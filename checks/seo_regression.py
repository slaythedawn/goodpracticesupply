"""Offline checks for sitemap dates and the daily SEO queue."""

import pathlib
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'gen'), str(ROOT / 'seo')]
import sitemap
import opportunities as jobs


PAGE = b'''<title>Sample</title><meta name="description" content="Details">
<script type="application/ld+json">{"name":"Entry"}</script>
<header>Menu</header><main><h1>Guide</h1><a href="/learn">Read</a>
<img src="/_vercel/image?url=%2Fphoto.jpg&w=800" alt="Photograph">
<script>const x = 0;</script></main><footer>Links</footer>'''


class Sitemap(unittest.TestCase):
    def test_deferred_url_bindings_keep_their_fingerprint(self):
        raw = PAGE.replace(b'/learn', b'{{ link }}').replace(b'/_vercel/image?url=%2Fphoto.jpg&w=800', b'{{ art }}')
        deferred = raw.replace(b' href=', b' sc-camel-href=').replace(b' src=', b' sc-camel-src=')
        self.assertEqual(sitemap.content_hash(raw), sitemap.content_hash(deferred))
        for binding in (b'{{ link }}', b'{{ art }}'):
            self.assertNotEqual(sitemap.content_hash(raw), sitemap.content_hash(deferred.replace(binding, b'{{ other }}')))

    def test_only_meaningful_changes_advance_dates(self):
        original = sitemap.content_hash(PAGE)
        for part in (b'Menu', b'Links', b'x = 0', b'w=800'):
            self.assertEqual(original, sitemap.content_hash(PAGE.replace(part, b'other')))
        for part in (b'Sample', b'Details', b'Entry', b'Guide', b'/learn', b'photo.jpg', b'Photograph'):
            self.assertNotEqual(original, sitemap.content_hash(PAGE.replace(part, b'other')))
        with self.assertRaises(ValueError):
            sitemap.content_hash(b'<html></html>')

    def test_migration_checks_baseline_and_preserves_indexnow_token(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(sitemap, 'DOCS', folder):
            old = pathlib.Path(folder) / 'before'
            old.mkdir()
            page = pathlib.Path(folder) / 'index.html'
            page.write_bytes(PAGE.replace(b'Menu', b'Navigation'))
            stamp = {'/': {'hash': sitemap.digest(PAGE), 'date': '2026-12-01'}}
            (old / 'index.html').write_bytes(b'wrong')
            with self.assertRaises(ValueError):
                sitemap.lastmod('/', stamp, '2026-12-02', old)
            (old / 'index.html').write_bytes(PAGE)
            self.assertEqual('2026-12-01', sitemap.lastmod('/', stamp, '2026-12-02', old))
            self.assertEqual(sitemap.digest(PAGE), stamp['/']['hash'])
            page.write_bytes(PAGE.replace(b'Guide', b'Updated'))
            self.assertEqual('2026-12-03', sitemap.lastmod('/', stamp, '2026-12-03'))
            self.assertNotEqual(sitemap.digest(PAGE), stamp['/']['hash'])
            self.assertEqual('2026-12-03', sitemap.lastmod('/', stamp, '2026-12-04'))


def cluster(path, **changes):
    return dict({'key': path, 'action': 'expand', 'held': [], 'unjudged': 0,
                 'page': path, 'target': 'test'}, **changes)


def row(query, path, impressions, position):
    return {'keys': [query, 'https://goodpracticesupply.com.au' + path],
            'impressions': impressions, 'position': position, 'clicks': 1}


class Briefs(unittest.TestCase):
    def test_unconfirmed_recrawls_are_held(self):
        stamps = {'/a': {'date': '2026-12-15'}}
        for crawl in (None, 'invalid', '2026-12-13', '2026-12-15', '2026-12-21'):
            inspection = {'pages': {'/a': crawl}}
            self.assertTrue(jobs.recrawl_hold('/a', stamps, inspection, '2026-12-20'))
        self.assertFalse(jobs.recrawl_hold('/a', stamps, {'pages': {'/a': '2026-12-16'}},
                                           '2026-12-20'))

    def test_inspection_priority_and_safety(self):
        cases = [cluster('/a'), cluster('/b'), cluster('/c', held=['unsafe']),
                 cluster('/d', unjudged=1), cluster('/e'), cluster('/f'),
                 cluster('/g', action_kind='expand_unseen'), cluster('/h'),
                 cluster('/i', action='new', in_our_catalogue=False)]
        stamps = {c['page']: {'date': '2026-12-15'} for c in cases}
        inspections = {'pages': {'/g': '2026-12-17', '/h': '2026-12-17'}}
        snapshot = {'rows': [row('test', '/b', 40, 8), row('test', '/a', 2, 4)]}
        allowed, held, checks = jobs.prioritise(
            cases, {'/e': '2026-12-18'}, {'/f': {'date': '2026-12-01'}},
            stamps, inspections, '2026-12-20', snapshot)
        self.assertEqual(['/h'], [c['page'] for c in allowed])
        self.assertEqual(8, len(held))
        self.assertEqual(['/b', '/a'], [item['page'] for item in checks])

    def test_queries_are_cleared_and_sorted_by_demand(self):
        snapshot = {'rows': [row('first', '/a', 40, 12), row('second', '/a', 3, 5),
                             row('deep', '/a', 60, 48), row('unreviewed', '/a', 200, 4)]}
        rows = jobs.near_misses('/a', snapshot, {'first', 'second', 'deep'})
        self.assertEqual(['first', 'second', 'deep'], [r['query'] for r in rows])

    def test_review_instructions_and_evidence_age(self):
        ages = jobs.data_ages('2026-12-20', {'pulled': '2026-12-01'}, {}, {}, {}, {})
        c = cluster(None, action='new', why='Test', score=1, volume=5, terms=['test'],
                    rivals=[], members=[], constraint='')
        text = jobs.brief(c, '2026-12-20', ages=ages)
        self.assertIn('19 days old', text)
        self.assertIn('seo/copy-review.md', text)
        self.assertNotIn('checks/compliance.py', text)
        self.assertIn('internal_links.py --dry-run', text)


if __name__ == '__main__':
    unittest.main()
