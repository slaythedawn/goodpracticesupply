"""Read optional GA4 outcomes in memory for a private review.

Counts are events in Organic Search sessions attributed to the landing page.
They are neither unique people nor proof that a particular query converted.
An absent path has no usable observation. Never write these counts to the
public queue, workflow summary or logs.
"""

import datetime
import json
import os
import re


EVENTS = ('sign_up', 'product_interest', 'catalogue_click')
SCOPE = 'https://www.googleapis.com/auth/analytics.readonly'


def _batch(property_id, account, reports):
    from google.oauth2 import service_account
    from googleapiclient.discovery import build

    creds = service_account.Credentials.from_service_account_info(
        json.loads(account), scopes=[SCOPE])
    api = build('analyticsdata', 'v1beta', credentials=creds, cache_discovery=False)
    return api.properties().batchRunReports(
        property='properties/' + property_id, body={'requests': reports}).execute()


def _reports(start, end):
    # Session totals must be measured separately. Summing a breakdown of
    # sessions by event would count one session several times.
    organic = {'filter': {'fieldName': 'sessionDefaultChannelGroup',
                          'stringFilter': {'matchType': 'EXACT', 'value': 'Organic Search'}}}
    events = {'filter': {'fieldName': 'eventName', 'inListFilter': {
        'values': ['page_view', *EVENTS], 'caseSensitive': True}}}
    base = {'dateRanges': [{'startDate': start, 'endDate': end}], 'limit': '10000'}
    return [
        dict(base, dimensions=[{'name': 'landingPage'}], metrics=[{'name': 'sessions'}],
             dimensionFilter=organic),
        dict(base, dimensions=[{'name': 'landingPage'}, {'name': 'eventName'}],
             metrics=[{'name': 'eventCount'}],
             dimensionFilter={'andGroup': {'expressions': [organic, events]}}),
    ]


def _rows(report, request):
    meta = report['metadata']
    rows = report['rows']
    if (not rows or report['rowCount'] != len(rows)
            or meta.get('dataLossFromOtherRow') or meta.get('subjectToThresholding')
            or meta.get('samplingMetadatas') or meta.get('emptyReason')
            or report['dimensionHeaders'] != request['dimensions']
            or [h['name'] for h in report['metricHeaders']] != [request['metrics'][0]['name']]):
        raise ValueError('Incomplete GA4 report')
    seen = set()
    for row in rows:
        key = tuple(d['value'] for d in row['dimensionValues'])
        value, = row['metricValues']
        if (len(key) != len(request['dimensions']) or key in seen
                or not re.fullmatch(r'[0-9]+', value['value'])):
            raise ValueError('Invalid GA4 row')
        seen.add(key)
        yield key, int(value['value'])


def read_outcomes(start, end, paths):
    """Return ('available', per-page counts) or ('unavailable', {}) on any gap."""
    prop = os.getenv('GA4_PROPERTY_ID', '')
    account = os.getenv('GA4_SERVICE_ACCOUNT_JSON')
    if not account or not re.fullmatch('[1-9][0-9]*', prop):
        return 'unavailable', {}
    try:
        allowed = set(paths)
        if not allowed or datetime.date.fromisoformat(start) > datetime.date.fromisoformat(end):
            return 'unavailable', {}
        reports = _reports(start, end)
        sessions, actions = _batch(prop, account, reports)['reports']
        result = {path: dict.fromkeys(EVENTS, 0) | {'sessions': count}
                  for (path,), count in _rows(sessions, reports[0])
                  if path in allowed and count > 0}
        # A page view confirms the event feed returned data for this landing
        # page even if no sign-up, product request or catalogue click occurred.
        observed = set()
        for (path, event), count in _rows(actions, reports[1]):
            if path not in result:
                continue
            if event == 'page_view' and count > 0:
                observed.add(path)
            elif event in EVENTS:
                result[path][event] = count
        if result and observed == set(result):
            return 'available', result
    except Exception:
        # Authentication and transport errors can contain private details.
        # This optional measurement must never interrupt the search audit.
        pass
    return 'unavailable', {}
