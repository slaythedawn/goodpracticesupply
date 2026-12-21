"""Render only the buying guides and list these new destinations separately."""
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

import capture
import images
import seo as SEO
from buyingguides import BUYING_GUIDES, BY_SLUG
from catalogue import I
from guidecontent import A_NOTE
from guides import path_of, table, SCRIPT
from shop import (LEARNCOLS, MENUCOLS, HEADER_VALS, REVEAL, SCRIPT_OPEN, MONO,
                  WRAP, H1, H2, CARD, crumbs, page, E, prose, faq_block)

PHOTO = {
 'blood-glucose-meter-test-strips': ('diagnostic', 'A blood glucose meter, a pot of strips and loose strips'),
 'incontinence-products': ('underpads', 'A stack of underpads beside one opened flat'),
 'paper-towel-dispenser-refills': ('hand_towels', 'A stack of interleaved paper hand towels'),
}

GUIDE_SOURCES = {
    'blood-glucose-meter-test-strips': [
        ('Accu-Chek Australia, Guide test strips and compatible meters',
         'https://www.accu-chek.com.au/products/strips/guide'),
        ('Accu-Chek Australia, Performa test strips and meter',
         'https://www.accu-chek.com.au/products/strips/performa'),
    ],
    'incontinence-products': [
        ('Continence Health Australia, continence products',
         'https://www.continence.org.au/living-with-incontinence/living-well-with-incontinence/continence-products/'),
    ],
    'paper-towel-dispenser-refills': [
        ('Caprice, interleaved towel dispenser and matching refills',
         'https://www.capricepaper.com.au/our-range/caprice-interleaved-towel-dispenser-white-abs-plastic/'),
        ('Abco, Puregiene dispenser and Enviroplus refill kit',
         'https://abcopro.com.au/puregiene-handtowel-dispenser-enviroplus-ultraslim-refills-kit'),
    ],
}

PRODUCTS = {
 'meter-strips': ('Blood glucose test strips', '/shop/diagnostics/blood-glucose-test-strips',
                  'diagnostic', 'Compare the two proposed vial sizes. Meter compatibility is still to be confirmed.'),
 'bed-pads': ('Disposable underpads', '/shop/clinic-disposal/blueys-underpads',
              'underpads', 'Check the dimensions of the square and rectangular pads, then choose a pack to register interest.'),
 'towel-refills': ('Interleaved hand towels', '/shop/hygiene-cleaning/hand-towels',
                   'hand_towels', 'Check the proposed folds and carton counts against your refill label.'),
}

FEATURED = {
 '/learn/blood-glucose-meter-test-strips': 'meter-strips',
 '/learn/incontinence-products': 'bed-pads',
 '/learn/paper-towel-dispenser-refills': 'towel-refills',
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
    actions = {
        'blood-glucose-meter-test-strips': ('/shop/diagnostics/blood-glucose-test-strips#buy',
                                             'Compare proposed vial sizes'),
        'incontinence-products': ('/shop/clinic-disposal/blueys-underpads#buy',
                                   'Compare underpad sizes'),
        'paper-towel-dispenser-refills': ('/shop/hygiene-cleaning/hand-towels#buy',
                                           'Compare proposed towel packs'),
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


def product_card(path):
    title, href, image, why = PRODUCTS[FEATURED[path]]
    img = I[image]
    bg = 'background:#F2F2F1;'
    card_wrap = 'max-width:1440px;margin:0 auto;padding:clamp(44px,6vw,80px) clamp(20px,5vw,72px)'
    o = []
    a = o.append
    a('    <section style="%sborder-bottom:1px solid #E3E3E1">\n      <div style="%s">\n'
      % (bg, card_wrap))
    a('        <div style="%s;font-size:11px;letter-spacing:.16em;text-transform:uppercase;'
      'color:#59595A;margin-bottom:18px">%s</div>\n'
      % (MONO, 'What this is about'))
    a('        <a href="%s" data-link style="display:grid;'
      'grid-template-columns:%s;gap:clamp(18px,3vw,32px);align-items:center;'
      'background:#FAFAFA;border:1px solid #E3E3E1;border-radius:22px;padding:%s;'
      'text-decoration:none;color:inherit">\n'
      % (E(href),
         'minmax(0,1fr)' if img is None else 'minmax(120px,190px) minmax(0,1fr)',
         '26px 24px' if img is None else '20px 24px 20px 20px'))
    if img is not None:
        a('          <span style="display:block;aspect-ratio:1;border-radius:16px;'
          'overflow:hidden;background:#EDEDEB">\n')
        a('            <img src="%s"%s alt="%s" loading="lazy" decoding="async" '
          'style="width:100%%;height:100%%;object-fit:cover">\n'
          % (images.optimised(img, 480), images.srcset(img, (320, 480, 640)), E(title)))
        a('          </span>\n')
    a('          <span style="display:block">\n')
    a("            <span style=\"display:block;font-family:'Archivo',sans-serif;"
      'font-weight:600;font-size:clamp(19px,2vw,24px);letter-spacing:-.025em;'
      'margin-bottom:8px">%s</span>\n' % E(title))
    a('            <span style="display:block;font-size:16px;line-height:1.55;'
      'color:#3A3A38;max-width:52ch">%s</span>\n' % E(why))
    a('            <span style="display:inline-block;margin-top:14px;font-size:15.5px;'
      'font-weight:600;color:#1C4034;border-bottom:1.5px solid #8FBFA6;padding-bottom:2px">'
      '%s <span data-arrow>&rarr;</span></span>\n' % 'See the details')
    a('          </span>\n')
    a('        </a>\n      </div>\n    </section>\n\n')
    return ''.join(o)


def build_main(g):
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
    a(guide_action(g['slug']))
    a('        </div>\n      </div>\n    </section>\n\n')

    a(hero(g))
    a(prose(g['body']))
    a(guide_sources(g['slug']))
    if g.get('table'):
        a(table(g['table']))

    # The one thing this reader reaches for next, then the ask. In that order:
    # a sign-up box before the reader has been given anything useful is a
    # sign-up box that gets scrolled past.
    a(product_card(path_of(g)))
    a(faq_block('Questions about this', g['faq']))
    category = PRODUCTS[FEATURED[path_of(g)]][1].split('/')[2]
    a(capture.block(path_of(g), category.replace('-', ' ')))

    # Where to go next, which is also what stops these being ten orphans.
    rel = [BY_SLUG[s] for s in g['related']]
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


def head_extra(g):
    path = path_of(g)
    return '\n'.join([
        SEO.head_tags(path=path, title=g['title'], description=g['desc'], kind='article',
                      image=I[PHOTO[g['slug']][0]]),
        SEO.jsonld(SEO.article(path=path, headline=g['title'], description=g['desc'])),
        SEO.jsonld(SEO.breadcrumbs([('Home', '/'), ('Guides', '/learn'), (g['title'], path)])),
        SEO.jsonld(SEO.faq_schema(g['faq'])),
    ])


def write_buyers(docs):
    urls = ['/tools/stocktake-template']
    for guide in BUYING_GUIDES:
        path = path_of(guide)
        script = SCRIPT % (SCRIPT_OPEN, REVEAL, HEADER_VALS, LEARNCOLS, MENUCOLS)
        html = page(guide['title'], build_main(guide), script, head_extra(guide), path)
        (Path(docs) / (path[1:] + '.html')).write_text(html, encoding='utf-8')
        urls.append(path)
    # Keep the primary sitemap and crawler policies under their existing owner.
    elements = ['<?xml version="1.0" encoding="UTF-8"?>',
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path in urls:
        if SEO.indexable(path):
            elements.append('  <url><loc>' + xml_escape(SEO.ORIGIN + path) + '</loc></url>')
    elements.append('</urlset>')
    (Path(docs) / 'sitemap-buyers.xml').write_text('\n'.join(elements) + '\n', encoding='utf-8')
