"""Reviewed query destinations for the offline SEO queue.

An equipment name on a council page is weak evidence of shopping intent.
Keep observed Google results separate from the page we would expect to serve
the query. A disagreement calls for review before a writing brief is issued.
"""

import re
from decimal import Decimal

from catalogue import CATEGORIES, SOURCING


GLOVES = '/shop/gloves-ppe/nitrile-examination-gloves'
CONTAINERS = '/shop/clinic-disposal/sharps-container-bench'
DISPOSAL = '/learn/sharps-disposal-australia'
SYRINGES = '/shop/syringes-needles'
INSULIN_SYRINGES = SYRINGES + '/u-100-insulin-syringes'
PRODUCTS = {'/shop/%s/%s' % (category['slug'], product['slug']): product
            for category in CATEGORIES for product in category['products']}

# Exact phrases only. In particular, "sharps bin disposal" and "sharps
# disposal bin" describe different jobs. Leave other modifiers intact.
PHRASES = {
    GLOVES: ('nitrile gloves', 'nitrile disposable gloves', 'disposable nitrile gloves',
             'nitrile examination gloves', 'buy nitrile gloves'),
    CONTAINERS: ('sharps container', 'sharps containers', 'sharps bin', 'sharps bins',
                 'sharps disposal bin', 'sharps disposal container'),
    '/shop/clinic-disposal/sharps-container-wall-mount': (
        'wall mounted sharps container', 'wall mounted sharps bin'),
    DISPOSAL: ('sharps disposal', 'safe sharps disposal', 'needle disposal',
               'sharps container disposal', 'sharps bin disposal', 'sharps box disposal',
               'disposal of sharps containers', 'where to dispose of sharps container',
               'how to dispose of sharps container', 'sharps disposal pharmacy near me',
               'sharps bin collection', 'sharps waste disposal', 'medical sharps disposal'),
    '/directory': ('sharps disposal near me', 'sharps container disposal near me',
                   'needle disposal near me', 'sharps bin disposal near me'),
    '/directory/clinical-waste-collectors': ('medical sharps disposal service',),
    '/learn/alcohol-swabs-and-wipes': ('alcohol wipes', 'alcohol swabs', 'alcohol swab'),
    '/shop/diluents-swabs/alcohol-swabs': ('alcohol prep pads', 'alcohol swabs bulk',
                                          'bulk alcohol swabs', 'alcohol swabs box of 200'),
    '/learn/gauze-swabs-explained': ('gauze swab sizes', 'woven vs non woven swabs',
                                     'what is 8 ply gauze', 'what are gauze swabs'),
    '/shop/wound-care/sterile-gauze-swabs': ('gauze swabs', 'sterile gauze', 'sterile gauze swabs'),
    '/shop/wound-care/hydrocolloid-foam-dressings': ('hydrocolloid dressing', 'foam dressing'),
    SYRINGES + '/pen-needles': ('insulin pen needles', 'pen needles'),
    INSULIN_SYRINGES: ('insulin syringe', 'insulin syringes'),
    '/index': ('gp supplies',),
}
ROUTES = {phrase: path for path, phrases in PHRASES.items() for phrase in phrases}

# These terms previously matched unrelated listings such as aprons, gowns
# and ear specula. A search synonym does not establish a product specification.
UNSUPPORTED = {
    'ear syringe', 'oral syringe', 'dental syringe', 'syringe pump', 'plastic syringe',
    'large syringe', 'sharps kit', 'glove size chart', 'free sharps containers australia',
}


def _syringe_route(capacity, insulin):
    """Use proposed barrel sizes, without inferring a fitting from capacity."""
    if insulin:
        product = PRODUCTS.get(INSULIN_SYRINGES, {})
        barrel = dict(product.get('extra', ())).get('Barrel', '')
        sizes = re.findall(r'(\d+(?:\.\d+)?)\s*ml\b', barrel.casefold())
        return INSULIN_SYRINGES if Decimal(capacity) in map(Decimal, sizes) else None
    matches = []
    for slug in ('luer-lock-syringes', 'luer-slip-syringes'):
        path = SYRINGES + '/' + slug
        product = PRODUCTS.get(path)
        if product and slug in SOURCING and any(
                size.casefold() == capacity + 'ml' for size, _ in product['variants']):
            matches.append(path)
    if not matches:
        return None
    return matches[0] if len(matches) == 1 else SYRINGES


def resolve(term, pages, home, fit, mine):
    """Return (indexable HTML path, fit, hold reason) before ordinary queue gates.

    pages comes from internal_links.load(). Search Console paths have no .html
    suffix. Leave the measured row untouched, even when its page has retired.
    """
    query = ' '.join(term.casefold().replace('-', ' ').split())
    target = ROUTES.get(query)
    city = re.fullmatch(r'(?:sharps(?: container)?|needle) disposal '
                        r'(adelaide|brisbane|canberra|darwin|geelong|hobart|melbourne|'
                        r'newcastle|perth|sydney)', query)
    capacity = re.fullmatch(r'(\d+(?:\.\d+)?|\.\d+)\s*ml (insulin )?syringes?', query)
    if 'bacteriostatic' in query.split():
        return None, 0.0, 'Removed from the catalogue. Do not brief a replacement page.'
    if query in UNSUPPORTED or ('nitrile' in query.split() and not target):
        return None, 0.0, 'No verified catalogue match for this equipment, variant or request.'
    if capacity:
        target = _syringe_route(capacity[1], capacity[2])
        if not target:
            return None, 0.0, 'This barrel capacity is outside the proposed range.'
    if city:
        target = '/directory/sharps-disposal-' + city[1]
    if target:
        home = target + '.html'
        if home not in pages:
            return None, 0.0, 'Check the missing or excluded destination ' + target
        fit = 1.0

    observed = mine['path'] if mine else None
    if observed and (observed.rstrip('/') or '/index') + '.html' not in pages:
        return home, fit, 'Check the missing or excluded Search Console page ' + observed
    if observed and target and (observed.rstrip('/') or '/index') != target:
        return home, fit, 'Review the overlap between %s and %s before briefing.' % (observed, target)

    path = observed or (home[:-5] if home and home.endswith('.html') else home)
    if path and path.startswith('/shop/') and path.count('/') == 3:
        product = PRODUCTS.get(path)
        if not product or product['slug'] not in SOURCING:
            return home, fit, 'This product is outside the range being sourced.'
    return home, fit, ''
