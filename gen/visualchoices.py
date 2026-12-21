"""Illustrate existing choices where the catalogue gives comparable measurements."""
from html import escape
import re

import gauzechoices
import seo


# Select by product, not just by a unit in a label. A width, a length and a
# diameter may all be in mm. Gauze retains its own woven drawings.
_DRESSINGS = {'non-adherent-dressings', 'island-dressings'}
_SHEETS = _DRESSINGS | {'blueys-underpads'}
_WIDTHS = {'fixation-tape', 'conforming-bandages', 'crepe-bandages',
           'cohesive-bandage', 'rigid-strapping-tape', 'elastic-adhesive-bandage'}
_ROLL_COUNTS = (_WIDTHS - {'conforming-bandages'}) | {'cotton-wool-rolls'}
_PACKS_ONLY = {
    'nitrile-examination-gloves', 'latex-examination-gloves', 'surgical-masks-level-2',
    'aprons-on-a-roll', 'thermometer-probe-covers', 'clinical-waste-bags',
    'surface-wipes-clinical', 'incontinence-pads', 'facial-tissues', 'cotton-wool-rolls',
}

_STYLE = gauzechoices.STYLE.replace('id="gauze-choices"', 'id="visual-choices"')
# A fragment navigation can arrive before the fixed header has a measurable
# height. Keep enough clearance for the compact header in that case.
_ANCHORS = '#buy,#product-alert{scroll-margin-top:max(108px,var(--gp-header-h,132px))}'
_LAYOUT = _ANCHORS + """

#buy > p + [role="group"]{margin-top:16px}
#buy [data-gp-choice]{min-width:0;overflow-wrap:anywhere;text-wrap:balance;font-variant-numeric:tabular-nums}
#buy [data-gp-choice] svg{max-width:calc(100% - 28px)}
#buy #product-alert a[href="#buy"]{display:inline-flex;align-items:center;min-height:44px}
#buy #product-alert [aria-live]{min-width:0;overflow-wrap:anywhere}
#buy #product-alert :is(a,input):focus-visible{outline:3px solid #39725b;outline-offset:3px}
@media(max-width:540px){
  #buy [data-gp-jump]{margin-left:0}
  #buy > div:first-child{justify-content:space-between;gap:6px!important}
  #buy > div:first-child > span{font-size:10.5px!important;letter-spacing:.06em!important;padding-inline:9px!important}
  [data-gp-thumbs]{max-width:168px;margin-inline:auto}
}
"""
_PLAIN = """
#buy [data-gp-choice="variants"]{min-height:48px;gap:0;padding:9px 18px}
@media(max-width:360px){#buy [data-gp-choice="variants"]{padding-inline:15px}}
"""


def _svg(content, width=60, height=34):
    return (f'<svg aria-hidden="true" width="60" height="34" viewBox="0 0 {width} {height}" '
            f'stroke="currentColor" stroke-width="1.5" fill="none">{content}</svg>')


def _sizes(labels, sheet):
    number = r'([1-9]\d{0,3}(?:\.\d+)?)'
    pattern = number + ' × ' + number + 'cm' if sheet else number + '(cm|mm)'
    matches = [re.fullmatch(pattern, label) for label in labels]
    if not all(matches):
        return []
    if sheet:
        sides = [(float(m[1]), float(m[2])) for m in matches]
        # One scale on both axes. No inner pad or border size is assumed.
        scale = min(54 / max(w for w, h in sides), 31 / max(h for w, h in sides))
        sizes = [(w * scale, h * scale) for w, h in sides]
    else:
        widths = [float(m[1]) * (10 if m[2] == 'cm' else 1) for m in matches]
        sizes = [(48 * w / max(widths), 20) for w in widths]

    pictures = []
    for w, h in sizes:
        x = (60 - w) / 2
        y = (34 - h) / 2 if sheet else 2
        ruler = '' if sheet else f'<path d="M{x:g} 26v6m0 -3h{w:g}m0 -3v6"/>'
        pictures.append(_svg(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" '
                             f'rx="2" fill="currentColor" fill-opacity=".18"/>{ruler}'))
    return pictures


def _grid(count, unit):
    if unit == 'Box' and count in (1, 10):
        return gauzechoices.boxes(count)
    # Keep rows complete, near the aspect ratio of the available space.
    columns = min((n for n in range(1, count + 1) if count % n == 0),
                  key=lambda n: max(n, 2 * count / n))
    items = []
    for i in range(count):
        x, y = 10 * (i % columns), 10 * (i // columns)
        if unit == 'Roll':
            items.append(f'<circle cx="{x+5}" cy="{y+5}" r="3.1" stroke-width="2"/>')
        else:
            items.append(f'<rect x="{x+1}" y="{y+1}" width="8" height="8" rx="1.5" stroke-width=".9"/>')
    return _svg(''.join(items), columns * 10, count // columns * 10)


def _packs(slug, labels):
    # A box of 100 is one box. Distinguish counts by the stripe across its
    # front, without inventing smaller boxes or a physical packaging size.
    if slug in _DRESSINGS:
        boxes = [re.fullmatch(r'Box of ([1-9]\d*)', label) for label in labels]
        if not all(boxes):
            return []
        counts = [int(m[1]) for m in boxes]
        return [_svg('<rect x="12" y="4" width="36" height="26" rx="3"/>'
                     f'<path d="M12 12H48"/><path d="M18 21h{24*n/max(counts):g}" stroke-width="3"/>')
                for n in counts]

    if slug in _ROLL_COUNTS:
        counts = [re.fullmatch(r'(?:Each|Roll|(?:Box|Carton) of ([1-9]\d?)(?: rolls)?)', label)
                  for label in labels]
        return [_grid(int(m[1] or 1), 'Roll') for m in counts] if all(counts) else []

    # Nested counts must name the inner unit explicitly. Never infer the
    # number of boxes from the number of individual items in a carton.
    first = re.fullmatch(r'(Box|Pack|Roll|Tub)(?: of [1-9]\d*)?', labels[0])
    if first:
        unit = first[1]
        plural = 'boxes' if unit == 'Box' else unit.lower() + 's'
        matches = [re.fullmatch(r'Carton of ([1-9]\d?) ' + plural, label) for label in labels[1:]]
        if all(matches):
            return [_grid(1, unit)] + [_grid(int(m[1]), unit) for m in matches]
    return []


def decorate(html, product):
    slug = product.get('slug')
    if (slug in {'blood-glucose-test-strips', 'hand-towels'}
            and not seo.PURCHASABLE and not seo.SHOW_PRICES and 'id="pack-links"' not in html):
        return html.replace('</head>', '<style id="pack-links">' + _ANCHORS + '</style></head>')
    if (seo.PURCHASABLE or seo.SHOW_PRICES or 'id="visual-choices"' in html
            or slug not in _SHEETS | _WIDTHS | _PACKS_ONLY):
        return html
    variants = [label for label, _ in product.get('variants', ())]
    packs = [label for label, _ in product.get('packs', ())]
    if not variants or len(packs) < 2:
        return html
    sizes = [] if slug in _PACKS_ONLY else _sizes(variants, slug in _SHEETS)
    amounts = _packs(slug, packs)
    if not amounts or (not sizes and slug not in _PACKS_ONLY):
        return html

    for labels, pictures in ((variants, sizes), (packs, amounts)):
        for label, picture in zip(labels, pictures):
            button = '<span>' + escape(label) + '</span></button>'
            if html.count(button) != 1:
                raise ValueError(f'Review choice button for {slug}: {label}')
            html = html.replace(button, picture + button, 1)
    if html.count('</head>') != 1:
        raise ValueError(f'Review page head for {slug}')
    css = _LAYOUT if sizes else _LAYOUT + _PLAIN
    if not sizes and len(variants) == 4:
        css += '#buy [data-gp-choice="variants"]{flex-basis:40%}\n'
    return html.replace('</head>', _STYLE.replace('</style>', css + '</style>') + '</head>')
