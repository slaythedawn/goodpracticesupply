"""Short links from each shopping task to a catalogue choice or enquiry."""
from html import escape
import seo

KIT = '/tools/first-aid-kit-checklist'
ASK = '/tools/supply-list'
CLINIC = '/for/clinic-fit-out#restock'
ROLLS = '/shop/taping-supports#sports-tape-calculator'
TIPS = '/shop/syringes-needles#syringe-packs'
CHART = '/learn/needle-gauge-chart#compare-gauges'
WOUND = '/shop/wound-care'
TAPE = '/shop/taping-supports'
COTTON = '/shop/diluents-swabs/cotton-wool-balls'
WOOL = '/shop/hygiene-cleaning/cotton-wool-rolls'

TOOLS = (
    ('Stocktake template', '/tools/stocktake-template', 'Compare shelf counts with your records and download a CSV.'),
    ('First aid kit checklist', KIT, 'Print a refill sheet and check pack counts.'),
    ('Sports tape calculator', ROLLS, 'Count rolls, boxes and cartons for your club.'),
    ('Clinic stocktake', CLINIC, 'Work out the shortfall in each room.'),
    ('Medical supplies list', ASK, 'Put together a product enquiry.'),
)


def toolbox():
    cards = ''.join(
        f'<a href="{url}" data-card style="color:#143026;background:#edf4ef;padding:20px;border:1px solid #cfded4;border-radius:18px;display:block">'
        f'<strong style="font-size:17px">{label} <span aria-hidden="true">&rarr;</span></strong>'
        f'<span style="display:block;margin-top:8px;font-size:15px;line-height:1.45">{desc}</span></a>'
        for label, url, desc in TOOLS)
    return ('<div style="margin:32px auto 40px"><h2 style="font-size:clamp(23px,3vw,32px);'
            'letter-spacing:-.03em;margin:0 0 16px">Plan a restock</h2>'
            '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(208px,100%),1fr));'
            'gap:12px">' + cards + '</div></div>')


def links(items):
    if not items:
        return ''
    return ('<div style="display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 0">' +
            ''.join(f'<a data-cta href="{escape(url)}" style="background:#1c4034;color:#fafafa;border-radius:25px;'
                    f'font-size:15px;padding:13px 18px;font-weight:600;line-height:1.35">{escape(label)}'
                    ' <span aria-hidden="true">&rarr;</span></a>' for label, url in items) + '</div>')


JUMPS = {
    '/shop/syringes-needles': ('Compare syringe tips', TIPS),
    '/shop/taping-supports': ('Calculate tape packs', ROLLS),
    '/shop/wound-care': ('Check first aid kit refills', KIT),
    '/shop/clinic-disposal': ('Count clinic supplies', CLINIC),
    '/shop/diagnostics': ('Make a supply list', ASK),
    '/shop/gloves-ppe': ('Check clinic stock', CLINIC),
    '/shop/hygiene-cleaning': ('Build a cleaning supplies enquiry', ASK),
    '/shop/diluents-swabs': ('Compare alcohol swabs and wipes', '/learn/alcohol-swabs-and-wipes'),
    '/for/clinic-fit-out': ('Start a clinic stocktake', CLINIC),
    '/for/wound-care-at-home': ('Check first aid kit refills', KIT),
    '/learn/medical-tape-types': ('Calculate sports tape packs', ROLLS),
    '/learn/bandage-types': ('Check first aid kit refills', KIT),
    '/learn/reading-a-syringe': ('Compare syringe tips', TIPS),
}


def jump(path):
    if path not in JUMPS:
        return ''
    label, destination = JUMPS[path]
    if destination.startswith(path + '#'):
        destination = destination[len(path):]
    actions = [(label, destination)]
    if path == '/learn/reading-a-syringe':
        actions.insert(0, ('Check a syringe size in Gauge Finder', '/gauge-finder'))
    return links(actions)


def product(slug):
    # Quantities are proposed catalogue packs. No price or ordering claim.
    options = {
        'rigid-strapping-tape': ('Strapping tape for a club',
            'Count each roll width separately. A full carton of 48 holds the same number of rolls as six boxes of eight. Enter the stock left in your kit to compare whole boxes with individual rolls.',
            'Calculate tape packs', ROLLS),
        'elastic-adhesive-bandage': ('How many rolls are in a carton?',
            'A proposed carton of 36 elastic adhesive bandages contains as many rolls as six boxes of six. Count the 50 mm and 75 mm rolls separately.',
            'Calculate tape packs', ROLLS),
        'kinesiology-tape': ('Six rolls or one long roll?',
            'Six standard 5 m rolls add up to 30 m. The proposed bulk roll is one continuous length of 31.5 m. The sports tape calculator counts standard rolls only.',
            'Count standard rolls', ROLLS),
        'cotton-wool-balls': ('Compare cotton balls by bag',
            'A proposed carton of 5,000 cotton balls equals ten bags of 500 or five bags of 1,000. If your label gives a weight in grams, check the separate cotton wool rolls.',
            'Compare cotton wool rolls', WOOL),
        'cotton-wool-rolls': ('What does a box weigh?',
            'Six 375 g rolls contain 2.25 kg of cotton wool. Six 500 g rolls contain 3 kg. Both examples exclude packaging. For a pack labelled by count, compare cotton balls.',
            'Compare cotton balls', COTTON),
        'surgical-masks-level-2': ('Surgical face masks by box or carton',
            'The proposed carton contains 40 boxes of 50 masks. That gives 2,000 masks in total. For a room by room count, use the box as your refill unit.',
            'Count clinic supplies', CLINIC),
        'adhesive-plasters': ('First aid kit refills',
            'Four proposed boxes of 250 plasters contain the same total as ten boxes of 100. Keep different materials and shapes on separate lines when you count an assorted kit.',
            'Print a refill checklist', KIT),
        'nitrile-examination-gloves': ('Comparing disposable gloves?',
            'Check the material and size printed on the box. Record each size separately in a supply enquiry. A total across all sizes can hide a shortage in one size.',
            'Build a supply list', ASK),
        'vaginal-speculum-disposable': ('Compare a pack with a carton',
            'Four boxes of 25 make 100 items. Record the model and size separately. The proposed small, medium and large labels alone do not establish the dimensions.',
            'Ask about a particular size', '/contact'),
        'first-aid-kit-workplace': ('Already have a first aid kit?',
            'Count what is in your kit against its own list. Use the printable refill sheet to separate missing items from the number of full packs.',
            'Open the kit checklist', KIT),
    }
    if slug not in options or seo.PURCHASABLE or seo.SHOW_PRICES:
        return ''
    title, body, label, href = options[slug]
    return f"""<section style="background:#ecf3ee;color:#143026;border-bottom:1px solid #d7e2db">
      <div style="max-width:1440px;margin:auto;padding:clamp(26px,4vw,54px) clamp(20px,5vw,72px);display:flex;align-items:center;flex-wrap:wrap;justify-content:space-between;gap:12px">
        <div style="max-width:62ch"><h2 style="font-size:clamp(22px,2.4vw,32px);letter-spacing:-.03em;margin:0 0 10px">{title}</h2>
        <p style="font-size:16px;line-height:1.55;margin:0">{body}</p></div>
        {links([(label,href),('Register interest','#product-alert')])}
      </div></section>"""

