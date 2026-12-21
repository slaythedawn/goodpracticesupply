# The guide cards on the Learn index.
#
# They used to be typed into docs/learn.html by hand while the guides themselves
# lived in guidecontent.py, which is two sources of truth for the same facts and
# they had already drifted: nine cards for ten guides, and the sharps card still
# advertised a reading time and a summary that had been rewritten.
#
# A missing card is not a small thing here. The Learn index is how a reader and
# a crawler reach a guide, and the site has been caught once before publishing a
# page that nothing linked to.
#
# The array is fenced by a comment pair and replaced wholesale on every run, so
# this is safe to run repeatedly. Everything outside the fence is left alone.

import io, os, pathlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from buyingguides import PUBLISHED_GUIDES as GUIDES, write_search_index

DOCS = str(pathlib.Path(__file__).resolve().parent.parent / 'docs')
OPEN, CLOSE = '/* gen:learncards */', '/* /gen:learncards */'

# Which guides sit under which heading, in the order they should be read. A
# guide missing from here is a mistake rather than a choice, so the build fails
# rather than quietly dropping a card.
SECTIONS = [
    ('Restocking supplies', ['blood-glucose-meter-test-strips', 'incontinence-products',
                             'paper-towel-dispenser-refills']),
    ('Getting started', ['needle-numbers-explained', 'gauge-comparison',
                         'reading-a-syringe', 'first-injection']),
    ('Technique', ['subcutaneous-technique', 'intramuscular-technique',
                   'reconstitution-basics']),
    ('Standards and disposal', ['sharps-disposal-australia', 'artg-explained',
                                'surgical-mask-levels', 'storing-supplies']),
    ('Dressings, tape and prep', ['wound-dressing-types', 'gauze-swabs-explained', 'bandage-types',
                                  'medical-tape-types',
                                  'alcohol-swabs-and-wipes']),
]


def esc(s):
    return s.replace('\\', '\\\\').replace("'", "\\'")


def build():
    by_slug = {g['slug']: g for g in GUIDES}
    placed = [s for _, slugs in SECTIONS for s in slugs]
    missing = [g['slug'] for g in GUIDES if g['slug'] not in placed]
    assert not missing, 'guides with no card on the Learn index: %s' % missing
    unknown = [s for s in placed if s not in by_slug]
    assert not unknown, 'cards for guides that do not exist: %s' % unknown

    out = [OPEN]
    for title, slugs in SECTIONS:
        n = len(slugs)
        out.append("        { title: '%s', count: '%d guide%s', articles: ["
                   % (esc(title), n, '' if n == 1 else 's'))
        rows = []
        for slug in slugs:
            g = by_slug[slug]
            rows.append("          { meta: '%s', title: '%s', href: '/learn/%s', "
                        "body: '%s' }"
                        % (esc(g['meta']), esc(g['title']), g['slug'], esc(g['blurb'])))
        out.append(',\n'.join(rows))
        out.append('        ] },')
    out.append('      ' + CLOSE)
    return '\n'.join(out)


HOPEN, HCLOSE = '<!-- gen:learncards-html -->', '<!-- /gen:learncards-html -->'


def h(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
             .replace('"', '&quot;'))


def build_html():
    """The same cards as plain HTML.

    Until 7 December 2026 the cards were drawn in the browser from the array
    above, so the page as served held no link to any guide. A crawler that does
    not run the script, or has not got round to it, found the Learn index empty.
    Search Console showed forty-five pages discovered and never fetched. Links
    that exist in the HTML itself are the cheapest thing we control.
    """
    by_slug = {g['slug']: g for g in GUIDES}
    from stockroutes import toolbox
    o = [HOPEN + '\n', toolbox()]
    for title, slugs in SECTIONS:
        n = len(slugs)
        o.append('          <div style="margin-bottom:clamp(36px,5vw,56px)">\n'
                 '            <div style="display:flex;justify-content:space-between;align-items:baseline;gap:24px;flex-wrap:wrap;margin-bottom:20px">\n'
                 '              <h2 style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:clamp(22px,2.4vw,30px);letter-spacing:-.025em;margin:0">%s</h2>\n'
                 '              <span style="font-family:\'IBM Plex Mono\',monospace;font-weight:500;font-size:11.5px;color:#59595A">%d guide%s</span>\n'
                 '            </div>\n'
                 '            <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(260px,100%%),1fr));gap:14px">\n'
                 % (h(title), n, '' if n == 1 else 's'))
        for slug in slugs:
            g = by_slug[slug]
            o.append('              <a href="/learn/%s" data-card style="background:#FAFAFA;border:1px solid #E3E3E1;border-radius:22px;padding:26px 24px;display:flex;flex-direction:column;gap:30px" style-hover="border-color:#0E0E0E">\n'
                     '                <span style="font-family:\'IBM Plex Mono\',monospace;font-weight:500;font-size:11.5px;color:#59595A">%s</span>\n'
                     '                <span>\n'
                     '                  <span style="display:block;font-family:\'Archivo\',sans-serif;font-weight:600;font-size:19px;letter-spacing:-.022em;line-height:1.25;margin-bottom:9px">%s</span>\n'
                     '                  <span style="display:block;font-size:15.5px;line-height:1.55;color:#3A3A38">%s</span>\n'
                     '                </span>\n'
                     '              </a>\n'
                     % (g['slug'], h(g['meta']), h(g['title']), h(g['blurb'])))
        o.append('            </div>\n          </div>\n')
    o.append('        ' + HCLOSE)
    return ''.join(o)


def place_html(s):
    block = build_html()
    if HOPEN in s:
        i = s.index(HOPEN)
        j = s.index(HCLOSE, i) + len(HCLOSE)
        return s[:i] + block + s[j:]
    # First run: replace the scripted list, outer tag to its matching close.
    start = s.index('<sc-for list="{{ groups }}"')
    inner = s.index('<sc-for', start + 10)
    first_close = s.index('</sc-for>', inner)
    end = s.index('</sc-for>', first_close + 9) + len('</sc-for>')
    return s[:start] + block + s[end:]


def main():
    # The chart and shop have now been generated. Add the buying tools
    # before assembling their links and before the final metadata passes.
    from buyerpages import extend_pages
    extend_pages(pathlib.Path(DOCS))
    path = DOCS + '/learn.html'
    s = io.open(path, encoding='utf-8').read()
    block = build()

    if OPEN in s:
        i = s.index(OPEN)
        j = s.index(CLOSE, i) + len(CLOSE)
        new = s[:i] + block + s[j:]
    else:
        # First run: swallow the hand-written array between "groups: [" and the
        # line that closes it, and fence what replaces it.
        start = s.index('      groups: [') + len('      groups: [\n')
        end = s.index('\n      ]\n', start) + 1
        new = s[:start] + block + s[end:]

    new = place_html(new)

    if new != s:
        io.open(path, 'w', encoding='utf-8').write(new)
    cards = sum(len(v) for _, v in SECTIONS)
    from buyerarticles import write_buyers
    write_buyers(DOCS)
    write_search_index(DOCS)
    print('learn index: %d cards across %d sections%s'
          % (cards, len(SECTIONS), '' if new != s else ' (no change)'))


if __name__ == '__main__':
    main()
