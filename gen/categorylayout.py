"""Catalogue browsing and filter presentation for reviewed categories."""
import json
import re

CATEGORY_CSS = """<style id="category-layout">
[data-gp-pagehead]{padding-block:clamp(24px,3vw,40px)!important}
[data-gp-pagehead-grid]{grid-template-columns:minmax(0,1fr) minmax(240px,32%)!important;gap:32px!important}
[data-gp-pagehead-grid] > div:last-child{aspect-ratio:1.7!important}
[data-gp-pagehead-grid] h1{margin:12px 0 14px!important}
[data-gp-pagehead-grid] p{max-width:64ch!important}
#grid > div{padding-top:24px!important}
#grid [data-gp-filters]{gap:12px!important;margin-bottom:16px!important}
#grid [data-chip]{min-height:44px}
#grid [data-chip][aria-pressed="true"]{background:#143026!important;border-color:#143026!important}
#grid [data-card]:focus-visible,#grid [data-chip]:focus-visible{outline:3px solid #39725b;outline-offset:3px}
@media(max-width:800px){
  [data-gp-pagehead-grid]{grid-template-columns:minmax(0,1fr)!important}
  [data-gp-pagehead-grid] > div:last-child{display:none}
  [data-gp-pagehead-grid] p{font-size:16px!important;line-height:1.45!important}
  #grid > div{padding-top:18px!important}
  #grid [data-gp-filters] > div:first-child{gap:6px!important}
  #grid [data-chip]{font-size:14px!important;padding-inline:13px!important}
}
@media(min-width:370px) and (max-width:660px){
  #grid [data-reveal]{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:10px!important}
  #grid [data-card]{border-radius:16px!important}
  #grid [data-card] > span:last-child{padding:14px 12px!important;overflow-wrap:anywhere}
  #grid [data-card] > span:last-child > span:first-child{letter-spacing:.03em!important;line-height:1.4}
}
</style>"""


def layout(html, category):
    slug = category['slug']
    if slug == 'diluents-swabs' or 'id="category-layout"' in html:
        return html
    marker = '<meta name="description"'
    if html.count(marker) != 1 or html.count('{{ resultLabel }}') != 1:
        raise ValueError('Review catalogue heading and results count for ' + slug)
    html = html.replace(marker, CATEGORY_CSS + '\n' + marker)
    html = re.sub(r'<div style="([^"]+)">{{ resultLabel }}',
                  r'<div role="status" aria-atomic="true" style="\1">{{ resultLabel }}',html)
    if slug == 'wound-care':
        # Read the tags from the visible cards, to keep the result count in sync.
        link = 'href="/shop/wound-care/conforming-bandages" data-card data-tag="tape"'
        label = '"tag": "tape", "label": "Tapes & bandages"'
        if html.count(link) != 1 or html.count(label) != 1:
            raise ValueError('Review the wound care categories')
        html = html.replace(link,link.replace('"tape"', '"bandages"'))
        html = html.replace(label, '"tag": "tape", "label": "Tapes"')
        tags = re.findall(r'data-card data-tag="([^"]+)"', html)
        if len(tags) != len(category['products']):
            raise ValueError('Check wound care card tags')
        html, n = re.subn(r'const TAGS = \[[^\]]*\];', 'const TAGS = '+json.dumps(tags)+';', html)
        if n != 1:
            raise ValueError('Check tag list')
    return html
