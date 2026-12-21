# Title, description and structured data for every page that is not a shop page.
#
# The shop had all of this and the rest of the site had none of it, which was the
# wrong way round the moment the content went indexable and the shop did not.
#
# Descriptions are written, not generated. They are the sentence under the link
# in a search result, and a machine-assembled one reads like a machine assembled
# it. Keep them between about 120 and 165 characters.

import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo as SEO
from content import PAGES
from buyingguides import PUBLISHED_GUIDES as GUIDES

HERO = ('https://d8j0ntlcm91z4.cloudfront.net/user_302vtY04kC9nbtUjJJAhLoDVMFw/'
        'hf_20260914_230224_9a313bac-1e72-4681-ae86-93b0d6fd46f8.png')

# path -> title, description, schema kind, image
FIXED = {
 '/': dict(
   title='Medical supplies for GP clinics and home',
   desc=('Browse medical supplies for Australian clinics and home use. Find local '
         'sharps disposal information, check the needle gauge chart or register product interest.'),
   kind='home', image=HERO),

 '/about': dict(
   title='About Good Practice Supply',
   desc=('Why we put every price on the page when nobody else in Australian medical '
         'consumables does, and what we will and will not supply.'),
   kind='AboutPage'),

 '/contact': dict(
   title='Contact us',
   desc=('How to reach a person about an order, delivery or a clinic account. '
         'Consumables questions answered seven days, from Sydney.'),
   kind='ContactPage'),

 '/learn': dict(
   title='Guides',
   desc=('Plain explanations of the things people get wrong about needles, gauges, '
         'reconstitution and sharps disposal in Australia. No product pitch.'),
   kind='CollectionPage'),

 '/gauge-finder': dict(
   title='Gauge Finder',
   desc=('Three plain questions and you have the needle gauge and length that suit '
         'you. We never ask what you inject, and your prescriber has the final say.'),
   kind='WebApplication'),

 '/always-stocked': dict(
   title='Always Stocked',
   desc=('A standing order that arrives before you run out. Set the cadence, change '
         'or skip any delivery, and stop paying attention to the boring things.'),
   kind='WebPage'),

 '/clinic-portal': dict(
   title='Clinic Portal',
   desc=('Tiered pricing, one login for the whole practice and order support seven '
         'days. Apply with an ABN and we set your pricing from there.'),
   kind='WebPage'),

 '/learn/needle-gauge-chart': dict(
   title='Needle gauge chart',
   desc=('Look up hypodermic needle gauges from 10G to 34G by hub colour or gauge number. '
         'Compare outer and inner diameters in mm and see which colours repeat.'),
   kind='Article'),

 '/tools/stocktake-template': dict(
   title='Stocktake template for clinics and sports clubs',
   desc='Count full boxes and loose supplies, compare with your stock record and download a CSV or print a stocktake sheet for a clinic or sports club.',
   kind='WebApplication'),

 '/tools/first-aid-kit-checklist': dict(
   title='First aid kit checklist and refill calculator',
   desc='Print a first aid kit checklist or enter the supplies you have and the counts on your kit list. Calculate refill packs for gauze, bandages and plasters.',
   kind='WebApplication'),

 '/tools/supply-list': dict(
   title='Medical supplies enquiry list',
   desc='Build a medical supplies list for a clinic or sports club. Compare the planned range with items you want to ask about, then copy your product enquiry.',
   kind='WebApplication'),

 '/tools/reconstitution-calculator': dict(
   title='Peptide reconstitution calculator',
   desc=('Enter the vial strength and the water you added, and read the dose off the '
         'barrel in units. Works for any U-100 syringe, with the working shown.'),
   kind='WebApplication'),
}

# Reworded from the one table in seo.py while no price is shown.
FIXED = SEO.unprice(FIXED)

CRUMBS = {
 '/about': [('Home', '/'), ('About', '/about')],
 '/contact': [('Home', '/'), ('Contact', '/contact')],
 '/learn': [('Home', '/'), ('Guides', '/learn')],
 '/gauge-finder': [('Home', '/'), ('Gauge Finder', '/gauge-finder')],
 '/always-stocked': [('Home', '/'), ('Always Stocked', '/always-stocked')],
 '/clinic-portal': [('Home', '/'), ('Clinic Portal', '/clinic-portal')],
 '/learn/needle-gauge-chart': [('Home', '/'), ('Guides', '/learn'),
                               ('Needle gauge chart', '/learn/needle-gauge-chart')],
 '/tools/stocktake-template': [('Home', '/'), ('Guides', '/learn'),
                               ('Stocktake template', '/tools/stocktake-template')],
 '/tools/first-aid-kit-checklist': [('Home', '/'), ('Guides', '/learn'),
                                    ('First aid kit checklist', '/tools/first-aid-kit-checklist')],
 '/tools/supply-list': [('Home', '/'), ('Guides', '/learn'), ('Medical supplies enquiry list', '/tools/supply-list')],
 '/tools/reconstitution-calculator': [('Home', '/'), ('Guides', '/learn'),
                                      ('Reconstitution calculator',
                                       '/tools/reconstitution-calculator')],
}


# Written rather than clipped from the lead paragraph. A description cut at the
# first full stop reads like a description cut at the first full stop.
GUIDE_DESC = {
 'glp-1-injections':
   'Pen needles or syringes, swabs and a sharps container, and how to tell which '
   'you need. The medicine comes from your pharmacy; this is everything else.',
 'trt-injections':
   'TRT supplies in one list: drawing-up needles, injecting needles, luer-lock '
   'syringes, swabs and a sharps container. Why you draw with one needle and '
   'inject with another.',
 'peptide-reconstitution':
   'Mixing, storing and drawing up, including how much water to add and what the '
   'number on the barrel means afterwards. With a calculator that does the maths.',
 'diabetes-at-home':
   'Testing and injecting day to day: strips and lancets that match your meter, '
   'U-100 syringes or pen needles, and where the used ones are meant to go.',
 'wound-care-at-home':
   'Compare wound care supplies for home. Read dressing dimensions, check the '
   'pad and border, and match pack labels to your clinician’s list.',
 'clinic-fit-out':
   'Plan a treatment room inventory for your clinic. Compare couch roll, gloves, '
   'swabs and sharps containers by size, pack count and storage location.',
}


def guide(p):
    """A /for/ page. Title, image and FAQ come from content.py so they cannot
    drift from the copy on the page; the description is written here."""
    path = '/for/' + p['slug']
    return path, dict(title=p['title'], desc=GUIDE_DESC[p['slug']],
                      kind='Article', image=p['img'], faq=p['faq'])


def legal(title, blurb, path):
    """One of the six legal pages.

    WebPage rather than Article, because these are not editorial and should not
    be offered as one. No FAQ block either: a policy is not a set of questions
    and marking it up as one invites a rich result that quotes a clause out of
    the document it belongs to.
    """
    return dict(title='%s | Good Practice Supply' % title, desc=blurb,
                kind='WebPage')


def all_pages():
    out = dict(FIXED)
    for p in PAGES:
        path, d = guide(p)
        out[path] = d
    for g in GUIDES:
        out['/learn/' + g['slug']] = dict(title=g['title'], desc=g['desc'],
                                          kind='Article', faq=g['faq'])
    return out


def blocks(path, meta):
    """Head tags plus every piece of structured data this page should carry."""
    kind = meta['kind']
    image = meta.get('image')
    og_kind = 'article' if kind == 'Article' else 'website'
    o = [SEO.head_tags(path=path, title=meta['title'], description=meta['desc'],
                       image=image, kind=og_kind)]
    if path == '/':
        o.append(SEO.jsonld(SEO.organization()))
        o.append(SEO.jsonld(SEO.website()))
    elif kind == 'Article':
        o.append(SEO.jsonld(SEO.article(path=path, headline=meta['title'],
                                        description=meta['desc'], image=image)))
    elif kind == 'WebApplication':
        app = SEO.web_application(path=path, name=meta['title'],
                                  description=meta['desc'], image=image)
        if path == '/tools/stocktake-template':
            # An inventory worksheet has no product offer or health function.
            app.pop('offers', None)
            app['applicationCategory'] = 'BusinessApplication'
        o.append(SEO.jsonld(app))
    else:
        o.append(SEO.jsonld(SEO.web_page(path=path, kind=kind, name=meta['title'],
                                         description=meta['desc'], image=image)))
    crumbs = CRUMBS.get(path)
    if crumbs is None and path.startswith('/for/'):
        crumbs = [('Home', '/'), ('Guides', '/learn'), (meta['title'], path)]
    if crumbs:
        o.append(SEO.jsonld(SEO.breadcrumbs(crumbs)))
    faq = meta.get('faq')
    if faq:
        o.append(SEO.jsonld(SEO.faq_schema(faq)))
    return '\n'.join(o)
