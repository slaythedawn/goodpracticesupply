# The guides under /learn/.
#
# The Learn index has been advertising nine of them as cards linking to "#",
# and the nav promised a tenth, on a page open to search. This builds them.
#
# Copy lives in guidecontent.py. This file is only the page.

import io, os, pathlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shop import (HEAD, FOOTER, LEARNCOLS, MENUCOLS, HEADER_VALS, REVEAL,
                  SCRIPT_OPEN, MONO, WRAP, H1, H2, LEAD, CARD, crumbs, page, E,
                  prose, faq_block)
import seo as SEO
import capture
import feature
import images
from catalogue import I
from guidecontent import PUBLISHED_GUIDES as GUIDES, BY_SLUG, A_NOTE

DOCS = str(pathlib.Path(__file__).resolve().parent.parent / 'docs')

# One photograph per guide. Presentation rather than copy, so it lives here
# rather than in guidecontent.py, and a guide missing from the table fails the
# build the way a guide missing from the Learn index does. The alt text is the
# photograph, not the guide: somebody using a screen reader wants to know what
# is in the picture.
PHOTO = {
 'gauze-swabs-explained': ('gauze', 'Gauze squares in a stack beside sealed pouches'),
 'needle-numbers-explained': ('barrel', 'Syringes of three lengths laid side by side'),
 'gauge-comparison': ('needle_macro', 'A close view of a needle bevel'),
 'reading-a-syringe': ('syringes', 'Three insulin syringes out of the box'),
 'first-injection': ('vial_swabs', 'Foil swab sachets beside a small vial'),
 'subcutaneous-technique': ('pen_needles', 'Eight pen needles in their outer caps beside a plain box'),
 'intramuscular-technique': ('lengths', 'Three syringes with needles of different lengths'),
 'reconstitution-basics': ('vial_swabs', 'A vial of sterile diluent beside foil sachets'),
 'sharps-disposal-australia': ('sharps', 'A yellow sharps container with a white lid and a carry handle'),
 'artg-explained': ('carton', 'An opened carton of syringes'),
 'storing-supplies': ('tray', 'Sealed sachets fanned out'),
 'wound-dressing-types': ('dressings_set', 'Four dressings in a row: island, pad, hydrocolloid and foam'),
 'alcohol-swabs-and-wipes': ('vial_swabs', 'Foil swab sachets laid out beside a vial'),
 'medical-tape-types': ('rigid_tape', 'Three rolls of strapping tape'),
 'bandage-types': ('crepe', 'Four crepe bandages in different widths, one partly unrolled'),
 'surgical-mask-levels': ('masks', 'A plain box of surgical masks with three laid in front'),
}


def path_of(g):
    return '/learn/' + g['slug']


# Named references for specific educational examples. Keep source links out
# of the escaped body copy and FAQ schema.
GUIDE_SOURCES = {
    'gauze-swabs-explained': [
        ('Multigate, 8 ply gauze swabs and pack sizes',
         'https://www.multigate.com.au/sponges-swabs-gauze/11-666/'),
        ('Multigate, non-woven swabs',
         'https://www.multigate.com.au/sponges-swabs-gauze/47-601p/'),
        ('EDANA, how non-woven fabrics are made',
         'https://www.edana.org/nw-related-industry/what-are-nonwovens'),
    ],
    'gauge-comparison': [
        ('Embecta Australia, BD SafetyGlide syringe sizes (PDF)',
         'https://www.embecta.com/content/dam/embecta/docs/anz/AU_SafetyGlide_guide.pdf#page=2'),
        ('Needle gauge chart and diameter sources', '/learn/needle-gauge-chart#chart-sources'),
    ],
    'reading-a-syringe': [
        ('B. Braun, Omnifix syringe sizes and graduations (PDF)',
         'https://www.bbraun.com/content/dam/b-braun/global/website/products-and-therapies/oem/brochures/Omnifix_colored_plunger_ENGLISH_22.01.2014.pdf#page=4'),
        ('B. Braun, Omnifix 100 Solo unit scale', 'https://catalogs.bbraun.com/en-01/p/PRID00000666'),
        ('ISO 8537:2016, scope of the insulin syringe standard', 'https://www.iso.org/standard/60510.html'),
    ],
    'needle-numbers-explained': [
        ('ISO 6009:2016, hypodermic needle colour coding', 'https://www.iso.org/standard/63277.html'),
        ('Needle gauge chart and diameter sources', '/learn/needle-gauge-chart#chart-sources'),
    ],
    'sharps-disposal-australia': [
        ('Healthdirect, needlestick injuries and first aid',
         'https://www.healthdirect.gov.au/accidents-and-injuries/needlestick-injuries'),
        ('NSW Health, community sharps guidance (PDF)',
         'https://www.health.nsw.gov.au/community-sharps/Publications/nsw-community-sharps-guidance.pdf#page=17'),
    ],
    'wound-dressing-types': [
        ('Royal Children’s Hospital Melbourne, types of wound dressings (PDF)',
         'https://www.rch.org.au/uploadedFiles/Main/Content/rchcpg/Dressing_Choices.pdf'),
        ('Royal Children’s Hospital Melbourne, wound assessment and management',
         'https://www.rch.org.au/rchcpg/hospital_clinical_guideline_index/Wound_assessment_and_management/'),
    ],
    'alcohol-swabs-and-wipes': [
        ('DailyMed, example US alcohol prep pad label with batch and expiry details (PDF)',
         'https://dailymed.nlm.nih.gov/dailymed/getFile.cfm?setid=22babe01-af92-9e7e-e063-6394a90a7b9f&type=pdf#page=2'),
    ],
}


def guide_sources(slug):
    if slug not in GUIDE_SOURCES:
        return ''
    links = ''.join('<li><a style="color:#1C4034;text-decoration:underline;'
                    'text-underline-offset:3px" href="%s">%s</a></li>\n' % (E(url), E(label))
                    for label, url in GUIDE_SOURCES[slug])
    return ('    <section style="max-width:1440px;margin:auto;padding:26px clamp(20px,5vw,72px)">'
            '<h2 style="font-size:20px;margin:0 0 10px">Sources</h2>'
            '<ul style="margin:0;padding-left:20px;line-height:1.7">%s</ul></section>\n' % links)


def guide_action(slug):
    """Give the most useful next step a permanent link above the photograph."""
    swabs = '/shop/diluents-swabs/alcohol-swabs'
    actions = {
        'gauze-swabs-explained': ('#pack-count', 'Calculate swabs per box'),
        'sharps-disposal-australia': ('/directory#find-your-council',
                                      'Find your council by suburb or postcode'),
        'alcohol-swabs-and-wipes': (swabs + '#product-alert', 'Get an alert when alcohol swabs are available')
                                   if not SEO.SHOW_PRICES and not SEO.PURCHASABLE
                                   else (swabs, 'View alcohol swabs and pack sizes'),
        'wound-dressing-types': ('/shop/wound-care/hydrocolloid-foam-dressings',
                                 'Compare hydrocolloid and foam dressings'),
    }
    if slug not in actions:
        return ''
    href, label = actions[slug]
    return ('          <a href="%s" style="display:inline-flex;align-items:center;gap:12px;'
            'min-height:44px;padding:12px 18px;margin-top:16px;border-radius:22px;'
            'background:#1C4034;color:#FAFAFA;font-weight:500;line-height:1.35" '
            'style-hover="background:#143026">%s<span aria-hidden="true">&rarr;</span></a>\n'
            % (E(href), E(label)))


def hero(g):
    """The photograph, full width, under the heading.

    Eager rather than lazy, because on a guide this is the largest thing above
    the fold and lazy loading the element that decides Largest Contentful Paint
    is how a page gets slower by being careful.
    """
    key, alt = PHOTO[g['slug']]
    url = I[key]
    o = []
    a = o.append
    a('    <section style="border-bottom:1px solid #E3E3E1">\n')
    a('      <div style="max-width:1440px;margin:0 auto;padding:0 clamp(20px,5vw,72px) '
      'clamp(36px,5vw,60px)">\n')
    a('        <div style="aspect-ratio:21/9;border-radius:22px;overflow:hidden;'
      'background:#EDEDEB">\n')
    a('          <img src="%s"%s alt="%s" fetchpriority="high" decoding="async" '
      'style="width:100%%;height:100%%;object-fit:cover">\n'
      % (images.optimised(url, 1440), images.srcset(url), E(alt)))
    a('        </div>\n      </div>\n    </section>\n\n')
    return ''.join(o)


def table(spec):
    """An optional reference table on a guide. (caption, [headings], [[cells]]).

    Static HTML rather than a streaming component, because a table of numbers has
    no state and the guides are built as plain pages. It is also the shape Google
    lifts into a result, which is the point of putting one here: several of the
    searches this page is already shown for are asking where a single mark falls
    on a barrel, and a sentence answers that worse than a row does.
    """
    caption, headings, rows = spec
    o = []
    a = o.append
    a('    <section style="background:#F2F2F1;border-bottom:1px solid #E3E3E1">\n')
    a('      <div style="%s">\n' % WRAP)
    a('        <div style="max-width:74ch">\n')
    a('          <h2 style="%s">%s</h2>\n' % (H2, E(caption)))
    a('          <div style="overflow-x:auto;margin-top:clamp(20px,3vw,32px)">\n')
    a('            <table style="width:100%;border-collapse:collapse;font-size:16px">\n')
    a('              <thead><tr>\n')
    for h in headings:
        a('                <th scope="col" style="%s;font-size:11.5px;letter-spacing:.14em;'
          'text-transform:uppercase;color:#1C4034;text-align:left;padding:0 16px 12px 0;'
          'border-bottom:1px solid #C4C4C2;white-space:nowrap">%s</th>\n' % (MONO, E(h)))
    a('              </tr></thead>\n              <tbody>\n')
    for row in rows:
        a('                <tr>\n')
        for i, cell in enumerate(row):
            style = ('padding:13px 16px 13px 0;border-bottom:1px solid #E3E3E1;'
                     'line-height:1.5;color:%s' % ('#0E0E0E' if i == 0 else '#3A3A38'))
            if i == 0:
                a('                  <th scope="row" style="%s;%s;font-weight:500;'
                  'text-align:left;white-space:nowrap">%s</th>\n' % (MONO, style, E(cell)))
            else:
                a('                  <td style="%s">%s</td>\n' % (style, E(cell)))
        a('                </tr>\n')
    a('              </tbody>\n            </table>\n          </div>\n')
    a('        </div>\n      </div>\n    </section>\n\n')
    return ''.join(o)


def build_main(g):
    import stockroutes, dressingpacks
    m = ['<main>\n']
    a = m.append
    a('    <section style="border-bottom:1px solid #E3E3E1">\n')
    a('      <div data-gp-pagehead style="max-width:1440px;margin:0 auto;'
      'padding:clamp(32px,5vw,64px) clamp(20px,5vw,72px) clamp(44px,6vw,80px)">\n')
    a(crumbs([('Home', '/'), ('Guides', '/learn'), (g['title'], None)]))
    a('        <div style="max-width:60ch">\n')
    a('          <div style="%s;font-size:11.5px;letter-spacing:.16em;text-transform:uppercase;'
      'color:#59595A;margin-bottom:16px">%s</div>\n' % (MONO, E(g['meta'])))
    a('          <h1 style="%s">%s</h1>\n' % (H1, E(g['title'])))
    # The answer first. A reader skimming and an assistant looking for something
    # to quote both want the sentence that answers the question in the title.
    a('          <div style="margin-top:22px;padding:18px 20px;background:#EDEDEB;'
      'border-radius:16px">\n')
    a('            <div style="%s;font-size:11px;letter-spacing:.16em;text-transform:uppercase;'
      'color:#1C4034;margin-bottom:8px">The short answer</div>\n' % MONO)
    a('            <p style="margin:0;font-size:16.5px;line-height:1.5;color:#0E0E0E">%s</p>\n'
      % E(g['answer']))
    a('          </div>\n')
    a('          <p style="margin:18px 0 0;font-size:14.5px;line-height:1.6;color:#59595A">%s</p>\n'
      % E(A_NOTE))
    # Offer the comparison tool while the reader has the sizes in view.
    finder = feature.for_page(path_of(g)) == 'tool:gauge-finder'
    if finder:
        title, href, detail = feature.TOOLS['gauge-finder']
        a('          <a href="%s" data-cta style="display:inline-flex;align-items:center;'
          'gap:12px;min-height:44px;padding:13px 18px;margin-top:18px;border-radius:24px;'
          'background:#171717;color:#fff;font-weight:600;line-height:1.35" '
          'style-hover="background:#343434">Open %s <span aria-hidden="true">&rarr;</span></a>\n'
          '          <p style="margin:10px 0 0;font-size:15px;line-height:1.45;color:#474747">%s</p>\n'
          % (E(href), E(title), E(detail)))
    a(guide_action(g['slug']))
    a(stockroutes.jump(path_of(g)))
    a('        </div>\n      </div>\n    </section>\n\n')

    if g['slug'] == 'gauze-swabs-explained':
        from gauze import comparison, calculator
        a(comparison(I[PHOTO[g['slug']][0]], PHOTO[g['slug']][1]))
        a(prose(g['body']))
        a(calculator())
    else:
        a(hero(g))
        a(prose(g['body']))
    a(dressingpacks.block(path_of(g)))
    a(guide_sources(g['slug']))
    if g.get('table'):
        a(table(g['table']))

    # The one thing this reader reaches for next, then the ask. In that order:
    # a sign-up box before the reader has been given anything useful is a
    # sign-up box that gets scrolled past.
    if not finder:
        a(feature.block(path_of(g)))
    a(faq_block('Questions about this', g['faq']))
    a(capture.block(path_of(g), feature.interest_for(path_of(g))))

    # Where to go next, which is also what stops these being ten orphans.
    rel = [BY_SLUG[s] for s in g['related']]
    # Keep copy on the four clinical technique guides at its last published
    # version until those pages (including their related links) are reviewed.
    if g['slug'] in {'first-injection','reconstitution-basics','intramuscular-technique','subcutaneous-technique'}:
        published = {
            'reading-a-syringe': {'meta': 'Guide · 8 min'},
            'gauge-comparison': {'meta': 'Guide · 5 min',
                                 'title': '29G, 30G or 31G: which should I buy?',
                                 'blurb': 'The trade between comfort and how long you spend drawing up.'},
        }
        rel = [dict(r, **published.get(r['slug'], {})) for r in rel]
    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">Read next</h2>\n' % H2)
    a('        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr));'
      'gap:14px;margin-top:clamp(24px,3vw,36px)">\n')
    for r in rel:
        a('          <a href="%s" data-link style="%s;display:block">\n' % (path_of(r), CARD))
        a('            <div style="%s;font-size:11px;letter-spacing:.16em;text-transform:uppercase;'
          'color:#59595A;margin-bottom:10px">%s</div>\n' % (MONO, E(r['meta'])))
        a('            <div style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:17.5px;'
          'letter-spacing:-.02em;margin-bottom:8px">%s</div>\n' % E(r['title']))
        a('            <div style="font-size:15px;line-height:1.55;color:#3A3A38">%s</div>\n' % E(r['blurb']))
        a('          </a>\n')
    a('        </div>\n')
    a('        <div style="margin-top:clamp(28px,4vw,40px)">\n')
    a('          <a href="/learn" data-link style="font-size:16px;font-weight:600;'
      'border-bottom:1.5px solid #C4C4C2;padding-bottom:3px">All guides <span data-arrow>&rarr;</span></a>\n')
    a('        </div>\n      </div>\n    </section>\n\n')
    a('  </main>')
    return ''.join(m)


SCRIPT = """%s
class Component extends DCLogic {
  state = { menu: null };

%s
  renderVals() {
    return {
%s
%s
%s
    };
  }
}
</script>"""


def head_extra(g):
    path = path_of(g)
    additions = []
    if g['slug'] == 'gauze-swabs-explained':
        from gauze import STYLES
        additions = [STYLES, '<script defer src="/pack-count.js"></script>']
    return '\n'.join([
        *additions,
        SEO.head_tags(path=path, title=g['title'], description=g['desc'], kind='article',
                      image=I[PHOTO[g['slug']][0]]),
        SEO.jsonld(SEO.article(path=path, headline=g['title'], description=g['desc'])),
        SEO.jsonld(SEO.breadcrumbs([('Home', '/'), ('Guides', '/learn'), (g['title'], path)])),
        SEO.jsonld(SEO.faq_schema(g['faq'])),
    ])


def main():
    missing = [g['slug'] for g in GUIDES if g['slug'] not in PHOTO]
    assert not missing, 'guides with no photograph: %s' % missing
    unfeatured = [path_of(g) for g in GUIDES if feature.for_page(path_of(g)) is None]
    assert not unfeatured, 'guides with no featured product or tool: %s' % unfeatured

    out = DOCS + '/learn'
    if not os.path.isdir(out):
        os.makedirs(out)
    for g in GUIDES:
        mount = REVEAL
        if g['slug'] == 'gauze-swabs-explained':
            from gauze import MOUNT
            mount = mount.replace('  componentDidMount() {', '  componentDidMount() {\n' + MOUNT)
        script = SCRIPT % (SCRIPT_OPEN, mount, HEADER_VALS, LEARNCOLS, MENUCOLS)
        doc = page(g['title'], build_main(g), script, head_extra(g), path_of(g))
        io.open('%s/%s.html' % (out, g['slug']), 'w', encoding='utf-8').write(doc)
        print('%-28s %6d bytes' % (g['slug'], len(doc)))
    print('%d guides written' % len(GUIDES))


if __name__ == '__main__':
    main()
