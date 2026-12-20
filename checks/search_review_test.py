"""Verify disclosure limits and review timing without API access."""
import contextlib
import io
import json
import os
import pathlib
import sys
import unittest
from unittest.mock import patch

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'seo'))
import opportunities as jobs
import search_review as review
import organic_metrics

PAGE = '/learn/example'
START = '2026-11-18'
END = '2026-12-15'
TODAY = '2026-12-20'


def row(query='unreviewed', path=PAGE, position=5, impressions=5, clicks=0):
    return dict(keys=[query, 'https://goodpracticesupply.com.au' + path],
                position=position, impressions=impressions, clicks=clicks)


class Discovery(unittest.TestCase):
    def report(self, rows, crawl='2026-11-17', today=TODAY):
        return review.discovery(dict(rows=rows, start=START, end=END),
            {'keywords': [{'keyword': 'known'}]}, {PAGE: {'date': '2026-11-16'}},
            {'pages': {PAGE: crawl}}, today, jobs.recrawl_hold)

    def test_no_query_leak_or_brief(self):
        results = self.report([row('KNOWN'), row(), row(path='/privacy'), row(path='/learn/missing'),
                               row(position=21), row(position=3), row(impressions=4), row(clicks=1)])
        self.assertEqual(1, results['review_rows'])
        self.assertEqual(1, results['outside_tracked_list'])
        self.assertNotIn('unreviewed', json.dumps(results))
        self.assertNotIn('brief', results)
        self.assertFalse(results['pages'][0]['hold'])

    def test_crawl_and_full_window_before_evaluation(self):
        for crawl in (None, '2026-11-16', START, END, 'not a date'):
            self.assertTrue(self.report([row()], crawl)['pages'][0]['hold'])
        self.assertTrue(self.report([row()], today='2026-12-29')['pages'][0]['hold'])

    def test_public_jobs_cannot_print_organic_data(self):
        with patch.dict(os.environ, CI='true'), self.assertRaises(SystemExit):
            review.private_review()

    def test_private_priority_prefers_product_interest(self):
        def metrics(*args):
            return 'available', {
                '/learn': dict(sessions=100, product_interest=0, sign_up=0, catalogue_click=20),
                '/shop': dict(sessions=5, product_interest=1, sign_up=0, catalogue_click=0)}
        output = io.StringIO()
        with patch.dict(os.environ, {}, clear=True), patch.object(organic_metrics, 'read_outcomes', metrics), contextlib.redirect_stdout(output):
            review.private_review()
        report = output.getvalue().split('Landing page')[-1]
        self.assertLess(report.index('/shop'), report.index('/learn'))


if __name__ == '__main__':
    unittest.main()
