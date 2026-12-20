"""Static comparisons of the syringe and needle formats in the planned range.

The drawings describe fittings, not products to scale. Pack labels always
come from the catalogue. No prices or unconfirmed variant combinations.
"""
from html import escape

import seo
from catalogue import CATEGORIES

CATEGORY = '/shop/syringes-needles'
PRODUCTS = {p['slug']: p for c in CATEGORIES if c['slug'] == 'syringes-needles'
            for p in c['products']}
LOCK = 'luer-lock-syringes'
SLIP = 'luer-slip-syringes'
FIXED = 'u-100-insulin-syringes'
PEN = 'pen-needles'
HYPO = 'hypodermic-needles'
FILL = 'drawing-up-needles'

# The three drawings share a barrel so the tip is what changes.
# Fitting references: Terumo Australia, Syringes, and m|devices IV481003.
TIPS = {
    LOCK: ('Luer lock', 'Threaded collar', 209, 56,
           '<path d="M172 70L235 74V88L172 92Z" fill="#fff"/>'
           '<path d="M172 56H219V66H172ZM172 96H219V106H172Z" fill="#8FBFA6"/>'
           '<path d="M181 66l5 5h6l-5-5m12 0 5 6h6l-5-6M182 96l5-5h6l-5 5m12 0 5-6h6l-5 6" fill="#1C4034"/>'),
    SLIP: ('Luer slip', 'Smooth tip', 213, 73,
           '<path d="M172 70L235 74V88L172 92Z" fill="#fff"/>'),
    FIXED: ('Fixed needle', 'Attached needle', 234, 81,
            '<path d="M172 68L195 75V87L172 94Z" fill="#8FBFA6"/>'
            '<path d="M195 80H281L289 82H195Z" fill="#1C4034" stroke-width="1"/>')
}

STYLE = """<style>
#syringe-packs,.gp-format{color:#143026;border-bottom:1px solid #E3E3E1;
  scroll-margin-top:var(--gp-header-h,132px);font:400 16px/1.5 'Archivo',sans-serif}
#syringe-packs .sp-wrap,.gp-format>div{max-width:1440px;margin:auto;
  padding:clamp(32px,4vw,64px) clamp(20px,5vw,72px)}
#syringe-packs h2,.gp-format h2{margin:0 0 12px;font:600 clamp(26px,3vw,40px)/1.1 'Archivo',sans-serif;
  letter-spacing:-.035em}
#syringe-packs p,.gp-format p{margin:0;max-width:68ch}
#syringe-packs .sp-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:24px}
#syringe-packs .sp-choice{display:flex;flex-direction:column;align-items:stretch;min-width:0;padding:18px;
  background:#E5EEE8;border:1px solid transparent;border-radius:22px;color:#143026;text-decoration:none}
#syringe-packs .sp-choice:hover{border-color:#1C4034}
#syringe-packs .sp-choice strong{font:600 clamp(20px,2vw,26px)/1.16 'Archivo',sans-serif;letter-spacing:-.03em}
#syringe-packs .sp-choice svg{width:100%;max-width:360px;height:auto;margin:4px auto;display:block}
#syringe-packs .sp-sizes{font-size:15px;margin-bottom:8px}
#syringe-packs .sp-box{border-top:1px solid #A0BBAF;margin-top:auto;padding:12px 0;font-size:14px}
#syringe-packs .sp-link,.gp-format a{color:#1C4034;font-weight:600;text-decoration:underline;text-underline-offset:4px}
#syringe-packs a:focus-visible,.gp-format a:focus-visible{outline:3px solid #1C4034;outline-offset:4px}
#syringe-packs .sp-note{font-size:14px;color:#505B56;margin:12px 0 24px;max-width:84ch}
#syringe-packs h3{letter-spacing:-.025em;font-size:22px;line-height:1.15;margin:0 0 12px}
#syringe-packs .sp-row{display:grid;grid-template-columns:1fr 1.4fr 1fr;gap:16px;
  align-items:baseline;border-top:1px solid #D4DED8;padding:14px 0;color:#143026}
#syringe-packs .sp-row small{font-size:14px;color:#46544E}
.gp-format{background:#E5EEE8}
.gp-format h2{font-size:clamp(22px,2.3vw,30px)}
.gp-format>div{padding-block:clamp(24px,3vw,42px);display:flex;justify-content:space-between;
  align-items:center;flex-wrap:wrap;gap:16px}
.gp-format nav{display:flex;gap:8px 20px;flex-wrap:wrap}
.gp-format a{display:inline-flex;min-height:44px;align-items:center}
@media(max-width:900px){
  #syringe-packs .sp-grid{grid-template-columns:minmax(0,1fr)}
  #syringe-packs .sp-row{grid-template-columns:minmax(0,1fr);gap:4px}
}
@media(min-width:610px) and (max-width:900px){
  #syringe-packs .sp-choice{display:grid;grid-template-columns:1fr 1.2fr;gap:5px 20px;align-items:center}
  #syringe-packs .sp-choice svg{grid-row:1/5;grid-column:1}
}
</style>
"""


def _packs(slug):
    return ' · '.join(escape(label) for label, _ in PRODUCTS[slug]['packs'])


def _drawing(slug):
    name, pointer, x, y, tip = TIPS[slug]
    return f"""<svg viewBox="0 0 310 126" width="310" height="126" role="img"
      aria-label="{name}. {pointer} at the end of the barrel.">
      <g stroke="#1C4034" stroke-linejoin="round" stroke-width="1.8">
        <path d="M15 52H153L172 68V94L153 110H15" fill="#FAFCFA"/>
        <path d="M16 99H148L163 90V94L151 108H16Z" fill="#D5E6DA" stroke="none"/>
        <path d="M15 52v58M38 52v15m16-15v9m16-9v9m16-9v9m16-9v15m16-15v9m16-9v9" stroke-width="1.4"/>
        {tip}
        <path d="M{x} 32V{y}" stroke-width="1.25" fill="none"/>
        <circle cx="{x}" cy="{y}" r="3.4" fill="#1C4034"/>
      </g>
      <text x="{x}" y="23" text-anchor="middle" fill="#143026"
        font-family="Archivo, sans-serif" font-size="16" font-weight="600">{pointer}</text>
    </svg>"""


def _card(slug):
    title = TIPS[slug][0]
    if slug == FIXED:
        barrel = dict(PRODUCTS[slug]['extra'])['Barrel']
        sizes = 'U-100 insulin syringes · ' + escape(barrel)
    else:
        sizes = ' · '.join(escape(v) for v, _ in PRODUCTS[slug]['variants'])
    return f"""<a class="sp-choice" href="{CATEGORY}/{slug}">
      <strong>{title}</strong>
      {_drawing(slug)}
      <span class="sp-sizes">{sizes}</span>
      <span class="sp-box">{_packs(slug)}</span>
      <span class="sp-link">View {title.lower() if slug == FIXED else title} packs <span aria-hidden="true">&rarr;</span></span>
    </a>"""


def _row(slug, label, detail):
    return f"""<a class="sp-row" href="{CATEGORY}/{slug}">
      <span class="sp-link">{label} <span aria-hidden="true">&rarr;</span></span>
      <span>{detail}</span><small>{_packs(slug)}</small>
    </a>"""


def block():
    for slug in (LOCK, SLIP):
        assert '1mL' in dict(PRODUCTS[slug]['variants'])
    assert '1.0mL' in dict(PRODUCTS[FIXED]['extra'])['Barrel']
    assert dict(PRODUCTS[FIXED]['extra'])['Needle'].startswith('Fixed')
    status = ('Open a listing to see sizes and packs.' if seo.SHOW_PRICES or seo.PURCHASABLE else
              'Sizes and packs are proposed. Open a listing to select a pack and register interest.')
    return STYLE + f"""<section id="syringe-packs" aria-labelledby="sp-title">
    <div class="sp-wrap">
      <h2 id="sp-title">What does a 1 mL syringe look like?</h2>
      <p>Three labels can give the same barrel capacity. Look at the tip to tell a Luer lock
      from a Luer slip, or check whether the syringe has a fixed needle.</p>
      <div class="sp-grid">{_card(LOCK)}{_card(SLIP)}{_card(FIXED)}</div>
      <p class="sp-note">Diagrams show the tip only and are not to scale. {status}</p>
      <h3>Needles in separate packs</h3>
      <p>If you’re comparing insulin needles, check whether the box says pen needles or
      insulin syringes. The fixed needle pack above includes the barrel.</p>
      <div style="margin-top:16px">
        {_row(PEN, 'Pen needles', 'Look for a gauge and a length in millimetres.')}
        {_row(HYPO, 'Hypodermic needles', 'Compare the length in inches as well as the gauge.')}
        {_row(FILL, 'Drawing-up needles', 'Read the tip description, blunt fill or sharp fill.')}
      </div>
    </div>
  </section>
"""


# One specific alternative per listing. These are packaging distinctions, not
# advice about substituting or connecting products.
ROUTES = {
    LOCK: ('Looking for a smooth tip?', 'A Luer slip has no threaded collar.', SLIP),
    SLIP: ('Looking for a threaded collar?', 'A Luer lock has a collar around the tip.', LOCK),
    FIXED: ('Does the box say pen needles?', 'A pen needle comes separately from the syringe formats pictured in the comparison.', PEN),
    PEN: ('Does the box say U-100 syringe?', 'Our U-100 listing pairs a barrel with a fixed needle.', FIXED),
    HYPO: ('Comparing two needle lengths?', 'The same gauge can appear on two different lengths. Check both on the label.', None),
    FILL: ('Comparing tip descriptions?', 'The drawing-up needle packs identify the tip type. Separate hypodermic needles are listed by gauge and length.', HYPO),
    'vial-access-devices': ('Comparing label measurements?', 'The adapter label describes the vial neck. The syringe label lists barrel capacity separately.', LOCK)
}


def product(slug):
    if slug not in ROUTES:
        return ''
    title, detail, other = ROUTES[slug]
    if other:
        alternative = f'<a href="{CATEGORY}/{other}">{escape(PRODUCTS[other]["name"])}</a>'
    else:
        alternative = '<a href="/learn/needle-gauge-chart">Needle gauge chart</a>'
    action = ('<a href="#buy">View options</a>' if seo.SHOW_PRICES or seo.PURCHASABLE else
              '<a href="#product-alert">Register interest</a>')
    return STYLE + f"""<section class="gp-format" aria-labelledby="sp-also">
      <div>
        <div><h2 id="sp-also">{title}</h2><p>{detail}</p></div>
        <nav aria-label="Pack comparison">
          {alternative}
          <a href="{CATEGORY}#syringe-packs">Compare syringe tips</a>
          {action}
        </nav>
      </div>
    </section>
"""
