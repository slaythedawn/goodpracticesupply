"""Run offline with python checks/intent_routes_test.py after building docs."""

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'gen'), str(ROOT / 'seo')]
import intent_routes as routes
import internal_links
import opportunities as jobs


class IntentRoutes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = internal_links.load()

    def test_reviewed_destinations_are_indexable(self):
        missing = [path for path in routes.PHRASES if path + '.html' not in self.pages]
        self.assertEqual([], missing)
        self.assertEqual(sum(map(len, routes.PHRASES.values())), len(routes.ROUTES))

    def test_equipment_and_information_have_different_destinations(self):
        for term, path in {
                'Sharps bin': routes.CONTAINERS,
                'sharps disposal bin': routes.CONTAINERS,
                'sharps containers': routes.CONTAINERS,
                'sharps bin disposal': routes.DISPOSAL,
                'sharps disposal near me': '/directory',
                'sharps disposal Perth': '/directory/sharps-disposal-perth',
                'sharps container disposal Melbourne': '/directory/sharps-disposal-melbourne',
                'alcohol wipes': '/learn/alcohol-swabs-and-wipes',
                'bulk alcohol swabs': '/shop/diluents-swabs/alcohol-swabs',
                'gauze swabs': '/shop/wound-care/sterile-gauze-swabs',
                'sterile gauze': '/shop/wound-care/sterile-gauze-swabs',
                'gauze swab sizes': '/learn/gauze-swabs-explained',
                'woven vs non-woven swabs': '/learn/gauze-swabs-explained',
                'what is 8-ply gauze': '/learn/gauze-swabs-explained',
                'what are gauze swabs': '/learn/gauze-swabs-explained',
                '1 mL syringe': routes.SYRINGES,
                '10ml syringe': routes.SYRINGES + '/luer-slip-syringes',
                '.5ml insulin syringe': routes.INSULIN_SYRINGES,
                '1 mL insulin syringe': routes.INSULIN_SYRINGES,
        }.items():
            with self.subTest(term=term):
                result = routes.resolve(term, self.pages, '/directory.html', 1, None)
                self.assertEqual((path + '.html', 1, ''), result)

    def test_unverified_variants_never_inherit_an_unrelated_destination(self):
        for term in ('black nitrile gloves', 'nitrile gloves black', 'heavy-duty nitrile gloves',
                     'blue nitrile gloves', 'ear syringe', 'oral syringe', 'dental syringe',
                     'syringe pump', '2ml syringe', '20 mL syringes', '2ml insulin syringe',
                     'bacteriostatic water'):
            with self.subTest(term=term):
                path, fit, reason = routes.resolve(term, self.pages, '/directory.html', 1, None)
                self.assertEqual((None, 0), (path, fit))
                self.assertTrue(reason)

    def test_missing_destination_and_retired_observation_block_briefing(self):
        self.assertTrue(routes.resolve('sharps bin', {}, '/directory.html', 1, None)[2])
        stale = {'path': '/removed', 'position': 32}
        self.assertTrue(routes.resolve('other', self.pages, None, 0, stale)[2])
        self.assertEqual(('/directory.html', .6, ''),
                         routes.resolve('other', self.pages, '/directory.html', .6, None))

    def test_holds_are_isolated_and_survive_the_complete_queue(self):
        terms = ['disposable nitrile gloves', 'nitrile disposable gloves', 'nitrile gloves',
                 'sharps bin', 'sharps disposal perth', '2ml syringe', '3ml syringe']
        false_match = '/directory/sharps-disposal-perth/bassendean'
        seen = {'sharps disposal perth': {'path': false_match, 'position': 5, 'impressions': 1}}
        keywords = {'keywords': [{'keyword': term, 'volume': 100} for term in terms]}
        rows = jobs.score_rows(keywords, {}, {}, seen, self.pages)
        jobs.apply_triage(rows, [{'keyword': term, 'safe_to_target': .99} for term in terms])
        clusters = {c['target']: c for c in jobs.cluster(rows)}
        self.assertEqual(set(terms), set(clusters))
        for term in terms[:3]:
            self.assertEqual(routes.GLOVES, clusters[term]['page'])
        conflict = clusters['sharps disposal perth']['members'][0]
        self.assertEqual(false_match, conflict['our_page'])
        self.assertEqual('/directory/sharps-disposal-perth', conflict['best_home'])
        for term, c in clusters.items():
            with self.subTest(term=term):
                allowed = term in ('sharps bin', '3ml syringe')
                self.assertEqual(allowed, jobs.ready(c, for_inspection=True)[0])
                self.assertFalse(jobs.ready(c)[0])
        _, _, checks = jobs.prioritise(list(clusters.values()), {}, {}, {}, {}, '2026-12-20', {})
        self.assertCountEqual([routes.CONTAINERS, routes.SYRINGES], [c['page'] for c in checks])


if __name__ == '__main__':
    unittest.main()
