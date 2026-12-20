"""After generating the site run python3 -B checks/directory_test.py.

Read the generated pages instead of importing generators, which can write files.
"""
import html
import json
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree

BASE = Path(__file__).resolve().parents[1]
DOCS = BASE / 'docs'
RYDE = '/directory/sharps-disposal-sydney/ryde'


def read(path):
    return path.read_text(encoding='utf-8')


def page(path):
    return html.unescape(read(DOCS / (path.lstrip('/') + '.html')))


class Directory(unittest.TestCase):
    def test_regions_and_actions(self):
        hub = page('/directory')
        self.assertIn('<title>Sharps disposal and health services directory', hub)
        self.assertLess(hub.index('id="find-your-council"'), hub.index('id="dir-all"'))
        regions = 0
        for path in (BASE / 'gen/data').glob('sharps-*.json'):
            data = json.loads(read(path))
            if not data.get('councils'):
                continue
            regions += 1
            area = path.stem.removeprefix('sharps-').replace('south-east-queensland', 'brisbane')
            region = '/directory/sharps-disposal-' + area
            listing = page(region)
            finder = listing.index('id="find-your-council"')
            self.assertLess(finder, listing.index('id="dir-q"'))
            self.assertLess(finder, listing.index('data-d="chip"'))
            self.assertIn('data-region="%s"' % region, listing)
            for record in data['councils']:
                slug = record['slug']
                with self.subTest(region=region, council=slug):
                    entry = listing.split('id="%s"' % slug, 1)[1].split('</article>', 1)[0]
                    detail = page(region + '/' + slug)
                    head = detail.split('<main>', 1)[1].split('data-d="shell"', 1)[0]
                    date = record.get('checked', data['checked'])
                    description = re.search(r'<meta name="description" content="(.*?)">', detail)[1]
                    self.assertIn(date, description)
                    self.assertLessEqual(len(description), 170)
                    for block in (head, entry):
                        self.assertIn(date, block)
                        self.assertIn('data-d="act-q" href="/contact"', block)
                        source = block.index('data-d="act" href="%s"' % record['url'])
                        if record.get('phone'):
                            phone = block.index('data-d="act" href="tel:')
                            if record['status'] != 'found':
                                self.assertLess(phone, source)
                        else:
                            self.assertNotIn('href="tel:', block)
                    if record['status'] != 'found':
                        self.assertIn('What to ask the council', detail)
                        if record.get('exclusion'):
                            self.assertIn(record['exclusion'], head)
                            self.assertIn(record['exclusion'], entry)
                    if record.get('secondary'):
                        for block in (entry, detail):
                            self.assertIn('href="%s"' % record['secondary']['url'], block)
                    self.assertEqual('data-d="handout"' in detail, region + '/' + slug == RYDE)
        self.assertGreaterEqual(regions, 9)

    def test_ryde_print_guide(self):
        detail = page(RYDE)
        self.assertIn('View the 15 pharmacies', detail)
        self.assertIn('data-d="print"', detail)
        handout = detail.split('data-d="handout">', 1)[1].split('</section>', 1)[0]
        self.assertIn('Checked ', handout)
        self.assertIn('https://www.ryde.nsw.gov.au/', handout)
        self.assertIn('src="/brand/ryde-directory.svg"', handout)
        qr = ElementTree.parse(DOCS / 'brand/ryde-directory.svg')
        url = qr.find('{http://www.w3.org/2000/svg}title').text
        self.assertEqual(url, 'https://goodpracticesupply.com.au' + RYDE)
        self.assertIn(url, handout)


if __name__ == '__main__':
    unittest.main()
