# Search data for the shop.
#
# Two things live here. The head tags and structured data that every category
# and product page emits, and the written copy that gives each page something
# worth ranking. Thin pages do not rank, and fifty-seven near-identical product
# pages are worse than none, so every page gets body copy and questions that are
# its own.
#
# The Target 10 from the sourcing shortlist, plus the starred items on tab 2,
# are written by hand because they are the launch range. The rest are composed
# from their own spec, variants and packs, which are different for every product,
# so no two pages come out the same.

import re

ORIGIN = 'https://goodpracticesupply.com.au'
BRAND = 'Good Practice Supply'

# Two switches, deliberately independent of each other.
#
# PURCHASABLE is whether anyone can complete an order. It is off: no factory has
# quoted, so every price in catalogue.py is invented. While it is off the buy
# button reads "Coming soon", nothing is added to a cart, and the Product
# structured data carries no offers block. A price in structured data is a
# machine-readable offer to sell at that price, and an offer you cannot honour
# is not a thing to publish.
PURCHASABLE = False

# Indexing is per section, because the content and the catalogue are ready at
# different times. The guides, the tools and the fixed pages are finished
# writing and are the pages that earn authority, so they index.
INDEX_CONTENT = True

# The shop splits in two, because the two halves have different problems.
#
# The eight category pages carry 380 to 616 words of copy written by hand, and
# their URLs survive any change to the catalogue: /shop/syringes-needles will
# still be the syringes page when the real syringes arrive. Indexing them now
# starts the clock on a new domain, and an aged, crawled URL is worth more on
# the day products land than a fresh one.
INDEX_SHOP_CATEGORIES = True

# The fifty-seven product pages were held back on the reasoning that their slugs
# will not survive a real catalogue and their prices are invented, so indexing
# them teaches Google to crawl URLs that are going to die.
#
# Opened anyway, and the argument for it is better than the argument against.
# Search Console settled it: this domain was crawled once, on 22 September, and
# had not been crawled again six weeks later, because it has zero referring
# domains. On a site that gets looked at that rarely, the cost of waiting is not
# a few days, it is the whole quarter. An aged, crawled URL on the day products
# land is worth more than a perfect URL nobody has fetched. A price is a number
# in a paragraph and businesses change those. A slug that changes costs one
# redirect.
INDEX_SHOP_PRODUCTS = True

# Between "cannot be bought" and "can be bought" there is a third state, and
# collapsing it into either one tells a lie.
#
# PREORDER means the page shows the product, shows the price it is expected to
# be, and takes an email address against that specific item. It does not take
# money and does not promise a date, because neither would be true. The button
# is real, it does something, and what it does is what it says.
#
# Deliberately not folded into PURCHASABLE. A pre-order button on a page with no
# checkout is honest. An add-to-cart button on the same page is not.
PREORDER = True

# Whether a price is printed anywhere on the site.
#
# Off since 8 December 2026. Every price in catalogue.py was invented before a
# factory had quoted, and by this date the quotes had shown how far out some of
# them were: one line was listed at about what it would cost us to land. A
# figure like that printed under "what we expect it to be" is not an indicative
# price, it is a wrong one, so no price is shown until each product has a real
# one. The same switch takes out the sentences that say a price is on the page,
# through UNPRICED below, so turning it back on restores the copy as well as the
# numbers. The invented batch and expiry on product pages went on the same day
# and are tied to PURCHASABLE, because those are only ever true of real stock.
SHOW_PRICES = False

# Google Analytics 4. Empty means no tag is written to any page. Switched on
# 9 December 2026 with the Measurement ID of the "Good Practice Supply" property
# the owner created that day (property 568485613, web stream for this domain).
# The privacy policy at /privacy already covers analytics and cookies. The tag
# and the events are written by gen/analytics.py, called from footer.py so it
# reaches every page without a new step in the build, and the tag only loads on
# the real domain, so the checks do not count as visits.
GA_ID = 'G-FLMMYRVDJK'


# The six legal documents, and whether they are live.
#
# Off, and it stays off until the documents are settled. They arrived from the
# lawyer on 27 October 2026 as drafts, every one of them carries highlighted
# sections that are open questions about how the business actually operates, and
# the covering email is explicit that they are to be finalised before they go
# live. Source text sits in legal/ and is never copied into docs/ while this is
# False.
#
# Publishing a draft privacy policy is not a small thing. It is a binding
# representation about how data is handled, and the highlights exist precisely
# because parts of it do not yet match practice. Same for refunds and shipping,
# which are representations about how orders are handled on a site that cannot
# yet take one.
LEGAL_LIVE = False

# slug, title, and what the page is, in the order they belong in the footer.
# Named here rather than in the generator so the footer and the pages cannot
# disagree about what exists.
LEGAL_PAGES = [
    ('terms', 'Terms and conditions of supply',
     'The terms on which goods are sold.'),
    ('terms-of-use', 'Website terms of use',
     'The terms on which this website may be used.'),
    ('privacy', 'Privacy policy',
     'What personal information is collected, why, and what happens to it.'),
    ('refunds', 'Refunds and returns',
     'When an order can be returned and how a refund is handled.'),
    ('shipping', 'Shipping policy',
     'How orders are packed, dispatched and delivered.'),
    ('payment', 'Payment information',
     'How payment is taken and what happens to card details.'),
]


# How fulfilment is described, in one place, because it was asserted in five
# files and on most of the fifty-seven product descriptions.
#
# "Dispatched from Sydney" is a claim that orders are being picked and sent, and
# none are. A warehouse that did not exist is a mistake already made once on this
# site and caught late by a person reading. While there is no checkout the
# descriptions say nothing about dispatch, and the pages that need to explain the
# arrangement describe it rather than asserting it is running.
FULFILMENT = ' Dispatched from Sydney.' if PURCHASABLE else ''
FULFILMENT_LINE = ('Orders are picked and dispatched from Sydney, and delivery is '
                   'free over $99 Australia wide.' if PURCHASABLE else
                   'Picking and dispatch is from Sydney, and delivery is free over '
                   '$99 Australia wide.')


def indexable(path):
    """Whether a path should carry an index directive.

    /shop and /shop/<category> follow INDEX_SHOP_CATEGORIES.
    /shop/<category>/<product> follows INDEX_SHOP_PRODUCTS.
    """
    if path == '/shop' or path == '/shop/':
        return INDEX_SHOP_CATEGORIES
    if path.startswith('/shop/'):
        rest = path[len('/shop/'):].strip('/')
        depth = len([seg for seg in rest.split('/') if seg])
        return INDEX_SHOP_CATEGORIES if depth <= 1 else INDEX_SHOP_PRODUCTS
    return INDEX_CONTENT


def robots(path):
    return ('index, follow, max-image-preview:large, max-snippet:-1'
            if indexable(path) else 'noindex, nofollow')


def robots_meta(path):
    return '<meta name="robots" content="%s">' % robots(path)


# headmeta.py fences the block it injects into the hand-written pages. Anything
# that slices a shell out of about.html has to strip it, or every generated page
# inherits About's canonical and About's structured data.
HEADMETA_OPEN, HEADMETA_CLOSE = '<!-- gen:headmeta -->', '<!-- /gen:headmeta -->'
_FENCE = re.compile(re.escape(HEADMETA_OPEN) + r'.*?' + re.escape(HEADMETA_CLOSE) + r'\n?', re.S)


def strip_headmeta(html):
    return _FENCE.sub('', html)


def set_robots(head, path):
    """Swap whatever robots meta a shell carries for the right one.

    The shell is sliced out of docs/about.html, which is itself a page with its
    own robots tag, so matching on one exact value breaks the moment that page
    changes. Match the tag, not its contents.
    """
    out, n = re.subn(r'<meta name="robots" content="[^"]*">', robots_meta(path), head, count=1)
    assert n == 1, 'no robots meta in shell for ' + path
    return out


def esc(t):
    return (str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            .replace('"', '&quot;'))


def clamp(text, n=158):
    """Meta descriptions are cut at about 160 characters, so cut on a word."""
    text = ' '.join(str(text).split())
    if len(text) <= n:
        return text
    cut = text[:n]
    return cut[:cut.rfind(' ')].rstrip(' ,.;:') + '.'


# --------------------------------------------------------------- head tags
def head_tags(*, path, title, description, image=None, kind='website'):
    """Canonical, description, Open Graph and Twitter, as one block."""
    url = ORIGIN + path
    image = image or DEFAULT_OG
    o = []
    a = o.append
    a('<meta name="description" content="%s">' % esc(description))
    a('<link rel="canonical" href="%s">' % esc(url))
    a('<meta property="og:type" content="%s">' % kind)
    a('<meta property="og:site_name" content="%s">' % esc(BRAND))
    a('<meta property="og:locale" content="en_AU">')
    a('<meta property="og:title" content="%s">' % esc(title))
    a('<meta property="og:description" content="%s">' % esc(description))
    a('<meta property="og:url" content="%s">' % esc(url))
    if image:
        a('<meta property="og:image" content="%s">' % esc(image))
        a('<meta name="twitter:card" content="summary_large_image">')
        a('<meta name="twitter:image" content="%s">' % esc(image))
    else:
        a('<meta name="twitter:card" content="summary">')
    a('<meta name="twitter:title" content="%s">' % esc(title))
    a('<meta name="twitter:description" content="%s">' % esc(description))
    return '\n'.join(o)


def jsonld(obj):
    import json
    return ('<script type="application/ld+json">%s</script>'
            % json.dumps(obj, ensure_ascii=False, separators=(',', ':')))


def breadcrumbs(items):
    """items: [(name, path or None)] in order, root first."""
    return {
        '@context': 'https://schema.org',
        '@type': 'BreadcrumbList',
        'itemListElement': [
            dict(**{'@type': 'ListItem', 'position': i + 1, 'name': name},
                 **({'item': ORIGIN + path} if path else {}))
            for i, (name, path) in enumerate(items)
        ],
    }


def faq_schema(pairs):
    return {
        '@context': 'https://schema.org',
        '@type': 'FAQPage',
        'mainEntity': [{
            '@type': 'Question',
            'name': q,
            'acceptedAnswer': {'@type': 'Answer', 'text': a},
        } for q, a in pairs],
    }


def product_schema(*, path, name, description, image, sku, price_cents, category, in_stock=True):
    d = {
        '@context': 'https://schema.org',
        '@type': 'Product',
        'name': name,
        'description': description,
        'image': image,
        'sku': sku,
        'category': category,
        'brand': {'@type': 'Brand', 'name': BRAND},
    }
    if not PURCHASABLE:
        # No Product markup at all while nothing can be bought.
        #
        # An offers block would be a price we are not yet in a position to
        # honour. A price printed in a paragraph is a figure a reader can see is
        # indicative. The same price in structured data is a machine-readable
        # offer to sell at it, read by Google and quoted in results with none of
        # the surrounding sentence. PREORDER does not change this.
        #
        # A Product with no offers, review or rating is what the site emitted
        # until December 2026. Google reads that as a broken product snippet and
        # reports it as a critical issue on every product page, and the only
        # ways to clear it are a price or a rating, neither of which exists. So
        # the page describes itself as what it is for now: a page about one
        # item. The Product block, with its offer, comes back by itself the day
        # PURCHASABLE is switched on.
        return {
            '@context': 'https://schema.org',
            '@type': 'ItemPage',
            'url': ORIGIN + path,
            'name': name,
            'description': description,
            'primaryImageOfPage': image,
            'isPartOf': {'@id': ORIGIN + '/#website'},
            'inLanguage': 'en-AU',
            'about': {'@type': 'Thing', 'name': name},
        }
    d['offers'] = {
            '@type': 'Offer',
            'url': ORIGIN + path,
            'priceCurrency': 'AUD',
            'price': '%.2f' % (price_cents / 100.0),
            'availability': 'https://schema.org/%s' % ('InStock' if in_stock else 'OutOfStock'),
            'itemCondition': 'https://schema.org/NewCondition',
            'seller': {'@type': 'Organization', 'name': BRAND},
            'shippingDetails': {
                '@type': 'OfferShippingDetails',
                'shippingDestination': {'@type': 'DefinedRegion', 'addressCountry': 'AU'},
            },
    }
    return d


# ------------------------------------------------------- site-wide entities
LOGO = ORIGIN + '/icon-512.png'

# Shared links used to render as a grey box on eighteen pages: the ten guides,
# the tools and the hand-written pages all called head_tags without an image.
# A photograph of the range is a better default than nothing, and a page with
# something more specific to say still passes its own.
DEFAULT_OG = ('https://d8j0ntlcm91z4.cloudfront.net/user_302vtY04kC9nbtUjJJAhLoDVMFw/'
              'hf_20260912_014655_c87ec5d7-96f6-4729-b6ef-fc062184ab3f.png')


def organization():
    """The brand entity. One per site, on the homepage.

    No contactPoint and no sameAs: there is no mailbox answering yet and no
    social profile to point at. An entity that claims a contact channel nobody
    reads is worse than one that claims none.
    """
    return {
        '@context': 'https://schema.org',
        '@type': 'Organization',
        '@id': ORIGIN + '/#organization',
        'name': BRAND,
        'url': ORIGIN,
        'logo': LOGO,
        'description': ('Australian supplier of medical consumables to clinics and '
                        'to people managing treatment at home. Consumables only.'),
        'areaServed': {'@type': 'Country', 'name': 'Australia'},
    }


def website():
    """WebSite, with the search the header actually runs.

    The SearchAction target is a real URL: search.js reads ?q= on load and opens
    the overlay with it. Declaring a search endpoint that does not exist is the
    usual way this markup goes wrong.
    """
    return {
        '@context': 'https://schema.org',
        '@type': 'WebSite',
        '@id': ORIGIN + '/#website',
        'url': ORIGIN,
        'name': BRAND,
        'publisher': {'@id': ORIGIN + '/#organization'},
        'inLanguage': 'en-AU',
        'potentialAction': {
            '@type': 'SearchAction',
            'target': {'@type': 'EntryPoint',
                       'urlTemplate': ORIGIN + '/?q={search_term_string}'},
            'query-input': 'required name=search_term_string',
        },
    }


def web_page(*, path, kind, name, description, image=None):
    """AboutPage, ContactPage, CollectionPage or plain WebPage."""
    d = {
        '@context': 'https://schema.org',
        '@type': kind,
        'url': ORIGIN + path,
        'name': name,
        'description': description,
        'isPartOf': {'@id': ORIGIN + '/#website'},
        'inLanguage': 'en-AU',
    }
    if image:
        d['primaryImageOfPage'] = image
    return d


def article(*, path, headline, description, image=None):
    d = {
        '@context': 'https://schema.org',
        '@type': 'Article',
        'url': ORIGIN + path,
        'headline': headline,
        'description': description,
        'inLanguage': 'en-AU',
        'isPartOf': {'@id': ORIGIN + '/#website'},
        'publisher': {'@id': ORIGIN + '/#organization'},
        'author': {'@id': ORIGIN + '/#organization'},
    }
    if image:
        d['image'] = image
    return d


def web_application(*, path, name, description, image=None):
    """The Gauge Finder and the calculator. They run in the browser and are free.

    No aggregateRating: there are no ratings, and inventing them is the single
    most common way this markup earns a manual action.
    """
    d = {
        '@context': 'https://schema.org',
        '@type': 'WebApplication',
        'url': ORIGIN + path,
        'name': name,
        'description': description,
        'applicationCategory': 'HealthApplication',
        'operatingSystem': 'Any',
        'browserRequirements': 'Requires JavaScript',
        'inLanguage': 'en-AU',
        'publisher': {'@id': ORIGIN + '/#organization'},
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'AUD'},
    }
    if image:
        d['image'] = image
    return d


def item_list(products, cat_slug):
    return {
        '@context': 'https://schema.org',
        '@type': 'ItemList',
        'itemListElement': [{
            '@type': 'ListItem',
            'position': i + 1,
            'name': p['name'],
            'url': '%s/shop/%s/%s' % (ORIGIN, cat_slug, p['slug']),
        } for i, p in enumerate(products)],
    }


# ------------------------------------------------- hand written, launch range
# slug -> title, desc, body sections, questions.
# body: list of (heading, [paragraph, ...])
# faq:  list of (question, answer)
# What the copy says while no price is shown.
#
# The site was written around one promise, that every price is on the page with
# no account. With SHOW_PRICES off that sentence is false wherever it stands in
# the present tense, and it stands in about seventy places. They are reworded
# here, in one table, rather than edited in place: the originals stay in the
# source as the copy for the day prices are real, and this is the whole list of
# what changed, so it can be read and judged in one sitting.
#
# Order matters. A longer phrase goes before a shorter one it contains.
NOT_YET = '. Not available to order. Register interest.'
UNPRICED = [
    # meta descriptions, product and category
    ('. Packs and cartons priced on the page, no account needed.', NOT_YET),
    (', priced on the page, no account needed.', NOT_YET),
    ('. Priced on the page, no account needed.', NOT_YET),
    (', priced on the page.', NOT_YET),
    ('. Priced on the page.', NOT_YET),
    # product and category questions
    ('No. Carton pricing is on the page like everything else. A Clinic Portal '
     'account adds trade rates on top of it, but it is not a gate.',
     'No. Carton pricing will be on the page like everything else once ordering '
     'opens. A Clinic Portal account will add trade rates on top of it, but it '
     'is not a gate.'),
    ('Yes, and the carton price is on the page. No account needed to see it.',
     'Yes, and the carton price will be on the page once ordering opens. No '
     'account will be needed to see it.'),
    # the six /for/ pages
    ('Three things, about the price of a coffee a week, listed at a price you '
     'can see without an account.',
     'Three things, all of them ordinary consumables.'),
    ('are consumables and listed here at a price you can see without an account '
     'or a script.',
     'are consumables, and none of them needs a script.'),
    ('Order what you need in whatever quantity you need, see the price before '
     'you buy, and set it to arrive before you run out.',
     'When ordering opens you will be able to order in whatever quantity you '
     'need, see the price before you buy, and set it to arrive before you run '
     'out.'),
    ('No. No account, no minimum order, and the price is on the page before you '
     'commit to anything.',
     'No. There will be no account to open and no minimum order, and the price '
     'will be on the page before you commit to anything.'),
    ('Yes. No minimum order and no account. Buy a single box or a pallet, the '
     'price per unit is on the page either way.',
     'Yes. There will be no minimum order and no account to open. A single box '
     'or a pallet, the price per unit will be on the page either way.'),
    ('This is the list per room, priced, with no account needed to see it.',
     'This is the list per room, with no account needed to see it.'),
    ('Yes. Prices are visible to everyone and there is no minimum order.',
     'Yes. Prices will be visible to everyone and there will be no minimum '
     'order.'),
    # category intros
    ('Buy a single box or a carton, and the price per unit is on the page '
     'either way, which is not true of most of the people we are competing '
     'with.',
     'A single box or a carton, the price per unit will be on the page either '
     'way once ordering opens.'),
    # tools
    ('All of it consumables, all priced on the page without an account.',
     'All of it consumables. Prices go on the page, with no account needed, '
     'once ordering opens.'),
    ('The gauges in our range, with the price on the page and no account '
     'needed to see it.',
     'The gauges in our range. Prices go on the page, with no account needed, '
     'once ordering opens.'),
    # page descriptions and the header search
    ('Syringes, needles, gloves, dressings and diagnostics, with every price '
     'on the page and no account needed. Sydney based, Australia wide.',
     'Syringes, needles, dressings and diagnostics for clinics and for home. '
     'Not open for orders yet. Every price will be on the page, no account '
     'needed.'),
    ('Why we put every price on the page when nobody else in Australian '
     'medical consumables does,',
     'Why we will put every price on the page when nobody else in Australian '
     'medical consumables does,'),
    ('Who we are and why the prices are on the page',
     'Who we are and why prices will be on the page'),
    ('Every category and every price, no account needed',
     'Every category and product, no account needed'),
    # cards that point at the clinic fit-out list
    ('The consumables list, room by room, priced.',
     'The consumables list, room by room.'),
    ('The consumables list, per room, priced.',
     'The consumables list, per room.'),
]


def unprice(obj):
    """Apply UNPRICED to every string inside obj, when no price is shown.

    Takes a string, or any nesting of lists, tuples and dicts of them, and
    returns the same shape. With SHOW_PRICES on it returns obj untouched, so
    callers do not have to test the switch themselves.
    """
    if SHOW_PRICES:
        return obj
    if isinstance(obj, str):
        for old, new in UNPRICED:
            if old in obj:
                obj = obj.replace(old, new)
        return obj
    if isinstance(obj, tuple):
        return tuple(unprice(x) for x in obj)
    if isinstance(obj, list):
        return [unprice(x) for x in obj]
    if isinstance(obj, dict):
        return {k: unprice(v) for k, v in obj.items()}
    return obj


PRODUCT_SEO = {

'u-100-insulin-syringes': dict(
 title='U-100 insulin syringes, 27G to 31G',
 desc='Compare U-100 insulin syringes with fixed needles in 27G, 29G, 30G and 31G. See proposed lengths, barrel sizes and packs of 100, 200 or 500.',
 body=[
  ('How to read the syringe size', [
   'A label such as 30G × 8mm gives two measurements. The first is the needle gauge and the second is the needle length. Our proposed 27G and 29G options both have a 13mm needle. The 30G option has an 8mm needle and the 31G option has a 6mm needle.',
   'Barrel capacity is a separate measurement. We are looking at 0.5mL and 1mL barrels with a U-100 scale. We have yet to confirm which barrel sizes will be paired with each needle.',
  ]),
  ('Fixed needles and pen needles', [
   'These syringes have a needle attached to the barrel. [Pen needles](/shop/syringes-needles/pen-needles) are listed separately, as are [luer-lock syringes](/shop/syringes-needles/luer-lock-syringes) with a screw fitting.',
   'If you are comparing a box you already have, look for the barrel capacity as well as the gauge and length. Ask your pharmacist or clinician about suitability.',
  ]),
 ],
 faq=[
  ('Do I need a prescription to buy insulin syringes in Australia?',
   'No. Syringes and needles are consumables and you can buy them here without an account or a script. The medicine you are injecting is a different matter and comes from your pharmacy.'),
  ('Which U-100 syringe packs are planned?',
   'We are sourcing boxes of 100 or 200 syringes and a carton of 500. Final pack counts may change.'),
  ('Can I request a particular needle size?',
   'Yes. Select a gauge and length, then a pack size. Registering interest records both choices. It does not reserve stock or place an order.'),
 ],
),

'alcohol-swabs': dict(
 title='Alcohol swabs, 70% isopropyl, box of 200',
 desc='Compare the proposed 70% isopropyl alcohol swabs in individual foil sachets. See the pad dimensions, box of 200 and carton of 20 boxes.',
 body=[
  ('What to look for on a box of alcohol prep pads', [
   'The proposed label gives the alcohol type, concentration and pad size. We are sourcing 70% isopropyl alcohol swabs, with a 65 × 30mm two ply pad in an individual foil sachet. The measurements refer to the pad inside the wrapper.',
   'If you are comparing these with a larger wipe, check the product description as well as the pack count. [Clinical surface wipes](/shop/clinic-disposal/surface-wipes-clinical) have their own listing.',
  ]),
  ('How many swabs are in a carton?', [
   'The proposed carton holds 20 boxes of 200 swabs. That works out to 4,000 individually wrapped pads. The single box and carton use the same pad specification.',
   'You can register interest in either pack size. The selection helps us compare demand for a single box with demand for full cartons.',
  ]),
 ],
 faq=[
  ('Are alcohol swabs and prep pads the same listing?',
   'Yes. On this page both names refer to the individually wrapped isopropyl alcohol pads.'),
  ('Does a box of 200 contain 200 sachets?',
   'Yes. Each proposed sachet contains one swab. We will confirm the final count with the supplier.'),
 ],
),

'hydrocolloid-foam-dressings': dict(
 title='Hydrocolloid and foam dressings, 10 x 10cm',
 desc='Compare planned 10 x 10cm hydrocolloid and foam dressings and a foam option with an adhesive border. See boxes of 5 or 10 and cartons of 50.',
 body=[
  ('Compare the three dressing labels', [
   'Two of the proposed dressings share a size. One is a 10 x 10cm hydrocolloid dressing and the other is a 10 x 10cm foam dressing. The material name distinguishes them when the dimensions on the box are the same.',
   'The third option is a foam dressing with an adhesive border. Its dimensions are still to be confirmed. If you are matching a dressing on a care plan, look for the material, dimensions and border description together.',
  ]),
  ('Pack counts and packaging', [
   'We are looking at individual pouches in boxes of 5 or 10, and cartons of 50 dressings. Each pack count refers to a single dressing type. The final combinations will depend on supply.',
   'You can also compare [island dressings](/shop/wound-care/island-dressings) and [non-adherent dressings](/shop/wound-care/non-adherent-dressings). Ask the clinician managing the wound which dressing and size are suitable.',
  ]),
 ],
 faq=[
  ('Which foam option has an adhesive border?',
   'The option labelled Foam adhesive border is the one we are sourcing with a border. Its size is still to be confirmed.'),
  ('Can I register interest in just the hydrocolloid dressing?',
   'Yes. Select Hydrocolloid, 10 x 10cm and choose the pack count. Your request will record that specific combination.'),
 ],
),

'hypodermic-needles': dict(
 title='Hypodermic needles, 23G, 25G and 27G',
 desc='Compare four proposed hypodermic needle sizes, from 23G to 27G. See the length in inches for each option and pack counts of 100 or 500.',
 body=[
  ('How the four sizes compare', [
   'The two 23G options share a gauge and differ in length. One is 1 inch and the other is 1.5 inches. At 25G we are looking at a 1 inch needle, and at 27G a half inch needle.',
   'The gauge and length are separate parts of the size. When checking a label against an existing box, compare both numbers and the unit of length. Your clinician can advise on the right size for you.',
  ]),
  ('Separate needles and fixed needles', [
   'This listing is for needles on their own. The [U-100 insulin syringes](/shop/syringes-needles/u-100-insulin-syringes) listing covers syringes with the needle already attached. [Drawing-up needles](/shop/syringes-needles/drawing-up-needles) are listed separately by tip type.',
  ]),
 ],
 faq=[
  ('Can I buy needles without a prescription in Australia?',
   'Yes. Needles are consumables and there is no script and no account required to buy them here.'),
  ('Which lengths are listed for 23G?',
   'We are sourcing a 1 inch option and a 1.5 inch option.'),
  ('How many needles are in a box?',
   'The proposed boxes contain 100 or 500 separate needles. The box count does not include syringes.'),
 ],
),

'drawing-up-needles': dict(
 title='Drawing-up needles, 18G blunt and 21G sharp',
 desc='Compare proposed 18G blunt fill and 21G sharp fill drawing-up needles. Check tip type, gauge and boxes of 100 or 500.',
 body=[
  ('Blunt fill and sharp fill options', [
   'The two options on this page differ in both gauge and tip type. The 18G option is labelled blunt fill. The 21G option is labelled sharp fill. Each is listed as a drawing-up needle only.',
   'If you have a product code from an existing box, check the full description alongside it. Gauge alone does not describe the tip. The [needle gauge chart](/learn/needle-gauge-chart) gives the outside diameter for each gauge.',
  ]),
  ('Comparing the packs', [
   'The planned smaller box contains 100 needles. The larger count is 500. Both counts refer to individual needles. [Luer-lock syringes](/shop/syringes-needles/luer-lock-syringes) and [vial access devices](/shop/syringes-needles/vial-access-devices) have separate pack options.',
  ]),
 ],
 faq=[
  ('Is the 18G option sharp?',
   'The 18G option in this listing is blunt fill. The sharp fill option is 21G.'),
  ('Does a box include both tip types?',
   'Each selection records a single tip type and pack size. We are sourcing separate boxes for the two options.'),
 ],
),

'luer-lock-syringes': dict(
 title='Luer-lock syringes, 1mL, 3mL and 5mL',
 desc='Compare planned luer-lock syringes in 1mL, 3mL and 5mL. Check the threaded fitting, three part construction and boxes of 100 or 200.',
 body=[
  ('Reading the barrel label', [
   'The amount in millilitres is the barrel capacity. For this listing we are sourcing three capacities with the same style of threaded fitting. The number on the box gives the count of syringes in that pack.',
   'The [luer-slip range](/shop/syringes-needles/luer-slip-syringes) has an unthreaded fitting. If you are matching a syringe you already have, look for the fitting name as well as the capacity.',
  ]),
 ],
 faq=[
  ('Does the proposed luer-lock range include 10mL?',
   'The three proposed sizes here are 1mL, 3mL and 5mL. The 10mL option is on the luer-slip page.'),
  ('What pack sizes are listed?',
   'You can register interest in a box of 100 or 200 syringes. Final pack counts may change.'),
 ],
),

'sharps-container-bench': dict(
 title='Bench sharps containers, 0.5L, 1.4L and 2L',
 desc='Compare proposed 0.5L, 1.4L and 2L bench sharps containers, individually or in cartons of 12. Find local sharps disposal options by postcode.',
 body=[
  ('Compare bench and wall mounted sharps containers', [
   'The smallest proposed bench container holds 0.5L, also written as 500mL. The other two capacities are 1.4L and 2L. These figures describe capacity. We are still waiting on the outside dimensions for each size.',
   'The [wall mounted sharps containers](/shop/clinic-disposal/sharps-container-wall-mount) have a bracket in the proposed specification. That range starts at 5L and includes 10L and 20L options.',
  ]),
  ('Where to check disposal arrangements', [
   'For household sharps, look up your postcode in the [sharps disposal directory](/directory). Check with the collection point about the size and type of container it accepts before travelling.',
   'For a practice, the [clinical waste collectors directory](/directory/clinical-waste-collectors) lists services separately from household disposal options.',
  ]),
 ],
 faq=[
  ('Can I register interest in one sharps container?',
   'Yes. Choose the capacity and select Each. A carton of 12 is the other planned pack size.'),
  ('Does the capacity tell me how many needles will fit?',
   'No. The litre figure describes volume. We do not list a needle count for any of the three proposed sizes.'),
 ],
),

'vial-access-devices': dict(
 title='Vial access devices, 13mm and 20mm',
 desc='Compare proposed 13mm and 20mm vial adapters with a vented filter and a luer-lock port. View the planned boxes of 50 or 100.',
 body=[
  ('Vial neck size and port type', [
   'The size in millimetres refers to the vial neck. The 13mm and 20mm labels describe two separate adapter options. The proposed port type is the same for both sizes.',
   'The fitting is listed as luer-lock. You can compare the barrel capacities on the separate [luer-lock syringe page](/shop/syringes-needles/luer-lock-syringes). Compatibility with specific equipment is still to be confirmed.',
  ]),
 ],
 faq=[
  ('Does the size refer to vial volume?',
   'No. The size here describes the vial neck in millimetres.'),
  ('Is the adapter included with a syringe?',
   'This listing is for boxes of adapters. Syringes have their own listing and pack counts.'),
 ],
),

# --- starred priority items from tab 2 -------------------------------------
'nitrile-examination-gloves': dict(
 title='Nitrile examination gloves, powder free',
 desc='Compare proposed powder free nitrile examination gloves in small to extra large. See the textured fingertip design and box and carton counts.',
 body=[
  ('Compare the proposed sizes', [
   'This listing has four size labels, from small through extra large. The proposed nitrile gloves have textured fingertips and a powder free finish. Hand measurements for each size are still to be confirmed.',
   'The [latex examination gloves](/shop/gloves-ppe/latex-examination-gloves) have their own size list. The proposed latex range stops at large. Size labels alone do not confirm an exact fit across different products.',
  ]),
 ],
 faq=[
  ('Do I need an account to buy gloves by the carton?',
   'No. Carton pricing is on the page like everything else. A Clinic Portal account adds trade rates on top of it, but it is not a gate.'),
  ('Does the box count refer to pairs?',
   'The proposed box contains 100 individual gloves. A carton would contain 10 boxes.'),
  ('Is extra large included in this range?',
   'Extra large is one of the four nitrile sizes under consideration. You can register interest in this size and your preferred pack.'),
 ],
),

'latex-examination-gloves': dict(
 title='Latex examination gloves, small to large',
 desc='Compare proposed powder free natural rubber latex examination gloves in small, medium and large. View the box of 100 and carton of 10 boxes.',
 body=[
  ('Material and finish', [
   'The proposed material is natural rubber latex. Powder free describes the finish of the glove. The [nitrile examination gloves](/shop/gloves-ppe/nitrile-examination-gloves) have a separate listing with a different material and size range.',
   'If you are comparing a box already on the shelf, check the material, size and count on its label. Final hand measurements for each of the three proposed latex sizes are still to be confirmed.',
  ]),
 ],
 faq=[
  ('Is extra large included?',
   'The planned latex sizes are small, medium and large. Extra large is listed in the nitrile range only.'),
  ('How many gloves are in a carton?',
   'The proposed carton contains 10 boxes of 100 individual gloves. A single box is the other pack option.'),
 ],
),

'surgical-masks-level-2': dict(
 title='Surgical masks, three ply with ear loops, box of 50',
 desc='Three ply surgical masks with ear loops, box of 50, being sourced as a Level 2 mask under AS 4381:2015. The specification is not final until supply is confirmed.',
 body=[
  ('What the levels mean', [
   'Mask levels describe fluid resistance and filtration, not fit. In the figures Queensland Health gives from the Australian standard, AS 4381:2015, a Level 2 mask resists synthetic blood at 120 mmHg, between Level 1 at 80 and Level 3 at 160. The guide to surgical mask levels has the rest. This mask is being sourced as a Level 2, and the specification is not final until supply is confirmed.',
  ]),
  ('A mask is not a respirator', [
   'A surgical mask is a barrier against droplets and splash. It does not seal to the face, so it does not do the job of a P2 or N95 respirator.',
  ]),
 ],
 faq=[
  ('What is the difference between Level 1, 2 and 3 masks?',
   'Mostly fluid resistance: 80, 120 and 160 mmHg for Levels 1, 2 and 3 in the figures Queensland Health gives from AS 4381:2015. Level 1 also has a lower filtration figure.'),
  ('Is a surgical mask the same as a P2 or N95?',
   'No. A surgical mask is a splash and droplet barrier that does not seal to the face. A P2 or N95 is a respirator, which Queensland Health describes as designed to form a very close seal around the nose and mouth. They are not interchangeable.'),
 ],
),

'cotton-wool-balls': dict(
 title='Cotton wool balls, bags of 500 or 1,000',
 desc='Compare medium and large cotton wool balls, tipped applicators and planned bulk pack counts. See bags of 500 or 1,000 and cartons of 5,000.',
 body=[
  ('Product size and pack count', [
   'The size labels medium and large describe the cotton wool balls. The number on the bag counts individual pieces. Two proposed bag sizes are listed alongside the larger carton.',
   'Tipped applicators have their own option here. If the product you are comparing is labelled by weight, see the [cotton wool rolls](/shop/hygiene-cleaning/cotton-wool-rolls) listing for 375g and 500g rolls.',
  ]),
 ],
 faq=[
  ('Are the cotton wool balls supplied as a roll?',
   'The proposed bags contain individual cotton wool balls. Rolls are a separate product.'),
  ('Which pack counts can I select?',
   'You can register interest in a bag of 500 or 1,000 or a carton of 5,000. The final combinations are still to be confirmed.'),
 ],
),

'adhesive-plasters': dict(
 title='Adhesive plasters, plastic, fabric and blue',
 desc='Compare assorted plastic and fabric adhesive plasters with a blue option. See proposed boxes of 100 or 250 and cartons of 1,000.',
 body=[
  ('Compare the pack labels', [
   'The plastic and fabric options both list assorted sizes. Each proposed pack contains one type of plaster. The exact number of each size in a box has yet to be confirmed.',
   'The blue option is listed separately. Check the final product details for detection specifications and any requirements that apply to your workplace.',
  ]),
 ],
 faq=[
  ('Is there a box of a single size?',
   'The proposed plastic and fabric boxes each contain an assortment of sizes.'),
  ('What does the pack count refer to?',
   'The number is the total count of individual plasters in the pack. You can select a box of 100 or 250, or a carton of 1,000.'),
 ],
),

'vaginal-speculum-disposable': dict(
 title='Disposable vaginal speculum, small to large',
 desc='Compare proposed single use vaginal speculums in small, medium and large with a light channel. View planned boxes of 25 and cartons of 100.',
 body=[
  ('What the size and light labels describe', [
   'The proposed range has three size labels. Exact blade length and width for each size still need supplier confirmation. The size selection records the label your practice is interested in.',
   'A light channel is part of the proposed design. The listing does not include an integral light or a separate light source. Compatibility with specific lighting equipment has yet to be confirmed.',
  ]),
 ],
 faq=[
  ('Can I select a version with an integral light?',
   'The three options vary by size. Each lists a channel for a light source.'),
  ('What are the planned pack sizes?',
   'The proposed box contains 25 individually wrapped speculums and the proposed carton contains 100.'),
 ],
),

'safety-lancets': dict(
 title='Safety lancets, 21G, 28G and 30G',
 desc='Compare three proposed safety lancet sizes, with depths of 1.5mm, 1.8mm and 2.2mm. See the planned boxes of 100 or 200.',
 body=[
  ('Gauge and depth on a lancet label', [
   'Each option lists two figures. The gauge is marked with a G and the depth is listed in millimetres. A 28G label in this range goes with a depth of 1.8mm. The 30G option lists 1.5mm and the 21G option lists 2.2mm.',
   'If you are comparing a particular lancet with an existing box, look for both figures alongside the mechanism. The proposed design is a retracting lancet for single use.',
  ]),
  ('Other supplies', [
   'Pack counts refer to lancets only. [Test strips](/shop/diagnostics/blood-glucose-test-strips) and [sharps containers](/shop/clinic-disposal/sharps-container-bench) have their own pack sizes. For local disposal information, look up your council in the [sharps directory](/directory).',
  ]),
 ],
 faq=[
  ('Which pack counts are proposed?',
   'The two planned boxes contain 100 or 200 lancets.'),
  ('Is every size in the first range?',
   'Safety lancets are outside the first range. You can register interest in a particular size and pack count to help us decide what to add.'),
 ],
),

'incontinence-pads': dict(
 title='Incontinence pads and pull-up pants',
 desc='Compare proposed shaped pads by absorbency and pull-up pants by size. View the planned pack of 14 and cartons of four or eight packs.',
),

}


# ------------------------------------------------------------- categories
# Category pages rank for the broad term. They need a buying guide, not just a
# grid, because the person searching "insulin syringes australia" has not
# decided which one yet.
CATEGORY_SEO = {

'syringes-needles': dict(
 title='Syringes, pen needles and hypodermic needles',
 desc='Compare planned U-100 insulin syringes, luer-lock and luer-slip barrels, pen needles and hypodermic needles. Check gauges, lengths and packs.',
 guide=[
  ('Which numbers are on the box?', [
   'For a needle, look for a gauge and a length. In 30G × 8mm, the gauge is 30G and the length is 8mm. The [needle gauge chart](/learn/needle-gauge-chart) lists outside diameters from 10G to 34G. The needle sizes in this catalogue cover only part of that range.',
   'A syringe also has a barrel capacity in millilitres. On our [U-100 insulin syringes](/shop/syringes-needles/u-100-insulin-syringes) page we list the proposed barrel capacities separately from needle sizes. Check both when comparing a box you already have.',
  ]),
  ('Fixed needles, separate needles and pen needles', [
   'A fixed needle is already attached to the syringe. For barrels with a separate fitting, compare [luer-lock syringes](/shop/syringes-needles/luer-lock-syringes) and [luer-slip syringes](/shop/syringes-needles/luer-slip-syringes). Needles have separate listings and pack counts.',
   'If the label you are matching says pen needle, go to [pen needles](/shop/syringes-needles/pen-needles). The proposed lengths there are 4mm, 5mm and 8mm. Ask your clinician or pharmacist to confirm suitability and compatibility.',
  ]),
 ],
 faq=[
  ('Can I buy syringes and needles without a prescription in Australia?',
   'Yes. Syringes, needles, swabs and sharps containers are consumables. You can buy them here without an account and without a script.'),
  ('Do I need a prescription for insulin needles in Australia?',
   'No. Syringes and needles are consumables and are sold without one. The medicine '
   'that goes in them is a separate matter and is not something we supply.'),
  ('Which needle sizes are listed for the U-100 syringes?',
   'The four proposed combinations are 27G × 13mm, 29G × 13mm, 30G × 8mm and 31G × 6mm.'),
  ('Where are the blunt fill needles?',
   'The drawing-up needles page lists the proposed 18G blunt fill and 21G sharp fill options.'),
 ],
),

'diluents-swabs': dict(
 title='Alcohol swabs, saline sachets and cotton wool',
 desc='Browse planned 70% isopropyl alcohol swabs, 0.9% saline sachets and cotton wool balls. Compare pad sizes, sachet volumes and pack counts.',
 guide=[
  ('How to compare alcohol swab packs', [
   'The [alcohol swabs](/shop/diluents-swabs/alcohol-swabs) listing describes one pad per foil sachet. The proposed box contains 200 sachets and a carton holds 20 boxes. If you are comparing a carton with loose boxes, check the count per box as well as the number of boxes.',
   'Pad dimensions describe the swab inside the sachet. The proposed pad measures 65 × 30mm. The label also lists 70% isopropyl alcohol. [Clinical surface wipes](/shop/clinic-disposal/surface-wipes-clinical) have a separate listing under Clinic and disposal.',
  ]),
  ('Saline sachets and cotton wool', [
   'The [sodium chloride sachets](/shop/diluents-swabs/sodium-chloride-sachets) listing gives the volume of each sachet in millilitres. The two proposed sizes are 20mL and 30mL. Both are listed at 0.9%.',
   'For cotton wool, the form is part of the product name. Find [cotton wool balls](/shop/diluents-swabs/cotton-wool-balls) here and [cotton wool rolls](/shop/hygiene-cleaning/cotton-wool-rolls) under Hygiene and cleaning.',
  ]),
 ],
 faq=[
  ('Do you sell water for injection or skin antiseptics?',
   'No. Water for injection, chlorhexidine and povidone iodine are on the Australian register as medicines, so they are not part of a consumables range. They come from a pharmacy.'),
  ('Where can I find alcohol prep pads?',
   'Look for Alcohol swabs. We use both names for the proposed foil wrapped pads.'),
  ('How many saline sachets are in a box?',
   'The planned count is 50 sachets per box and 10 boxes per carton. Final pack sizes may change.'),
 ],
),

'gloves-ppe': dict(
 title='Gloves & PPE',
 desc='Powder free nitrile and latex examination gloves, three ply surgical masks, isolation gowns and aprons on a roll.',
 guide=[
  ('The two gloves', [
   'The latex gloves are made from natural rubber latex, so they are not for anyone with a latex sensitivity. Both examination gloves listed here are powder free.',
   '[Nitrile examination gloves](/shop/gloves-ppe/nitrile-examination-gloves) are listed in small through extra large.',
  ]),
  ('Mask levels are about fluid, not fit', [
   'The three levels differ mostly in how much fluid pressure the mask resists: 80, 120 and 160 mmHg for Levels 1, 2 and 3 in the figures Queensland Health gives from AS 4381:2015. None of them seal to the face, so none of them do the job of a P2 or N95 respirator.',
  ]),
 ],
 faq=[
  ('What does Level 2 mean on a surgical mask?',
   'The middle of three barrier levels in AS 4381:2015. In the figures Queensland Health gives from the standard, a Level 2 mask resists synthetic blood at 120 mmHg and filters at least 98 per cent in the bacterial filtration test.'),
 ],
),

'wound-care': dict(
 title='Wound care, dressings, gauze and bandages',
 desc='Compare hydrocolloid and foam dressings, island dressings, non-adherent pads, gauze, fixation tape and bandages. See planned sizes and pack counts.',
 guide=[
  ('Matching a dressing label', [
   'Start with the name on the box or the wording on your care plan. A 10 x 10cm dressing could refer to more than one product. On the [hydrocolloid and foam dressings](/shop/wound-care/hydrocolloid-foam-dressings) page, two different materials share those dimensions.',
   'A border is another detail to compare. Foam with an adhesive border has its own option. [Island dressings](/shop/wound-care/island-dressings) and [non-adherent dressings](/shop/wound-care/non-adherent-dressings) have separate listings. Your clinician can advise on the dressing, size and changing schedule for a particular wound.',
  ]),
  ('Tape and bandages', [
   'The [fixation tape](/shop/wound-care/fixation-tape) listing gives the proposed roll sizes and counts. The [medical tape guide](/learn/medical-tape-types) explains how the names on different rolls compare.',
   'For [crepe bandages](/shop/wound-care/crepe-bandages) or [conforming bandages](/shop/wound-care/conforming-bandages), compare the width on the pack as well as the number of rolls.',
  ]),
 ],
 faq=[
  ('Which dressings are listed at 10 x 10cm?',
   'The proposed hydrocolloid and foam options both list 10 x 10cm. The size of the foam option with an adhesive border is still to be confirmed.'),
  ('Are the foam and hydrocolloid dressings in a mixed box?',
   'No. Each proposed pack contains one dressing type. Select the material and pack count together to register interest.'),
 ],
),

'diagnostics': dict(
 title='Diagnostics and examination supplies',
 desc='Compare proposed glucose meters, test strips, safety lancets, thermometer covers, ear specula, ECG electrodes and ultrasound gel.',
 guide=[
  ('Matching a meter and test strips', [
   'The [blood glucose meter](/shop/diagnostics/blood-glucose-meter) page lists a meter on its own and a proposed starter kit. The [test strips](/shop/diagnostics/blood-glucose-test-strips) page lists vials of 50 or 100. A vial count describes pack size. Matching a strip to a meter also requires the model information.',
   'We are still waiting on equipment compatibility details. Check the manufacturer’s instructions for a particular meter and strip combination.',
  ]),
  ('Compare examination supplies', [
   'For [thermometer probe covers](/shop/diagnostics/thermometer-probe-covers), the proposed options are oral and tympanic. For [otoscope ear specula](/shop/diagnostics/otoscope-ear-specula), compare the listed sizes in millimetres and the mixed bag option.',
  ]),
 ],
 faq=[
  ('Where can I find lancet sizes?',
   'The safety lancet page pairs each proposed gauge with its depth in millimetres.'),
  ('Does the glucose meter include strips?',
   'The proposed starter kit includes 10 strips. There is also a meter only option.'),
 ],
),

'clinic-disposal': dict(
 title='Sharps containers and clinic supplies',
 desc='Compare bench sharps containers from 0.5L to 2L and wall mounted options from 5L to 20L. Find local disposal information and browse clinic supplies.',
 guide=[
  ('Compare the two sharps container ranges', [
   'The [bench sharps container](/shop/clinic-disposal/sharps-container-bench) listing covers 0.5L, 1.4L and 2L. These capacities are listed individually and in cartons of 12. The [wall mounted containers](/shop/clinic-disposal/sharps-container-wall-mount) are planned in 5L, 10L and 20L, individually and in cartons of six.',
   'The litre figure describes capacity. The outside measurements and final bracket details will depend on the supplier.',
  ]),
  ('Find a disposal service', [
   'For a household, start with the [sharps disposal directory](/directory) and enter your postcode. Check the collection point’s accepted container sizes before visiting. The [state and territory guide](/learn/sharps-disposal-australia) brings the regional information together.',
   'For a clinic, see [clinical waste collectors](/directory/clinical-waste-collectors) for collection services. For room supplies, browse [couch roll](/shop/clinic-disposal/couch-roll), [underpads](/shop/clinic-disposal/blueys-underpads) and [surface wipes](/shop/clinic-disposal/surface-wipes-clinical).',
  ]),
 ],
 faq=[
  ('Where is the 500mL sharps container?',
   'Select 0.5L on the bench container page. Both labels describe the same capacity.'),
  ('Can I register interest in an individual container?',
   'Yes. Both listings include an option called Each as well as a carton count.'),
 ],
),

'hygiene-cleaning': dict(
 title='Hand wash, towels and cleaning supplies',
 desc='Compare liquid hand wash, interleaved hand towels, facial tissues and cotton wool rolls. See proposed pump, refill and carton sizes.',
 guide=[
  ('Compare bottles and refills', [
   'The [liquid hand wash](/shop/hygiene-cleaning/hand-soap) listing includes a 500mL pump bottle and a 5L refill. The larger carton holds two refills. The volume on the pack is for each bottle or refill.',
   'The proposed formulations and final packaging still need supplier confirmation. You can register interest in a bottle, a refill or a carton.',
  ]),
  ('Paper sizes and folds', [
   'The [hand towels](/shop/hygiene-cleaning/hand-towels) page lists slimfold and ultraslim options. If you are matching an existing dispenser, check its fold and dimensions against the final towel specification.',
   'The [facial tissues](/shop/hygiene-cleaning/facial-tissues) have two box shapes. The box shape and number of boxes per carton are separate selections.',
  ]),
 ],
 faq=[
  ('What are the proposed towel counts?',
   'The two carton counts are 2,400 and 4,000 interleaved towels.'),
  ('Which cotton wool products are listed here?',
   'The proposed rolls are 375g and 500g. Cotton wool balls are listed under Swabs and saline.'),
 ],
),

'taping-supports': dict(
 title='Strapping tape, elastic bandages and supports',
 desc='Compare proposed rigid strapping tape, elastic adhesive bandages, kinesiology tape and knee high stockings. Check roll widths, lengths and pack counts.',
 guide=[
  ('Compare roll measurements', [
   'The [rigid strapping tape](/shop/taping-supports/rigid-strapping-tape) listing gives widths of 25mm, 38mm and 50mm. The 13.7m figure describes roll length. For [elastic adhesive bandage](/shop/taping-supports/elastic-adhesive-bandage), the proposed widths are 50mm and 75mm and the 4.5m length is measured when stretched.',
   'The [kinesiology tape](/shop/taping-supports/kinesiology-tape) page lists colours separately from the pre-cut strip option. The final combinations will depend on supply.',
  ]),
  ('Stocking measurements', [
   'The [compression stocking](/shop/taping-supports/compression-stockings) listing gives four size labels. The proposed chart uses ankle and calf measurements. The size boundaries and compression rating are still to be confirmed. Ask your clinician about the appropriate product and fit.',
  ]),
 ],
 faq=[
  ('What does EAB stand for?',
   'EAB is short for elastic adhesive bandage. It has a separate listing from the rigid strapping tape.'),
  ('Which rolls list a 50mm width?',
   'Both rigid strapping tape and elastic adhesive bandage have a proposed 50mm option. The two roll lengths differ.'),
 ],
),

}


# ----------------------------------------------- composed copy for the rest
PRODUCT_SEO = unprice(PRODUCT_SEO)
CATEGORY_SEO = unprice(CATEGORY_SEO)


def lower_name(name):
    """Lowercase a product name for mid-sentence use, without wrecking it.

    "Crepe bandages" wants lowercasing. "U-100 insulin syringes" and "ECG
    electrodes" do not, and "Questions about u-100 insulin syringes" is the kind
    of detail that makes a page look machine written.
    """
    first = name.split(' ', 1)[0]
    if first.isupper() or any(ch.isdigit() for ch in first):
        return name
    return name[0].lower() + name[1:]


def _sentence_list(items):
    items = list(items)
    if len(items) == 1:
        return items[0]
    return ', '.join(items[:-1]) + ' and ' + items[-1]


def compose(cat, p):
    """SEO copy for a product with no hand written entry.

    Everything here is built from that product's own spec, options, pack sizes
    and spec table, all of which differ product to product, so two pages never
    come out reading the same. It is thinner than the hand written launch range
    and it is meant to be.
    """
    seo = dict(PRODUCT_SEO.get(p['slug'], {}))
    if seo.get('body') and seo.get('faq'):
        seo.setdefault('title', p['name'])
        seo.setdefault('desc', clamp(
            unprice('%s. %s. Priced on the page, no account needed.'
                    % (p['name'], p['spec'])) + FULFILMENT))
        return seo

    extra = dict(p['extra'])
    opts = [v[0] for v in p['variants']]
    packs = [k[0] for k in p['packs']]

    title = seo.get('title') or '%s, %s' % (p['name'], p['spec'].split(',')[0].strip().lower())
    desc = seo.get('desc') or clamp(
        ('%s: %s. Available as %s. Priced on the page, no account needed.'
         if SHOW_PRICES else
         '%s: %s. Planned as %s. Not available to order. Register interest.')
        % (p['name'], p['spec'].rstrip('.'), _sentence_list(packs).lower()) + FULFILMENT)

    about = [p['blurb']]
    made = []
    for key in ('Material', 'Construction', 'Active', 'Adhesive'):
        if key in extra:
            made.append('%s is %s' % (key.lower(), extra[key].lower()))
    if made:
        about.append('The %s.' % _sentence_list(made))
    ster = extra.get('Sterility') or extra.get('Sterilisation')
    if ster:
        about.append(('Supplied %s.' if PURCHASABLE else 'The proposed specification lists %s.')
                     % ster.lower().rstrip('.'))

    body = [('About %s' % lower_name(p['name']), about)]
    if len(opts) > 1:
        lines = [('The options are %s.' if PURCHASABLE else 'The proposed options are %s.') % _sentence_list(opts)]
        lines += ['%s (%s).' % (label, hint.rstrip('.')) for label, hint in p['variants'] if hint.strip()]
        body.append(('Comparing the options', lines))
    body.append(('Pack sizes', [
        ('Available as %s. The larger packs work out cheaper per unit, and the price for every one of them is on this page rather than behind a login.'
         if SHOW_PRICES else
         'Planned as %s. Pack sizes are confirmed with the manufacturer, so they can change before ordering opens. When it does, the price for every pack will be on this page rather than behind a login.')
        % _sentence_list(packs).lower(),
    ]))

    faq = list(seo.get('faq') or [])
    if len(opts) > 1:
        faq.append((('What options are listed for %s?' % lower_name(p['name'])),
                    'The %d options are %s.' % (len(opts), _sentence_list(opts))))
    if ster and PURCHASABLE:
        faq.append(('Are %s sterile?' % lower_name(p['name']),
                    'Supplied %s. It is on the spec table on this page and on the carton.' % ster.lower().rstrip('.')))
    if SHOW_PRICES:
        faq.append(('What pack sizes are available?',
                    '%s. Every price is on the page, with no account required to see it.' % _sentence_list(packs)))
    else:
        faq.append(('What pack sizes are planned?',
                    '%s. These can change before ordering opens. Prices will be on the page then, with no account required to see them.' % _sentence_list(packs)))

    return dict(title=title, desc=desc, body=seo.get('body') or body, faq=faq)
