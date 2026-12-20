"""Wound care pack comparisons. External examples are separate from proposed specs."""
from html import escape as E
from catalogue import CATEGORIES

WOUND = '/shop/wound-care/'
SWABS = '/shop/diluents-swabs/alcohol-swabs'
SENTRY = 'https://www.sentrymedical.com.au/wp-content/uploads/2024/01/'
SOURCES = {
    'crepe': ('Multigate MultiCrepe sheet (PDF)',
              'https://www.multigate.com.au/uploaded/Brochures/MultiCrepeBandage_Flyer.pdf'),
    'clear': ('Sentry Medical · AsGUARD Clear + (PDF)',
              SENTRY + 'ISC-AsGuard-ClearFilm-Island-Dressing-Flyer-Rev_3.pdf'),
    'flex': ('Sentry Medical · SurgiFlex (PDF)',
             SENTRY + 'Asguard-SurgiFlex-Post-Operative-Silicone-Dressing-Product-Flyer.pdf'),
    'hydro': ('Sentry Medical · Osmocol (PDF)', SENTRY + 'AWH-Osmocol-Flyer-Rev_5.pdf'),
    'foam': ('Sentry Medical · Osmocel Si (PDF)', SENTRY + 'AWS-Osmocel-Si-IFU-Rev_4.pdf'),
    'prep': ('Sentry Medical · Bodichek alcohol swabs',
             'https://www.sentrymedical.com.au/products/alcohol-swab-3cm-x-6cm/'),
}
PRODUCTS = {p['slug']: p for c in CATEGORIES for p in c['products']}

CSS = """<style>
.gp-pack {max-width:1440px;margin:auto;padding:clamp(28px,4.5vw,64px) clamp(20px,5vw,72px);
  color:#143026;scroll-margin-top:var(--gp-header-h,132px);overflow-wrap:anywhere}
.gp-pack h2 {margin:0 0 14px;font:600 clamp(26px,3vw,40px)/1.12 Archivo,sans-serif;letter-spacing:-.04em}
.gp-pack p {max-width:72ch;margin:0;font-size:17px;line-height:1.55;color:#364d41}
.gp-pack .gp-pair {display:grid;grid-template-columns:repeat(var(--cols,2),minmax(0,1fr));
  gap:14px;margin:24px 0 18px}
.gp-pack figure,.gp-pack .gp-option {margin:0;border-radius:20px;background:#e8f1eb;
  padding:clamp(17px,2.2vw,32px);display:flex;flex-direction:column;gap:8px}
.gp-pack figure {align-items:center;text-align:center}
.gp-pack figure strong,.gp-pack .gp-option b {font:600 clamp(19px,2vw,24px)/1.2 Archivo,sans-serif;letter-spacing:-.025em}
.gp-pack figcaption,.gp-pack .gp-option span {line-height:1.5;font-size:15px}
.gp-pack .gp-code {font:500 13px/1.4 'IBM Plex Mono',monospace;letter-spacing:.04em;color:#335447}
.gp-pack .gp-art {width:100%;height:146px;display:grid;place-items:center;margin:4px auto 10px}
.gp-pack .gp-sheet {display:grid;place-items:center;border-radius:8px;box-sizing:content-box;
  background:#fff;outline:1px solid #81a28f;box-shadow:0 5px 5px #1430260f}
.gp-pack .gp-pad {display:block;border-radius:3px;background-color:#245641;
  background-image:radial-gradient(#ffffff36 .8px,transparent 1px);background-size:5px 5px}
.gp-pack .gp-hydro {background:#f8dfaf;outline-color:#a08352}
.gp-pack .gp-ruler {width:100%;display:block;border-bottom:1px solid #87a595;
  background:linear-gradient(90deg,#87a595 1px,transparent 1px) left bottom /25% 10px repeat-x;
  padding-bottom:18px;margin:20px 0 10px}
.gp-pack .gp-strip {display:block;background:repeating-linear-gradient(90deg,#265c47 0 3px,#396b56 3px 5px);
  height:35px;border-radius:3px}
.gp-pack .gp-bundle {display:grid;grid-template-columns:repeat(4,1fr);gap:4px;width:100%;max-width:174px}
.gp-pack .gp-bundle i {display:block;height:52px;border-radius:5px;border:1px solid #20513b;
  background:repeating-linear-gradient(#fff 0 4px,#80ae95 4px 6px);background-size:100% 12px}
.gp-pack .gp-sources,.gp-pack .gp-next {display:flex;flex-wrap:wrap;align-items:center;gap:8px 20px;margin-top:16px}
.gp-pack a {text-decoration:underline;text-underline-offset:4px;color:#164635;line-height:1.5;
  min-height:44px;display:inline-flex;align-items:center;font-size:16px;font-weight:600}
.gp-pack a:focus-visible {outline:3px solid #267453;outline-offset:4px}
.gp-pack .gp-option {align-items:flex-start;justify-content:center;background:#f0f3ef;gap:5px;
  text-decoration:none;color:#143026;font-weight:400}
.gp-pack .gp-option:hover {background:#e0efe3}
.gp-pack .gp-option b {text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px}
.gp-pack .gp-sources a {min-height:28px;font-size:14px;font-weight:400}
.gp-pack .gp-primary {color:#fff;background:#1c4034;border-radius:999px;padding:12px 22px;
  text-decoration:none;text-align:center;justify-content:center;gap:12px}
.gp-pack .gp-primary:hover {background:#102c22}
@media(max-width:710px){
  .gp-pack .gp-pair {grid-template-columns:1fr;gap:10px}
  .gp-pack .gp-ruler {max-width:270px}
  .gp-pack .gp-next {align-items:flex-start;flex-direction:column}
  .gp-pack .gp-primary {align-self:stretch}
}
</style>"""


def _panel(title, lead, pieces, note, primary, other, refs=(), cols=2):
    names = []
    for key in refs:
        label, href = SOURCES[key]
        names.append(f'<a href="{E(href)}" rel="noopener">{E(label)}</a>')
    sources = '<div class="gp-sources">' + ''.join(names) + '</div>' if names else ''
    return f"""{CSS}
    <section class="gp-pack" id="pack-comparison" aria-labelledby="gp-pack-title">
      <h2 id="gp-pack-title">{E(title)}</h2>
      <p>{E(lead)}</p>
      <div class="gp-pair" style="--cols:{cols}">{pieces}</div>
      <p>{E(note)}</p>
      {sources}
      <div class="gp-next">
        <a class="gp-primary" href="{E(primary[0])}">{E(primary[1])} <span aria-hidden="true">&rarr;</span></a>
        <a href="{E(other[0])}">{E(other[1])}</a>
      </div>
    </section>
"""


def _figure(tag, visual, measure, caption):
    return (f'<figure><span class="gp-code">{E(tag)}</span>'
            f'<div class="gp-art" aria-hidden="true">{visual}</div>'
            f'<strong>{E(measure)}</strong><figcaption>{E(caption)}</figcaption></figure>')


def _pad(width, height, inner_w, inner_h, scale, colour=''):
    # Outer and inner measurements use the same scale on both axes.
    return (f'<span class="gp-sheet {colour}" style="width:{width * scale:g}px;height:{height * scale:g}px">'
            f'<i class="gp-pad" style="width:{inner_w * scale:g}px;height:{inner_h * scale:g}px"></i></span>')


def _listing():
    # Source dimensions from the same catalogue as the product selectors.
    items = []
    for slug, action in (
        ('crepe-bandages', 'Check the stretched and unstretched lengths'),
        ('cohesive-bandage', 'Compare boxes with cartons'),
        ('conforming-bandages', 'Compare pack counts'),
        ('island-dressings', 'Compare outer and inner sizes'),
        ('non-adherent-dressings', 'Check the pad dimensions'),
        ('sterile-gauze-swabs', 'Compare squares and packs'),
    ):
        p = PRODUCTS[slug]
        sizes = ', '.join(label.replace('cm', ' cm') for label, _ in p['variants'])
        items.append(f'<a class="gp-option" href="{WOUND}{slug}"><b>{E(p["name"])}</b>'
                     f'<span>{E(sizes)}</span><span>{E(action)} &rarr;</span></a>')
    return _panel(
        'Compare bandage widths and dressing sizes',
        'A bandage roll has a width and a length. A dressing pack usually lists the two sides of a pad or the whole dressing. These are the proposed sizes in our range.',
        ''.join(items),
        'If you are checking an existing first aid kit, count the individual rolls, pads and plasters before comparing box sizes.',
        ('/tools/first-aid-kit-checklist', 'Check first aid kit refills'),
        (WOUND + 'adhesive-plasters', 'Compare adhesive plaster packs'), cols=3)


def _crepe():
    pictures = []
    for tag, length in (('Unstretched', 2.3), ('Stretched', 4)):
        ratio = length / 4 * 100
        pictures.append(f'<figure><span class="gp-code">{tag}</span>'
                        f'<span class="gp-ruler" aria-hidden="true"><i class="gp-strip" style="width:{ratio:g}%"></i></span>'
                        f'<figcaption><strong>{length:g} m</strong></figcaption></figure>')
    return _panel(
        'Why a crepe bandage can have two lengths',
        'Multigate lists its MultiCrepe roll 20-383 as 10 cm wide and 4 m long. The asterisk beside the size column explains that the length is measured under stretch.',
        ''.join(pictures),
        'The bars show the relative lengths for this example only. When comparing rolls, look for the same measurement method on both packs. The length of our proposed crepe rolls is still to be confirmed.',
        ('#buy', 'Compare proposed roll widths'), ('/learn/bandage-types', 'See the different bandage types'), ('crepe',))


def _island():
    examples = (
        _figure('Clear + · ISC002', _pad(6, 7, 3, 4, 18), '3 × 4 cm pad', 'Outer dressing 6 × 7 cm') +
        _figure('SurgiFlex · SGF6070', _pad(6, 7, 3.5, 4.5, 18), '3.5 × 4.5 cm pad', 'Outer dressing 6 × 7 cm'))
    return _panel(
        'Two island dressings with the same outer size',
        'Both Sentry Medical examples measure 6 × 7 cm. The green rectangle shows the pad inside each one. The SurgiFlex pad is 5 mm wider and 5 mm longer.',
        examples,
        'The drawings use the same scale. Check the padding size against the product code on your box. Our proposed sizes describe the outer dressing. The pad sizes are still to be confirmed.',
        ('#buy', 'View proposed island dressing sizes'), (WOUND + 'non-adherent-dressings', 'Compare separate pads'), ('clear', 'flex'))


def _foam():
    examples = (
        _figure('Osmocol · AWH004', _pad(10, 10, 0, 0, 12, 'gp-hydro'),
                'Hydrocolloid', 'Dressing size 10 × 10 cm') +
        _figure('Osmocel Si · AWS052', _pad(10, 10, 10, 10, 12),
                'Foam without a border', 'Dressing size 10 × 10 cm') +
        _figure('Osmocel Si · AWS004', _pad(10, 10, 6.4, 6.4, 12),
                'Foam with a border', 'Dressing size 10 × 10 cm. Inner foam 6.4 × 6.4 cm.'))
    return _panel(
        'What does 10 × 10 cm measure?',
        'These three Sentry Medical examples show why it helps to check the product code as well as the size. In the bordered example, the stated dressing size includes the border.',
        examples,
        'The colours distinguish the materials in the diagrams. These measurements apply to the examples shown. The size of our proposed bordered foam dressing is still to be confirmed.',
        ('#buy', 'Compare proposed dressing packs'), ('/learn/wound-dressing-types', 'Read the dressing guide'), ('hydro', 'foam'), 3)


def _swabs():
    swab = PRODUCTS['alcohol-swabs']
    assert ('Size', '65 × 30mm') in swab['extra'] and ('Alcohol', '70% isopropyl') in swab['extra']
    assert swab['packs'][0][0] == 'Box of 200'
    examples = (
        _figure('Bodichek · Sentry Medical', _pad(60, 30, 60, 30, 2.6),
                '60 × 30 mm', 'Listed as 3 × 6 cm. Pack of 200.') +
        _figure('Good Practice Supply · Proposed', _pad(65, 30, 65, 30, 2.6),
                '65 × 30 mm', 'Proposed box of 200.'))
    return _panel(
        'Compare two alcohol swab labels',
        'Both examples list 70% isopropyl alcohol and 200 swabs. Convert centimetres to millimetres and line up the longer sides to see the difference in pad size.',
        examples,
        'The proposed pad is 5 mm longer. These drawings compare the pads inside the sachets. The size of an alcohol wipe and its stated use are separate details to check on the label.',
        (SWABS, 'Compare swab boxes and cartons'), ('/shop/clinic-disposal/surface-wipes-clinical', 'See the separate surface wipe listing'), ('prep',))


def _cohesive():
    packs = [v for v, _ in PRODUCTS['cohesive-bandage']['packs']]
    assert packs == ['Box of 12', 'Box of 24', 'Carton of 96']
    pictures = []
    for count in (12, 24):
        boxes = 96 // count
        visual = '<span class="gp-bundle">' + '<i></i>' * boxes + '</span>'
        pictures.append(_figure(f'Box of {count}', visual, f'{boxes} boxes', f'{boxes} × {count} rolls = 96 rolls'))
    return _panel(
        'How many boxes add up to a carton?',
        'Our proposed carton holds 96 cohesive bandage rolls. Each rectangle represents a box. Changing the box size changes how many boxes give you the same roll count.',
        ''.join(pictures),
        'These are equivalent quantities. The way the rolls will be packed inside the carton is still to be confirmed.',
        ('#buy', 'View cohesive bandage pack sizes'), ('/tools/first-aid-kit-checklist', 'Check first aid kit refills'))


def _fixation():
    assert [v for v, _ in PRODUCTS['fixation-tape']['variants']] == ['2.5cm', '5cm', '7.5cm']
    pictures = []
    for cm in (2.5, 5, 7.5):
        mm = int(cm * 10)
        visual = f'<span class="gp-strip" style="width:{mm * 2}px;height:110px"></span>'
        pictures.append(_figure(f'{cm:g} cm', visual, f'{mm} mm', 'Roll width'))
    return _panel(
        'Fixation tape widths in millimetres',
        'A roll marked 25 mm has the same width as a roll marked 2.5 cm. These drawings show the relative widths of the three proposed tapes.',
        ''.join(pictures),
        'Read the width across the strip. A measurement in metres along the strip describes the length of tape on the roll.',
        ('#buy', 'View proposed tape options'), ('/learn/medical-tape-types', 'Compare types of medical tape'), cols=3)


_BLOCKS = {
    WOUND.rstrip('/'): _listing,
    WOUND + 'crepe-bandages': _crepe,
    WOUND + 'island-dressings': _island,
    WOUND + 'hydrocolloid-foam-dressings': _foam,
    WOUND + 'cohesive-bandage': _cohesive,
    WOUND + 'fixation-tape': _fixation,
    '/learn/alcohol-swabs-and-wipes': _swabs,
}


def block(path):
    render = _BLOCKS.get(path)
    return render() if render else ''
