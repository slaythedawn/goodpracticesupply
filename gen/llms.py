# docs/llms.txt — a plain-text map of the site for language models.
#
# llms.txt is a proposed convention (llmstxt.org), not a standard, and no major
# model provider has committed to reading it. It is here because it costs a few
# kilobytes and the downside is nil, not because it is known to do anything.
# The work that actually earns a citation is the answer-first copy on each guide
# and the structured data in the head.
#
# Only indexable pages are listed, for the same reason the sitemap lists only
# those: the shop is fifty-seven placeholder products at prices no factory has
# quoted, and pointing anything at it would be worse than pointing nothing.

import io, os, pathlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pagemeta as META
import seo as SEO
from content import PAGES
from guidecontent import PUBLISHED_GUIDES as GUIDES, A_NOTE
from catalogue import CATEGORIES
from inline import EXTERNAL
import directory as DIRECTORY
import re

DOCS = str(pathlib.Path(__file__).resolve().parent.parent / 'docs')

INTRO = """> Australian supplier of medical consumables to clinics and to people managing
> treatment at home. %s

Good Practice Supply sells consumables only: syringes, needles, gloves, swabs,
dressings, diagnostics and clinical waste. We do not supply peptides, hormones
or any prescription medicine, in any form. Nothing on this site is medical
advice, and the directions of a prescriber or treating practitioner come first.

%s Clinic account
applications are open.

The full text of every guide, in one plain file, is at
https://goodpracticesupply.com.au/llms-full.txt
"""

SECTIONS = [
 ('Start here', ['/']),
 ('Tools', ['/gauge-finder', '/tools/first-aid-kit-checklist', '/tools/supply-list', '/tools/reconstitution-calculator']),
 ('Guides', ['/learn/needle-gauge-chart', '/for/glp-1-injections',
             '/for/trt-injections', '/for/peptide-reconstitution',
             '/for/diabetes-at-home', '/for/wound-care-at-home',
             '/for/clinic-fit-out']
            + ['/learn/' + g['slug'] for g in GUIDES] + ['/learn']),
 ('About', ['/about', '/always-stocked', '/clinic-portal', '/contact']),
]

# llms-full.txt is the same idea one step further: the guides themselves as
# plain Markdown, so a model that fetches one file has every answer the site
# gives without parsing fourteen pages of markup. Like llms.txt it is a
# convention and not a standard. It is generated from the same data as the
# pages, so it cannot say anything the pages do not.
_INT = re.compile(r'\]\((/[A-Za-z0-9\-/]*)\)')
_EXT = re.compile(r'\]\(ext:([a-z0-9\-]+)\)')


def absolute(text):
    text = _INT.sub(lambda m: '](%s%s)' % (SEO.ORIGIN, m.group(1)), text)
    return _EXT.sub(lambda m: '](%s)' % EXTERNAL[m.group(1)], text)


def full():
    o = ['# %s: the guides in full' % SEO.BRAND, '',
         '> ' + A_NOTE, '',
         'Good Practice Supply sells medical consumables only. It does not supply '
         'peptides, hormones or any prescription medicine. These guides describe '
         'equipment. They are not medical advice.', '']
    for g in GUIDES:
        o += ['---', '', '# ' + g['title'], '',
              'Source: %s/learn/%s' % (SEO.ORIGIN, g['slug']), '',
              '**The short answer.** ' + g['answer'], '']
        for heading, paras in g['body']:
            o += ['## ' + heading, '']
            for para in paras:
                o += [absolute(para), '']
        if g.get('table'):
            caption, heads, rows = g['table']
            o += ['## ' + caption, '',
                  '| ' + ' | '.join(heads) + ' |',
                  '| ' + ' | '.join('---' for _ in heads) + ' |']
            o += ['| ' + ' | '.join(str(c) for c in row) + ' |' for row in rows]
            o.append('')
        if g.get('faq'):
            o += ['## Questions', '']
            for q, a in g['faq']:
                o += ['**%s** %s' % (q, absolute(a)), '']
    path = DOCS + '/llms-full.txt'
    io.open(path, 'w', encoding='utf-8').write('\n'.join(o).rstrip() + '\n')
    print('llms-full.txt: %d guides, %d bytes' % (len(GUIDES), os.path.getsize(path)))


def main():
    meta = META.all_pages()
    answers = {'/for/' + p['slug']: p['answer'] for p in PAGES}
    answers.update({'/learn/' + g['slug']: g['answer'] for g in GUIDES})
    intro = INTRO % (
        ('Every price is on the page and visible without an account,\n'
         '> which is not true of the incumbents.',
         'Ordering is not open yet and prices shown are indicative.')
        if SEO.SHOW_PRICES else
        ('Ordering is not open yet and no prices are shown. When it opens,\n'
         '> every price will be on the page and visible without an account.',
         'Ordering is not open yet. Each product page says whether we are sourcing\n'
         'that product now or may add it later, and takes an email address either way.'))
    o = ['# %s' % SEO.BRAND, '', intro]
    for title, paths in SECTIONS:
        o.append('## %s' % title)
        o.append('')
        for path in paths:
            m = meta.get(path)
            if not m:
                raise SystemExit('llms: no metadata for ' + path)
            if not SEO.indexable(path):
                continue
            o.append('- [%s](%s%s): %s' % (m['title'], SEO.ORIGIN, path,
                                           answers.get(path) or m['desc']))
        o.append('')
    o += ['## Directory', '']
    for dpath, name, line in DIRECTORY.pages():
        o.append('- [%s](%s%s): %s' % (name, SEO.ORIGIN, dpath, line))
    o.append('')
    # The categories, named by what is in them. Listed only while the shop is
    # open to search, and with no prices: every price is still indicative.
    shop = [c for c in CATEGORIES if SEO.indexable('/shop/' + c['slug'])]
    if shop:
        o += ['## What the catalogue covers', '']
        for c in shop:
            o.append('- [%s](%s/shop/%s): %s.' % (
                c['name'], SEO.ORIGIN, c['slug'],
                ', '.join(p['name'] for p in c['products'])))
        o.append('')
    path = DOCS + '/llms.txt'
    io.open(path, 'w', encoding='utf-8').write('\n'.join(o).rstrip() + '\n')
    print('llms.txt: %d links, %d bytes' % (
        sum(len(p) for _, p in SECTIONS), os.path.getsize(path)))
    full()


if __name__ == '__main__':
    main()
