import io, json, os, re, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catalogue import CATEGORIES, SHOTS, I, REGULATORY, SOURCING
import seo as SEO

# Said once above a product grid, because a page of prices with no way to act
# on them reads as a shop you can order from. The honest fix is to say what the
# prices are, which also answers the question a reader was about to ask.
# Every product is in one of two states and the shop says which, on the card
# and on the page. SOURCING in catalogue.py is the list.
STATE_IN, STATE_OUT = 'Being sourced', 'Not in our first range'
def state_of(p):
    return STATE_IN if p['slug'] in SOURCING else STATE_OUT

GRID_STATE = (
    'Nothing here can be ordered yet, and no prices are shown because none is '
    'final. Products marked Being sourced are the ones we have gone to '
    'manufacturers for first. Open any product to leave an email address. We '
    'tell you when it can be ordered or, for a product outside that first '
    'range, if we decide to stock it.'
    if not SEO.SHOW_PRICES else
    'Prices are indicative while the range is being finalised, and you cannot '
    'check out yet. Open any product to pre-order it, which takes an email '
    'address and no payment, and the price and the pack size are confirmed '
    'before anything is charged.'
    if SEO.PREORDER else
    'Prices are indicative while the range is being finalised, and ordering is '
    'not open yet.')


import pathlib
DOCS=str(pathlib.Path(__file__).resolve().parent.parent / 'docs')
SRC=SEO.strip_headmeta(io.open(DOCS+'/about.html',encoding='utf-8').read())
SP='<div data-gp-spacer aria-hidden="true"></div>'
HEAD=SRC[:SRC.find(SP)+len(SP)]
FOOTER=SRC[SRC.find('<footer'):SRC.find('</footer>')+9]
E=html.escape
from inline import EL, LINKSTYLE
import capture
import feature

def grab(marker, src=SRC):
    i=src.find('      %s: ['%marker); j=src.find('\n      ],',i)+len('\n      ],')
    return src[i:j]
LEARNCOLS, MENUCOLS = grab('learnCols'), grab('menuCols')

MONO="font-family:'IBM Plex Mono',monospace;font-weight:500"
WRAP='max-width:1440px;margin:0 auto;padding:clamp(48px,7vw,96px) clamp(20px,5vw,72px)'
H1="font-family:'Archivo',sans-serif;font-weight:600;font-size:clamp(32px,3.8vw,52px);letter-spacing:-.035em;line-height:1.02;margin:0 0 16px"
H2="font-family:'Archivo',sans-serif;font-weight:600;font-size:clamp(26px,3vw,40px);letter-spacing:-.03em;line-height:1.05;margin:0 0 16px"
LEAD="margin:0;font-size:17.5px;line-height:1.55;color:#3A3A38;max-width:52ch"
CARD="background:#FAFAFA;border:1px solid #E3E3E1;border-radius:22px;padding:26px 24px"
money=lambda c:'$%.2f'%(c/100.0)

def crumbs(items):
    """items: list of (label, href or None)"""
    out=['        <div style="%s;font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;color:#59595A;margin-bottom:clamp(20px,3vw,28px)">\n'%MONO]
    parts=[]
    for label,href in items:
        if href: parts.append('<a href="%s" style="color:#59595A">%s</a>'%(href,E(label)))
        else:    parts.append('<span style="color:#0E0E0E">%s</span>'%E(label))
    out.append('          '+' / '.join(parts)+'\n        </div>\n')
    return ''.join(out)

def page(title, main, script, head_extra='', path='/'):
    head=HEAD.replace('<title>About | Good Practice Supply</title>','<title>%s | Good Practice Supply</title>'%E(title))
    assert E(title) in head
    head=SEO.set_robots(head, path)
    if head_extra:
        assert '</head>' in head
        head=head.replace('</head>', head_extra.rstrip()+'\n</head>', 1)
    return head+'\n\n  '+main+'\n\n  '+FOOTER+'\n\n</div>\n\n</x-dc>\n'+script+'\n</body>\n</html>\n'

SCRIPT_OPEN='<script type="text/x-dc" data-dc-script data-props="{&quot;$preview&quot;:{&quot;width&quot;:1280,&quot;height&quot;:880}}">'
HEADER_VALS="""      shopOpen: this.state.menu === 'shop',
      shopCaret: this.state.menu === 'shop' ? 'rotate(180deg)' : 'none',
      toggleShop: () => this.setState(s => ({ menu: s.menu === 'shop' ? null : 'shop' })),
      learnOpen: this.state.menu === 'learn',
      learnCaret: this.state.menu === 'learn' ? 'rotate(180deg)' : 'none',
      toggleLearn: () => this.setState(s => ({ menu: s.menu === 'learn' ? null : 'learn' })),
      navOpen: this.state.menu === 'nav',
      toggleNav: () => this.setState(s => ({ menu: s.menu === 'nav' ? null : 'nav' })),"""
REVEAL="""  componentDidMount() {
    const nodes = Array.from(document.querySelectorAll('[data-reveal]'));
    if (!nodes.length || !('IntersectionObserver' in window)) return;
    this._io = new IntersectionObserver((entries, obs) => {
      entries.filter(e => e.isIntersecting).forEach((e, i) => {
        e.target.style.setProperty('--reveal-delay', (i * 70) + 'ms');
        e.target.classList.add('is-in');
        obs.unobserve(e.target);
      });
    }, { rootMargin: '0px 0px -12% 0px', threshold: 0.08 });
    nodes.forEach(n => this._io.observe(n));
  }

  componentWillUnmount() {
    if (this._io) this._io.disconnect();
  }
"""

# ------------------------------------------------------- long form sections
# A product page with a buy panel and a spec table has nothing on it for a
# search engine to understand, and nothing for a buyer who has not decided yet.
# These two sections are what the page is actually about.

def prose(sections, bg=''):
    """[(heading, [paragraph, ...])] as one readable column."""
    o=[]; a=o.append
    a('    <section style="%sborder-bottom:1px solid #E3E3E1">\n      <div style="%s">\n'%(bg,WRAP))
    for i,(head,paras) in enumerate(sections):
        a('        <div style="max-width:74ch%s">\n'%('' if i==0 else ';margin-top:clamp(36px,5vw,60px)'))
        a('          <h2 style="%s">%s</h2>\n'%(H2,E(head)))
        for t in paras:
            a('          <p style="margin:0 0 18px;font-size:17px;line-height:1.62;color:#3A3A38">%s</p>\n'%EL(t))
        a('        </div>\n')
    a('      </div>\n    </section>\n\n')
    return ''.join(o)

def faq_block(title, pairs, bg='background:#F2F2F1;'):
    o=[]; a=o.append
    a('    <section style="%sborder-bottom:1px solid #E3E3E1">\n      <div style="%s">\n'%(bg,WRAP))
    a('        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:clamp(28px,4vw,64px);align-items:start">\n')
    a('          <div>\n            <h2 style="%s">%s</h2>\n'%(H2,E(title)))
    if not SEO.PURCHASABLE and 'Ordering is closed' not in title and any('prescription' in q for q, _ in pairs):
        a('            <p style="%s">Ordering is closed. These answers describe the proposed range.</p>\n' % LEAD)
    a('            <p style="%s">If your question is not listed, use the contact form to make an enquiry.</p>\n          </div>\n'%LEAD.replace('0 0 16px','0'))
    a('          <div style="border-top:1px solid #E3E3E1">\n')
    for q,ans in pairs:
        a('            <div style="padding:22px 0;border-bottom:1px solid #E3E3E1">\n')
        a('              <h3 style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:17px;letter-spacing:-.02em;margin:0 0 8px">%s</h3>\n'%E(q))
        a('              <div style="font-size:15.5px;line-height:1.6;color:#3A3A38">%s</div>\n            </div>\n'%E(ans))
    a('          </div>\n        </div>\n      </div>\n    </section>\n\n')
    return ''.join(o)

# Where a category sits in the rest of the site. Product pages that only link to
# other product pages are a dead end for a crawler and for a reader.
# The first link is also the category's featured guide. Product pages can
# feature it close to the specifications when it directly answers a query.
GAUGE = ('/learn/needle-gauge-chart', 'Needle gauge chart', 'Compare needle gauges, outside diameters and hub colours.')
SWABS = ('/learn/alcohol-swabs-and-wipes', 'Alcohol swabs and wipes', 'Compare the labels on prep pads and larger wipes.')
DRESSINGS = ('/learn/wound-dressing-types', 'Wound dressing types', 'See how foam, hydrocolloid, island and pad dressings differ.')
TAPE = ('/learn/medical-tape-types', 'Medical tape types', 'Compare fixation tape, rigid strapping and elastic tape.')
SHARPS = ('/directory#find-your-council', 'Find local sharps disposal', 'Look up your council by postcode to check household sharps disposal options.')
DISPOSAL = ('/learn/sharps-disposal-australia', 'Sharps disposal in Australia', 'Find the guide for your state or territory.')
CLINIC = ('/for/clinic-fit-out', 'Clinic fit-out', 'Browse supplies for each room in a practice.')
STORAGE = ('/learn/storing-supplies', 'Storing supplies', 'Read the storage guide for home and clinic supplies.')
DIABETES = ('/for/diabetes-at-home', 'Diabetes supplies at home', 'Browse lancets, test strips and related supplies.')
USE_WITH = {
 'syringes-needles': [GAUGE, DIABETES, DISPOSAL],
 'diluents-swabs': [SWABS, STORAGE, DISPOSAL],
 'gloves-ppe': [('/learn/surgical-mask-levels','Surgical mask levels','Compare Level 1, 2 and 3 mask labels.'), CLINIC, STORAGE],
 'wound-care': [DRESSINGS, TAPE, ('/for/wound-care-at-home','Wound care at home','Browse dressings, pads and tape together.')],
 'diagnostics': [DIABETES, DISPOSAL, CLINIC],
 'clinic-disposal': [SHARPS, DISPOSAL, ('/directory/clinical-waste-collectors','Clinical waste collectors','Find collection services for a practice.')],
 'hygiene-cleaning': [CLINIC, STORAGE, ('/shop/gloves-ppe','Gloves and PPE','Compare glove materials, sizes and pack counts.')],
 'taping-supports': [TAPE, ('/learn/bandage-types','Bandage types','Compare crepe, conforming and cohesive bandages.'), DRESSINGS],
}
# Put the size check before the options, away from the registration form.
FINDER_ACTIONS = {
    'pen-needles': 'Compare pen needles in Gauge Finder',
    'luer-lock-syringes': 'Check my label in Gauge Finder',
    'luer-slip-syringes': 'Compare barrels in Gauge Finder',
}
PRODUCT_GUIDE = {
    'sterile-gauze-swabs': ('/learn/gauze-swabs-explained', 'Gauze swab sizes and ply',
                            'Compare square sizes and calculate the number of swabs in a box.'),
    'u-100-insulin-syringes': GAUGE, 'hypodermic-needles': GAUGE,
    'sharps-container-bench': SHARPS, 'sharps-container-wall-mount': SHARPS,
    'alcohol-swabs': SWABS, 'hydrocolloid-foam-dressings': DRESSINGS,
}
SHOP_CSS = """<style>
  #product-alert, #buy {scroll-margin-top:var(--gp-header-h,132px)}
  [data-gp-choice] {cursor:pointer;text-align:left;font:500 15px 'Archivo',sans-serif;border:1px solid #C4C4C2;background:#FAFAFA;color:#0E0E0E;border-radius:14px;padding:13px 16px}
  [data-gp-choice][aria-pressed="true"] {background:#143026;border-color:#143026;color:#FAFAFA}
  [data-gp-choice]:focus-visible {outline:3px solid #39725B;outline-offset:3px}
  [data-gp-choice="packs"] {display:flex;align-items:center;justify-content:space-between;gap:16px;width:100%}
  [data-gp-jump] {display:inline-flex;align-items:center;min-height:44px;color:#1C4034;text-decoration:underline;text-underline-offset:4px;font-weight:600}
  @media(max-width:760px) {
    [data-gp-thumbs] {max-width:260px}
    [data-gp-gallery] {width:100%;max-width:420px;margin:auto}
    #buy [data-gp-choice] {font-size:14px;padding:13px 12px}
  }
</style>
<noscript><style>
  x-dc {display:block}
  sc-if, sc-for, [data-gp-header] button, [data-gp-search], [data-gp-thumbs],
  [data-gp-gallery] img + img, [data-gp-filters], [data-gp-subscribe],
  [data-gp-jump], #product-alert > div {display:none!important}
  [data-gp-choice] {cursor:default;opacity:1}
  [data-reveal] {opacity:1!important;transform:none!important}
</style></noscript>"""


def choice_group(key, heading, items):
    """Keep real labels in the source. Only selection state needs the runtime."""
    out=['            <div role="group" aria-label="%s" style="margin-bottom:24px">\n'%E(heading),
         '              <div style="%s;font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:#1C4034;margin-bottom:12px">%s</div>\n'%(MONO,E(heading)),
         '              <div style="display:flex;flex-wrap:wrap;gap:8px">\n']
    for i,(label,hint) in enumerate(items):
        binding='%s.%d'%(key,i)
        out.append('                <button type="button" data-gp-choice="%s" disabled="{{ false }}" onClick="{{ %s.pick }}" aria-pressed="{{ %s.on }}"><span>%s</span>'%(key,binding,binding,E(label)))
        if key=='packs':
            if SEO.SHOW_PRICES:
                out.append('<span style="%s;font-size:14px">%s</span>'%(MONO,money(hint)))
        elif hint.strip():
            out.append('<span style="display:block;%s;font-size:12px;margin-top:4px">%s</span>'%(MONO,E(hint)))
        out.append('</button>\n')
    out.append('              </div>\n            </div>\n')
    return ''.join(out)


def use_with(cat_slug, heading='Related guides', skip_first=False):
    links=SEO.unprice(USE_WITH.get(cat_slug) or [])
    if skip_first: links=links[1:]
    if not links: return ''
    o=[]; a=o.append
    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n'%WRAP)
    a('        <h2 style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:clamp(22px,2.4vw,30px);letter-spacing:-.025em;margin:0 0 22px">%s</h2>\n'%E(heading))
    a('        <div data-reveal style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr));gap:14px">\n')
    for href,name,blurb in links:
        a('          <a href="%s" data-card style="%s;display:block" style-hover="border-color:#0E0E0E">\n'%(href,CARD))
        a('            <span style="display:block;font-family:\'Archivo\',sans-serif;font-weight:600;font-size:17px;letter-spacing:-.02em;margin-bottom:8px">%s</span>\n'%E(name))
        a('            <span style="display:block;font-size:15px;line-height:1.5;color:#3A3A38">%s</span>\n          </a>\n'%E(blurb))
    a('        </div>\n      </div>\n    </section>\n\n')
    return ''.join(o)

def product_card(cat, p):
    url='/shop/%s/%s'%(cat['slug'],p['slug'])
    key,alt=SHOTS[p['family']][0]
    return ('          <a href="%s" data-card data-tag="%s" style="border:1px solid #E3E3E1;border-radius:22px;overflow:hidden;display:block;background:#FAFAFA" style-hover="border-color:#0E0E0E">\n'
            '            <span style="display:block;background:#EDEDEB;aspect-ratio:4/3;overflow:hidden">\n'
            '              <img src="%s" alt="%s" loading="lazy" decoding="async" style="width:100%%;height:100%%;object-fit:cover">\n            </span>\n'
            '            <span style="padding:18px 20px 20px;display:flex;flex-direction:column;gap:7px">\n'
            '              <span style="%s;font-size:11.5px;letter-spacing:.1em;text-transform:uppercase;color:#59595A">%s</span>\n'
            '              <span style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:17px;letter-spacing:-.02em">%s</span>\n'
            '              <span style="display:flex;justify-content:space-between;align-items:baseline;gap:10px;margin-top:4px">\n'
            '                <span style="font-size:16.5px;font-weight:600">%s</span>\n'
            '                <span style="%s;font-size:12px;color:#59595A">%s</span>\n'
            '              </span>\n            </span>\n          </a>\n'
            %(url,p['tag'],I[key],E(alt),MONO,E(p['spec']),E(p['name']),money(p['packs'][0][1]),MONO,E(p['packs'][0][0]))
            if SEO.SHOW_PRICES else
            '          <a href="%s" data-card data-tag="%s" style="border:1px solid #E3E3E1;border-radius:22px;overflow:hidden;display:block;background:#FAFAFA" style-hover="border-color:#0E0E0E">\n'
            '            <span style="display:block;background:#EDEDEB;aspect-ratio:4/3;overflow:hidden">\n'
            '              <img src="%s" alt="%s" loading="lazy" decoding="async" style="width:100%%;height:100%%;object-fit:cover">\n            </span>\n'
            '            <span style="padding:18px 20px 20px;display:flex;flex-direction:column;gap:7px">\n'
            '              <span style="%s;font-size:11.5px;letter-spacing:.1em;text-transform:uppercase;color:#59595A">%s</span>\n'
            '              <span style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:17px;letter-spacing:-.02em">%s</span>\n'
            '              <span style="%s;font-size:12px;color:%s;margin-top:4px">%s</span>\n'
            '            </span>\n          </a>\n'
            %(url,p['tag'],I[key],E(alt),MONO,E(p['spec']),E(p['name']),MONO,
              '#1C4034' if p['slug'] in SOURCING else '#59595A',state_of(p)))

# ---------------------------------------------------------------- category page
def build_category(cat):
    m=['<main>\n']
    a=m.append
    a('    <section style="border-bottom:1px solid #E3E3E1">\n')
    a('      <div data-gp-pagehead style="max-width:1440px;margin:0 auto;padding:clamp(32px,5vw,64px) clamp(20px,5vw,72px) clamp(40px,5vw,56px)">\n')
    a(crumbs([('Home','/'),('Shop','/shop'),(cat['name'],None)]))
    a('        <div data-gp-pagehead-grid style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(340px,100%),1fr));gap:clamp(28px,4vw,64px);align-items:center">\n')
    a('          <div>\n            <span style="display:inline-block;%s;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#1C4034;border:1px solid rgba(28,64,52,.3);border-radius:1000px;padding:7px 13px;margin-bottom:20px">%d products</span>\n'%(MONO,cat['count']))
    a('            <h1 style="%s">%s</h1>\n'%(H1,E(cat['name'])))
    a('            <p style="%s">%s</p>\n          </div>\n'%(LEAD,EL(SEO.unprice(cat['intro']))))
    a('          <div style="border-radius:28px;overflow:hidden;background:#EDEDEB;aspect-ratio:4/3">\n')
    a('            <img src="%s" alt="%s" fetchpriority="high" decoding="async" style="width:100%%;height:100%%;object-fit:cover">\n          </div>\n        </div>\n      </div>\n    </section>\n\n'%(cat['img'],E(cat['alt'])))
    # grid
    a('    <section id="grid" style="border-bottom:1px solid #E3E3E1">\n      <div style="max-width:1440px;margin:0 auto;padding:clamp(28px,4vw,44px) clamp(20px,5vw,72px) clamp(48px,7vw,96px)">\n')
    a('        <div data-gp-filters style="display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap;margin-bottom:24px">\n')
    a('          <div style="display:flex;gap:8px;flex-wrap:wrap">\n')
    a('            <sc-for list="{{ filters }}" as="fl" hint-placeholder-count="%d">\n'%len(cat['filters']))
    a('              <button type="button" onClick="{{ fl.pick }}" aria-pressed="{{ fl.on }}" data-chip style="cursor:pointer;font-family:\'Archivo\',sans-serif;font-size:15px;font-weight:500;border:1px solid {{ fl.border }};background:{{ fl.bg }};color:{{ fl.fg }};border-radius:1000px;padding:10px 18px">{{ fl.label }}</button>\n')
    a('            </sc-for>\n          </div>\n')
    a('          <div style="%s;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#59595A">{{ resultLabel }}</div>\n        </div>\n'%MONO)
    # What a reader can actually do with these prices, said once above the grid
    # rather than repeated on thirty-four cards. A page of prices with no cart,
    # no pill and no checkout reads as a shop that works, and the compliance rule
    # reported exactly that on the category pages.
    if not SEO.PURCHASABLE:
        a('        <p style="margin:0 0 22px;font-size:14.5px;line-height:1.6;color:#59595A;max-width:70ch">%s</p>\n'
          % E(GRID_STATE))
    a('        <div data-reveal style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr));gap:14px">\n')
    for p in cat['products']:
        a(product_card(cat,p))
    a('        </div>\n      </div>\n    </section>\n\n')
    href,name,blurb=USE_WITH[cat['slug']][0]
    a('    <section style="background:#1C4034;color:#FAFAFA">\n      <div style="%s;display:flex;justify-content:space-between;gap:24px;flex-wrap:wrap;align-items:center">\n'%WRAP)
    a('        <div>\n          <h2 style="%s;color:#FAFAFA">%s</h2>\n'%(H2,E(name)))
    a('          <p style="margin:0;font-size:16.5px;line-height:1.5;color:#DDEEE5;max-width:46ch">%s</p>\n        </div>\n'%E(blurb))
    a('        <a href="%s" data-cta style="background:#8FBFA6;color:#143026;border-radius:1000px;padding:16px 26px;font-size:16px;font-weight:600">%s <span aria-hidden="true">&rarr;</span></a>\n'%(href,E(name)))
    a('      </div>\n    </section>\n\n')
    cs=SEO.CATEGORY_SEO[cat['slug']]
    a(prose(cs['guide'], bg='background:#F2F2F1;'))
    a(use_with(cat['slug'], skip_first=True))
    a(faq_block('Questions about %s'%SEO.lower_name(cat['name']), cs['faq'], bg=''))
    # The sign-up went on the guides and nowhere else, which left it off the
    # eight category pages and the six /for/ pages: the pages that are actually
    # indexed and the highest intent on the site. Same copy as the guides, so
    # there is no new wording to judge, and the interest tag is the category.
    a(capture.block('/shop/'+cat['slug'], feature.interest_for('/shop/'+cat['slug'])))
    a('  </main>')
    tags=[t for t,_ in cat['filters']]
    prods=[{'tag':p['tag']} for p in cat['products']]
    script="""%s
class Component extends DCLogic {
  state = { menu: null, filter: 'all' };

%s
  renderVals() {
    const f = this.state.filter;
    const FILTERS = %s;
    const TAGS = %s;
    const shown = TAGS.filter(t => f === 'all' || t === f).length;

    return {
%s
      cartCount: String(this.state.cart || 0),

      filters: FILTERS.map(o => ({
        label: o.label,
        on: f === o.tag,
        bg: f === o.tag ? '#0E0E0E' : '#FAFAFA',
        fg: f === o.tag ? '#FAFAFA' : '#0E0E0E',
        border: f === o.tag ? '#0E0E0E' : '#E3E3E1',
        pick: () => this.setState({ filter: o.tag })
      })),
      resultLabel: shown + (shown === 1 ? ' product' : ' products'),

%s
%s
    };
  }

  componentDidUpdate() { this.syncFilter(); }

  syncFilter() {
    // The grid is rendered server side for crawlers, so filtering toggles
    // visibility on the cards rather than rebuilding the list.
    const f = this.state.filter;
    document.querySelectorAll('#grid [data-tag]').forEach(el => {
      el.style.display = (f === 'all' || el.getAttribute('data-tag') === f) ? '' : 'none';
    });
  }
}
</script>"""%(SCRIPT_OPEN, REVEAL,
              json.dumps([{'tag':t,'label':l} for t,l in cat['filters']]),
              json.dumps([p['tag'] for p in cat['products']]),
              HEADER_VALS, LEARNCOLS, MENUCOLS)
    path='/shop/'+cat['slug']
    head_extra='\n'.join([
        SHOP_CSS,
        SEO.head_tags(path=path, title=cs['title'], description=cs['desc'], image=cat['img']),
        SEO.jsonld({'@context':'https://schema.org','@type':'CollectionPage',
                    'name':cs['title'],'description':cs['desc'],'url':SEO.ORIGIN+path,
                    'isPartOf':{'@type':'WebSite','name':SEO.BRAND,'url':SEO.ORIGIN}}),
        SEO.jsonld(SEO.breadcrumbs([('Home','/'),('Shop','/shop'),(cat['name'],path)])),
        SEO.jsonld(SEO.item_list(cat['products'], cat['slug'])),
        SEO.jsonld(SEO.faq_schema(cs['faq'])),
    ])
    return ''.join(m), script, head_extra

# ---------------------------------------------------------------- product page
def build_product(cat, p, idx):
    shots=SHOTS[p['family']]
    # The three products after this one in its category, wrapping round. Taking
    # the first three every time gave those three a link from every sibling and
    # every other product a single link from the category page, which is thin
    # for a crawler deciding what is worth fetching.
    _ps = cat['products']
    _i = next(k for k, q in enumerate(_ps) if q is p)
    related = [_ps[(_i + k) % len(_ps)] for k in range(1, min(4, len(_ps)))]
    m=['<main>\n']; a=m.append
    a('    <section style="border-bottom:1px solid #E3E3E1">\n')
    a('      <div data-gp-pagehead style="max-width:1440px;margin:0 auto;padding:clamp(32px,5vw,64px) clamp(20px,5vw,72px) clamp(48px,7vw,96px)">\n')
    a(crumbs([('Home','/'),('Shop','/shop'),(cat['name'],'/shop/'+cat['slug']),(p['name'],None)]))
    a('        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(380px,100%),1fr));gap:clamp(28px,4vw,64px);align-items:start">\n')
    # gallery
    a('          <div data-gp-gallery>\n            <div style="position:relative;border-radius:28px;overflow:hidden;background:#EDEDEB;aspect-ratio:4/3">\n')
    for i,(key,alt) in enumerate(shots):
        a('              <img src="%s" alt="%s"%s style="position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;opacity:{{ op%d }};transition:opacity var(--dur-base,260ms) ease">\n'%(I[key],E(alt),
             ' fetchpriority="high" decoding="async"' if i==0 else ' loading="lazy" decoding="async"', i))
    a('            </div>\n')
    # A product with one photograph gets no thumbnail strip. A single thumbnail
    # under a single image is a control that does nothing.
    if len(shots) > 1:
        a('            <div data-gp-thumbs style="display:grid;grid-template-columns:repeat(%d,1fr);gap:10px;margin-top:10px">\n'%len(shots))
        for i,(key,alt) in enumerate(shots):
            a('              <button type="button" onClick="{{ pick%d }}" aria-label="%s" style="padding:0;cursor:pointer;background:#EDEDEB;border:1px solid {{ th%d }};border-radius:14px;overflow:hidden;aspect-ratio:1/1">\n'%(i,E(alt),i))
            a('                <img src="%s" alt="" loading="lazy" decoding="async" style="width:100%%;height:100%%;object-fit:cover">\n              </button>\n'%I[key])
        a('            </div>\n')
    a('          </div>\n')
    # buy panel
    a('          <div id="buy">\n')
    a('            <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:18px">\n')
    sourcing = p['slug'] in SOURCING
    pill = ('In stock' if SEO.PURCHASABLE
            else state_of(p) if not SEO.SHOW_PRICES
            else 'Pre-order' if SEO.PREORDER else 'Coming soon')
    pill_style = ('color:#143026;background:#8FBFA6' if SEO.SHOW_PRICES or sourcing
                  else 'color:#3A3A38;background:#E3E3E1')
    a('              <span style="display:inline-block;%s;font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;%s;border-radius:1000px;padding:7px 12px">%s</span>\n'%(MONO,pill_style,pill))
    if not SEO.SHOW_PRICES and not SEO.PURCHASABLE:
        a('              <a href="#product-alert" data-gp-jump>Register interest <span aria-hidden="true">&nbsp;&darr;</span></a>\n')
    # A batch and an expiry belong to stock that exists. They were printed here
    # as placeholders, on every product, until 8 December 2026.
    if SEO.PURCHASABLE:
        a('              <span style="%s;font-size:11.5px;color:#59595A">{{ batchLine }}</span>\n'%MONO)
    a('            </div>\n')
    a('            <h1 style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:clamp(30px,3.4vw,46px);letter-spacing:-.035em;line-height:1.04;margin:0 0 14px">%s</h1>\n'%E(p['name']))
    a('            <p style="margin:0 0 26px;font-size:17px;line-height:1.55;color:#3A3A38;max-width:46ch">%s</p>\n'%E(p['blurb']))
    if cat['slug'] == 'syringes-needles' and p['slug'] in FINDER_ACTIONS:
        a('            <a href="/gauge-finder" data-cta style="display:inline-flex;align-items:center;'
          'gap:10px;min-height:44px;padding:11px 16px;border-radius:24px;border:1px solid #202020;'
          'color:#171717;font-weight:600;font-size:15px;line-height:1.35;margin:0 12px 18px 0" '
          'style-hover="background:#171717;color:#fff">%s'
          ' <span aria-hidden="true">&rarr;</span></a>\n' % E(FINDER_ACTIONS[p['slug']]))
    guide=PRODUCT_GUIDE.get(p['slug'])
    if guide:
        a('            <a href="%s" data-link style="display:inline-block;color:#1C4034;font-weight:600;text-decoration:underline;text-underline-offset:4px;margin-bottom:24px">%s <span aria-hidden="true">&rarr;</span></a>\n'%(guide[0],E(guide[1])))
    a(choice_group('variants', 'Option' if SEO.PURCHASABLE else 'Proposed options', p['variants']))
    a(choice_group('packs', 'Pack size' if SEO.PURCHASABLE else 'Proposed packs', p['packs']))
    # qty + cart
    if SEO.SHOW_PRICES:
      a('            <div style="display:flex;align-items:center;gap:16px;flex-wrap:wrap;margin-bottom:20px">\n')
      a('              <div style="display:flex;align-items:center;gap:6px;border:1px solid #E3E3E1;border-radius:1000px;padding:6px 10px;background:#FAFAFA">\n')
      a('                <button type="button" onClick="{{ dec }}" aria-label="Decrease quantity" style="border:0;background:none;cursor:pointer;font-size:19px;width:34px;height:34px;color:#0E0E0E">&minus;</button>\n')
      a('                <span style="%s;font-size:15px;min-width:26px;text-align:center">{{ qty }}</span>\n'%MONO)
      a('                <button type="button" onClick="{{ inc }}" aria-label="Increase quantity" style="border:0;background:none;cursor:pointer;font-size:19px;width:34px;height:34px;color:#0E0E0E">+</button>\n')
      a('              </div>\n              <span style="%s;font-size:22px">{{ totalLabel }}</span>\n            </div>\n'%MONO)
    # A button that cannot do anything should not look like it can. There are
    # three states and each gets the control that tells the truth about it:
    # add to cart when there is a cart, a pre-order that collects an address when
    # there is not, and a dead button only if we are not even taking interest.
    if SEO.PURCHASABLE:
        a('            <button type="button" onClick="{{ addToCart }}" data-cta style="width:100%;cursor:pointer;border:0;background:#0E0E0E;color:#FAFAFA;border-radius:1000px;padding:17px 30px;font-family:\'Archivo\',sans-serif;font-size:16px;font-weight:600">{{ ctaLabel }}</button>\n')
        ship = 'Free delivery over $99. Dispatched from Sydney. Plain unmarked box.'
        a('            <div style="%s;font-size:11.5px;color:#59595A;margin-top:14px;line-height:1.7">%s</div>\n'%(MONO,ship))
    elif not SEO.SHOW_PRICES:
        a('            <div id="product-alert" tabindex="-1" style="border-top:1px solid #C4C4C2;padding-top:18px">\n')
        a('              <div style="display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:16px">\n')
        a('                <span aria-live="polite" aria-atomic="true" style="line-height:1.5">Your selection<br><strong>')
        for key in ('variants','packs'):
            if key=='packs': a(' · ')
            for i,(label,_) in enumerate(p[key]):
                a('<span hidden="{{ !%s.%d.on }}">%s</span>'%(key,i,E(label)))
        a('</strong></span><a href="#buy" style="color:#1C4034;font-weight:600;text-decoration:underline">Change</a>\n              </div>\n')
        a(capture.interest(p['name'], '/shop/%s/%s' % (cat['slug'], p['slug']), sourcing))
        a('              <noscript><p>Enable JavaScript to select a pack and register interest.</p></noscript>\n            </div>\n')
    elif SEO.PREORDER:
        a(capture.preorder(p['name'], '/shop/%s/%s' % (cat['slug'], p['slug'])))
    else:
        a('            <button type="button" disabled="disabled" aria-disabled="true" style="width:100%;cursor:not-allowed;border:1px solid #C4C4C2;background:#EDEDEB;color:#59595A;border-radius:1000px;padding:17px 30px;font-family:\'Archivo\',sans-serif;font-size:16px;font-weight:600">{{ ctaLabel }}</button>\n')
        ship = ('Ordering opens shortly. Delivery will be free over $99, dispatched '
                'from Sydney in a plain unmarked box.')
        a('            <div style="%s;font-size:11.5px;color:#59595A;margin-top:14px;line-height:1.7">%s</div>\n'%(MONO,ship))
    a('          </div>\n        </div>\n      </div>\n    </section>\n\n')
    ps=SEO.compose(cat,p)
    sections = ps['body']
    if not SEO.SHOW_PRICES and p['slug'] in ('pen-needles', 'luer-slip-syringes'):
        # The Finder compares proposed counts. No manufacturer confirmation
        # is recorded for these two packs.
        provisional = 'Pack sizes are confirmed with the manufacturer, so they can change before ordering opens.'
        sections = [(title, [line.replace(provisional, 'Pack sizes may change before ordering opens.')
                             for line in lines] if title == 'Pack sizes' else lines)
                    for title, lines in sections]
    a(prose(sections))
    # Only show supplier details that have actually been entered in REGULATORY.
    specs=[('Brand','Good Practice Supply'), *p['extra'],
           ('Pack sizes', ', '.join(label for label,_ in p['packs'])),
           *REGULATORY.get(p['slug'],[])]
    a('    <section style="background:#F2F2F1;border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n'%WRAP)
    a('        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:clamp(28px,4vw,64px);align-items:start">\n')
    a('          <div><h2 style="%s">%s</h2>\n'%(H2,'Specifications' if SEO.PURCHASABLE else 'Proposed specifications'))
    if not SEO.PURCHASABLE:
        a('            <p style="%s">Sizes, packs and materials may change before supply is confirmed.</p>\n'%LEAD)
    a('          </div>\n          <dl style="margin:0;border-top:1px solid #E3E3E1">\n')
    if SEO.PURCHASABLE:
        specs.extend([('Product code','{{ code }}'), ('Batch','{{ batch }}'), ('Expiry','04/2028')])
    for k,v in specs:
        a('            <div style="display:flex;justify-content:space-between;gap:16px;padding:16px 0;border-bottom:1px solid #E3E3E1;align-items:baseline;overflow-wrap:anywhere">\n')
        a('              <dt style="font-size:16px;color:#3A3A38">%s</dt>\n'%E(k))
        a('              <dd style="%s;font-size:14.5px;color:#0E0E0E;text-align:right;margin:0">%s</dd>\n            </div>\n'%(MONO,E(v)))
    a('          </dl>\n        </div>\n      </div>\n    </section>\n\n')
    a(faq_block('Questions about %s'%SEO.lower_name(p['name']), ps['faq'], bg=''))
    a(use_with(cat['slug'], skip_first=bool(guide)))
    # related
    a('    <section style="background:#F2F2F1;border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n'%WRAP)
    a('        <div style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap;margin-bottom:22px">\n')
    a('          <h2 style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:clamp(22px,2.4vw,30px);letter-spacing:-.025em;margin:0">More in this range</h2>\n')
    a('          <a href="/shop/%s" data-link style="font-size:15px;font-weight:600;border-bottom:1.5px solid #C4C4C2;padding-bottom:3px;white-space:nowrap">All %s <span data-arrow>&rarr;</span></a>\n        </div>\n'%(cat['slug'],E(cat['name'].lower().replace('ppe','PPE'))))
    a('        <div data-reveal style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr));gap:14px">\n')
    for q in related:
        a(product_card(cat,q))
    a('        </div>\n      </div>\n    </section>\n\n  </main>')

    code='GPS-%s-%03d'%(cat['slug'][:3].upper(), idx+1)
    script="""%s
class Component extends DCLogic {
  state = { menu: null, img: 0, variant: 0, pack: 0, qty: 1, cart: 0, added: false };

%s
  renderVals() {
    const s = this.state;
    const VARIANTS = %s;
    const PACKS = %s;
    const money = c => '$' + (c / 100).toFixed(2);
    const pack = PACKS[s.pack];
    const total = pack.price * s.qty;
    const code = %s + '-' + String(s.variant + 1).padStart(2, '0');

    const vals = {
%s
      cartCount: String(s.cart),

      variants: VARIANTS.map((_, i) => ({
        on: s.variant === i, pick: () => this.setState({ variant: i, added: false })
      })),
      packs: PACKS.map((_, i) => ({
        on: s.pack === i, pick: () => this.setState({ pack: i, added: false })
      })),
      qty: String(s.qty),
      inc: () => this.setState(p => ({ qty: Math.min(20, p.qty + 1), added: false })),
      dec: () => this.setState(p => ({ qty: Math.max(1, p.qty - 1), added: false })),
      totalLabel: money(total),
      ctaLabel: %s,
      addToCart: () => %s,

      batchLine: code + ' · Batch 26F-114 · Exp 04/28',
      code,
      batch: '26F-114',
      packLabel: pack.label,
      optLabel: VARIANTS[s.variant].label,

%s
%s
    };
    // stacked images, one visible
    for (let i = 0; i < %d; i++) {
      vals['op' + i] = s.img === i ? '1' : '0';
      vals['th' + i] = s.img === i ? '#0E0E0E' : '#E3E3E1';
      vals['pick' + i] = () => this.setState({ img: i });
    }
    return vals;
  }
}
</script>"""%(SCRIPT_OPEN, REVEAL,
              json.dumps([{'label':l} for l,_ in p['variants']]),
              json.dumps([{'label':l,'price':pr if SEO.SHOW_PRICES else 0} for l,pr in p['packs']]),
              json.dumps(code),
              HEADER_VALS,
              ("s.added ? 'Added to cart' : 'Add to cart'" if SEO.PURCHASABLE
               else "'Pre-order'" if SEO.PREORDER and SEO.SHOW_PRICES else "'Coming soon'"),
              ("this.setState(p => ({ added: true, cart: p.cart + p.qty }))"
               if SEO.PURCHASABLE else "undefined"),
              LEARNCOLS, MENUCOLS,
              len(shots))
    if not SEO.PURCHASABLE:
        for old,new in [("code + ' \u00b7 Batch 26F-114 \u00b7 Exp 04/28'","''"),
                        ("batch: '26F-114',","batch: '',")]:
            assert script.count(old)==1, old
            script=script.replace(old,new)
    path='/shop/%s/%s'%(cat['slug'],p['slug'])
    # The offer carries the cheapest pack, because that is the price a result
    # should show. Prices are still placeholders: nothing is sourced yet, which
    # is the other reason SEO.INDEXABLE is off.
    head_extra='\n'.join([
        SHOP_CSS,
        SEO.head_tags(path=path, title=ps['title'], description=ps['desc'],
                      image=I[SHOTS[p['family']][0][0]], kind='product'),
        SEO.jsonld(SEO.product_schema(path=path, name=p['name'],
                    description=ps['desc'], image=I[SHOTS[p['family']][0][0]],
                    sku=code, price_cents=min(pr for _,pr in p['packs']),
                    category=cat['name'])),
        SEO.jsonld(SEO.breadcrumbs([('Home','/'),('Shop','/shop'),
                    (cat['name'],'/shop/'+cat['slug']),(p['name'],path)])),
        SEO.jsonld(SEO.faq_schema(ps['faq'])),
    ])
    return ''.join(m), script, head_extra

# ---------------------------------------------------------------- shop index
def build_shop():
    total=sum(c['count'] for c in CATEGORIES)
    m=['<main>\n']; a=m.append
    a('    <section style="border-bottom:1px solid #E3E3E1">\n')
    a('      <div data-gp-pagehead style="max-width:1440px;margin:0 auto;padding:clamp(32px,5vw,64px) clamp(20px,5vw,72px) clamp(40px,5vw,56px)">\n')
    a(crumbs([('Home','/'),('Shop',None)]))
    a('        <div data-gp-pagehead-grid style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(340px,100%),1fr));gap:clamp(28px,4vw,64px);align-items:center">\n')
    a('          <div>\n            <span style="display:inline-block;%s;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#1C4034;border:1px solid rgba(28,64,52,.3);border-radius:1000px;padding:7px 13px;margin-bottom:20px">%d products</span>\n'%(MONO,total))
    if SEO.SHOW_PRICES:
        a('            <h1 style="%s">Every product, priced, without an account.</h1>\n'%H1)
        a('            <p style="%s">Eight categories covering what a treatment room and a bathroom cupboard both need. Every price on this site is visible to anyone, including search engines, which is not true of a single one of our competitors.</p>\n          </div>\n'%LEAD)
    else:
        a('            <h1 style="%s">Medical supplies for home and clinic</h1>\n'%H1)
        a('            <p style="%s">Browse the planned range by category or go straight to a product. Orders are closed while we confirm supply. You can register interest on each product page.</p>\n          </div>\n'%LEAD)
    a('          <div style="border-radius:28px;overflow:hidden;background:#EDEDEB;aspect-ratio:4/3">\n')
    a('            <img src="%s" alt="A box of insulin syringes with three laid in front" fetchpriority="high" decoding="async" style="width:100%%;height:100%%;object-fit:cover">\n          </div>\n        </div>\n      </div>\n    </section>\n\n'%I['syringe_box'])
    a('    <nav aria-label="Featured products" style="display:flex;flex-wrap:wrap;gap:10px;max-width:1440px;margin:0 auto;padding:24px clamp(20px,5vw,72px) 0">\n')
    for slug,label in [('syringes-needles/u-100-insulin-syringes','U-100 insulin syringes'),
                       ('wound-care/hydrocolloid-foam-dressings','Hydrocolloid and foam dressings'),
                       ('clinic-disposal/sharps-container-bench','Sharps containers'),
                       ('diluents-swabs/alcohol-swabs','Alcohol swabs')]:
        a('      <a href="/shop/%s" data-chip style="border:1px solid #A7C7B6;background:#E8F1EB;color:#143026;border-radius:24px;padding:13px 18px;font-weight:600">%s <span aria-hidden="true">&rarr;</span></a>\n'%(slug,E(label)))
    a('    </nav>\n')
    # category grid
    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="max-width:1440px;margin:0 auto;padding:clamp(28px,4vw,44px) clamp(20px,5vw,72px) clamp(48px,7vw,96px)">\n')
    a('        <div data-reveal style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:14px">\n')
    for c in CATEGORIES:
        a('          <a href="/shop/%s" data-card style="border-radius:22px;overflow:hidden;display:block;background:#FAFAFA;border:1px solid #E3E3E1" style-hover="border-color:#0E0E0E">\n'%c['slug'])
        a('            <span style="display:block;background:#EDEDEB;aspect-ratio:4/3;overflow:hidden">\n')
        a('              <img src="%s" alt="%s" loading="lazy" decoding="async" style="width:100%%;height:100%%;object-fit:cover">\n            </span>\n'%(c['img'],E(c['alt'])))
        a('            <span style="display:flex;justify-content:space-between;align-items:baseline;gap:10px;padding:16px 18px;min-height:62px">\n')
        a('              <span style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:16.5px;letter-spacing:-.02em">%s</span>\n'%E(c['name']))
        a('              <span style="%s;font-size:12px;color:#59595A">%d</span>\n            </span>\n          </a>\n'%(MONO,c['count']))
    a('        </div>\n      </div>\n    </section>\n\n')
    # by protocol
    a('    <section style="background:#F2F2F1;border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n'%WRAP)
    a('        <div style="max-width:48ch;margin-bottom:clamp(28px,4vw,40px)">\n')
    a('          <span style="display:inline-block;%s;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#1C4034;border:1px solid rgba(28,64,52,.3);border-radius:1000px;padding:7px 13px;margin-bottom:20px">Equipment guides</span>\n'%MONO)
    a('          <h2 style="%s">Or start from what you are doing.</h2>\n'%H2)
    a('          <p style="%s">These guides describe consumables and equipment choices%s.</p>\n        </div>\n'%(LEAD, ', with the whole kit priced' if SEO.SHOW_PRICES else ', item by item'))
    a('        <div data-reveal style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr));gap:14px">\n')
    for slug,name,blurb in [
        ('glp-1-injections','Injection consumables at home','Compare equipment descriptions and pack choices.'),
        ('trt-injections','Needles and syringes','Compare needle and syringe specifications.'),
        ('peptide-reconstitution','Reconstitution equipment','Equipment and pack descriptions.'),
        ('diabetes-at-home','Diabetes at home','Syringes, lancets and what the NDSS covers.'),
        ('wound-care-at-home','Wound care at home','What a treatment room does differently.'),
        ('clinic-fit-out','Clinic fit-out',SEO.unprice('The consumables list, per room, priced.'))]:
        a('          <a href="/for/%s" data-card style="%s;display:block" style-hover="border-color:#0E0E0E">\n'%(slug,CARD))
        a('            <span style="display:block;font-family:\'Archivo\',sans-serif;font-weight:600;font-size:17px;letter-spacing:-.02em;margin-bottom:8px">%s</span>\n'%E(name))
        a('            <span style="display:block;font-size:15px;line-height:1.5;color:#3A3A38">%s</span>\n          </a>\n'%E(blurb))
    a('        </div>\n      </div>\n    </section>\n\n')
    a(prose([
      ('How the shop is organised', [
       'Eight categories, and a product only ever sits in one of them, so there is no hunting through three places for the same box. If you know what you want, the category is the fastest route. If you know the job but not the part number, the protocol pages below list a whole kit with every line priced.',
       'Every price on this page and every page under it is visible without an account, including to search engines. That is not true of a single one of the incumbents, and it is the main thing we are trying to change about buying consumables in Australia.',
      ]),
      ('Pack sizes and what they are for', [
       'Most lines come in three sizes: a box for a household, a larger box for regular use, and a carton for a treatment room. The carton is always cheaper per unit and the difference is on the page, so you can see whether it is worth the shelf space.',
       'There is no minimum order. One box of gloves is a normal thing to want, and the price on the page is the price for one box.',
      ]),
    ] if SEO.SHOW_PRICES else [
      ('How the shop is organised', [
       'Eight categories, and a product only ever sits in one of them, so there is no hunting through three places for the same box. If you know what you want, the category is the fastest route. If you know the job but not the part number, the equipment guides list consumables, item by item.',
       'Every product carries one of two labels. Being sourced marks the products we have gone to manufacturers for first. Samples are checked before anything is ordered, so a product can still drop out. Not in our first range marks the rest, which we may add later. A product page takes an email address either way, and the requests are one of the things we look at when deciding what to add.',
       'No prices are shown yet, because none is final. When ordering opens, every price will be on the page without an account, including to search engines. Having to apply to see a price is the main thing we are trying to change about buying consumables in Australia.',
      ]),
      ('Pack sizes and what they are for', [
       'Pack sizes vary by product. Each listing shows the proposed counts for individual packs, boxes or cartons. These may change before ordering opens.',
       'There will be no minimum order. One box is a normal thing to want.',
      ]),
    ], bg='background:#F2F2F1;'))
    SHOP_FAQ=[
      ('Do I need an account to see a price?',
       'No. Every price is on the page without one, including to search engines, which is '
       'not true of a single one of our competitors. A Clinic Portal account is for trade '
       'pricing and standing orders once ordering opens, and it will never be a gate on prices.')
      if SEO.SHOW_PRICES else
      ('Will I need an account to see a price?',
       'No. No prices are shown yet, because none is final. When ordering opens, every '
       'price will be on the page without an account. A Clinic Portal account is for trade '
       'pricing and standing orders, and it will never be a gate on prices.'),
      ('Will there be a minimum order?',
       'No. One box is fine.'),
      ('Do I need a prescription for any of this?',
       'Ordering is not open yet. Ask your pharmacist about requirements for a specific product. We do not stock peptides, hormones or any prescription medicine.'),
      ('Where will orders ship from?',
       ('%s It goes in a plain unmarked box.' % SEO.FULFILMENT_LINE if SEO.PURCHASABLE else 'Ordering is not open yet.')),
    ]
    heading = 'Questions about ordering' if SEO.PURCHASABLE else 'Plans for launch. Ordering is closed.'
    a(faq_block(heading, SHOP_FAQ, bg=''))
    a(capture.block('/shop', 'general'))
    a('  </main>')
    script="""%s
class Component extends DCLogic {
  state = { menu: null };

%s
  renderVals() {
    return {
%s
      cartCount: String(this.state.cart || 0),

%s
%s
    };
  }
}
</script>"""%(SCRIPT_OPEN, REVEAL, HEADER_VALS, LEARNCOLS, MENUCOLS)
    desc=(('Every product priced on the page, no account needed. %d medical consumables across %d categories, '
           'from insulin syringes to sharps containers. Sydney based.' if SEO.SHOW_PRICES else
           'The range we are building: %d medical consumables across %d categories, from insulin '
           'syringes to sharps containers. Not open for orders yet. Sydney based.')%(total,len(CATEGORIES)))
    head_extra='\n'.join([
        SHOP_CSS,
        SEO.head_tags(path='/shop', title='Shop all products', description=desc, image=I['syringe_box']),
        SEO.jsonld({'@context':'https://schema.org','@type':'CollectionPage',
                    'name':'Shop all products','description':desc,'url':SEO.ORIGIN+'/shop',
                    'isPartOf':{'@type':'WebSite','name':SEO.BRAND,'url':SEO.ORIGIN}}),
        SEO.jsonld(SEO.breadcrumbs([('Home','/'),('Shop','/shop')])),
        SEO.jsonld({'@context':'https://schema.org','@type':'ItemList',
                    'itemListElement':[{'@type':'ListItem','position':i+1,'name':c['name'],
                                        'url':'%s/shop/%s'%(SEO.ORIGIN,c['slug'])}
                                       for i,c in enumerate(CATEGORIES)]}),
        SEO.jsonld(SEO.faq_schema(SHOP_FAQ)),
    ])
    return ''.join(m), script, head_extra

def main():
    # A standalone shop build should also produce optimised image URLs.
    import optimise_images as OPTIMG
    def write(path, html):
        io.open(path,'w',encoding='utf-8').write(OPTIMG.rewrite_html(html)[0])
    os.makedirs(DOCS+'/shop',exist_ok=True)
    n=0
    mn,sc,hx=build_shop()
    write(DOCS+'/shop.html',page('Shop all products',mn,sc,hx,'/shop')); n+=1
    for cat in CATEGORIES:
        os.makedirs('%s/shop/%s'%(DOCS,cat['slug']),exist_ok=True)
        mn,sc,hx=build_category(cat)
        cs=SEO.CATEGORY_SEO[cat['slug']]
        write('%s/shop/%s.html'%(DOCS,cat['slug']),page(cs['title'],mn,sc,hx,'/shop/'+cat['slug'])); n+=1
        for i,p in enumerate(cat['products']):
            mn,sc,hx=build_product(cat,p,i)
            write('%s/shop/%s/%s.html'%(DOCS,cat['slug'],p['slug']),
                  page(SEO.compose(cat,p)['title'],mn,sc,hx,
                       '/shop/%s/%s'%(cat['slug'],p['slug']))); n+=1
    print('wrote',n,'pages')


if __name__ == "__main__":
    main()
