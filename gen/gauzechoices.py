"""Illustrate the existing size and pack choices on the sterile gauze page."""
from html import escape

import seo


STYLE = """<style id="gauze-choices">
#buy > p{margin-bottom:6px!important}
#buy > a[data-link]{display:inline-flex!important;align-items:center;min-height:44px;
  margin-bottom:12px!important;gap:4px}
#buy [data-gp-jump]{margin-left:auto;padding-inline:16px;border-radius:28px;
  background:#dbece1;text-decoration:none;font-size:15px}
#buy [data-gp-jump]:hover{background:#c3dece}
#buy [role="group"]{margin-bottom:18px!important}
#buy [role="group"] > div:first-child{margin-bottom:8px!important}
#buy [data-gp-choice]{position:relative;display:flex;flex-direction:column;
  align-items:center;justify-content:center;gap:8px;min-height:76px;
  flex:1 1 0%;width:auto;padding:10px 3px;line-height:1.3;text-align:center;font-weight:600}
#buy [data-gp-choice]:not([aria-pressed="true"]):hover{border-color:#39725b;background:#edf4ef}
#buy [data-gp-choice] svg{color:#396451;display:block;pointer-events:none}
#buy [data-gp-choice][aria-pressed="true"] svg{color:#c2e6ce}
#buy [data-gp-choice][aria-pressed="true"]::after{position:absolute;right:10px;top:10px;
  content:"";height:9px;width:5px;transform:rotate(45deg);border:solid currentColor;border-width:0 2px 2px 0}
#buy #product-alert{padding:20px!important;background:#eaf2ec;border:0!important;border-radius:20px;color:#143026}
#buy #product-alert form button{background:#143026!important}
#buy #product-alert form button:hover{background:#29513f!important}
#buy #product-alert form button:focus-visible,#buy [data-gp-jump]:focus-visible{outline:3px solid #39725b;outline-offset:3px}
#buy #product-alert form input[type="email"]{min-width:0}
#buy #product-alert [data-gp-status]:empty{display:none}
@media(max-width:880px){
  [data-gp-pagehead] > div:first-child{letter-spacing:.07em!important;font-size:11px!important;margin-bottom:14px!important}
  [data-gp-pagehead] > div:nth-child(2){gap:16px!important}
  [data-gp-gallery] > div:first-child{aspect-ratio:5/2!important;border-radius:18px!important}
  #buy > div:first-child{margin-bottom:10px!important}
  #buy h1{margin-bottom:10px!important}
  #buy > a[data-link]{margin-bottom:8px!important}
  #buy [data-gp-choice]{padding:9px 2px;font-size:14px;gap:6px}
  #buy #product-alert{padding:16px!important}
}
@media(max-width:540px){
  #buy #product-alert form button{width:100%}
  #buy [data-gp-jump]{padding-inline:12px;font-size:14px}
  #buy [data-gp-choice][aria-pressed="true"]::after{top:8px;right:8px}
}
@media(max-width:360px){
  #buy > div:first-child{gap:6px!important}
  #buy [data-gp-jump]{padding-inline:7px;font-size:13px}
}
</style>
"""


def swab(side):
    # One scale across the three woven squares. The actual sizes stay in text.
    offset = (32 - side) // 2
    threads = ''.join(f'M{i} 1V{side-1}M1 {i}H{side-1}' for i in range(4, side, 4))
    return (f'<svg aria-hidden="true" width="34" height="34" viewBox="-1 -1 34 34">'
            f'<g transform="translate({offset} {offset})" stroke="currentColor" fill="none">'
            f'<rect width="{side}" height="{side}" rx="2" stroke-width="1.5"/>'
            f'<path d="{threads}" stroke-opacity="0.52"/></g></svg>')


def boxes(count):
    items = ''.join(
        f'<rect x="{1 + 14 * (i % 5)}" y="{2 + 16 * (i // 5)}" width="11" height="13" rx="2"/>'
        for i in range(count))
    if count == 1:
        items = '<rect x="22" y="5" width="25" height="23" rx="3"/><path d="M22 12H47M31 16H38"/>'
    return ('<svg aria-hidden="true" width="69" height="34" viewBox="0 0 69 34" '
            'stroke="currentColor" stroke-width="1.5" fill="none">' + items + '</svg>')


def decorate(html, product):
    if seo.PURCHASABLE or seo.SHOW_PRICES or 'id="gauze-choices"' in html:
        return html
    icons = {'5 × 5cm': swab(16), '7.5 × 7.5cm': swab(24), '10 × 10cm': swab(32),
             'Box of 100': boxes(1), 'Carton of 10 boxes': boxes(10)}
    labels = [label for key in ('variants', 'packs') for label, _ in product[key]]
    if len(labels) != len(icons) or set(labels) != set(icons):
        raise ValueError('Check gauze choice illustrations against the new catalogue')
    for label in labels:
        button = '<span>' + escape(label) + '</span></button>'
        if html.count(button) != 1:
            raise ValueError('Review the gauze button template')
        html = html.replace(button, icons[label] + button)
    if html.count('</head>') != 1:
        raise ValueError('Missing gauze page head')
    return html.replace('</head>', STYLE + '</head>')

