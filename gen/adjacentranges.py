"""Prelaunch pack comparisons and paths to the existing product forms.

Sizes, counts and status refer to our proposed catalogue, not supplier stock.
The pack examples use only arithmetic on catalogue.py and catalogue_extra.py.
"""

from html import escape

from catalogue import CATEGORIES
import seo as SEO


_PRODUCTS = {p['slug']: '/shop/%s/%s' % (c['slug'], p['slug'])
             for c in CATEGORIES for p in c['products']}

_STYLE = """
<style>
.gp-compare {background:#f0f5f1;color:#143026;border-bottom:1px solid #d8e2da}
.gp-compare>div {display:grid;grid-template-columns:minmax(0,4fr) minmax(0,6fr);
    gap:clamp(30px,6vw,90px);max-width:1440px;margin:auto;
    padding:clamp(36px,5vw,72px) clamp(20px,5vw,72px)}
.gp-compare h2,.gp-compare h3 {font-family:'Archivo',sans-serif;font-weight:600;text-wrap:balance}
.gp-compare h2 {font-size:clamp(26px,3vw,40px);letter-spacing:-.03em;line-height:1.08;margin:0 0 16px}
.gp-compare h3 {font-size:20px;letter-spacing:-.02em;line-height:1.2;margin:0 0 8px}
.gp-compare p {color:#36483f;font-size:16px;line-height:1.55;margin:0;max-width:62ch}
.gp-compare .gp-lead {font-size:17px}
.gp-compare .gp-entry {padding:20px 0;border-top:1px solid #bacdc0}
.gp-compare .gp-entry:last-child {padding-bottom:0}
.gp-compare .gp-decisions {display:flex;flex-wrap:wrap;gap:4px 24px;margin-top:7px}
.gp-compare a {color:#1c4034;display:inline-flex;align-items:center;padding:9px 0;
    font-size:16px;line-height:1.45;font-weight:600;text-decoration:underline;
    text-decoration-color:#769889;text-underline-offset:4px}
.gp-compare a:hover {text-decoration-color:currentColor}
.gp-compare a:focus-visible {outline:3px solid #1c4034;outline-offset:3px}
.gp-compare figure {margin:0;display:flex;align-items:end;gap:6%;padding:20px;
    background:#fafafa;border:1px solid #d8e2da;border-radius:22px}
.gp-compare .gp-size {display:grid;gap:11px;flex:2;min-width:0;text-align:center;
    font:500 clamp(12px,1.6vw,15px)/1.4 'IBM Plex Mono',monospace}
.gp-compare .gp-size+.gp-size {flex:3}
.gp-compare .gp-size b {display:block;aspect-ratio:1;background:#c8e3d5;
    border:1px solid #38735b;border-radius:7px}
.gp-compare .gp-size+.gp-size b {aspect-ratio:3/2}
@media(max-width:790px){
    .gp-compare>div {grid-template-columns:minmax(0,1fr);gap:24px}
    .gp-compare a {min-height:44px}
}
</style>
"""


def _actions(items):
    """Use a product slug so catalogue renames are detected during a build."""
    links = []
    for label, target in items:
        href = target if target.startswith(('/', '#')) else _PRODUCTS[target]
        links.append('<a href="%s">%s</a>' % (escape(href), escape(label)))
    return '<div class="gp-decisions">%s</div>' % ''.join(links) if links else ''


def _entry(title, text, *actions):
    return ('<div class="gp-entry"><h3>%s</h3><p>%s</p>%s</div>\n'
            % (escape(title), escape(text), _actions(actions)))


def _panel(title, lead, body, *actions):
    return ('%s<section class="gp-compare" aria-labelledby="gp-compare-title">'
            '<div><div><h2 id="gp-compare-title">%s</h2><p class="gp-lead">%s</p>%s'
            '</div><div>%s</div></div></section>\n'
            % (_STYLE, escape(title), escape(lead), _actions(actions), body))


def _gloves():
    return _panel(
        'Disposable gloves and surgical face masks by the box',
        'Check what the box counts before comparing cartons. A box of 100 gloves '
        'contains 100 individual gloves. A pair counts as two. The pack sizes here are '
        'proposed and may change.',
        _entry('Nitrile gloves or latex gloves?',
               'Both proposed cartons contain 10 boxes of 100 gloves, or 1,000 gloves. '
               'The nitrile size list runs from small to extra large. The latex list '
               'stops at large. Both are outside our first range.',
               ('Compare nitrile sizes', 'nitrile-examination-gloves'),
               ('Compare latex sizes', 'latex-examination-gloves')) +
        _entry('Surgical face masks',
               'We are sourcing a three ply mask with ear loops. The proposed box holds '
               '50 masks. A carton of 40 boxes would contain 2,000 masks.',
               ('Register interest in masks', 'surgical-masks-level-2')) +
        _entry('Isolation gowns',
               'We are sourcing regular and large gowns. Five packs of 10 would give '
               'the same count as the proposed carton of 50.',
               ('View gown sizes and packs', 'isolation-gowns')),
        ('Read the mask levels guide', '/learn/surgical-mask-levels'))


def _cleaning():
    return _panel(
        'What goes on the room supply list?',
        'Keep hand wash, hand sanitiser and surface wipes on separate lines. '
        'Record the exact product name, pack size and number of packs you need. '
        'Our proposed pack sizes may change.',
        _entry('Liquid hand wash',
               'Two proposed 5 L refills contain 10 L in total. That equals the volume '
               'of twenty 500 mL bottles. The hand wash is outside our first range. '
               'We have no hand sanitiser listing.',
               ('View hand wash formats', 'hand-soap')) +
        _entry('Surface wipes',
               'The proposed tub holds 200 wipes. They are outside our first range. '
               'If your list specifies disinfectant wipes, check the stated purpose on '
               'the label. We have yet to confirm the surface wipe specifications.',
               ('View proposed surface wipes', 'surface-wipes-clinical'),
               ('Compare swabs and wipes', '/learn/alcohol-swabs-and-wipes')) +
        _entry('Cotton wool rolls and cotton balls',
               'We are sourcing both formats. For rolls, compare the weight of each roll '
               'in grams. For cotton balls, compare the number in a bag. There is no '
               'fixed number of balls equivalent to a 500 g roll.',
               ('Compare roll weights', 'cotton-wool-rolls'),
               ('Compare cotton ball packs', 'cotton-wool-balls')),
        ('Ask about a missing item', '/contact'))


def _clinic():
    return _panel(
        'Looking for a sharps bin or a place to take one?',
        'If you already have a full household container, the directory can help '
        'you find your council’s disposal information. For a new container, '
        'compare the proposed formats and register interest on the product page.',
        _entry('Bench sharps containers',
               'The proposed capacities are 0.5 L, 1.4 L and 2 L. A carton contains '
               '12 separate containers. The litre figure is for one container.',
               ('View bench container sizes', 'sharps-container-bench')) +
        _entry('Wall mounted sharps containers',
               'The proposed capacities are 5 L, 10 L and 20 L, individually or '
               'in cartons of six. The outside dimensions and bracket details '
               'still need supplier confirmation.',
               ('View wall mounted sizes', 'sharps-container-wall-mount')) +
        _entry('Also restocking the treatment room?',
               'Compare square and rectangular disposable bed pads, also called '
               'blueys. The proposed box contains 50 underpads.',
               ('Compare underpad dimensions', 'blueys-underpads')),
        ('Find household disposal options', '/directory'),
        ('Find clinical waste collectors', '/directory/clinical-waste-collectors'))


def _diagnostics():
    return _panel(
        'Examination supplies by the box',
        'A stocktake starts with the exact item and size on the pack. '
        'Keep a separate count for each size. We are sourcing disposable '
        'vaginal speculums and wooden tongue depressors. Pack sizes may change.',
        _entry('Disposable vaginal speculum',
               'The proposed box holds 25. Four boxes equal the count in one '
               'carton of 100. The three labels are small, medium and large. '
               'We have yet to confirm the measurements for each size.',
               ('View the proposed speculum packs', 'vaginal-speculum-disposable')) +
        _entry('Tongue depressors',
               'Compare the proposed 150 mm adult and 140 mm paediatric lengths. '
               'A box holds 100. The proposed cartons hold 1,000 or 5,000.',
               ('Compare tongue depressor packs', 'tongue-depressors')) +
        _entry('Blood glucose monitor supplies',
               'Meters and strips are outside our first range. If you are matching '
               'a strip to a meter, record the model on the box. Compatibility '
               'has yet to be confirmed.',
               ('View the proposed meter', 'blood-glucose-meter'),
               ('View test strip packs', 'blood-glucose-test-strips')),
        ('Plan a clinic stocktake', '/for/clinic-fit-out'))


def _stockings():
    return _panel(
        'Comparing compression socks and stockings',
        'If your pack says compression socks, check the label before comparing '
        'it with these proposed knee high stockings. We have no separate sports '
        'sock range. Stockings are outside our first range.',
        _entry('What the label can tell you',
               'Look for the garment length, the stated compression rating and the '
               'maker’s size chart. Our proposed chart uses ankle and calf measurements. '
               'We have yet to confirm the rating and size boundaries. Ask your '
               'clinician about product choice and fit.') +
        _entry('How the pack count works',
               'The proposed unit is a pair. A box of five pairs contains ten individual '
               'stockings. A carton of 20 pairs equals four boxes by count.',
               ('Register interest in stockings', '#product-alert')),
        ('Ask about a different format', '/contact'))


def _pads():
    return _panel(
        'Disposable bed pads compared to scale',
        'Both proposed blueys measure 60 cm along one side. The rectangular '
        'underpad extends 30 cm further along the other side. The outlines show '
        'overall dimensions only. The absorbent core may have different dimensions.',
        '<figure aria-label="Proposed underpad outlines at the same scale">'
        '<div class="gp-size"><b aria-hidden="true"></b>60 × 60 cm</div>'
        '<div class="gp-size"><b aria-hidden="true"></b>60 × 90 cm</div></figure>',
        ('Select a size and register interest', '#buy'))


_PANELS = {
    '/shop/gloves-ppe': _gloves,
    '/shop/hygiene-cleaning': _cleaning,
    '/shop/clinic-disposal': _clinic,
    '/shop/diagnostics': _diagnostics,
    _PRODUCTS['compression-stockings']: _stockings,
    _PRODUCTS['blueys-underpads']: _pads,
}


def block(path):
    """Product alerts and proposed counts only apply to the prelaunch range."""
    render = _PANELS.get(path)
    if not render or SEO.PURCHASABLE or SEO.SHOW_PRICES:
        return ''
    return render()
