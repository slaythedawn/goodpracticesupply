"""Offline tests for the optional, private GA4 review."""

import contextlib
import io
import os
import pathlib
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'seo'))
import organic_metrics as ga


def report(dimensions, metric, data):
    return {'dimensionHeaders': [{'name': d} for d in dimensions],
            'metricHeaders': [{'name': metric, 'type': 'TYPE_INTEGER'}],
            'metadata': {'timeZone': 'Australia/Sydney'}, 'rowCount': len(data),
            'rows': [{'dimensionValues': [{'value': d} for d in keys],
                      'metricValues': [{'value': str(n)}]} for *keys, n in data]}


@patch.dict(os.environ, {'GA4_PROPERTY_ID': '123', 'GA4_SERVICE_ACCOUNT_JSON': 'mock'}, clear=True)
class Outcomes(unittest.TestCase):
    def setUp(self):
        call = patch.object(ga, '_batch')
        self.fetch = call.start()
        self.addCleanup(call.stop)
        self.sessions = report(['landingPage'], 'sessions', [('/a', 8), ('/', 4), ('/ignored', 1)])
        self.events = report(['landingPage', 'eventName'], 'eventCount', [
            ('/a', 'page_view', 12), ('/a', 'sign_up', 1), ('/a', 'product_interest', 2),
            ('/a', 'catalogue_click', 17), ('/ignored', 'sign_up', 3), ('/', 'page_view', 4)])
        self.fetch.return_value = {'reports': [self.sessions, self.events]}

    def read(self):
        return ga.read_outcomes('2026-11-18', '2026-12-15', {'/', '/a', '/no-observation'})

    def test_independent_denominator_and_event_counts(self):
        self.assertEqual(self.read(), ('available', {
            '/a': dict(sessions=8, sign_up=1, product_interest=2, catalogue_click=17),
            '/': dict(sessions=4, sign_up=0, product_interest=0, catalogue_click=0)}))
        sessions, events = self.fetch.call_args.args[2]
        self.assertEqual(sessions['dimensions'], [{'name': 'landingPage'}])
        self.assertEqual(sessions['metrics'], [{'name': 'sessions'}])
        self.assertEqual(events['metrics'], [{'name': 'eventCount'}])
        self.assertEqual(events['dateRanges'], sessions['dateRanges'])
        self.assertEqual(sessions['dimensionFilter']['filter']['stringFilter']['value'], 'Organic Search')
        filters = events['dimensionFilter']['andGroup']['expressions']
        self.assertEqual(filters[0], sessions['dimensionFilter'])
        self.assertEqual(set(filters[1]['filter']['inListFilter']['values']), {'page_view', *ga.EVENTS})

    def test_no_implicit_credentials_or_invalid_window(self):
        self.assertEqual(ga.read_outcomes('2026-12-15', '2026-11-18', {'/'}), ('unavailable', {}))
        for key in ('GA4_PROPERTY_ID', 'GA4_SERVICE_ACCOUNT_JSON'):
            with patch.dict(os.environ, {key: '', 'GSC_SERVICE_ACCOUNT_JSON': 'mock'}):
                self.assertEqual(self.read(), ('unavailable', {}))
        self.fetch.assert_not_called()

    def test_private_errors_do_not_escape(self):
        self.fetch.side_effect = ValueError('an error containing credentials')
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            self.assertEqual(self.read(), ('unavailable', {}))
        self.assertEqual(buf.getvalue(), '')

    def test_missing_or_suppressed_data_is_unavailable(self):
        for change in ({'rowCount': 30000}, {'metadata': {'samplingMetadatas': [{}]}},
                       {'metadata': {'subjectToThresholding': True}},
                       {'metadata': {'dataLossFromOtherRow': True}}, {'metricHeaders': []},
                       {'rows': [], 'rowCount': 0}):
            for target in (self.events, self.sessions):
                with self.subTest(change=change), patch.dict(target, change):
                    self.assertEqual(self.read(), ('unavailable', {}))

    def test_no_event_coverage_for_a_measured_landing_page(self):
        self.events['rows'].pop()
        self.events['rowCount'] -= 1
        self.assertEqual(self.read(), ('unavailable', {}))

    def test_invalid_or_duplicated_observations(self):
        self.sessions['rows'][0]['metricValues'][0]['value'] = '-1'
        self.assertEqual(self.read(), ('unavailable', {}))
        self.sessions['rows'][0] = self.sessions['rows'][1]
        self.assertEqual(self.read(), ('unavailable', {}))


if __name__ == '__main__':
    unittest.main()
