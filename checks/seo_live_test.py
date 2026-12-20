"""Offline checks for the private Search Console handoff between Actions steps."""

import contextlib
import datetime
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'seo'))
import performance as measurement


def sample():
    today = datetime.date.today()
    end = today - datetime.timedelta(days=3)
    rows = []
    for i in range(5):
        page = '/learn/one' if i == 0 else '/learn/two'
        rows.append({'keys': ['privatequery %d' % i,
                              'https://goodpracticesupply.com.au' + page + '?q=privatequery'],
                     'clicks': 0, 'impressions': 12, 'position': 8 if i == 0 else 42})
    return {'property': measurement.PROPERTY, 'start': (end - datetime.timedelta(days=27)).isoformat(),
            'end': end.isoformat(), 'pulled': today.isoformat(), 'rows': rows}


class LiveMeasurement(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name) / 'repository'
        seo = root / 'seo'
        seo.mkdir(parents=True)
        self.runner = Path(temp.name) / 'runner'
        self.runner.mkdir()
        self.env = self.runner / 'environment'
        self.env.touch()
        self.offline = dict(sample(), rows=[{'keys': ['offline', 'https://goodpracticesupply.com.au/'],
                                             'clicks': 1, 'impressions': 30, 'position': 2}])
        (seo / 'gsc-snapshot.json').write_text(json.dumps(self.offline))
        (seo / 'keywords-au.json').write_text('{"keywords":[]}')
        state = patch.multiple(measurement, ROOT=root, HISTORY=seo / 'performance.json',
                               WEIGHTS=seo / 'weights.json', SNAPSHOT=seo / 'gsc-snapshot.json')
        state.start()
        self.addCleanup(state.stop)
        env = patch.dict(os.environ, {'GITHUB_ACTIONS': 'true', 'GITHUB_RUN_ID': '321',
                                     'GITHUB_RUN_ATTEMPT': '1', 'GITHUB_REPOSITORY': 'demo/site',
                                     'GITHUB_JOB': 'loop', 'RUNNER_TEMP': str(self.runner),
                                     'GITHUB_ENV': str(self.env)}, clear=True)
        env.start()
        self.addCleanup(env.stop)

    def measure(self, *args, failure=None, expected=0):
        live = sample()
        del live['pulled']  # The API supplies the date window. Measurement adds the pull date.
        output = io.StringIO()
        with patch.dict(os.environ, GSC_SERVICE_ACCOUNT_JSON='test-only'), \
                patch.object(sys, 'argv', ['performance.py', *args]), \
                patch.object(measurement, 'fetch_live', return_value=live, side_effect=failure), \
                contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            self.assertEqual(expected, measurement.main())
        self.assertNotIn('privatequery', output.getvalue())
        if self.env.read_text():
            key, name = self.env.read_text().strip().split('=')
            self.assertEqual(measurement.HANDOFF, key)
            os.environ[key] = name  # The decision step receives no credentials.
            return self.runner / name

    def test_live_handoff_keeps_queries_out_of_repo_history_and_logs(self):
        path = self.measure()
        self.assertEqual(0o600, path.stat().st_mode & 0o777)
        self.assertEqual(sample(), measurement.decision_snapshot())
        self.assertEqual(self.offline, measurement.load_snapshot(measurement.SNAPSHOT))
        self.assertFalse(measurement.HISTORY.exists())
        self.assertEqual({}, json.loads(measurement.WEIGHTS.read_text())['pages'])
        self.assertNotIn('/learn/one', measurement.WEIGHTS.read_text())
        for file in [self.env, *measurement.HISTORY.parent.iterdir()]:
            self.assertNotIn('privatequery', file.read_text())

    def test_offline_fallback_only_without_live_data_or_credentials(self):
        self.assertEqual(self.offline, measurement.decision_snapshot())
        with patch.dict(os.environ, GSC_SERVICE_ACCOUNT_JSON='test-only'), self.assertRaises(ValueError):
            measurement.decision_snapshot()
        measurement.SNAPSHOT.write_text('{}')
        with self.assertRaises(ValueError):
            measurement.decision_snapshot()

    def test_other_jobs_runs_attempts_and_stale_measurements_fail_closed(self):
        path = self.measure()
        for key in ('GITHUB_REPOSITORY', 'GITHUB_RUN_ID', 'GITHUB_RUN_ATTEMPT', 'GITHUB_JOB'):
            with self.subTest(key=key), patch.dict(os.environ, {key: 'other'}), self.assertRaises(ValueError):
                measurement.decision_snapshot()
        created = json.loads(path.read_text())['created']
        for now in (created - 1, created + 3601):
            with patch.object(measurement.time, 'time', return_value=now), self.assertRaises(ValueError):
                measurement.decision_snapshot()

    def test_invalid_handoff_never_uses_committed_rows(self):
        path = self.measure()
        original = json.loads(path.read_text())
        for change in ({'property': 'another'}, {'end': '2000-01-01'}, {'rows': []},
                       {'rows': [{}]}, {'rows': [dict(sample()['rows'][0], position=float('nan'))]}):
            path.write_text(json.dumps(dict(original, snapshot=dict(sample(), **change))))
            with self.subTest(change=list(change)), self.assertRaises(ValueError):
                measurement.decision_snapshot()
        path.write_text('invalid')
        with self.assertRaises(ValueError):
            measurement.decision_snapshot()
        path.unlink()
        with self.assertRaises(ValueError):
            measurement.decision_snapshot()
        path.symlink_to(measurement.SNAPSHOT)
        with self.assertRaises(ValueError):
            measurement.decision_snapshot()

    def test_dry_run_and_api_failure_do_not_write_or_expose_queries(self):
        self.assertIsNone(self.measure('--dry-run'))
        self.assertIsNone(self.measure(failure=RuntimeError('privatequery'), expected=3))
        self.assertFalse(measurement.WEIGHTS.exists())
        self.assertFalse(measurement.HISTORY.exists())
        self.assertEqual([self.env], list(self.runner.iterdir()))


if __name__ == '__main__':
    unittest.main()
