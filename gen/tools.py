import io, json, os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pagemeta as META
import seo as SEO
import capture
from shop import HEAD, FOOTER, LEARNCOLS, MENUCOLS, HEADER_VALS, REVEAL, SCRIPT_OPEN, MONO, WRAP, H1, H2, LEAD, CARD, crumbs, page, E, prose, faq_block
import pathlib
DOCS=str(pathlib.Path(__file__).resolve().parent.parent / 'docs')

EYE_L = ('<span style="display:inline-block;%s;font-size:12px;letter-spacing:.16em;text-transform:uppercase;'
         'color:#1C4034;border:1px solid rgba(28,64,52,.3);border-radius:1000px;padding:7px 13px;margin-bottom:20px">%%s</span>'%MONO)

CDN='https://d8j0ntlcm91z4.cloudfront.net/user_302vtY04kC9nbtUjJJAhLoDVMFw/'
SHOT_VIAL=CDN+'hf_20260912_014655_90258385-316a-41e3-ad9d-cb1d75f7eda4.png'
SHOT_NEEDLES=CDN+'hf_20261215_062239_8640134d-1dbf-47c8-9efd-3c1401535759.png'

def head_grid_open():
    return ('        <div data-gp-pagehead-grid style="display:grid;grid-template-columns:'
            'repeat(auto-fit,minmax(min(340px,100%),1fr));gap:clamp(28px,4vw,64px);align-items:center">\n')

def head_shot(src, alt):
    """The tools pages were the only two on the site with no photography at all,
    which made them read as a different product. One shot in the page head."""
    return ('          <div data-reveal style="border-radius:28px;overflow:hidden;background:#E4E4E2;aspect-ratio:3/2">\n'
            '            <img src="' + src + '" alt="' + alt + '" loading="lazy" '
            'style="width:100%;height:100%;object-fit:cover;display:block">\n'
            '          </div>\n        </div>\n')

# ---------------------------------------------------------------- drawn parts
def barrel_svg():
    """A U-100 barrel with the draw point filled live from the calculation."""
    o=['              <svg viewBox="0 0 640 118" width="100%" style="display:block;overflow:visible" role="img" aria-label="A U-100 insulin syringe barrel with the draw point marked">\n']
    a=o.append
    # plunger and flange
    a('                <path d="M10 59h34M14 41v36" stroke="#8FBFA6" stroke-width="3" stroke-linecap="round" fill="none"/>\n')
    a('                <rect x="44" y="47" width="16" height="24" rx="3" fill="#8FBFA6"/>\n')
    # barrel body
    a('                <rect x="60" y="41" width="500" height="36" rx="6" fill="rgba(250,250,250,.05)" stroke="#2A5245" stroke-width="2"/>\n')
    # the drawn volume
    a('                <rect x="60" y="41" width="0" height="36" rx="6" fill="#8FBFA6" opacity=".55" style="width:{{ fillW }}px"/>\n')
    # needle
    a('                <path d="M560 59h34M594 59h34" stroke="#8FBFA6" stroke-width="3" stroke-linecap="round" fill="none"/>\n')
    # graduations, every 10 units, taller and labelled every 20
    for i in range(11):
        x=60+i*50
        major = (i % 2 == 0)
        a('                <path d="M%d 77v%d" stroke="#B7CFC3" stroke-width="%s" opacity="%s"/>\n'
          %(x, 13 if major else 8, '1.6' if major else '1.2', '.85' if major else '.5'))
        if major:
            a('                <text x="%d" y="108" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="12" fill="#B7CFC3">%d</text>\n'%(x,i*10))
    # the marker
    a('                <g style="transform:translateX({{ fillW }}px)">\n')
    a('                  <path d="M60 28v53" stroke="#FAFAFA" stroke-width="2.5" stroke-linecap="round"/>\n')
    a('                  <circle cx="60" cy="26" r="5" fill="#FAFAFA"/>\n')
    a('                </g>\n')
    a('              </svg>\n')
    a('              <div style="%s;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#8FBFA6;text-align:center;margin-top:14px">Illustrative scale position</div>\n'%MONO)
    return ''.join(o)

# ---------------------------------------------------------------- calculator
def reconstitution():
    m=['<main>']; a=m.append
    a('<section style="border-bottom:1px solid #E3E3E1"><div style="%s">'%WRAP)
    a(crumbs([('Home','/'),('Guides','/learn'),('Syringe scale calculator',None)]))
    a('<h1 style="%s">Syringe scale calculator</h1>'%H1)
    a('<p style="%s">Compare millilitres with the numbered markings on a U-100 syringe scale. This is a volume illustration, not a medicine or dose calculator.</p>'%LEAD)
    a('<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:24px;align-items:start" id="calc">')
    a('<div style="%s"><h2 style="font-size:22px;margin-top:0">Select an example volume</h2>'%CARD)
    a('<p>These examples illustrate the scale of a 1 mL barrel. They are not recommended volumes.</p>')
    a('<div style="display:flex;flex-wrap:wrap;gap:8px"><sc-for list="{{ examples }}" as="o" hint-placeholder-count="5"><button type="button" onClick="{{ o.pick }}" aria-pressed="{{ o.on }}" style="cursor:pointer;font-size:16px;border:1px solid #1C4034;background:{{ o.bg }};color:{{ o.fg }};border-radius:1000px;padding:12px 18px">{{ o.label }}</button></sc-for></div>')
    a('<p style="margin:22px 0 0;line-height:1.6">The U-100 scale counts to 100 at 1 mL. Multiply millilitres by 100 to get the corresponding scale number. Divide the scale number by 100 to get millilitres.</p></div>')
    a('<div style="background:#143026;color:#FAFAFA;border-radius:22px;padding:24px;min-width:0"><h2 style="font-size:20px;margin-top:0">Illustrative scale number</h2><div aria-live="polite" style="font-size:48px;font-weight:600;text-align:center">{{ units }}</div>')
    a(barrel_svg())
    a('<p style="line-height:1.6;color:#DCE5E1">{{ calculation }}</p><p style="line-height:1.6;color:#DCE5E1">This illustration is not an actual syringe. Barrel capacity and graduation intervals vary. Check the manufacturer label.</p></div></div></div></section>')
    a('<section><div style="%s"><h2 style="%s">Compare the equipment</h2>'%(WRAP,H2))
    a('<p style="%s">Compare the labelled capacity, graduations and pack options on the planned range. Ask your healthcare professional to confirm any equipment specifications.</p>'%LEAD)
    a('<div style="display:flex;flex-wrap:wrap;gap:12px"><a data-cta href="/shop/syringes-needles/u-100-insulin-syringes" style="background:#1C4034;color:#FAFAFA;padding:14px 24px;border-radius:1000px">View U-100 syringe options</a><a data-cta href="/learn/reading-a-syringe" style="border:1px solid #1C4034;padding:14px 24px;border-radius:1000px">Read the syringe markings guide</a><a data-cta href="/gauge-finder" style="border:1px solid #1C4034;padding:14px 24px;border-radius:1000px">Gauge Finder</a></div>')
    a('<p style="max-width:68ch;line-height:1.6;margin-top:24px">Look at the capacity and the scale separately. A barrel labelled in millilitres has a different scale from a barrel labelled U-100. The numbered markings need not be spaced identically across products. The examples above are only mathematical positions on the scale, and do not describe the intended use of any product.</p>')
    a('<p style="max-width:68ch;line-height:1.6">Source: <a href="https://www.bd.com/documents/international/catalogs/medication-delivery-solutions/MDS_Medication-Delivery-Solutions-Product-Catalogue_CT_EN.pdf#page=17" style="text-decoration:underline">BD equipment catalogue, 1 mL syringe scale examples (p. 17)</a>. This is a manufacturer example, not a statement that the planned range is supplied by BD.</p>')
    a('</div></section>')
    a(capture.block('/tools/reconstitution-calculator', 'syringe scale calculator'))
    a('</main>')
    script="""%s
class Component extends DCLogic {
  state = { menu: null, volume: 0.25 };
%s
  renderVals() {
    const v = this.state.volume;
    const units = v * 100;
    return {
%s
      cartCount: String(this.state.cart || 0),
      units: String(units),
      fillW: String(v * 500),
      calculation: v + ' mL × 100 = ' + units,
      examples: [0, 0.1, 0.25, 0.5, 0.75, 1].map(n => ({
        on: n === v, label: n + ' mL', bg: n === v ? '#1C4034' : '#FAFAFA',
        fg: n === v ? '#FAFAFA' : '#1C4034', pick: () => this.setState({volume: n})
      })),
%s
%s
    };
  }
}
</script>"""%(SCRIPT_OPEN, REVEAL, HEADER_VALS, LEARNCOLS, MENUCOLS)
    return ''.join(m), script


# ---------------------------------------------------------------- gauge chart
# Chart dimensions use the nominal Birmingham gauge table. The ISO colour code
# applies to single use hypodermic needles. Screen swatches are illustrative.
# Keep repeated colours identical and retain the written name for every row.
GAUGES = [
 ('10G','3.40','2.69','Olive brown'),
 ('11G','3.05','2.39','Green-yellow'),
 ('12G','2.77','2.16','Pale blue'),
 ('13G','2.41','1.80','Purple'),
 ('14G','2.11','1.60','Pale green'),
 ('15G','1.83','1.37','Blue-grey'),
 ('16G','1.65','1.19','White'),
 ('17G','1.47','1.07','Red-violet'),
 ('18G','1.27','0.84','Pink'),
 ('19G','1.07','0.69','Cream'),
 ('20G','0.91','0.60','Yellow'),
 ('21G','0.82','0.51','Deep green'),
 ('22G','0.72','0.41','Black'),
 ('23G','0.64','0.34','Deep blue'),
 ('24G','0.57','0.31','Medium purple'),
 ('25G','0.51','0.26','Orange'),
 ('26G','0.46','0.26','Brown'),
 ('27G','0.41','0.21','Medium grey'),
 ('28G','0.36','0.18','Blue-green'),
 ('29G','0.34','0.18','Red'),
 ('30G','0.31','0.16','Yellow'),
 ('31G','0.26','0.13','White'),
 ('32G','0.235','0.11','Deep green'),
 ('33G','0.21','0.11','Black'),
 ('34G','0.18','0.08','Orange'),
]
SWATCHES = {
    'Olive brown':'#756132', 'Green-yellow':'#BDCE3D', 'Pale blue':'#A9D6EF',
    'Purple':'#6B428C', 'Pale green':'#A9D8A3', 'Blue-grey':'#7C93A7',
    'White':'#FFFFFF', 'Red-violet':'#AF327E', 'Pink':'#F298B9', 'Cream':'#F6E6C0',
    'Yellow':'#F7D642', 'Deep green':'#087550', 'Black':'#222523',
    'Deep blue':'#2456AB', 'Medium purple':'#9966BB', 'Orange':'#FA8937',
    'Brown':'#915C3D', 'Medium grey':'#929292', 'Blue-green':'#139C9D', 'Red':'#D7333C',
}

GAUGE_NOTES = [
 ('How to read a needle size', [
  'On a pack marked 25G × 16 mm, the 25G gives the gauge and the 16 mm gives the length. '
  'The outer diameter of a 25G needle is about 0.51 mm. A 25G needle with a different '
  'length has the same nominal outer diameter.',
  'The inner diameter is the width of the opening. Two needles of the same gauge can '
  'have different openings if the wall thickness differs. See '
  '[what the numbers on a needle mean](/learn/needle-numbers-explained) for more on pack labels.',
 ]),
 ('Why more than one gauge can have the same colour', [
  'Five hub colours appear twice in the chart. Yellow marks 20G and 30G, white marks '
  '16G and 31G, deep green marks 21G and 32G, black marks 22G and 33G, and orange '
  'marks 25G and 34G. Always confirm the gauge printed on the pack.',
  'A colour search includes related shades. Searching for blue shows pale blue, blue-grey, '
  'deep blue and blue-green. The written colour in each row gives the specific shade.',
 ]),
]

GAUGE_FAQ = [
 ('What colour is a 25 gauge needle?',
  'A 25G hypodermic needle has an orange hub under ISO 6009. The same orange also appears at 34G.'),
 ('Is a 23 gauge needle bigger than a 25 gauge?',
  'Yes. The outer diameter is about 0.64 mm for 23G and 0.51 mm for 25G. '
  'The lower gauge number means a wider needle.'),
 ('Is a 27 gauge needle smaller than a 25 gauge?',
  'Yes. A 27G needle is about 0.41 mm across, compared with 0.51 mm for a 25G needle.'),
 ('How many millimetres is a 21 gauge needle?',
  'A 21G needle has an outer diameter of about 0.82 mm. Check the separate length printed on the pack.'),
 ('What is the biggest needle in the chart?',
  '10G is the widest at about 3.40 mm. The finest is 34G at about 0.18 mm.'),
 ('How many millimetres is a 16 gauge needle?',
  'About 1.65 mm across the outside. The inner diameter is about 1.19 mm for a regular wall.'),
 ('What gauge is a blue needle?',
  'Deep blue is 23G. Other shades include pale blue at 12G, blue-grey at 15G and blue-green at 28G.'),
 ('What gauge is a green needle?',
  'Deep green is 21G or 32G. Pale green is 14G. The chart also includes green-yellow at 11G '
  'and blue-green at 28G.'),
 ('What gauge is a pink needle?',
  'Pink corresponds to 18G for a hypodermic needle, about 1.27 mm across. '
  'IV cannulas use a different colour code.'),
 ('Which gauge should I use?',
  'Check the specifications with your prescriber. This chart compares physical dimensions and hub colours.'),
]

CHART_CSS = """
<style>
  #chart, #chart-sources, #chart tbody tr {scroll-margin-top:calc(var(--gp-header-h,132px) + 12px)}
  #chart {max-width:1440px;margin:auto;padding:0 clamp(16px,5vw,72px) clamp(40px,6vw,80px)}
  #chart [hidden] {display:none!important}
  #chart .gc-lookup {max-width:900px}
  #chart .gc-controls {visibility:hidden;margin:20px 0 12px}
  #chart[data-ready] .gc-controls {visibility:visible}
  #chart .gc-entry {display:flex;align-items:center;gap:14px}
  #chart input {font:inherit;font-size:16px;min-width:0;flex:1;padding:14px 15px;
    color:#143026;border:1px solid #788F84;background:white;border-radius:12px}
  #chart input::placeholder {color:#586C62;opacity:1}
  #chart button {min-height:44px;border:0;padding:0;background:none;cursor:pointer;
    color:#143026;font:500 15px 'Archivo',sans-serif}
  #chart .gc-quick {display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
  #chart .gc-quick button {display:inline-flex;align-items:center;justify-content:center;
    gap:6px;padding:0 10px;border:1px solid #AFBDB6;border-radius:40px;flex:1}
  #chart .gc-quick button:hover {border-color:#143026}
  #chart .gc-quick [aria-pressed="true"] {background:#143026;color:#fff;border-color:#143026}
  #chart .gc-dot {display:inline-block;width:1em;height:1em;border-radius:50%;flex:none;
    border:1px solid rgba(14,44,30,.3)}
  #chart .gc-quick [aria-pressed="true"] .gc-dot {border-color:#fff}
  #chart .gc-status {margin:12px 0 0;min-height:1.2em;font-size:14px;font-weight:500;color:#1C4034}
  #chart .gc-note {line-height:1.45;color:#3A3A38;font-size:14px;margin:12px 0 16px}
  #chart .gc-link, #chart tbody a {color:#1C4034;text-decoration:underline;text-underline-offset:3px}
  #chart .gc-link:hover, #chart tbody a:hover {color:#000}
  #chart table {width:100%;border-collapse:separate;border-spacing:0;border:1px solid #D3DCD7;
    border-radius:16px;color:#143026;text-align:left;font-size:clamp(14px,1.65vw,16px)}
  #chart thead th {font-weight:500;padding:12px clamp(5px,1.5vw,24px);font-size:.93em;
    line-height:1.3;background:#1C4034;color:#fff}
  #chart thead th:first-child {border-top-left-radius:15px}
  #chart thead th:last-child {border-top-right-radius:15px}
  #chart tbody th, #chart td {padding:0 clamp(5px,1.5vw,24px);border-top:1px solid #DFE6E2;
    font:500 1em 'IBM Plex Mono',monospace}
  #chart tbody th a {min-height:46px;min-width:44px;display:inline-flex;align-items:center}
  #chart th:nth-child(n+3), #chart td:nth-child(n+3) {text-align:right;width:19%}
  #chart td:nth-child(2) {font:inherit}
  #chart .gc-name {display:flex;align-items:center;gap:8px;padding:6px 0}
  #chart tbody tr:hover {background:#EDF3F0}
  #chart tbody tr:target {background:#D3EBDD;box-shadow:inset 4px 0 #1C4034}
  #chart-sources {margin-top:24px;padding:20px;background:#EFF3F0;border-radius:20px;
    color:#3A3A38;font-size:15px;line-height:1.55}
  #chart-sources h2 {margin:0 0 10px;color:#143026;font-size:21px;letter-spacing:-.02em}
  #chart-sources p {margin:8px 0 0}
  #chart-sources img {display:none;width:100%;aspect-ratio:3/2;object-fit:cover;
    margin-bottom:16px;border-radius:12px}
  @media (max-width:389px) {
    #chart .gc-quick button {font-size:14px;padding:0 5px;gap:4px}
    #chart .gc-quick .gc-dot {width:10px;height:10px}
    #chart .gc-name {gap:5px}
    #chart .gc-entry {gap:9px}
  }
  @media (min-width:560px) {
    #chart .gc-quick button {flex:none;padding:0 16px}
    #chart tbody th a {min-width:52px}
  }
  @media (min-width:960px) {
    #chart {display:grid;grid-template-columns:minmax(0,2.1fr) minmax(270px,1fr);
      gap:clamp(28px,4vw,68px);align-items:start}
    #chart-sources {margin:0;padding:clamp(18px,2vw,32px)}
    #chart-sources img {display:block}
  }
</style>
<noscript><style>#chart .gc-controls {display:none}</style></noscript>"""


def gauge_chart():
    m=['<main>\n']; a=m.append
    a('    <section style="border-bottom:1px solid #E3E3E1">\n')
    a('      <div data-gp-pagehead style="max-width:1440px;margin:auto;padding:0 clamp(16px,5vw,72px)">\n')
    a(crumbs([('Home','/'),('Learn','/learn'),('Needle gauge chart',None)]))
    a('      </div>\n')
    a('      <div id="chart">\n        <div class="gc-lookup">\n')
    a('          <h1 style="%s">Needle gauge chart</h1>\n'%H1)
    a('          <p style="%s">Compare 10G to 34G by hub colour and diameter in millimetres. '
      'A higher gauge number means a thinner needle.</p>\n'%LEAD)
    a("""          <div class="gc-controls" role="search" aria-label="Needle gauge chart">
            <label for="gc-search" style="display:block;font-weight:600;margin-bottom:8px">Gauge or hub colour</label>
            <div class="gc-entry">
              <input type="search" id="gc-search" placeholder="Try 25G or orange" autocomplete="off" aria-controls="gc-results">
              <button type="button" class="gc-link" id="gc-reset" aria-controls="gc-results">Show all</button>
            </div>
            <div class="gc-quick" role="group" aria-label="Common colours">
""")
    for label,colour in [('Blue','Deep blue'), ('Green','Deep green'), ('Orange','Orange'), ('Pink','Pink')]:
        a('              <button type="button" aria-controls="gc-results" aria-pressed="false" '
          'data-colour="%s"><span class="gc-dot" style="background:%s" aria-hidden="true"></span>%s</button>\n'
          %(label,SWATCHES[colour],label))
    a("""            </div>
            <p class="gc-status" role="status" aria-live="polite" aria-atomic="true"></p>
          </div>
          <p id="gc-note" class="gc-note"><strong>Check the gauge on the pack.</strong> Some colours repeat.
            This chart covers single use hypodermic needles only. <a class="gc-link" href="#chart-sources">Sources and scope</a></p>
          <table aria-label="Needle gauges, hub colours and approximate diameters in millimetres" aria-describedby="gc-note">
            <thead><tr>
              <th scope="col">Gauge</th><th scope="col">Hub colour</th>
              <th scope="col" aria-label="Outer diameter in millimetres">Outer (mm)</th>
              <th scope="col" aria-label="Inner diameter in millimetres">Inner (mm)</th>
            </tr></thead>
            <tbody id="gc-results">
""")
    for g,od,idm,colour in GAUGES:
        anchor = 'gauge-' + g.lower()
        a('              <tr id="%s" data-gauge="%s" data-hub="%s">\n'%(anchor,g,E(colour)))
        a('                <th scope="row"><a href="#%s" aria-label="Link to %s">%s</a></th>\n'%(anchor,g,g))
        a('                <td><span class="gc-name"><span class="gc-dot" style="background:%s" '
          'aria-hidden="true"></span>%s</span></td>\n'%(SWATCHES[colour],E(colour)))
        a('                <td>%s</td><td>%s</td>\n              </tr>\n'%(od,idm))
    a("""            </tbody>
          </table>
          <p class="gc-note">Select a gauge number to link to that row. Inner diameters assume a regular wall and vary by manufacturer.</p>
        </div>
        <aside id="chart-sources" aria-labelledby="gc-sources-title">
          <img src="%s" loading="lazy" decoding="async" alt="Six needles with different hub colours">
          <h2 id="gc-sources-title">Sources and scope</h2>
          <p><a class="gc-link" href="https://www.iso.org/standard/63277.html">ISO 6009:2016</a> sets out hub colours for single use hypodermic needles. Pen needles and IV cannulas fall outside this chart. Colours on screen are approximate.</p>
          <p>Diameters are rounded from the <a class="gc-link" href="https://en.wikipedia.org/wiki/Birmingham_gauge#Sizes_of_hypodermic_needles">Birmingham gauge table</a>. Check the manufacturer’s specifications for the exact dimensions.</p>
          <p style="font-size:14px;margin-top:16px">Table checked <time datetime="2026-12-20">20 December 2026</time></p>
          <p><a class="gc-link" href="#chart">Back to the chart</a></p>
        </aside>
      </div>
    </section>

"""%SHOT_NEEDLES)
    # shop the gauges
    a('    <section style="background:#F2F2F1;border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n'%WRAP)
    a('        <div style="max-width:48ch;margin-bottom:clamp(28px,4vw,40px)">\n          %s\n'%(EYE_L%'Catalogue'))
    a('          <h2 style="%s">Needles and syringes by size</h2>\n'%H2)
    intro = ('Compare the gauges, lengths and pack sizes listed in our catalogue.' if SEO.PURCHASABLE
             else 'Compare proposed sizes and register interest on each product page. Ordering is closed.')
    a('          <p style="%s">%s</p>\n        </div>\n'%(LEAD,intro))
    a('        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr));gap:14px">\n')
    for name,blurb,href in [
      ('Insulin syringes','Fixed needles in 27G, 29G, 30G and 31G.','/shop/syringes-needles/u-100-insulin-syringes'),
      ('Pen needles','32G in 4 mm and 31G in 5 mm or 8 mm.','/shop/syringes-needles/pen-needles'),
      ('Hypodermic needles','Compare sizes in 23G, 25G and 27G.','/shop/syringes-needles/hypodermic-needles'),
      ('Drawing-up needles','18G blunt fill and 21G sharp fill.','/shop/syringes-needles/drawing-up-needles')]:
        a('          <a href="%s" data-card style="%s;display:block" style-hover="border-color:#0E0E0E">\n'%(href,CARD))
        a('            <span style="display:block;font-family:\'Archivo\',sans-serif;font-weight:600;font-size:17px;letter-spacing:-.02em;margin-bottom:8px">%s</span>\n'%E(name))
        a('            <span style="display:block;font-size:15px;line-height:1.5;color:#3A3A38">%s</span>\n          </a>\n'%E(blurb))
    a('        </div>\n      </div>\n    </section>\n\n')
    a('    <section style="background:#1C4034;color:#FAFAFA">\n      <div style="%s;display:flex;justify-content:space-between;gap:32px;flex-wrap:wrap;align-items:center">\n'%WRAP)
    a('        <div>\n          <h2 style="%s;color:#FAFAFA">Compare gauges and lengths</h2>\n'%H2)
    a('          <p style="margin:0;font-size:16.5px;line-height:1.5;color:#B7CFC3;max-width:46ch">Explore the sizes in the Gauge Finder. Check the specifications with your prescriber.</p>\n        </div>\n')
    a('        <a href="/gauge-finder" data-cta style="background:#8FBFA6;color:#143026;border-radius:1000px;padding:16px 30px;font-size:16px;font-weight:600;white-space:nowrap">Open the Gauge Finder</a>\n')
    a('      </div>\n    </section>\n\n')
    a(prose(GAUGE_NOTES, bg='background:#F2F2F1;'))
    a(faq_block('Questions about gauges', GAUGE_FAQ, bg=''))
    a(capture.block('/learn/needle-gauge-chart', 'gauge chart'))
    a('  </main>')
    script=r"""%s
class Component extends DCLogic {
  state = { menu: null };

  componentDidMount() {
    const chart = document.getElementById('chart');
    const input = chart.querySelector('#gc-search');
    const status = chart.querySelector('.gc-status');
    const rows = Array.from(chart.querySelectorAll('tr[data-gauge]'));
    const colours = Array.from(chart.querySelectorAll('button[data-colour]'));
    const track = action => {
      if (typeof window.gpTrack === 'function') window.gpTrack('chart_action', {action});
    };
    const normalise = text => text.toLowerCase().replace(/gray/g, 'grey')
      .replace(/[-\s]+/g, ' ').trim();
    const filter = () => {
      const query = normalise(input.value);
      const terms = query.replace(/\b(?:gauges?|needles?|hubs?|colou?rs?)\b/g, ' ')
        .replace(/(\d)\s+g\b/g, '$1g').trim().split(/\s+/);
      let count = 0;
      for (const row of rows) {
        const gauge = row.dataset.gauge.toLowerCase();
        const words = normalise(row.dataset.hub).split(' ');
        const match = !query || terms.every(term => term && (
          /^\d+g?$/.test(term) ? gauge === term.replace(/g?$/, 'g') :
          words.some(word => word.startsWith(term))
        ));
        row.hidden = !match;
        if (match) count++;
      }
      colours.forEach(button => button.setAttribute('aria-pressed',
        String(query === normalise(button.dataset.colour))));
      status.textContent = !count ? 'No matches. Try 25G, blue or another hub colour.'
        : count === rows.length ? 'Showing all ' + count + ' gauges'
        : count === 1 ? '1 matching gauge' : count + ' matching gauges';
      return count;
    };
    const choose = value => {
      clearTimeout(this._chartTimer);
      input.value = value;
      filter();
      track(value ? 'colour' : 'reset');
    };
    colours.forEach(button => button.addEventListener('click', () => {
      choose(button.getAttribute('aria-pressed') === 'true' ? '' : button.dataset.colour);
    }));
    chart.querySelector('#gc-reset').addEventListener('click', () => {
      choose('');
      input.focus();
    });
    input.addEventListener('input', () => {
      clearTimeout(this._chartTimer);
      if (filter() && input.value.trim()) {
        const action = /\d/.test(input.value) ? 'gauge' : 'colour';
        this._chartTimer = setTimeout(() => track(action), 650);
      }
    });
    chart.querySelector('tbody').addEventListener('click', event => {
      if (event.target.closest('a')) track('share');
    });

    // A fragment can target a row hidden by a previous search, including on Back.
    this._showGauge = () => {
      const row = rows.find(item => '#' + item.id === window.location.hash);
      if (!row) return;
      if (row.hidden) {
        input.value = '';
        filter();
      }
      row.scrollIntoView({block: 'start'});
    };
    window.addEventListener('hashchange', this._showGauge);
    chart.dataset.ready = 'true';
    filter();
    this._showGauge();
  }

  componentWillUnmount() {
    clearTimeout(this._chartTimer);
    window.removeEventListener('hashchange', this._showGauge);
  }

  renderVals() {
    return {
%s
      cartCount: String(this.state.cart || 0),
%s
%s
    };
  }
}
</script>"""%(SCRIPT_OPEN, HEADER_VALS, LEARNCOLS, MENUCOLS)
    return ''.join(m), script

def main():
    os.makedirs(DOCS+'/tools',exist_ok=True)
    os.makedirs(DOCS+'/learn',exist_ok=True)
    mn,sc=reconstitution()
    io.open(DOCS+'/tools/reconstitution-calculator.html','w',encoding='utf-8').write(
        page('Syringe scale calculator',mn,sc,
             head_extra=META.blocks('/tools/reconstitution-calculator',
                 META.FIXED['/tools/reconstitution-calculator']),
             path='/tools/reconstitution-calculator'))
    mn,sc=gauge_chart()
    io.open(DOCS+'/learn/needle-gauge-chart.html','w',encoding='utf-8').write(
        page('Needle gauge chart: colours and sizes in mm',mn,sc,
             head_extra=META.blocks('/learn/needle-gauge-chart',
                 dict(META.FIXED['/learn/needle-gauge-chart'], image=SHOT_NEEDLES)) + CHART_CSS,
             path='/learn/needle-gauge-chart'))
    print('wrote 2 pages')

main()
