# The directory under /directory/.
#
# The guides explain a thing. A directory answers "where" and "who", and it is
# the only kind of page on this site that another organisation has a reason to
# link to without being asked twice. A council will not link to a supplier's
# explainer. It may link to the one page that says what every council in its
# region does with household sharps.
#
# Rules for everything in here, because a directory is a list of statements
# about other people:
#
#   - Every fact comes from the organisation's own published page, read on the
#     date shown, and every entry links to that page as the authority.
#   - No ratings, no rankings, no "best". Alphabetical.
#   - Lists that change are not copied. A council's list of forty pharmacies is
#     counted and linked, never reproduced, because a pharmacy that has left
#     the scheme would stay on this page long after it left the council's.
#   - A gap is published as a gap. "We could not find it" is information, and
#     filling it from a neighbouring council would send somebody carrying used
#     needles to the wrong place.
#   - No product block. These pages are reference, and they have to read that
#     way to the people being asked to link to them. On 7 December 2026 the
#     owner decided two things may sit on them all the same: one line on the
#     council lists pointing to the guide on sharps containers, never to the
#     shop, and the email sign-up at the foot of every list, below the entries
#     and worded about lists and guides, not about stock.
#
# Data lives in gen/data/*.json so a scheduled run can re-check an entry and
# change one value without touching this file.

import io, json, os, pathlib, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo as SEO
from shop import (LEARNCOLS, MENUCOLS, HEADER_VALS, REVEAL, SCRIPT_OPEN, MONO, WRAP,
                  H1, H2, CARD, crumbs, page, E)
from inline import EL, LINKSTYLE
from guides import SCRIPT
import dirui as U
import capture as CAPTURE

ROOT = pathlib.Path(__file__).resolve().parent
DOCS = str(ROOT.parent / 'docs')
DATA = ROOT / 'data'

H3 = ("font-family:'Archivo',sans-serif;font-weight:600;font-size:22px;"
      "letter-spacing:-.02em;line-height:1.15;margin:0 0 14px")
P = 'margin:0 0 14px;font-size:16.5px;line-height:1.6;color:#3A3A38;max-width:68ch'
SMALL = 'font-size:14.5px;line-height:1.55;color:#59595A'
LABEL = ("%s;font-size:11px;letter-spacing:.14em;text-transform:uppercase;"
         "color:#59595A;margin:0 0 4px" % MONO)


def load(name):
    return json.loads((DATA / name).read_text(encoding='utf-8'))


def out_link(url, label):
    return '<a href="%s" rel="noopener" style="%s">%s</a>' % (E(url), LINKSTYLE, E(label))


def head(path, title, desc, trail, kind='Article'):
    first = (SEO.article(path=path, headline=title, description=desc) if kind == 'Article'
             else SEO.web_page(path=path, kind=kind, name=title, description=desc))
    return '\n'.join([
        SEO.head_tags(path=path, title=title, description=desc,
                      kind='article' if kind == 'Article' else 'website'),
        SEO.jsonld(first),
        SEO.jsonld(SEO.breadcrumbs(trail)),
        U.HEAD_EXTRA,
    ])


from catalogue import I as PHOTOS

HEAD_PHOTOS = [(('needle', 'syringe'), 'syringe_box', 'A plain box of syringes with three laid in front of it'),
               (('sharps',), 'sharps', 'A yellow sharps container with a white lid'),
               (('wound',), 'dressings', 'Gauze squares, tape and dressing pouches'),
               (('waste',), 'gloves', 'A box of blue disposable gloves'),
               (('stoma', 'support', 'organisation'), 'crepe', 'Rolled crepe bandages'),
               (('donat', 'scheme'), 'carton', 'An open carton of supplies'),
               (('airline', 'flying', 'travel'), 'tray', 'Sealed sachets fanned out')]


def head_photo(text):
    low = text.lower()
    for words, key, alt in HEAD_PHOTOS:
        if any(w in low for w in words):
            return PHOTOS[key], alt
    return PHOTOS['sharps'], 'A yellow sharps container with a white lid'


def first_sentence(text):
    """The header carries one line. The detail is on the page below it."""
    if not text:
        return text
    m = re.match(r'(.+?[.?!])(\s+[A-Z0-9\[]|$)', text, re.S)
    return m.group(1) if m else text


def page_head(trail, meta, title, answer, note, actions=''):
    image, alt = head_photo(title + ' ' + meta)
    return U.page_head(trail, meta, title, first_sentence(answer), first_sentence(note),
                       image=image, alt=alt, actions=actions)


# ------------------------------------------------------------- where to go next
#
# A list sends its reader away: that is what it is for. What it did not do was
# offer anything else on this site once they had their answer. Each list now
# names three other pages a person with that question is likely to want. They
# are guides and other lists, never products. The rule at the top of this file
# stands: a list that carries a product block stops reading as reference to the
# council officer being asked to link to it. The guides carry the products.
RELATED = {
    'sharps': ['/learn/sharps-disposal-australia', '/directory/flying-with-needles',
               '/directory/clinical-waste-collectors'],
    '/directory/support-organisations': ['/directory/consumables-schemes', '/learn/storing-supplies',
                                         '/learn/wound-dressing-types'],
    '/directory/flying-with-needles': ['/learn/sharps-disposal-australia', '/learn/storing-supplies',
                                       '/directory/support-organisations'],
    '/directory/wound-care-services': ['/learn/wound-dressing-types', '/learn/bandage-types',
                                       '/learn/medical-tape-types'],
    '/directory/clinical-waste-collectors': ['/directory/sharps-rules-by-state',
                                             '/learn/sharps-disposal-australia', '/learn/artg-explained'],
    '/directory/donate-medical-supplies': ['/learn/storing-supplies', '/directory/consumables-schemes',
                                           '/directory/support-organisations'],
    '/directory/consumables-schemes': ['/directory/support-organisations',
                                       '/directory/donate-medical-supplies', '/learn/wound-dressing-types'],
    '/directory/sharps-rules-by-state': ['/directory/clinical-waste-collectors', '/learn/artg-explained',
                                         '/learn/sharps-disposal-australia'],
    # Nothing about equipment or technique from these pages. See the rules above them.
    'nsp': ['/learn/sharps-disposal-australia', '/directory/flying-with-needles'],
}
STATE_SHARPS = {'nsw': ['sharps-disposal-sydney', 'sharps-disposal-newcastle'],
                'vic': ['sharps-disposal-melbourne', 'sharps-disposal-geelong'],
                'qld': ['sharps-disposal-brisbane'], 'wa': ['sharps-disposal-perth'],
                'sa': ['sharps-disposal-adelaide'], 'tas': ['sharps-disposal-hobart'],
                'nt': ['sharps-disposal-darwin'], 'act': ['sharps-disposal-canberra']}


def related_rows(paths):
    """Turn paths into the tiles and side links for 'Related on this site'."""
    import guidecontent
    guides = {'/learn/' + g['slug']: g for g in guidecontent.GUIDES}
    lists = {href: (name, line) for href, name, line, _, _ in listing()}
    if nsp_data():
        lists.update({href: (name, line) for href, name, line in nsp_page_meta(nsp_data())})
    rows = []
    for p in paths:
        if p in guides:
            rows.append((p, 'Guide', guides[p]['title'], guides[p]['blurb'], 'doc'))
        else:
            name, line = lists[p]
            rows.append((p, 'List', name, line, next(ico for key, ico in HUB_ICONS if key in p)))
    return rows


def related_links(paths):
    return [('Related on this site', [(name, href) for href, _, name, _, _ in related_rows(paths)])]


# ------------------------------------------------------------ sharps, by council

SHARPS_NOTE = ('General information, not advice. Your council’s own page is the '
               'authority and is linked from every entry. Arrangements change, so '
               'check it before you travel with a full container.')


def sharps_counts(rows):
    found = [r for r in rows if r['status'] == 'found']
    return dict(
        total=len(rows), found=len(found),
        pharmacy=sum(1 for r in found if 'Participating pharmacies' in r['routes']),
        free=sum(1 for r in found if r['cost'] == 'Free'),
        centre=sum(1 for r in found if 'A council service centre' in r['routes']),
        declines=sum(1 for r in found if r.get('declines')),
        bin=sum(1 for r in found if r.get('bin')),
        gaps=len(rows) - len(found))


GAP_ADVICE = ('Ring the council, or ask a local pharmacy whether it takes sharps. '
              'The council’s waste page is')


# The chips beside a council list. A council's route is its own words, and there
# are sixty different ones, so each is sorted into a few kinds by what it
# mentions. A route can be two kinds: a sharps bin at a council site is both.
ROUTE_KINDS = [
    ('Pharmacies', ('pharmac', 'chemist')),
    ('Public sharps bins', ('sharps bin', 'sharps disposal bin', 'syringe disposal')),
    ('Hospitals and health services', ('hospital', 'health', 'medical practice', 'drug and alcohol')),
    ('Needle and syringe programs', ('needle and syringe',)),
    ('Council sites', ('council', 'civic', 'community centre', 'community hub', 'community sites',
                       'community link')),
    ('Waste facilities', ('waste facilit', 'landfill', 'recycling centre')),
    ('Household bin', ('general waste bin', 'garbage bin')),
]
NO_ANSWER = 'No option confirmed by council'
ROUTE_PHRASE = {'Pharmacies': 'name pharmacies', 'Public sharps bins': 'name public sharps bins',
                'Hospitals and health services': 'name a hospital or health service',
                'Needle and syringe programs': 'name needle and syringe programs',
                'Council sites': 'name a council site', 'Waste facilities': 'name a waste facility',
                'Household bin': 'allow the household bin'}


def sharps_kinds(r):
    if r['status'] != 'found':
        return [NO_ANSWER]
    text = ' | '.join(r['routes']).lower()
    out = [name for name, words in ROUTE_KINDS if any(w in text for w in words)]
    if r.get('bin') and 'Household bin' not in out:
        out.append('Household bin')
    return out


def sharps_actions(r, own=None):
    """Keep the council's list live. Never duplicate a roster of pharmacies here."""
    label = r.get('page_label', 'View council page')
    if r.get('listed') and re.fullmatch(r'\w+ pharmacies', r['listed']):
        label = 'View the %s' % r['listed']
    return U.actions(r['url'], label, r.get('phone'),
                     more=('%s in full' % r['council'], own) if own else None,
                     phone_first=r['status'] != 'found')


def sharps_entry(r, checked, gap_advice=GAP_ADVICE, own=None, alone=False):
    """One council. own is the address of its own page, linked from the list.
    alone is the entry on that page, where nothing is folded away."""
    checked = r.get('checked', checked)
    facets = {'where': sharps_kinds(r), 'cost': ['Free'] if r.get('cost') == 'Free' else []}
    owner_s = r.get('owner_s', 'the council’s')
    # The standalone page puts these same actions directly below the heading.
    acts = '' if alone else sharps_actions(r, own)
    secondary = ''
    if r.get('secondary'):
        s = r['secondary']
        secondary = U.para('%s %s' % (E(s['note']), U.xlink(s['url'], s['label'])), raw=True)
    if r['status'] != 'found':
        more = (U.para(r['note']) + secondary
                + '<p>%s %s.</p>' % (E(r.get('gap_advice', gap_advice)), U.xlink(r['url'], r['page_title']))
                + U.fine('Checked %s.' % checked))
        gap = '<p data-d="gap">%s</p>' % E(r.get('exclusion') or r.get('gap_label') or
                                            'We could not confirm a local option on the council’s website.')
        question = U.para('Ask the council “Where can I take my full household sharps container, '
                          'and are there any size limits or fees?”')
        return U.item(r['council'], r['url'], tags=[('Exclusion only' if r.get('exclusion') else NO_ANSWER, 'mute')],
                      summary=question + more if alone else gap,
                      more='' if alone else more, more_label='What we found', facets=facets,
                      ident=r['slug'], acts=acts, feature=alone, index=not alone)
    where = E('. '.join(r['routes']) + '.')
    if r.get('listed'):
        where += ' <span data-d="k">The page listed %s.</span>' % E(r['listed'])
    summary = '<p>%s</p>' % where + secondary
    if r.get('places'):
        summary += U.sites(r['places'], 'Drop-off addresses' if len(r['places']) > 1 else 'Drop-off address')
    tags = []
    if r['cost'] == 'Free':
        tags.append(('Free', 'good'))
    else:
        summary += U.kv('Cost', r['cost'] + '.')
    more = []
    if r.get('who'):
        more.append(U.kv('Who it is for', r['who']))
    if r.get('container'):
        more.append(U.quote('On the container', r['container']))
    if r.get('quote'):
        more.append(U.quote('In its own words', r['quote']))
    if r.get('note'):
        more.append(U.para(r['note']))
    more.append('<p>%s</p>' % U.xlink(r['url'], 'Read it on %s page: %s' % (owner_s, r['page_title'])))
    tail = 'Checked %s.' % checked
    if r.get('updated'):
        tail = '%s page is dated %s. ' % (owner_s[:1].upper() + owner_s[1:], r['updated']) + tail
    if r.get('phone'):
        tail += ' Council phone as published: %s.' % r['phone']
    more.append(U.fine(tail))
    return U.item(r['council'], r['url'], tags=tags,
                  summary=summary + ''.join(more) if alone else summary,
                  more='' if alone else ''.join(more),
                  more_label='What the page says', facets=facets, ident=r['slug'], acts=acts,
                  feature=alone, index=not alone)


# One entry per region. The words differ because the arrangements do: New South
# Wales leaves it to each council and most of them use pharmacies, and the other
# states do not. Nothing here is written until the region's data has been read.
def _sydney_answer(n, rows):
    return ('Most Sydney councils take household sharps through participating '
            'pharmacies: %d of the %d councils with a published answer name them, and '
            '%d say the service is free. A few use public sharps bins or hospitals '
            'instead. For %d councils we could find no instructions on the website.'
            % (n['pharmacy'], n['found'], n['free'], n['gaps']))


def _melbourne_answer(n, rows):
    return ('In Melbourne, %d of the %d councils with published information list a '
            'council service centre and %d describe a free service. %s say the council takes no sharps and name health '
            'services and pharmacies instead. None tells residents to use a household bin. '
            'For %d councils we could find no usable instructions.'
            % (n['centre'], n['found'], n['free'], {2: 'Two'}.get(n['declines'], str(n['declines'])),
               n['gaps']))


def _seq_answer(n, rows):
    return ('In South East Queensland the answer is often the household bin. %d of the %d '
            'councils with a published answer say a sealed, rigid container of sharps can go '
            'in the general waste bin, which Queensland Health says is legal in some council '
            'areas. Others name waste facilities, hospitals or public sharps bins. For %d of '
            'the %d councils we could find no usable instructions.'
            % (n['bin'], n['found'], n['gaps'], n['total']))


def _perth_answer(n, rows):
    return ('We found household sharps disposal options on %d of the %d Greater Perth '
            'council websites. Some of the other councils only list places that refuse '
            'sharps. Check with your council before travelling.'
            % (n['found'], n['total']))


COUNCIL_ROUTES = ('A council service centre', 'A sharps bin at a council site',
                  'A council civic centre or library', 'The council, by arrangement')


def _adelaide_answer(n, rows):
    own = sum(1 for r in rows if r['status'] == 'found'
              and any(x in COUNCIL_ROUTES for x in r['routes']))
    return ('South Australia prohibits medical sharps in household waste and recycling bins, '
            'so every route here is a drop-off. %d of the %d Greater Adelaide councils with a '
            'published answer take sharps themselves, at a counter, at a sharps bin on a '
            'council site or by arrangement. The others name chemists or health services. '
            '%d say the service is free. For %d councils we could find no instructions.'
            % (own, n['found'], n['free'], n['gaps']))


NUMBER_WORDS = ('no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten')


def _w(n, cap=False):
    word = NUMBER_WORDS[n] if n < len(NUMBER_WORDS) else str(n)
    return word.capitalize() if cap else word


def _hobart_answer(n, rows):
    return ('Tasmania’s health department says a full sharps container can go back to any local '
            'council except Tasman, or to a 24 hour community sharps bin. %s of the %s Greater Hobart '
            'councils say on their own website where to take one. The six 24 hour bins in the south '
            'are on this page with their addresses.' % (_w(n['found'], True), _w(n['total'])))


def _newcastle_answer(n, rows):
    return ('Around Newcastle and the Central Coast, %s of the %s councils with a published answer '
            'name participating pharmacies. %s councils say the service is free. '
            'Check each council’s list for public sharps bins and any conditions.'
            % (_w(n['pharmacy']), _w(n['found']), _w(n['free'], True)))


def _geelong_answer(n, rows):
    return ('%s of the %s councils around Geelong publish an answer, and both use drop-off bins. '
            'Greater Geelong lists sharps bins at health centres, libraries and the hospital, and '
            'Golden Plains has two 24 hour units outside its customer hubs. Surf Coast and '
            'Queenscliffe name nowhere to take them.' % (_w(n['found'], True), _w(n['total'])))


def _darwin_answer(n, rows):
    return ('Only %s of the %s Greater Darwin councils names a place for household sharps. Palmerston '
            'points to a 24 hour bin at the needle and syringe program site in Farrar. Darwin’s guide '
            'says to ring the council, and Litchfield says only that its transfer stations do not '
            'take them.' % (_w(n['found']), _w(n['total'])))


RECORD = ('We record where each council says sharps go, what it says about the container and the '
          'cost, and a sentence or two in its own words. Lists of pharmacies are counted, not copied, '
          'because they change.')
BUSINESS = ('Businesses are outside all of this and arrange their own collection: see '
            '[clinical waste and sharps collectors](/directory/clinical-waste-collectors). '
            'What a sharps container is, and what goes in it, is covered in '
            '[Sharps disposal, state by state](/learn/sharps-disposal-australia).')


def _state_page(data):
    sp = data['state_page']
    dated = ''
    if sp.get('updated'):
        dated = ' The page %s %s.' % (sp.get('updated_label', 'is dated'), E(sp['updated']))
    intro = ''
    if sp.get('intro'):
        intro = '        <p style="%s">%s</p>\n' % (P, E(sp['intro']))
    return (intro +
            '        <blockquote style="margin:18px 0 6px;padding:2px 0 2px 16px;border-left:3px solid #C4C4C2;'
            'font-size:15.5px;line-height:1.55;color:#3A3A38;max-width:68ch">%s</blockquote>\n'
            '        <p style="margin:0 0 14px;%s">%s, %s.%s</p>\n'
            % (' '.join(E(q) for q in sp['quote']), SMALL, E(sp['publisher']),
               out_link(sp['url'], sp['name']), dated))


SHARPS_REGIONS = {
    'sharps-disposal-sydney': dict(
        file='sharps-sydney.json', short='Sydney',
        title='Sharps disposal in Sydney, council by council',
        desc=('Where household sharps go in each of the %d Greater Sydney council areas, '
              'from each council’s own page. Full list checked %s.'),
        answer=_sydney_answer,
        how=('Sharps means used needles, syringes, pen needles and lancets. In New South Wales '
             'the arrangements for getting rid of them are made council by council, and there is '
             'no single list. We reviewed Greater Sydney council websites '
             'on %(checked)s. Each entry shows its latest check.',
             'We record the kinds of place each council names, what it says about the container '
             'and the cost, and a sentence or two in its own words. We do not copy the lists of '
             'pharmacies. They change, and the council’s page is where the current list is.',
             'Two councils allow the household bin in specific circumstances. '
             'Some councils accept any puncture proof '
             'container and others only a medical grade one. Follow your own council. What a '
             'sharps container is, and what goes in it, is covered in '
             '[Sharps disposal, state by state](/learn/sharps-disposal-australia).')),
    'sharps-disposal-melbourne': dict(
        file='sharps-melbourne.json', short='Melbourne',
        title='Sharps disposal in Melbourne, council by council',
        desc=('Where household sharps go in each of the %d Greater Melbourne council areas, '
              'from each council’s own page. Full list checked %s.'),
        answer=_melbourne_answer,
        gap_advice='Ring the council and ask. The page we read is',
        how=('Sharps means used needles, syringes, pen needles and lancets. Some Melbourne '
             'councils let residents collect an empty sharps container at a service centre '
             'and return it there when full. We reviewed the Greater Melbourne '
             'council websites on %(checked)s. Each entry shows its latest check.',
             'We record the kinds of place each council names, what it says about the container '
             'and the cost, and a sentence or two in its own words. Lists of pharmacies and '
             'public bins are counted, not copied, because they change.',
             'The councils do not agree with each other. Some accept only a container that the '
             'council or a pharmacy issued, and one accepts a rigid household container. Limits '
             'on size and number differ. Two take no sharps at all and name health services and '
             'pharmacies instead. None tells residents to put sharps in a household bin. Most '
             'exclude businesses, which arrange their own collection: see '
             '[clinical waste and sharps collectors](/directory/clinical-waste-collectors).',
             'Several pages print a state syringe disposal helpline, and they do not all print '
             'the same number for it. Take the number from your own council’s page. What a '
             'sharps container is, and what goes in it, is covered in '
             '[Sharps disposal, state by state](/learn/sharps-disposal-australia).')),
    'sharps-disposal-brisbane': dict(
        file='sharps-south-east-queensland.json', short='Brisbane and South East Queensland',
        title='Sharps disposal in Brisbane, council by council',
        desc=('Where household sharps go in %d Brisbane and South East Queensland council areas, '
              'from each council’s own page. Full list checked %s.'),
        answer=_seq_answer,
        gap_advice='Ring the council and ask. The page we read is',
        state_pages=(_state_page,),
        how=('Sharps means used needles, syringes, pen needles and lancets. Queensland differs '
             'from New South Wales and Victoria. Its health department says that in some council '
             'areas a sealed container of used sharps can legally go in the household rubbish '
             'bin, and tells people to check with their council first. We reviewed Brisbane and surrounding '
             'council websites on %(checked)s. Each entry shows its latest check.',
             'We record where each council says sharps go, what it says about the container, and '
             'a sentence or two in its own words. Lists of sites are counted, not copied.',
             'Where a council allows the household bin, it is for a sealed, rigid, puncture '
             'resistant container. Loose sharps never go in a bin, and nothing goes in the '
             'recycling bin. The councils differ on what counts as a suitable container. '
             'Businesses are outside all of this and arrange their own collection: see '
             '[clinical waste and sharps collectors](/directory/clinical-waste-collectors).',
             'Pharmacies are less certain here than in Sydney. Queensland Health’s page says '
             'pharmacy disposal bins under its needle and syringe program are for that '
             'program’s equipment only, while one council says participating pharmacies accept '
             'household sharps. Ask the pharmacy before you take a container in. What a sharps '
             'container is, and what goes in it, is covered in '
             '[Sharps disposal, state by state](/learn/sharps-disposal-australia).')),
    'sharps-disposal-perth': dict(
        file='sharps-perth.json', short='Perth',
        title='Sharps disposal in Perth, council by council',
        desc=('Where household sharps go in each of the %d Greater Perth council areas, '
              'from each council’s own page. Full list checked %s.'),
        answer=_perth_answer,
        gap_advice='Ring the council and ask. The page we read is',
        state_pages=(_state_page,),
        how=('Sharps means used needles, syringes, pen needles and lancets. In Western '
             'Australia there is no single list of where they go, and the councils around '
             'Perth say less about it than the councils in Sydney or Melbourne. We reviewed '
             'Greater Perth council websites on %(checked)s. Each entry shows its latest check.',
             'We record where each council says sharps go, what it says about the container '
             'and the cost, and a sentence or two in its own words. Lists of sites are '
             'counted, not copied.',
             'A gap here is a finding, not an oversight. Several council pages list sharps '
             'among the things a waste facility or a hazardous waste drop-off will not take, '
             'and stop there. Where that is all a council says, the entry says so and links '
             'to the page we read.',
             'The councils that do answer do not agree. Two allow a rigid container of '
             'sharps in the general waste bin, and others say in words that sharps never go '
             'in a kerbside bin. Three pages contradict themselves or another official page, '
             'and the entry says where.',
             'Several councils send residents to a pharmacy without naming one. The state '
             'health department’s page on needle and syringe programs says most pharmacies '
             'and health services do not take back or exchange used needles and syringes. '
             'Ask the pharmacy before you take a container in.',
             'Businesses are outside all of this and arrange their own collection: see '
             '[clinical waste and sharps collectors](/directory/clinical-waste-collectors). '
             'What a sharps container is, and what goes in it, is covered in '
             '[Sharps disposal, state by state](/learn/sharps-disposal-australia).')),
    'sharps-disposal-adelaide': dict(
        file='sharps-adelaide.json', short='Adelaide',
        title='Sharps disposal in Adelaide, council by council',
        desc=('Where household sharps go in each of the %d Greater Adelaide council areas, '
              'from each council’s own page. Full list checked %s.'),
        answer=_adelaide_answer,
        gap_advice='Ring the council and ask. The page we read is',
        state_pages=(_state_page,),
        how=('Sharps means used needles, syringes, pen needles and lancets. South Australia '
             'is the one state among those we have read where the household bin is ruled out '
             'by law, in the words quoted below. We reviewed Greater Adelaide council '
             'websites on %(checked)s. Each entry shows its latest check.',
             'We record the kinds of place each council names, what it says about the '
             'container and the cost, and a sentence or two in its own words. Lists of '
             'pharmacies are counted, not copied, because they change.',
             'The councils do not agree with each other. Several take only a proper medical '
             'sharps container, and two also accept a hard, rigid plastic container. Some '
             'give containers out, some sell them and print the price, and some do not stock '
             'them. Prices date, so take them from the council’s own page.',
             'Businesses are outside all of this and arrange their own collection: see '
             '[clinical waste and sharps collectors](/directory/clinical-waste-collectors). '
             'What a sharps container is, and what goes in it, is covered in '
             '[Sharps disposal, state by state](/learn/sharps-disposal-australia).')),
    'sharps-disposal-hobart': dict(
        file='sharps-hobart.json', short='Hobart',
        title='Sharps disposal in Hobart, council by council',
        desc=('Where household sharps go in the %d Greater Hobart council areas, with the 24 hour '
              'sharps bins the state lists. Full list checked %s.'),
        answer=_hobart_answer,
        gap_advice='Ring the council and ask. The page we read is',
        state_pages=(_state_page,),
        how=('Sharps means used needles, syringes, pen needles and lancets. In Tasmania the state '
             'health department says the public can return sharps containers to every local council '
             'except Tasman, to 24 hour community sharps bins and to a few pharmacies. We reviewed '
             'Greater Hobart council websites on %(checked)s. Each entry shows its latest check.',
             RECORD,
             'Where the council website has no instructions, call the council to confirm '
             'a location before you travel. The pharmacies the state lists as taking '
             'containers are all in the Launceston area.',
             BUSINESS)),
    'sharps-disposal-newcastle': dict(
        file='sharps-newcastle.json', short='Newcastle and the Hunter',
        title='Sharps disposal in Newcastle, council by council',
        desc=('Where household sharps go in %d council areas across Newcastle, the Hunter and the '
              'Central Coast, from each council’s own page. Full list checked %s.'),
        answer=_newcastle_answer,
        gap_advice='Ring the council and ask. The page we read is',
        state_pages=(_state_page,),
        how=('Sharps means used needles, syringes, pen needles and lancets. In New South Wales the '
             'arrangements are made council by council, and there is no single list. We reviewed '
             'Newcastle, Hunter and Central Coast council websites on %(checked)s. '
             'Each entry shows its latest check.',
             RECORD,
             'Council rules vary. Some accept any rigid, puncture resistant '
             'plastic container, and some do not say.',
             BUSINESS)),
    'sharps-disposal-geelong': dict(
        file='sharps-geelong.json', short='Geelong',
        title='Sharps disposal in Geelong, council by council',
        desc=('Where household sharps go in %d council areas across Geelong, the Bellarine and the '
              'Surf Coast, from each council’s own page. Full list checked %s.'),
        answer=_geelong_answer,
        gap_advice='Ring the council and ask. The page we read is',
        how=('Sharps means used needles, syringes, pen needles and lancets. In Victoria each council '
             'makes its own arrangements. We reviewed council websites across Geelong, the '
             'Bellarine and the Surf Coast on %(checked)s. Each entry shows its latest check.',
             RECORD,
             'The two councils that answer both use drop-off bins, and '
             'neither tells residents to use a household bin. The other two list sharps among the '
             'things a kerbside bin will not take, and stop there.',
             BUSINESS)),
    'sharps-disposal-darwin': dict(
        file='sharps-darwin.json', short='Darwin',
        title='Sharps disposal in Darwin, council by council',
        desc=('Where household sharps go in the %d Greater Darwin council areas, Darwin, Palmerston '
              'and Litchfield, from each council’s own page. Full list checked %s.'),
        answer=_darwin_answer,
        gap_advice='Ring the council and ask. The page we read is',
        how=('Sharps means used needles, syringes, pen needles and lancets. The Northern Territory '
             'has no single list of where a resident’s own sharps go. The Territory Government’s '
             'needle and syringe program page says the program’s three primary outlets, in Darwin, '
             'Palmerston and Alice Springs, offer 24 hour disposal. Their addresses are on '
             '[our Northern Territory list](/directory/needle-and-syringe-programs-nt). We reviewed '
             'Greater Darwin council websites on %(checked)s. Each entry shows its latest check.',
             RECORD,
             'None of the three councils has a page about sharps. What each says is an entry in a '
             'recycling guide, or a line in a list of things a transfer station will not take.',
             BUSINESS)),
}

# The ACT has no councils, so Canberra is one page built from one government
# page and is not in SHARPS_REGIONS. Everything that lists the regions goes
# through sharps_regions() so that it is not left out.
CANBERRA = 'sharps-disposal-canberra'
CANBERRA_TITLE = 'Sharps disposal in Canberra: where to take them'


def sharps_regions():
    """(short name, address) for every sharps list, Canberra included."""
    return [(c['short'], '/directory/' + k) for k, c in SHARPS_REGIONS.items()] + [
        ('Canberra', '/directory/' + CANBERRA)]


def state_places(data):
    """Drop-off points a state page lists for the whole region, with addresses."""
    if not data.get('state_places'):
        return ''
    sp = data['state_page']
    return ('<section data-d="prose" id="state-places" style="scroll-margin-top:136px">\n<h2 data-d="sec-h">%s '
            '<span data-d="sec-n">%d</span></h2>\n%s<p data-d="lead">%s Source: %s.</p>\n</section>\n'
            % (E(data['state_places_head']), len(data['state_places']),
               U.sites(data['state_places'], 'Addresses'), E(data['state_places_note']),
               U.xlink(sp['url'], '%s, %s' % (sp['publisher'], sp['name']))))


def sharps_page(slug):
    copy = SHARPS_REGIONS[slug]
    data = load(copy['file'])
    rows = sorted(data['councils'], key=lambda r: r['council'].replace('City of ', '').replace('The ', ''))
    n = sharps_counts(rows)
    path = '/directory/' + slug
    title = copy['title']
    desc = copy['desc'] % (n['total'], data['checked'])
    answer = copy['answer'](n, rows)
    trail = [('Home', '/'), ('Directory', '/directory'), ('Sharps disposal, ' + copy['short'], None)]
    m = ['<main>\n']
    a = m.append
    a(page_head(trail, 'Directory · %d councils · full list checked %s' % (n['total'], data['checked']),
                title, answer, SHARPS_NOTE))

    kinds = [k for k, _ in ROUTE_KINDS] + [NO_ANSWER]
    where = [(k, sum(1 for r in rows if k in sharps_kinds(r))) for k in kinds]
    nearby = list(RELATED['sharps'])
    state = next((code for code, s in STATE_SHARPS.items() if slug in s), None)
    if state and nsp_data():
        nearby.insert(1, '/directory/%s-%s' % (NSP_BASE, state))
    side = U.sidebar(
        'councils', len(rows), placeholder='Council name',
        filters=[('where', 'Where its page says sharps go', where),
                 ('cost', 'Cost', [('Free', n['free'])])],
        links=[('Other regions', [x for x in sharps_regions() if x[1] != path])]
        + related_links(nearby))

    named = [(k, c) for k, c in where if k != NO_ANSWER and c]
    top = max(named, key=lambda x: x[1]) if named else None
    figures = [(n['found'], 'of %d councils with a published answer' % n['total'])]
    if top:
        phrase = ROUTE_PHRASE[top[0]]
        if top[1] == 1:
            phrase = phrase.replace('name ', 'names ').replace('allow ', 'allows ')
        figures.append((top[1], phrase))
    figures += [(n['free'], 'says the service is free' if n['free'] == 1 else 'say the service is free'), (n['gaps'], 'without a confirmed council answer')]
    how = [para % {'checked': data['checked']} for para in copy['how']]
    how.append('If something here is out of date, [tell us](/contact) and we will correct it.')
    how += [extra(data) for extra in copy.get('state_pages', ())]
    others = ['[%s](%s)' % x for x in sharps_regions() if x[1] != path]
    lead = ('The same list exists for these regions: %s. ' % ', '.join(others)) if others else 'Other regions are being added. '
    a(U.shell(side, [
        U.stats(figures),
        state_places(data),
        '<p data-d="tip">%s</p>\n' % EL(
            'Not sure what counts as a sharps container? '
            '[What one is, and what to look for](/learn/sharps-disposal-australia).'),
        U.about('How this list was made, and how to read it', how),
        U.section('Council by council',
                  [sharps_entry(r, data['checked'], copy.get('gap_advice', GAP_ADVICE),
                                own=council_path(slug, r)) for r in rows],
                  key='councils'),
        U.empty('councils'),
        U.related(related_rows(nearby)),
        U.prose('Outside %s' % copy['short'], [
            lead + 'For anywhere else, '
            '[Sharps disposal, state by state](/learn/sharps-disposal-australia) says what '
            'each state’s pages say and how to find the answer for your own council.',
            U.fine('Compiled by Good Practice Supply, an Australian supplier of medical '
                   'consumables, from each council’s public website. We are not affiliated '
                   'with any council.')]),
    ], lead=U.finder(path)))
    a('  </main>')
    return path, title, desc, ''.join(m), head(path, title, desc,
                                               [('Home', '/'), ('Directory', '/directory'), (title, path)])


# One page for each council.
#
# People search by the name of their council, not their region, and a section
# of a long list is a poor answer to "sharps disposal Randwick". The owner asked
# for these on 7 December 2026. A page for one council is short by nature, so
# each carries what makes the answer usable and none of it is filler: the
# council's own words, what the state says, how the rest of the region compares,
# and every other council in the region one click away. A council that
# published no answer still gets a page, because "we looked on this date and
# found nothing, so ring them" is what a resident of that council needs to know.
STATE_NAMES = {'NSW': 'New South Wales', 'VIC': 'Victoria', 'QLD': 'Queensland',
               'WA': 'Western Australia', 'SA': 'South Australia', 'TAS': 'Tasmania',
               'NT': 'the Northern Territory', 'ACT': 'the ACT'}


def council_path(slug, r):
    return '/directory/%s/%s' % (slug, r['slug'])


def write_suburb_index():
    """docs/suburb-index.json, which the "which council am I in" box reads.

    gen/data/suburbs.json holds which council each suburb and postcode is in,
    built by gen/suburbdata.py from the Bureau of Statistics files. This adds
    the address of each council's page and writes the short keys the script in
    docs/directory.js expects: c for councils, s for suburbs, p for postcodes.
    """
    d = load('suburbs.json')
    councils = [[name, state, '/directory/%s/%s' % (region, slug)]
                for state, name, region, slug in d['councils']]
    suburbs = [[name, state, ' '.join(codes), where] for name, state, codes, where in d['localities']]
    io.open(DOCS + '/suburb-index.json', 'w', encoding='utf-8').write(
        json.dumps({'c': councils, 's': suburbs, 'p': d['postcodes']},
                   ensure_ascii=False, separators=(',', ':')))
    print('%d suburbs and %d postcodes in the council finder' % (len(suburbs), len(d['postcodes'])))


def council_title(r, state):
    """The words in the browser tab and in a search result. Kept short: the
    site name is added after it and the two together have to fit."""
    return '%s sharps disposal, %s' % (r['council'], state)


def council_heading(r, state):
    area = r['council'] if r['council'].startswith('The ') else 'the ' + r['council']
    return 'Sharps disposal in %s council area, %s' % (area, state)


def council_desc(r, state, checked):
    checked = r.get('checked', checked)
    if r['status'] != 'found' and r.get('gap_desc') and checked in r['gap_desc']:
        text = r['gap_desc']
    elif r['status'] != 'found':
        text = ('Household sharps disposal in %s, %s. Check the council’s contact details '
                'and what we could confirm on %s.' % (r['council'], state, checked))
    else:
        routes = list(r['routes'])
        while True:
            text = ('Where household sharps go in the %s council area, %s, from the council’s own '
                    'page: %s. Checked %s.' % (r['council'], state, '; '.join(routes).lower(), checked))
            if len(text) <= 168 or len(routes) == 1:
                break
            routes.pop()
        if len(text) > 168:
            text = ('Where household sharps go in the %s council area, %s, taken from the '
                    'council’s own page and checked on %s.' % (r['council'], state, checked))
    return text.replace("in the The Hills Shire", "in The Hills Shire")


def ryde_handout(r, checked):
    """Print the source, not a list of pharmacies that could become stale.

    The static QR asset encodes the canonical Ryde page and has a four module
    margin. Regenerate it if that URL ever changes.
    """
    url = 'https://goodpracticesupply.com.au/directory/sharps-disposal-sydney/ryde'
    return (
        '<div data-d="print-action"><button type="button" data-d="print">Print Ryde guide</button>'
        '<span>One page with a QR link to this guide.</span></div>'
        '<section data-d="handout">'
        '<p>Good Practice Supply &nbsp; / &nbsp; Community directory</p>'
        '<h2>Household sharps disposal in Ryde</h2>'
        '<p>The City of Ryde lists participating pharmacies for residents. '
        'Check the council’s current list for an address and phone number.</p>'
        '<h3>Before you go</h3>'
        '<p>The council requires a medical grade sharps container. A pharmacy may be full. '
        'Call ahead to confirm it can take your container.</p>'
        '<h3>Find the current list</h3>'
        '<p>Visit the City of Ryde website and search for “Medical Waste”, '
        'or call the council on %s.</p>'
        '<p>City of Ryde, %s. Checked %s.</p><p>%s</p>'
        '<div><img src="/brand/ryde-directory.svg" width="148" height="148" '
        'alt="QR code for the Good Practice Supply Ryde guide">'
        '<p>Scan to open the guide and follow the council link.<br>%s</p></div>'
        '<p>Good Practice Supply is independent of the council.</p></section>'
        % (E(r['phone']), E(r['page_title']), E(checked), E(r['url']), E(url)))


def council_page(slug, r):
    copy = SHARPS_REGIONS[slug]
    data = load(copy['file'])
    state = data['state']
    rows = sorted(data['councils'], key=lambda x: x['council'].replace('City of ', '').replace('The ', ''))
    n = sharps_counts(rows)
    path = council_path(slug, r)
    title = council_title(r, state)
    checked = r.get('checked', data['checked'])
    desc = council_desc(r, state, checked)
    region = '/directory/' + slug
    ryde = (path == '/directory/sharps-disposal-sydney/ryde' and r['status'] == 'found'
            and r.get('listed') and r.get('phone'))
    if ryde:
        cost = ' for free' if r['cost'] == 'Free' else ''
        answer = ('The City of Ryde lists %s where residents can drop off household sharps%s.'
                  % (r['listed'], cost))
    elif r['status'] == 'found':
        routes = [route if route.startswith('Diabetes SA') else route[:1].lower() + route[1:]
                  for route in r['routes']]
        options = ', '.join(routes[:-1]) + ' or ' + routes[-1] if len(routes) > 1 else routes[0]
        answer = 'For household sharps, the council lists %s.' % options
    elif r.get('exclusion'):
        answer = r['exclusion']
    elif r.get('gap_answer'):
        answer = r['gap_answer']
    else:
        answer = ('We could not verify a local option on the council’s website, '
                  'so check directly with the council before you travel.')
    trail = [('Home', '/'), ('Directory', '/directory'),
             ('Sharps disposal, ' + copy['short'], region), (r['council'], None)]
    m = ['<main>\n']
    a = m.append
    a(page_head(trail, 'Sharps disposal · %s · checked %s' % (data['region'], checked),
                council_heading(r, state), answer, SHARPS_NOTE, actions=sharps_actions(r)))

    nearby = list(RELATED['sharps'])
    code = next((c for c, s in STATE_SHARPS.items() if slug in s), None)
    if code and nsp_data():
        nearby.insert(1, '/directory/%s-%s' % (NSP_BASE, code))
    side = U.sidebar(
        'councils', len(rows), search=False,
        links=[('All of %s' % copy['short'],
                [('Compare all %d councils' % len(rows), region),
                 ('Not your council? Find it by suburb or postcode', region + '#find-your-council')]),
               ('Other councils', [(x['council'], council_path(slug, x)) for x in rows
                                   if x['slug'] != r['slug']])]
        + related_links(nearby))

    how = [para % {'checked': data['checked']} for para in copy['how']]
    state_block = [how[0]] + ([how[2]] if len(how) > 2 else [])
    state_block += [extra(data) for extra in copy.get('state_pages', ())]
    state_block.append(
        'How %s compares with the other states, and what a sharps container is, is in '
        '[Sharps disposal, state by state](/learn/sharps-disposal-australia).' % STATE_NAMES[state])
    after_answer = ['Arrangements change, and a council page can be out of date. Check the '
                    'council’s page, or ring, before you travel with a full container.']
    a(U.shell(side, [
        ryde_handout(r, checked) if ryde else '',
        U.section('What the council’s page says' if r['status'] == 'found' else 'What to ask the council',
                  [sharps_entry(r, checked, copy.get('gap_advice', GAP_ADVICE), alone=True)],
                  key='answer', feature=True, count=False),
        '<p data-d="tip">%s</p>\n' % EL(
            'Not sure what counts as a sharps container? '
            '[What one is, and what to look for](/learn/sharps-disposal-australia).'),
        U.prose('Before you go', after_answer),
        state_places(data),
        U.prose('How it works in %s' % STATE_NAMES[state], state_block),
        U.prose('How the rest of %s compares' % copy['short'], [
            copy['answer'](n, rows),
            'Every council in the region is on [%s](%s), where the answers can be searched '
            'and filtered.' % (copy['title'], region)]),
        U.related(related_rows(nearby)),
        U.fine('Compiled by Good Practice Supply, an Australian supplier of medical consumables, '
               'from the council’s public website. We are not affiliated with any council.'),
    ]))
    a('  </main>')
    return path, title, desc, ''.join(m), head(path, title, desc,
                                               [('Home', '/'), ('Directory', '/directory'),
                                                (copy['title'], region), (title, path)])


def canberra_desc(data):
    return ('In the ACT, used sharps must not go in a household bin. The %d places the ACT '
            'Government lists for dropping them off, with maps, checked %s.'
            % (len(data['entry']['places']), data['checked']))


def canberra_page():
    data = load('sharps-canberra.json')
    r = data['entry']
    path, title, desc = '/directory/' + CANBERRA, CANBERRA_TITLE, canberra_desc(data)
    trail = [('Home', '/'), ('Directory', '/directory'), ('Sharps disposal, Canberra', None)]
    answer = ('In the ACT, used sharps must not go in a household bin, even sealed in a sharps '
              'container. The ACT Government lists %d places that take them in bulk, and puts '
              'containers for single sharps in public toilets.' % len(r['places']))
    m = ['<main>\n']
    a = m.append
    a(page_head(trail, 'Directory · %d drop-off points · checked %s' % (len(r['places']), data['checked']),
                'Sharps disposal in Canberra', answer,
                'General information, not advice. The ACT Government’s own page is the authority '
                'and is linked below. Arrangements change, so check it before you travel.',
                actions=sharps_actions(r)))
    nearby = list(RELATED['sharps'])
    if nsp_data():
        nearby.insert(1, '/directory/%s-act' % NSP_BASE)
    side = U.sidebar('places', 1, search=False,
                     links=[('Other regions', [x for x in sharps_regions() if x[1] != path])]
                     + related_links(nearby))
    a(U.shell(side, [
        U.section('What the ACT Government’s page says',
                  [sharps_entry(r, data['checked'], alone=True)], key='answer', feature=True, count=False),
        '<p data-d="tip">%s</p>\n' % EL(
            'Not sure what counts as a sharps container? '
            '[What one is, and what to look for](/learn/sharps-disposal-australia).'),
        U.prose('How it works in the ACT', [
            'The ACT has no local councils. The ACT Government runs waste services for all of '
            'Canberra, so this one page covers every suburb.',
            'Businesses arrange their own collection: see '
            '[clinical waste and sharps collectors](/directory/clinical-waste-collectors).']),
        U.related(related_rows(nearby)),
        U.fine('Compiled by Good Practice Supply, an Australian supplier of medical consumables, '
               'from the ACT Government’s public website. We are not affiliated with it.'),
    ]))
    a('  </main>')
    return path, title, desc, ''.join(m), head(path, title, desc,
                                               [('Home', '/'), ('Directory', '/directory'), (title, path)])


def council_pages_meta():
    """Path, title and one line for every council page: sitemap and site search."""
    out = []
    for slug, copy in SHARPS_REGIONS.items():
        data = load(copy['file'])
        for r in data['councils']:
            out.append((council_path(slug, r), council_title(r, data['state']),
                        council_desc(r, data['state'], data['checked'])))
    return out


# ------------------------------------------------- organisations, grouped by topic

STATE_CODES = ('NSW', 'VIC', 'QLD', 'WA', 'SA', 'TAS', 'ACT', 'NT')


def org_area(r):
    first = r['scope'].split(' ')[0].strip('(),')
    return 'National' if r['national'] or first.lower() == 'national' else first


def org_entry(r):
    area = org_area(r)
    return U.item(r['name'], r['url'],
                  tags=[('National', 'strong')] if area == 'National' else [],
                  meta='' if area == 'National' else r['scope'],
                  summary=U.para(r['offers']), facets={'area': [area]}, acts=U.actions(r['url'], phone=r.get('phone')))


anchor = U.anchor


def support_page(data, slug):
    orgs = data['organisations']
    groups = [g for g in data['groups'] if any(r['group'] == g for r in orgs)]
    path = '/directory/' + slug
    title = 'Patient and carer support organisations'
    desc = ('%d Australian support organisations for people who inject, infuse, tube '
            'feed, dress wounds or manage a stoma at home, grouped by condition.' % len(orgs))
    answer = ('There are %d organisations here, in %d groups, from national bodies to '
              'volunteer run local associations. Each one supports people who manage part '
              'of their own treatment at home, or the people who care for them. Every '
              'name links to the organisation’s own site.' % (len(orgs), len(groups)))
    trail = [('Home', '/'), ('Directory', '/directory'), ('Support organisations', None)]
    m = ['<main>\n']
    a = m.append
    a(page_head(trail, 'Directory · %d organisations · checked %s' % (len(orgs), data['checked']),
                title, answer,
                'General information, not advice. We have no affiliation with any '
                'organisation listed and none has paid to be here. The one line about '
                'each is our summary of what its own site says it offers.'))

    areas = ['National'] + list(STATE_CODES)
    side = U.sidebar(
        'organisations', len(orgs), placeholder='Condition, name or place',
        filters=[('area', 'Covers', [(x, sum(1 for r in orgs if org_area(r) == x)) for x in areas])],
        nav=[(g, U.anchor(g), sum(1 for r in orgs if r['group'] == g)) for g in groups],
        links=related_links(RELATED[path]), expandable=False)
    blocks = [U.stats([(len(orgs), 'organisations'), (len(groups), 'conditions and needs'),
                       (sum(1 for r in orgs if org_area(r) == 'National'), 'national bodies')]),
              U.about('About this list', [
        'Organisations for people who manage treatment at home. Some run a phone line or '
        'local meetings, and some lend or supply equipment under a government scheme. '
        'National bodies are listed first in each group.'])]
    for g in groups:
        mine = sorted([r for r in orgs if r['group'] == g],
                      key=lambda r: (not r['national'], r['scope'].lower(), r['name'].lower()))
        blocks.append(U.section(g, [org_entry(r) for r in mine]))
    blocks.append(U.empty('organisations'))
    blocks.append(U.related(related_rows(RELATED[path])))
    blocks.append(U.prose('Missing, or out of date?', [
        'This list is not complete. Small groups without a website of their own are not '
        'here, and some conditions have no Australian group that we could find. If you run '
        'or belong to one that should be listed, or an entry here is wrong, '
        '[tell us](/contact) and we will add or correct it.',
        'For the equipment itself, the [guides](/learn) explain needles, syringes, '
        'dressings, tape and sharps disposal in plain terms. Your own treating team comes '
        'first on anything about your treatment.',
        U.fine('Compiled by Good Practice Supply, an Australian supplier of medical '
               'consumables. Checked %s.' % data['checked'])]))
    a(U.shell(side, blocks))
    a('  </main>')
    return path, title, desc, ''.join(m), head(path, title, desc,
                                               [('Home', '/'), ('Directory', '/directory'), (title, path)])


# --------------------------------------------------- flying with needles and sharps

def quote_block(parts):
    return ''.join(U.quote('', q) for q in parts)


def travel_page(data, slug):
    air = data['airlines']
    path = '/directory/' + slug
    title = 'Flying with needles: what each airline says'
    desc = ('What %d airlines flying to and within Australia publish about carrying needles '
            'and syringes on board, in their own words, with the government rule.' % len(air))
    answer = ('Australian screening rules exempt medically required hypodermic needles from '
              'the ban on sharp objects in the cabin, if you show them and supporting medical '
              'documentation at the checkpoint. None of the %d airline pages below that '
              'mention needles bans them for medical use. They differ on what proof to '
              'carry, where to declare them and what to do with a used one.' % len(air))
    trail = [('Home', '/'), ('Directory', '/directory'), ('Flying with needles', None)]
    m = ['<main>\n']
    a = m.append
    a(page_head(trail, 'Directory · %d airlines · checked %s' % (len(air), data['checked']),
                title, answer,
                'General information, not advice. Each quote is copied from the page linked '
                'beside it. Policies change and screening officers have the final say, so '
                'read your airline’s page before you fly.'))

    checked = U.fine('Checked %s.' % data['checked'])
    rule = [U.item(g['name'], g['url'], feature=True,
                   summary=quote_block(g['quote'])
                   + U.kv('What the page says it applies to', '&ldquo;%s&rdquo;' % E(g['applies_to']), raw=True)
                   + checked, acts=U.actions(g['url'], 'Official page'))
            for g in data['government']]
    airlines = []
    for r in air:
        more = ''
        if r.get('section'):
            more += U.fine('From the section headed %s' % r['section'])
        if r['name'] != 'Malaysia Airlines':
            more += quote_block(r['quote'])
        else:
            more += U.fine('See the airline’s official page for its current documentation requirements.')
        if r.get('note'):
            more += U.para(r['note'])
        more += '<p>%s</p>' % U.xlink(r['url'], 'Read it on the airline’s page') + checked
        airlines.append(U.item(r['name'], r['url'],
                               summary=U.kv('Proof its page asks for', r['proof'])
                               + U.kv('Used needles on board', r['used']),
                               more=more, more_label='In its own words', ident=anchor(r['name']),
                               acts=U.actions(r['url'], 'Airline page')))
    airports = [U.item(r['name'], r['url'], summary=quote_block(r['quote']) + checked,
                       acts=U.actions(r['url'], 'Airport page'))
                for r in data['airports']]
    names = [out_link(x['url'], x['name']) for x in data['silent']]

    side = U.sidebar('entries', len(rule) + len(airlines) + len(airports), placeholder='Airline or airport',
                     nav=[('The rule at checkpoints', 'the-rule', len(rule)),
                          ('Airlines', 'airlines', len(airlines)),
                          ('Airports', 'airports', len(airports))],
                     links=related_links(RELATED[path]))
    a(U.shell(side, [
        U.stats([(len(airlines), 'airlines'), (len(rule), 'government pages on screening'),
                 (len(airports), 'airports with their own wording')]),
        U.about('How to read this', [
            'The checkpoint applies the government rule whatever the airline says, and the '
            'airline’s conditions apply once you are on board. Overseas airports apply their '
            'own rules, which this page does not cover.',
            'Where a page is silent, the entry says not stated. Not stated does not mean not '
            'allowed. What to carry and how much is a question for your prescriber.']),
        U.section('The rule at Australian checkpoints', rule, key='the-rule', feature=True, lead=E(
            'Security screening in Australia is set by the Department of Home Affairs, not by '
            'the airline. Two of its pages cover needles, and they are worded differently, so '
            'both are here with the flights each says it applies to.')),
        U.section('Airlines', airlines, key='airlines', lead=E(
            'The two lines beside each airline are our short summary. The airline’s own '
            'words are under In its own words.')),
        U.prose('Pages that say nothing about needles', [
            '<p>The pages we read for %s and %s do not mention needles, syringes or sharps at all. '
            'That is not the same as a ban. It means the airline has to be asked.</p>\n'
            % (', '.join(names[:-1]), names[-1])]),
        U.section('Airports', airports, key='airports', lead=E(
            'Two airports publish their own wording on needles at screening. We found nothing '
            'about sharps disposal bins on the website of any of the ten major airports. That '
            'tells you what the websites say, not what is in the terminals. The pages we read '
            'for %s and %s airports do not mention needles.'
            % (', '.join(data['airports_silent'][:-1]), data['airports_silent'][-1]))),
        U.empty('entries'),
        U.related(related_rows(RELATED[path])),
        U.fine('Compiled by Good Practice Supply, an Australian supplier of medical consumables. '
               'We are not affiliated with any airline or airport.'),
    ]))
    a('  </main>')
    return path, title, desc, ''.join(m), head(path, title, desc,
                                               [('Home', '/'), ('Directory', '/directory'), (title, path)])


# ------------------------------------------------ services and companies, by place

def detail(label, value):
    return U.kv(label, value)


def grouped_page(*, path, title, desc, answer, note, meta, crumb, groups, rows, entry,
                 intro, closing, after='', sort_key=None, noun='entries', filters=(),
                 placeholder='', feature_groups=(), links=(), expandable=True, figures=(), related=None):
    """A list in groups, with search, filters and a link to each group.

    entry(r, facets) returns one U.item(). filters are (facet, label, fn, order):
    fn(r) gives the values a row answers to, and order lists the chips, or is
    None to take them most common first. A group named in feature_groups is the
    one to start with, and is set apart from the rest.
    """
    used = [g for g in groups if any(r['group'] == g for r in rows)]
    trail = [('Home', '/'), ('Directory', '/directory'), (crumb, None)]
    m = ['<main>\n']
    a = m.append
    a(page_head(trail, meta, title, answer, note))

    chips = []
    for facet, label, fn, order in filters:
        seen = {}
        for r in rows:
            for v in fn(r):
                seen[v] = seen.get(v, 0) + 1
        names = order or sorted(seen, key=lambda v: (-seen[v], v))
        chips.append((facet, label, [(v, seen.get(v, 0)) for v in names]))

    def built(r):
        return entry(r, {facet: fn(r) for facet, _, fn, _ in filters})

    related = RELATED.get(path, []) if related is None else related
    side = U.sidebar(noun, len(rows), placeholder=placeholder, filters=chips,
                     nav=[(g, U.anchor(g), sum(1 for r in rows if r['group'] == g)) for g in used],
                     links=list(links) + (related_links(related) if related else []),
                     expandable=expandable)
    blocks = [U.stats(figures) if figures else '', U.about(intro[0], list(intro[1:])) if intro else '']
    for g in used:
        mine = sorted([r for r in rows if r['group'] == g], key=sort_key or (lambda r: r['name'].lower()))
        blocks.append(U.section(g, [built(r) for r in mine], feature=g in feature_groups))
    blocks.append(U.empty(noun))
    blocks.append(after)
    blocks.append(U.related(related_rows(related)))
    blocks.append(U.prose(closing[0], list(closing[1:-1]) + [U.fine(closing[-1])]))
    a(U.shell(side, blocks))
    a('  </main>')
    return path, title, desc, ''.join(m), head(path, title, desc,
                                               [('Home', '/'), ('Directory', '/directory'), (title, path)])


FUNDING_WORDS = [('Medicare', ('medicare',)), ('NDIS', ('ndis',)), ('DVA', ('dva', 'veteran')),
                 ('Aged care packages', ('home care', 'aged care')),
                 ('Private health insurance', ('private health',)),
                 ('Workers compensation', ('workcover', 'worksafe', 'workers compensation'))]


def wound_seen(r):
    return [x.strip()[:1].upper() + x.strip()[1:] for x in (r.get('seen') or '').split(',') if x.strip()]


def wound_funding(r):
    text = (r.get('funding') or '').lower()
    return [name for name, words in FUNDING_WORDS if any(w in text for w in words)]


def wound_entry(r, facets):
    summary = ''
    if r.get('seen'):
        summary += U.kv('How patients are seen', r['seen'])
    if r.get('areas'):
        summary += U.kv('Area, as its site puts it', r['areas'])
    more = ''
    if r.get('funding'):
        more += U.kv('Funding its site names', r['funding'])
    if r.get('referral'):
        more += U.kv('Referral', r['referral'])
    place = None if r['group'].startswith('Australia wide') else '%s, %s' % (r['name'], r['where'])
    return U.item(r['name'], r['url'], tags=[r['kind']], meta=r['where'], summary=summary,
                  more=more, more_label='Funding and referral', facets=facets,
                  acts=U.actions(r['url'], phone=r.get('phone'), place=place))


def wound_page(data, slug):
    rows = data['services']
    missing = data['missing']
    return grouped_page(
        path='/directory/' + slug,
        title='Private wound care services in Australia',
        desc=('%d private wound nurses, nurse practitioners and wound clinics that a patient, '
              'carer or care provider can contact directly, by state.' % len(rows)),
        answer=('There are %d services here: wound nurse practitioners and consultants in '
                'private practice, mobile wound nurses, and private wound clinics. Several '
                'see patients anywhere in Australia by telehealth. This is a start, not a '
                'complete list, and we found none we could confirm in %s or %s.'
                % (len(rows), ', '.join(missing[:-1]), missing[-1])),
        note=('General information, not advice or a recommendation. We have no affiliation '
              'with any service listed and none has paid to be here. Check with the service '
              'that it is taking new patients.'),
        meta='Directory · %d services · checked %s' % (len(rows), data['checked']),
        crumb='Wound care services', groups=data['groups'], rows=rows, entry=wound_entry,
        noun='services', placeholder='Name, suburb or kind of service',
        figures=[(len(rows), 'services'),
                 (sum(1 for r in rows if 'Home visits' in wound_seen(r)), 'visit patients at home'),
                 (sum(1 for r in rows if 'Telehealth' in wound_seen(r)), 'see patients by telehealth')],
        filters=[('seen', 'How patients are seen', wound_seen,
                  ['In clinic', 'Home visits', 'Visits to care facilities', 'Telehealth']),
                 ('funding', 'Funding its site names', wound_funding, [n for n, _ in FUNDING_WORDS])],
        intro=('Who these are',
               'Services whose own websites say they assess and manage wounds for the '
               'public, for aged care homes or for NDIS participants. Each entry is what the '
               'service’s own site says. Public hospital clinics and general home care '
               'providers are not listed.'),
        closing=('Missing, or out of date?',
                 'Sole practitioners often work under their own name with no website, so '
                 'many are not here. If you run a wound care service that should be listed, '
                 'or your entry is wrong, [tell us](/contact) and we will add or correct it.',
                 'What the different dressings are is in '
                 '[wound dressing types](/learn/wound-dressing-types). Which one a wound '
                 'needs is the decision these services exist to make.',
                 'Compiled by Good Practice Supply, an Australian supplier of medical '
                 'consumables. Checked %s.' % data['checked']))


def waste_kind(r):
    k = r['kind'].lower()
    if 'specialist' in k or 'hazardous' in k:
        return ['Clinical waste specialist']
    if 'hygiene' in k:
        return ['Washroom hygiene company']
    return ['General waste company']


def waste_states(r):
    if r['group'] == 'National operators':
        return ['National']
    return [x.strip() for x in (r.get('states') or '').split(',') if x.strip()]


def waste_entry(r, facets):
    summary = ''
    if r.get('states'):
        summary += U.kv('States its page names', r['states'])
    if r.get('waste'):
        summary += U.kv('Waste its page names', r['waste'])
    more = ''
    if r.get('model'):
        more += U.kv('How it collects', r['model'])
    if r.get('containers'):
        more += U.kv('Containers', 'Its page says it supplies them')
    return U.item(r['name'], r['url'], tags=[r['kind']], summary=summary, more=more,
                  more_label='How it collects', facets=facets, acts=U.actions(r['url'], phone=r.get('phone')))


def waste_page(data, slug):
    rows = data['companies']
    national = sum(1 for r in rows if r['group'] == 'National operators')
    return grouped_page(
        path='/directory/' + slug,
        title='Clinical waste and sharps collectors for clinics',
        desc=('%d companies that collect sharps and clinical waste from small clinics in '
              'Australia, from national operators to local ones, by state.' % len(rows)),
        answer=('There are %d companies here, %d of them national. A general practice, '
                'dental, allied health, cosmetic or tattoo premises that produces sharps or '
                'clinical waste has to have it collected by a licensed operator, and these '
                'are companies whose own websites say they do that for small businesses. '
                'The list is strongest for Victoria, New South Wales and south east '
                'Queensland and thin elsewhere.' % (len(rows), national)),
        note=('General information, not advice or a recommendation. We have no affiliation '
              'with any company listed and none has paid to be here. Licensing is a matter '
              'for your state environment regulator, so ask any collector for its licence.'),
        meta='Directory · %d companies · checked %s' % (len(rows), data['checked']),
        crumb='Clinical waste collectors', groups=data['groups'], rows=rows, entry=waste_entry,
        noun='companies', placeholder='Company or state',
        links=[('By state', [(g, waste_state_path(g)) for g in WASTE_STATES])],
        figures=[(len(rows), 'companies'), (national, 'national operators'),
                 (sum(1 for r in rows if waste_kind(r) == ['Clinical waste specialist']),
                  'clinical waste specialists')],
        filters=[('states', 'Where its page says it collects', waste_states,
                  ['National', 'New South Wales', 'Victoria', 'Queensland', 'Western Australia',
                   'South Australia', 'Tasmania', 'ACT']),
                 ('kind', 'Kind of company', waste_kind,
                  ['Clinical waste specialist', 'Washroom hygiene company', 'General waste company'])],
        intro=('Who these are',
               'A business cannot use the council and pharmacy schemes that take household '
               'sharps, so a clinic arranges its own collection. Each entry is taken from the '
               'company’s own page: the states it names, the waste it takes and how it '
               'collects. Brokers are not listed.'),
        closing=('Missing, or out of date?',
                 'Local and regional operators are the hardest to find, and we expect many '
                 'are missing. If you run a collection service that should be here, or your '
                 'entry is wrong, [tell us](/contact) and we will add or correct it.',
                 'For households, the council by council answers are in the sharps lists '
                 'for %s, and the rest of the country is covered state by state in '
                 '[the sharps disposal guide](/learn/sharps-disposal-australia).'
                 % ', '.join('[%s](%s)' % x for x in sharps_regions()),
                 'Compiled by Good Practice Supply, an Australian supplier of medical '
                 'consumables. Checked %s.' % data['checked']))


# ------------------------------------------------------------ stoma associations

def stoma_entry(r, facets):
    return U.item(r['name'], r['url'],
                  summary=U.sites([{'label': None, 'address': r['address']}], 'Address')
                  + (U.kv('Post', r['postal']) if r.get('postal') else ''),
                  facets=facets, acts=U.actions(r['url'], phone=r.get('phone')))


def stoma_page(data, slug):
    rows = data['associations']
    return grouped_page(
        path='/directory/' + slug, title='Stoma associations in Australia',
        desc=('The %d stoma associations in Australia with their street addresses, by state: '
              'where members order and collect ostomy supplies. Checked %s.' % (len(rows), data['checked'])),
        answer=('%d stoma associations, each with its street address, from the Australian Council '
                'of Stoma Associations’ list.' % len(rows)),
        note='Opening hours are not listed. Call before you travel.',
        meta='%d associations · checked %s' % (len(rows), data['checked']),
        crumb='Stoma associations', groups=data['groups'], rows=rows, entry=stoma_entry,
        noun='associations', placeholder='Name, suburb or state', intro=None, expandable=False,
        closing=('Something wrong?',
                 'If an association has moved, [tell us](/contact) and we will fix it. The scheme that '
                 'pays for the products is in [Schemes that help pay for medical consumables]'
                 '(/directory/consumables-schemes).',
                 'Compiled by Good Practice Supply, an Australian supplier of medical consumables. '
                 'We are not connected with any association listed. Checked %s.' % data['checked']))


# ------------------------------------------------- clinical waste, state by state

WASTE_STATES = {'New South Wales': ('nsw', 'in New South Wales'), 'Victoria': ('vic', 'in Victoria'),
                'Queensland': ('qld', 'in Queensland'), 'South Australia': ('sa', 'in South Australia'),
                'Western Australia': ('wa', 'in Western Australia'), 'Tasmania': ('tas', 'in Tasmania')}


def waste_state_path(state):
    return '/directory/clinical-waste-collectors-' + WASTE_STATES[state][0]


def waste_state_rows(data, state):
    local = [dict(r, group='Named %s' % WASTE_STATES[state][1]) for r in data['companies']
             if state in waste_states(r)]
    national = [dict(r, group='National operators') for r in data['companies']
                if r['group'] == 'National operators']
    return local, national


def waste_state_page(data, state):
    code, inwhere = WASTE_STATES[state]
    local, national = waste_state_rows(data, state)
    rows = local + national
    rules = [r for r in load('sharps-rules-by-state.json')['pages']
             if r['group'] == state and r['kind'] in ('Clinical waste', 'Sharps')]
    after = ''
    if rules:
        after = U.prose('The rules %s' % inwhere, [
            '<p>%s, %s. %s</p>\n' % (U.xlink(r['url'], r['name']), E(r['publisher']), E(r.get('covers') or ''))
            for r in rules] + ['Every state is on [Rules for premises that use sharps, state by state]'
                               '(/directory/sharps-rules-by-state).'])
    others = [(g, waste_state_path(g)) for g in WASTE_STATES if g != state]
    title = 'Clinical waste collection %s' % inwhere
    return grouped_page(
        path=waste_state_path(state), title=title,
        desc=('Clinical waste and sharps collection for clinics %s: %d companies whose pages name the '
              'state and %d national operators. Checked %s.' % (inwhere, len(local), len(national), data['checked'])),
        answer=('%d companies whose own pages name %s, and %d that say they collect nationally.'
                % (len(local), state, len(national))),
        note='Not a recommendation. Ask any collector for its licence.',
        meta='%d companies · checked %s' % (len(rows), data['checked']),
        crumb='Clinical waste collection, %s' % state,
        groups=['Named %s' % inwhere, 'National operators'], rows=rows, entry=waste_entry,
        noun='companies', placeholder='Company or word', intro=None,
        filters=[('kind', 'Kind of company', waste_kind,
                  ['Clinical waste specialist', 'Washroom hygiene company', 'General waste company'])],
        related=RELATED.get('/directory/clinical-waste-collectors', []),
        links=[('Other states', others),
               ('The whole country', [('Clinical waste and sharps collectors for clinics',
                                       '/directory/clinical-waste-collectors')])],
        after=after,
        closing=('Something wrong?',
                 'If you run a collection service that should be here, [tell us](/contact).',
                 'Compiled by Good Practice Supply, an Australian supplier of medical consumables. '
                 'No company has paid to be listed. Checked %s.' % data['checked']))


def waste_state_meta(data):
    return [(waste_state_path(g), 'Clinical waste collection %s' % WASTE_STATES[g][1],
             'Companies that collect clinical waste and sharps from clinics %s.' % WASTE_STATES[g][1])
            for g in WASTE_STATES]


# ------------------------------------------------------- needle vending machines

def town_box(idle, label='Find a town'):
    """The box that narrows a long address list to one town. docs/directory.js
    filters every address list in the same section, or on the whole page when
    the box sits outside one."""
    return ('<div data-d="allbox" data-list>\n<label for="list-q">%s</label>\n'
            '<input data-d="listq" id="list-q" type="search" autocomplete="off" '
            'placeholder="Town or suburb">\n'
            '<p data-d="allhint" data-listhint data-idle="%s">%s</p>\n</div>\n' % (E(label), E(idle), E(idle)))


def machine_rows(data):
    """Every dispensing or vending machine the needle program data holds, by state."""
    out = {}
    def add(group, row, who):
        note = ((row.get('kind_note') or '') + ' ' + (row.get('label') or '')).lower()
        if 'machine' not in note and 'vending' not in note:
            return
        label = row.get('label') or who
        # A row from a state's town list says what kind of machine it is and
        # when, in the state's words. The older rows say only "vending machine".
        out.setdefault(group, []).append(dict(row, label=label,
                                              kind_note=row.get('kind_note') if row.get('town') else None))
    for r in data['services']:
        for s_ in r.get('sites') or []:
            add(r['group'], s_, r['name'])
    for group, L in (data.get('lists') or {}).items():
        for x in L['regions']:
            for o in x['outlets']:
                add(group, o, None)
    for group in out:
        seen, rows = set(), []
        for row in out[group]:
            if row['address'] not in seen:
                seen.add(row['address']); rows.append(row)
        out[group] = rows
    return out


def machines_page(data):
    path, title = '/directory/needle-vending-machines', 'Needle and syringe vending machines in Australia'
    by = machine_rows(data)
    total = sum(len(v) for v in by.values())
    # Most machines come from the states' own lists, which carry their own date.
    checked = data.get('lists_checked') or data.get('sites_checked', data['checked'])
    desc = ('%d needle and syringe vending and dispensing machines in Australia with street addresses, '
            'by state, for when the counter is closed. Checked %s.' % (total, checked))
    trail = [('Home', '/'), ('Directory', '/directory'), ('Needle vending machines', None)]
    m = ['<main>\n', page_head(trail, '%d machines · checked %s' % (total, checked), title,
                               '%d machines with a street address, from each service’s own site or the '
                               'state health department’s list. Most run 24 hours.' % total,
                               'Machines move and break down, so check the service’s page before you travel.')]
    blocks = [town_box('%d machines in %d states and territories.' % (total, len(by)), 'Find a machine by town')]
    for g in data['groups']:
        if g == 'National' or g not in NSP_STATES:
            continue
        rows = by.get(g)
        link = '[%s](%s)' % ('Needle exchange %s' % NSP_STATES[g][2], nsp_state_path(g))
        if rows:
            blocks.append('<section data-d="prose" id="%s" style="scroll-margin-top:136px">\n<h2 data-d="sec-h">%s '
                          '<span data-d="sec-n">%d</span></h2>\n%s<p data-d="lead">%s</p>\n</section>\n'
                          % (U.anchor(g), E(g), len(rows), U.sites(rows, 'Addresses'),
                             EL('Staffed outlets are on %s.' % link)))
        else:
            extra = (' WA Health lists free machines at hospitals in Busselton, Carnarvon, Esperance, Geraldton, '
                     'Kalgoorlie, Katanning, Northam and Tambellup, without street addresses.'
                     if g == 'Western Australia' else '')
            blocks.append(U.prose(g, ['We have no machine with a street address here yet.%s Staffed outlets '
                                      'are on %s.' % (extra, link)]))
    blocks.append(U.prose('Something wrong?', [
        'If a machine has moved or gone, [tell us](/contact) and we will fix it.',
        U.fine(NSP_US % checked)]))
    m.append('    <div data-d="shell" style="display:block">\n<div data-d="main">\n%s</div>\n    </div>\n\n' % ''.join(blocks))
    m.append('  </main>')
    return path, title, desc, ''.join(m), head(path, title, desc,
                                               [('Home', '/'), ('Directory', '/directory'), (title, path)])



def prose_section(heading, paras, shaded=False):
    return U.prose(heading, paras)


# ------------------------------------------------------ where unused supplies can go

def donate_entry(r, facets):
    more = ''
    if r.get('wont'):
        more += U.kv('What it will not take', r['wont'])
    more += U.kv('Expiry dates', r['expiry']) + U.kv('How to offer something', r['how'])
    more += U.kv('Where it goes', r['goes'])
    if r.get('note'):
        more += U.fine(r['note'])
    return U.item(r['name'], r['url'], tags=[r['kind']], meta=r['where'],
                  summary=U.kv('What its page says it takes', r['takes']),
                  more=more, more_label='What it refuses, expiry dates and how to offer', facets=facets,
                  acts=U.actions(r['url'], phone=r.get('phone')))


def donate_page(data, slug):
    rows = data['organisations']
    public = sum(1 for r in rows if r['group'] == data['groups'][0])
    med = data['medicines']
    skipped = data['not_listed']
    after = prose_section('What none of them will take', [
        'Medicines. Every organisation here that publishes a list rules them out. Unwanted and '
        'out of date medicines go back to a pharmacy, through the Return Unwanted Medicines '
        'scheme, whose site says:',
        '<span style="display:block;padding-left:16px;border-left:3px solid #C4C4C2">&ldquo;%s&rdquo; %s</span>'
        % (E(med['quote']), out_link(med['url'], med['name'])),
        'Used sharps. A needle or lancet that has been used is waste, not a donation. Where a '
        'full sharps container goes depends on where you live: see '
        '[sharps disposal, state by state](/learn/sharps-disposal-australia), or the council '
        'lists for %s.' % ', '.join('[%s](%s)' % x for x in sharps_regions()),
        'Opened single-use items. A dressing or syringe out of its wrapper is no longer '
        'sterile, and nobody here will take one. Tape is the exception at one organisation, '
        'which accepts part rolls.',
        'Stoma bags are the hard one. We found no organisation whose site says it takes back '
        'unused stoma bags. The one place that takes stoma hygiene supplies lists two-piece '
        'bags among the things it does not want. If you have unused appliances, your stoma '
        'association is the place to ask.'])
    after += prose_section('The rules on expiry dates do not agree', [
        'One organisation says most of what it receives is past its date and takes it anyway. '
        'Another takes nothing more than six months past. A third wants at least six months '
        'left. A wildlife organisation takes expired supplies because an animal carer can '
        'still use them. Each entry above gives that organisation’s own rule. Check the '
        'dates on what you have before you fill in a form.',
        'Nearly all of them want to be asked first, through a form, an email or a call. Send '
        'nothing unannounced. An unsuitable parcel costs a volunteer organisation money to '
        'throw away.'], shaded=True)
    return grouped_page(
        path='/directory/' + slug,
        title='Where to donate unused medical supplies in Australia',
        desc=('%d Australian organisations whose own websites say they take unused medical '
              'supplies, what each will and will not accept, and how to offer them.' % len(rows)),
        answer=('There are %d organisations here, and %d say plainly that an individual can '
                'donate. The rest take supplies from clinics and businesses, or do not say. '
                'Almost all want an offer form first, none takes medicines, and their rules on '
                'expiry dates differ.' % (len(rows), public)),
        note=('General information, not advice or a recommendation. We have no affiliation '
              'with any organisation listed. Each one decides what it can use, so ask before '
              'you send anything.'),
        meta='Directory · %d organisations · checked %s' % (len(rows), data['checked']),
        crumb='Donating unused supplies', groups=data['groups'], rows=rows, entry=donate_entry,
        noun='organisations', placeholder='Dressings, gloves, a place',
        figures=[(len(rows), 'organisations'), (public, 'say an individual can donate'),
                 (0, 'take medicines')],
        intro=('Who these are',
               'Australian organisations whose own websites say they accept unused medical '
               'supplies. Each entry gives what its page says it takes, what it refuses, its '
               'rule on expiry dates and how to offer something. They are grouped by who can '
               'donate.'),
        after=after,
        closing=('Looked at and not listed',
                 'We read the sites of %s and %s and found nothing on them saying they accept '
                 'donated medical supplies, so they are not listed. Two other organisations '
                 'could not be read on the day.' % (', '.join(skipped[:-1]), skipped[-1]),
                 'If you run an organisation that takes unused supplies and should be here, or '
                 'your entry is wrong, [tell us](/contact) and we will add or correct it.',
                 'Compiled by Good Practice Supply, an Australian supplier of medical '
                 'consumables. Checked %s.' % data['checked']))


# ------------------------------------------------ schemes that help pay for consumables

def quoted(label, text):
    return U.quote(label, text)


def scheme_entry(r, facets):
    more = U.kv('How it works', r['how']) + U.kv('How to apply', r['apply'])
    if r.get('amount'):
        more += U.quote('In its own words', r['amount'])
    if r.get('phone'):
        more += U.kv('Phone, as published', r['phone'])
    if r.get('note'):
        more += U.fine(r['note'])
    return U.item(r['name'], r['url'], meta=r['run_by'],
                  summary=U.kv('What it covers', r['covers']) + U.kv('Who can get it', r['who']),
                  more=more, more_label='How it works and how to apply', facets=facets,
                  acts=U.actions(r['url'], 'Official page', r.get('phone')))


def schemes_page(data, slug):
    rows = data['schemes']
    national = sum(1 for r in rows if r['group'] == 'Australia wide')
    gone = data['none_found']
    left = data['left_out']
    after = prose_section('Checked and left out', [
        'Five schemes that are often listed beside these do not pay for consumables on the '
        'pages we read, so they are not above: '
        + '; '.join('%s, which is %s' % (x['name'], x['why']) for x in left) + '.',
        'We found no state scheme for consumables in %s. South Australia’s own continence '
        'page points only to the Commonwealth payment and the NDIS.' % ' or '.join(gone)], shaded=True)
    return grouped_page(
        path='/directory/' + slug,
        title='Schemes that help pay for medical consumables',
        desc=('%d Australian government schemes that subsidise or supply consumables used at '
              'home: who each one is for, what it covers and how to apply.' % len(rows)),
        answer=('There are %d schemes here, %d of them national. Between them they cover '
                'diabetes consumables, stoma appliances, continence products, dressings for '
                'one skin condition and supplies for veterans. Most need a health professional '
                'to sign or apply, and most will not pay for something another scheme already '
                'covers.' % (len(rows), national)),
        note=('General information, not advice. We have no connection with any scheme. '
              'Eligibility is summarised here and the scheme’s own page, linked from each '
              'entry, is the authority. Amounts are quoted as the page printed them on the '
              'date shown and change from year to year.'),
        meta='Directory · %d schemes · checked %s' % (len(rows), data['checked']),
        crumb='Schemes for consumables', groups=data['groups'], rows=rows, entry=scheme_entry,
        noun='schemes', placeholder='Diabetes, stoma, continence',
        figures=[(len(rows), 'schemes'), (national, 'Australia wide'),
                 (len(rows) - national, 'run by a state or territory')],
        intro=('What these are',
               'Government schemes that meet part of the cost of everyday consumables, each '
               'run by a different department. Each entry is taken from the scheme’s own '
               'official page: who runs it, what it covers, who can get it and how to apply.',
               'Most exclude a person who is funded for the same product elsewhere. If you '
               'might qualify for more than one, ask the health professional who would sign '
               'the form which one to use.'),
        after=after,
        closing=('Missing, or out of date?',
                 'Rules and rates change, usually on 1 July or 1 January. If something here is '
                 'out of date, or a scheme is missing, [tell us](/contact) and we will correct it.',
                 'For people who would rather talk to somebody who has been through it, the '
                 '[support organisations](/directory/support-organisations) list has a group '
                 'for most of the conditions these schemes cover.',
                 'Compiled by Good Practice Supply, an Australian supplier of medical '
                 'consumables. Checked %s.' % data['checked']))


# ---------------------------------------------- rules for premises that use sharps

def rule_entry(r, facets):
    more = ''
    if r.get('names'):
        more += U.kv('It names', '; '.join(r['names']))
    if r.get('registration'):
        more += U.quote('On registering', r['registration'])
    if r.get('sharps'):
        more += U.quote('On sharps', r['sharps'])
    if r.get('note'):
        more += U.fine(r['note'])
    if r.get('dated'):
        more += U.fine('The page is dated %s.' % r['dated'])
    return U.item(r['name'], r['url'], tags=[r['kind']], meta=r['publisher'],
                  summary=U.para(r['covers']), more=more, facets=facets,
                  acts=U.actions(r['url'], 'Official page'))


def rules_page(data, slug):
    rows = data['pages']
    order = {'Businesses that pierce the skin': 0, 'Clinical waste': 1, 'Sharps': 2}
    for i, r in enumerate(rows):
        r['sort'] = '%d %02d' % (order[r['kind']], i)
    nat = ''.join(
        '<p>%s, %s. %s</p>\n' % (U.xlink(n['url'], n['name']), E(n['publisher']), E(n['covers']))
        for n in data['national'])
    after = U.prose('National documents', [nat])
    after += prose_section('The pages do not agree on the container standard', [
        'Three of the official pages above name the Australian standards for sharps containers '
        'as AS 4031 and AS/NZS 4261. Tasmania’s tattooing guidelines, reissued in October 2026, '
        'name AS 23907:2023 instead. We could not read the Standards Australia catalogue to '
        'confirm which is current, so we do not say. If your state’s rules name a standard, '
        'ask whoever supplies your containers which one they are certified to.',
        'Registration is not uniform either. New South Wales and Tasmania say a business '
        'registers with its local council. Western Australia says it notifies the local '
        'government. The ACT and the Northern Territory license or register through the '
        'territory government. Victoria and Queensland state a requirement without saying on '
        'the page who issues it, and South Australia’s page describes no registration step.'],
        shaded=True)
    return grouped_page(
        path='/directory/' + slug,
        title='Rules for premises that use sharps, state by state',
        desc=('The official pages in each state and territory for businesses that use needles: '
              'skin penetration rules, clinical waste and sharps. %d pages.' % len(rows)),
        answer=('Every state and territory has rules for businesses that pierce the skin, and '
                'separate rules for the clinical waste they produce, and they sit on different '
                'websites run by different agencies. This page links the %d official pages we '
                'could find and read, with what each covers. It is a signpost, not a summary of '
                'the law.' % len(rows)),
        note=('General information, not legal advice. Each page linked here is the authority '
              'and this page is not. Rules change, and some of the official pages are old. '
              'Your council’s environmental health officer or your state health department '
              'can tell you what applies to your premises.'),
        meta='Directory · %d official pages · checked %s' % (len(rows), data['checked']),
        crumb='Rules for premises that use sharps', groups=data['groups'], rows=rows, entry=rule_entry,
        noun='official pages', placeholder='Tattoo, clinical waste, a law',
        figures=[(len(rows), 'official pages'), (len(set(r['group'] for r in rows)), 'states and territories'),
                 (len(data['national']), 'national documents')],
        filters=[('kind', 'What the page is about', lambda r: [r['kind']],
                  ['Businesses that pierce the skin', 'Clinical waste', 'Sharps'])],
        sort_key=lambda r: r['sort'],
        intro=('Who this is for',
               'For anybody who opens premises where a needle goes into skin: a tattoo or '
               'piercing studio, a cosmetic practice, an acupuncture practice, a small clinic. '
               'For each state and territory this lists the official pages on skin penetration, '
               'clinical waste and sharps, with a sentence from each in its own words.',
               'Who collects the waste is a separate list: '
               '[clinical waste and sharps collectors](/directory/clinical-waste-collectors).'),
        after=after,
        closing=('Missing, or out of date?',
                 'If a page here has moved or been replaced, or you know of an official page we '
                 'missed, [tell us](/contact) and we will correct it.',
                 'What a sharps container is and what goes in one is covered in '
                 '[Sharps disposal, state by state](/learn/sharps-disposal-australia), which is '
                 'written for households.',
                 'Compiled by Good Practice Supply, an Australian supplier of medical '
                 'consumables. Checked %s.' % data['checked']))


# ------------------------------------------ needle and syringe programs, by state
#
# Added on 7 December 2026 at the owner's request. These pages list public
# health services, not products, and three things are held to here that the
# other lists do not need:
#
#   - Titles, headings and descriptions name the services, never a drug. Where
#     a service's own page says it sees people who inject steroids, peptides or
#     other performance and image enhancing drugs, the entry quotes it. Nothing
#     is written to rank for a medicine.
#   - Nothing about how to inject, where, with what gauge for which substance,
#     or how much. Some of the services publish that. We link to the service
#     and stop.
#   - The business does not supply any medicine, and the page says so.

NSP_FILE = 'needle-syringe-programs.json'
NSP_BASE = 'needle-and-syringe-programs'
NSP_STATES = {
    'New South Wales': ('nsw', 'New South Wales', 'in New South Wales'),
    'Victoria': ('vic', 'Victoria', 'in Victoria'),
    'Queensland': ('qld', 'Queensland', 'in Queensland'),
    'Western Australia': ('wa', 'Western Australia', 'in Western Australia'),
    'South Australia': ('sa', 'South Australia', 'in South Australia'),
    'Tasmania': ('tas', 'Tasmania', 'in Tasmania'),
    'Australian Capital Territory': ('act', 'the ACT', 'in the ACT'),
    'Northern Territory': ('nt', 'the NT', 'in the NT'),
}
NSP_PLACES_HEAD = 'Where to go'
NSP_PROGRAM_HEAD = 'The government program and its outlet finder'
NSP_OTHER_HEAD = 'Other services'
NSP_KIND_HEADS = [
    (NSP_PROGRAM_HEAD, ('State program', 'Outlet finder')),
    (NSP_OTHER_HEAD, ('Supervised injecting service', 'Fixed-site service', 'Peer organisation',
                      'Information service')),
]
NSP_NOTE = ('Hours change, so check the service’s page or call before you travel. '
            'In an emergency call 000.')
# The towns people search for, in the order the page names them.
NSP_TOWNS = {
    'New South Wales': 'Sydney, Kings Cross, Surry Hills, Redfern, Marrickville, Brookvale, St Leonards, Caringbah and Wollongong',
    'Victoria': 'Melbourne, Richmond, Collingwood, Footscray, Prahran, Frankston and Geelong',
    'Queensland': 'Brisbane, Southport, Burleigh Heads, Redcliffe, Caboolture, Maroochydore, Townsville and Cairns',
    'Western Australia': 'Perth, Fremantle, Mandurah, Bunbury, Albany, Kalgoorlie, Geraldton and Broome',
    'South Australia': 'Adelaide, Port Adelaide, Elizabeth, Noarlunga, Mount Gambier, Port Augusta, Whyalla and Port Lincoln',
    'Tasmania': 'Hobart, Glenorchy, Launceston, Burnie and Devonport',
    'Australian Capital Territory': 'Canberra City and Phillip',
    'Northern Territory': 'Darwin, Palmerston, Alice Springs, Katherine and Tennant Creek',
}
NSP_US = ('Compiled by Good Practice Supply, an Australian supplier of medical consumables. '
          'We are not connected with any service listed. Our range is consumables. We do not '
          'supply any medicine, and nothing on this page is advice about using one. Checked %s.')


def nsp_data():
    """The list, or None while its data file has not been reviewed and added.

    The generator was written before the data was ready. Until the file is in
    gen/data/ nothing is built, nothing is listed and nothing breaks.
    """
    return load(NSP_FILE) if (DATA / NSP_FILE).exists() else None


NSP_FIRST = ('State program', 'Outlet finder')
NSP_SAYS = 'Mentions performance and image enhancing drugs'
NSP_PLACES = ('Fixed-site service', 'Supervised injecting service')
NSP_KINDS = ['State program', 'Outlet finder', 'Supervised injecting service', 'Fixed-site service',
             'Peer organisation', 'Information service']


def nsp_kind(r):
    return [r['kind']]


def nsp_says(r):
    return [NSP_SAYS] if r.get('pied') else []


def nsp_entry(r, facets, brief=False, feature=None):
    """One service. brief is the one line version used on the national page."""
    first = r['kind'] in NSP_FIRST
    meta = ' · '.join(x for x in (r.get('run_by') if r.get('run_by') != r['name'] else None,
                                  r.get('where')) if x)
    sites = r.get('sites') or []
    summary = U.sites(sites, 'Addresses' if len(sites) > 1 else 'Address') if sites else ''
    summary += U.para(r['offers']) if r.get('offers') else ''
    if r.get('pied') and 'stay safer and monitor' not in r['pied']:
        summary += U.quote('On steroids and other performance and image enhancing drugs', r['pied'])
    place = None
    if not sites and r['kind'] in NSP_PLACES and r.get('where') and 'wide' not in r['where'].lower():
        place = '%s, %s' % (r['name'], r['where'])
    acts = U.actions(r['url'], phone=r.get('phone'), place=place)
    if brief:
        return U.item(r['name'], r['url'], tags=[(r['kind'], 'strong' if first else '')], meta=meta,
                      summary=summary, facets=facets, acts=acts, index=False)
    more = ''
    if r.get('pied_note'):
        more += U.fine(r['pied_note'])
    if r.get('access'):
        more += U.kv('Access', r['access'])
    if r.get('outlets'):
        more += U.kv('Outlets', r['outlets'])
    if r.get('quote') and not any(t in r['quote'].lower() for t in ('prevent the spread', 'reduces the risk', 'prevent and reduce', 'reduces the spread', 'reduce infections', 'prevents deaths', 'aims to minimise', 'reducing the health risks', 'aims to reduce the risk of transmission', 'to reduce and minimise the spread', 'aims to reduce the transmission', 'reducing the risks associated with substance use', 'aimed at preventing the transmission', 'aims to reduce the incidence')):
        more += U.quote('In its own words', r['quote'])
    if r.get('limits'):
        more += U.quote('A limit the page states', r['limits'])
    if r.get('note'):
        more += U.fine(r['note'])
    if r.get('sites_note'):
        more += U.fine(r['sites_note'])
    tail = []
    if r.get('phone'):
        tail.append('Phone as published: %s.' % r['phone'])
    if r.get('dated'):
        tail.append('The page is dated %s.' % r['dated'])
    if tail:
        more += U.fine(' '.join(tail))
    return U.item(r['name'], r['url'], tags=[(r['kind'], 'strong' if first else '')], meta=meta,
                  summary=summary, more=more, facets=facets, acts=acts,
                  feature=first if feature is None else feature)


def nsp_state_path(group):
    return '/directory/%s-%s' % (NSP_BASE, NSP_STATES[group][0])


def nsp_pied_services(data, group=None):
    return [r for r in data['services'] if r.get('pied') and (group is None or r['group'] == group)]


def nsp_state_page(data, group):
    code, short, inwhere = NSP_STATES[group]
    rows = [r for r in data['services'] if r['group'] == group]
    national = [r for r in data['services'] if r['group'] == 'National']
    path = nsp_state_path(group)
    title = 'Needle exchange %s' % inwhere
    n = len(rows)
    order = {k: i for i, (_, kinds) in enumerate(NSP_KIND_HEADS) for k in kinds}
    kind_rank = {'State program': 0, 'Outlet finder': 1}
    regrouped = []
    for r in rows:
        head_for = NSP_PLACES_HEAD if r.get('sites') else next(
            h for h, kinds in NSP_KIND_HEADS if r['kind'] in kinds)
        regrouped.append(dict(r, group=head_for))
    heads = [h for h in (NSP_PLACES_HEAD, NSP_PROGRAM_HEAD, NSP_OTHER_HEAD)
             if any(r['group'] == h for r in regrouped)]
    listed = (data.get('lists') or {}).get(group)
    places = sum(len(r.get('sites') or []) for r in rows) + (
        sum(len(x['outlets']) for x in listed['regions']) if listed else 0)
    towns = NSP_TOWNS.get(group, '')
    checked = data.get('sites_checked', data['checked'])
    answer = ('%d needle and syringe program addresses %s, including %s.' % (places, inwhere, towns)
              if places > 2 else '%d needle and syringe program addresses %s: %s.' % (places, inwhere, towns))
    intro = None
    after = ''
    if listed:
        total = sum(len(x['outlets']) for x in listed['regions'])
        body = ['<p data-d="lead">From %s, %s.%s</p>\n'
                % (U.xlink(listed['source'], 'the list published by ' + listed['publisher']),
                   E(listed.get('when') or 'dated %s' % listed['dated']),
                   ' ' + E(listed['note']) if listed.get('note') else '')]
        if listed.get('by_town'):
            n_towns = len(set(o['town'] for x in listed['regions'] for o in x['outlets']))
            idle = '%d outlets in %d towns and suburbs.' % (total, n_towns)
            body.append(town_box(idle))
        body += [U.sites(x['outlets'], x['name']) for x in listed['regions']]
        after = ('<section data-d="prose" id="full-list" style="scroll-margin-top:136px">\n<h2 data-d="sec-h">%s '
                 '<span data-d="sec-n">%d</span></h2>\n%s</section>\n' % (E(listed['title']), total, ''.join(body)))
    if national:
        links = ['<p>%s, %s. %s</p>\n' % (U.xlink(r['url'], r['name']), E(r['run_by']), E(r.get('offers') or ''))
                 for r in national]
        after += U.prose('National finders', links + [
            'Every other state and territory is on '
            '[Needle exchange programs in Australia](/directory/%s).' % NSP_BASE])
    others = [(NSP_STATES[g][1][:1].upper() + NSP_STATES[g][1][1:], nsp_state_path(g))
              for g in data['groups'] if g in NSP_STATES and g != group
              and any(r['group'] == g for r in data['services'])]
    desc = 'Needle exchange and syringe program addresses %s, with maps: %s.' % (inwhere, towns)
    if len(desc) > 170:
        desc = 'Needle exchange addresses %s, with maps: %s.' % (inwhere, towns)
    return grouped_page(
        path=path, title=title, desc=desc, answer=answer, note=NSP_NOTE,
        meta='%d addresses · %s' % (places, 'updated %s' % data['lists_checked']
                                    if listed and listed.get('when') and data.get('lists_checked')
                                    else 'checked %s' % checked),
        crumb='Needle exchange, %s' % short,
        groups=heads, rows=regrouped, entry=nsp_entry,
        sort_key=lambda r: (kind_rank.get(r['kind'], 2), (r.get('run_by') or '').startswith('Listed by'),
                            r['name'].lower()),
        noun='services', placeholder='Name, suburb or word',
        filters=[('kind', 'Kind of service', nsp_kind,
                  [k for k in NSP_KINDS if any(r['kind'] == k for r in rows)]),
                 ('says', 'What its page says', nsp_says, [NSP_SAYS])],
        feature_groups=(NSP_PROGRAM_HEAD,),
        related=RELATED['nsp'] + ['/directory/' + x for x in STATE_SHARPS.get(code, [])],
        links=[('Other states and territories', others),
               ('The whole country', [('Needle exchange programs in Australia', '/directory/' + NSP_BASE)])],
        intro=intro, after=after,
        closing=('Something wrong?',
                 'If a service has moved or closed, [tell us](/contact) and we will fix it.',
                 NSP_US % checked))


def nsp_national_page(data):
    path = '/directory/' + NSP_BASE
    title = 'Needle exchange programs in Australia'
    rows = data['services']
    national = sorted([r for r in rows if r['group'] == 'National'], key=lambda r: r['name'].lower())
    states = [g for g in data['groups'] if g != 'National' and any(r['group'] == g for r in rows)]
    total = len(rows)
    with_program = sum(1 for g in states if any(r['group'] == g and r['kind'] == 'State program' for r in rows))
    answer = ('Needle and syringe programs are run state by state, and each state and territory '
              'publishes its own page about its program. This page links the national finders '
              'and, for each of the %s states and territories, the program’s page and its outlet '
              'list or finder. A page for each state then lists the supervised injecting services, peer '
              'organisations and fixed-site services we could find and read: %d services in all.'
              % ({8: 'eight'}.get(with_program, str(with_program)), total))
    desc = ('Needle and syringe programs, supervised injecting services and peer organisations '
            'in every Australian state and territory, each from its own page. %d services.' % total)
    trail = [('Home', '/'), ('Directory', '/directory'), ('Needle and syringe programs', None)]
    m = ['<main>\n']
    a = m.append
    a(page_head(trail, 'Directory · %d services · checked %s' % (total, data['checked']),
                title, answer, NSP_NOTE))

    def facets(r):
        return {'kind': nsp_kind(r), 'says': nsp_says(r)}

    def count(fn, v):
        return sum(1 for r in rows if v in fn(r))

    side = U.sidebar(
        'services', total, placeholder='Name, suburb or word',
        filters=[('kind', 'Kind of service', [(k, count(nsp_kind, k)) for k in NSP_KINDS]),
                 ('says', 'What its page says', [(NSP_SAYS, count(nsp_says, NSP_SAYS))])],
        nav=[('National finders', 'national', len(national))]
            + [(g, U.anchor(g), sum(1 for r in rows if r['group'] == g)) for g in states],
        links=related_links(RELATED['nsp']), expandable=False)

    blocks = [U.stats([(total, 'services'), (with_program, 'state and territory programs'),
                       (count(nsp_kind, 'Outlet finder'), 'outlet lists and finders'),
                       (count(nsp_kind, 'Fixed-site service'), 'fixed-site services')]),
              U.about('What is listed here, and how it was made', [
        'A needle and syringe program supplies sterile injecting equipment and takes used '
        'equipment back for disposal. Most are run or funded by a state or territory health '
        'department, through hospitals, community health services, peer organisations and '
        'pharmacies. Some people call them needle exchanges.',
        'For each state and territory we looked for the government’s own page about its '
        'program, the outlet finder or list, any medically supervised injecting service, the '
        'peer organisation, and fixed-site services that have a page of their own. Every '
        'entry is taken from that page, read on %s, and links to it.' % data['checked'],
        'Where a service prints the street address of a place you can walk into, the entry '
        'gives it, copied from the service’s own site. The pages for New South Wales, '
        'Victoria, Queensland, South Australia and Tasmania also carry the outlets the state '
        'health department lists, without the pharmacies. Hours are as printed and change, '
        'so check the service’s page or call before you travel.'])]

    tiles = []
    for g in states:
        mine = [r for r in rows if r['group'] == g]
        rest = sum(1 for r in mine if r['kind'] not in NSP_FIRST)
        tiles.append((nsp_state_path(g), '%d services' % len(mine), g,
                      'The program, its outlet list%s' % (' and %d more' % rest if rest else '')))
    blocks.append('<section data-d="prose" id="states" style="scroll-margin-top:136px">\n'
                  '<h2 data-d="sec-h">Choose a state or territory</h2>\n'
                  '<p data-d="lead">Each has a page of its own with the full detail for every service: '
                  'access, outlets and what the service says in its own words.</p>\n%s</section>\n'
                  % U.tiles(tiles))
    if national:
        blocks.append(U.section('National finders', [nsp_entry(r, facets(r), feature=True) for r in national],
                                key='national', feature=True))
    for g in states:
        mine = sorted([r for r in rows if r['group'] == g],
                      key=lambda r: (NSP_KINDS.index(r['kind']), r['name'].lower()))
        blocks.append(U.section(g, [nsp_entry(r, facets(r), brief=True) for r in mine],
                                aside=('Full detail for %s' % NSP_STATES[g][1], nsp_state_path(g))))
    blocks.append(U.empty('services'))

    pied = nsp_pied_services(data)
    if pied:
        names = []
        for r in sorted(pied, key=lambda r: (data['groups'].index(r['group']), r['name'].lower())):
            where = 'National' if r['group'] == 'National' else NSP_STATES[r['group']][1]
            names.append('%s (%s)' % (r['name'], where))
        blocks.append(U.prose('Performance and image enhancing drugs', [
            'Some of these pages mention people who inject steroids, peptides or other '
            'performance and image enhancing drugs. A few describe a service for them, some '
            'list an equipment pack, and some only point elsewhere. The entry on the state page '
            'quotes the words so you can see which. Where a page does not mention them, we have '
            'not assumed anything either way, so ask the service.',
            'On %s the pages that mentioned them were: %s.' % (data['checked'], ', '.join(names)),
            'Queensland’s program page says its outlets are not funded to supply equipment for '
            'injecting medical, cosmetic or therapeutic substances. The entry quotes it.'
            if any(r.get('limits') and r['group'] == 'Queensland' and r['kind'] == 'State program' for r in rows) else
            'Good Practice Supply does not supply any medicine.']))
    blocks.append(U.related(related_rows(RELATED['nsp'])))
    blocks.append(U.prose('Missing, or out of date?', [
        'If a service here has moved, closed or changed, or you run a service that belongs on '
        'one of these pages, [tell us](/contact) and we will correct it. A service that asks to '
        'be removed is removed.',
        'Where a full sharps container goes is a separate question, answered council by council '
        'in [Sharps disposal, state by state](/learn/sharps-disposal-australia).',
        U.fine(NSP_US % data['checked'])]))
    a(U.shell(side, blocks))
    a('  </main>')
    return path, title, desc, ''.join(m), head(path, title, desc,
                                               [('Home', '/'), ('Directory', '/directory'), (title, path)])


def nsp_pages(data):
    states = [g for g in data['groups'] if g != 'National' and any(r['group'] == g for r in data['services'])]
    return [nsp_national_page(data)] + [nsp_state_page(data, g) for g in states]


def nsp_page_meta(data):
    """Path, title and one line for each state page, for the sitemap and llms.txt."""
    out = []
    for g in data['groups']:
        if g == 'National' or not any(r['group'] == g for r in data['services']):
            continue
        out.append((nsp_state_path(g), 'Needle exchange %s' % NSP_STATES[g][2],
                    'Needle and syringe program addresses %s, with maps.' % NSP_STATES[g][2]))
    return out


# ----------------------------------------------------------------------- the hub

# Every directory that is live: path, name, one line, and the count shown on its card.
def listing():
    support = load('support-organisations.json')
    travel = load('flying-with-needles.json')
    wound = load('wound-care-services.json')
    waste = load('clinical-waste-collectors.json')
    donate = load('donate-medical-supplies.json')
    schemes = load('consumables-schemes.json')
    rules = load('sharps-rules-by-state.json')
    nsp = nsp_data()
    out = [
    ]
    for slug, c in SHARPS_REGIONS.items():
        d = load(c['file'])
        out.append(('/directory/' + slug, c['title'],
                    'Where household sharps go in each %s council area, from each council’s own page.'
                    % c['short'], '%d councils' % len(d['councils']), d['checked']))
    act = load('sharps-canberra.json')
    out.append(('/directory/' + CANBERRA, CANBERRA_TITLE,
                'The places the ACT Government lists for dropping off household sharps, with addresses.',
                '%d drop-off points' % len(act['entry']['places']), act['checked']))
    out += [
        ('/directory/support-organisations', 'Patient and carer support organisations',
         'Australian support organisations for people who manage treatment at home, '
         'grouped by condition.',
         '%d organisations' % len(support['organisations']), support['checked']),
        ('/directory/flying-with-needles', 'Flying with needles: what each airline says',
         'What airlines and Australian screening rules say about needles and syringes in '
         'the cabin, in their own words.',
         '%d airlines' % len(travel['airlines']), travel['checked']),
        ('/directory/wound-care-services', 'Private wound care services in Australia',
         'Private wound nurses, nurse practitioners and wound clinics that can be contacted '
         'directly, by state.',
         '%d services' % len(wound['services']), wound['checked']),
        ('/directory/clinical-waste-collectors', 'Clinical waste and sharps collectors for clinics',
         'Companies that collect sharps and clinical waste from small clinics, by state.',
         '%d companies' % len(waste['companies']), waste['checked']),
        ('/directory/stoma-associations', 'Stoma associations in Australia',
         'Every stoma association in Australia with its street address, by state.',
         '%d associations' % len(load('stoma-associations.json')['associations']),
         load('stoma-associations.json')['checked']),
        ('/directory/donate-medical-supplies', 'Where to donate unused medical supplies',
         'Organisations that take unused dressings, syringes, gloves and other supplies, '
         'and what each will accept.',
         '%d organisations' % len(donate['organisations']), donate['checked']),
        ('/directory/consumables-schemes', 'Schemes that help pay for medical consumables',
         'Government schemes that subsidise or supply consumables used at home, and how to '
         'apply for each.',
         '%d schemes' % len(schemes['schemes']), schemes['checked']),
        ('/directory/sharps-rules-by-state', 'Rules for premises that use sharps, state by state',
         'The official pages on skin penetration, clinical waste and sharps for businesses in '
         'each state and territory.',
         '%d official pages' % len(rules['pages']), rules['checked']),
    ]
    if nsp:
        out.append(
            ('/directory/' + NSP_BASE, 'Needle exchange programs in Australia',
             'Needle and syringe programs, supervised injecting services and peer organisations '
             'in each state and territory, from each service’s own page.',
             '%d services' % len(nsp['services']), nsp['checked']))
        out.append(
            ('/directory/needle-vending-machines', 'Needle and syringe vending machines in Australia',
             'Vending and dispensing machines with street addresses, by state.',
             '%d machines' % sum(len(v) for v in machine_rows(nsp).values()),
             nsp.get('lists_checked') or nsp.get('sites_checked', nsp['checked'])))
    return out


# The hub sorts the lists by who is looking, because fourteen equal cards in the
# order they were written told nobody where to start.
HUB_GROUPS = [
    ('Sharps disposal, council by council', lambda p: p.startswith('/directory/sharps-disposal-'),
     'Where a full sharps container goes in each council area, from each council’s own page.'),
    ('Services and support', lambda p: p in ('/directory/' + NSP_BASE, '/directory/needle-vending-machines',
                                             '/directory/wound-care-services',
                                             '/directory/stoma-associations',
                                             '/directory/support-organisations'), ''),
    ('Paying for supplies, passing them on, and travelling',
     lambda p: p in ('/directory/consumables-schemes', '/directory/donate-medical-supplies',
                     '/directory/flying-with-needles'), ''),
    ('For clinics and studios', lambda p: p in ('/directory/clinical-waste-collectors',
                                                '/directory/sharps-rules-by-state'), ''),
]


HUB_ICONS = [('sharps-disposal-', 'container'), ('needle-and-syringe', 'pin'), ('needle-vending', 'pin'),
             ('stoma', 'people'), ('wound-care', 'plus'),
             ('support-organisations', 'people'), ('consumables-schemes', 'coin'),
             ('donate-medical', 'box'), ('flying-with', 'plane'), ('clinical-waste', 'truck'),
             ('sharps-rules', 'doc')]


HUB_TITLE = 'Sharps disposal and health services directory'
HUB_DESCRIPTION = ('Find household sharps disposal by suburb or postcode in Australia. '
                   'Search for needle exchanges, wound care services and clinical waste collectors.')


def hub_page():
    path, title, desc = '/directory', HUB_TITLE, HUB_DESCRIPTION
    trail = [('Home', '/'), ('Directory', None)]
    m = ['<main>\n']
    a = m.append
    rows = listing()
    a(page_head(trail, 'Directory · %d lists' % len(rows), 'Find sharps disposal and health services',
                'Look up your council or search for needle exchanges, clinical waste collectors '
                'and wound care services across Australia.',
                'Every entry links to the organisation’s own page. Nothing is rated or ranked.'))
    idle = 'Search %d lists by name or place.' % len(rows)
    blocks = ['<div data-d="searches">\n' + U.finder() +
              '<div data-d="allbox">\n<label for="dir-all">Search all services</label>\n'
              '<input data-d="allq" id="dir-all" type="search" autocomplete="off" '
              'aria-controls="dir-all-matches" aria-describedby="dir-all-hint" '
              'placeholder="Council, service, suburb or airline">\n'
              '<p id="dir-all-hint" role="status" data-d="allhint" data-idle="%s">%s</p>\n'
              '<div id="dir-all-matches" data-d="results"></div>\n</div>\n</div>\n'
              % (E(idle), E(idle))]
    placed = set()
    for name, belongs, lead in HUB_GROUPS:
        mine = [r for r in rows if belongs(r[0])]
        placed.update(r[0] for r in mine)
        if not mine:
            continue
        short = name.startswith('Sharps disposal')
        blocks.append(
            '<section data-d="prose" id="%s" style="scroll-margin-top:136px">\n<h2 data-d="sec-h">%s '
            '<span data-d="sec-n">%d</span></h2>\n%s%s</section>\n'
            % (U.anchor(name), E(name), len(mine),
               '<p data-d="lead">%s</p>\n' % E(lead) if lead else '',
               U.tiles([(href, count if short else '%s · checked %s' % (count, checked),
                         next(n for n, h in sharps_regions() if h == href) if short else label,
                         'Checked %s' % checked if short else line,
                         next(ico for key, ico in HUB_ICONS if key in href),
                         None if short else head_photo(href + ' ' + label))
                        for href, label, line, count, checked in mine], wide=not short)))
    assert len(placed) == len(rows), 'a list is missing from HUB_GROUPS: %s' % (
        sorted(set(r[0] for r in rows) - placed))

    blocks.append(U.prose('How these lists are made', [
        'Every entry comes from the organisation’s own published page, read on the date shown, '
        'and links to it. Nothing is rated or ranked, and nobody pays to be listed. If an entry '
        'is wrong, or you would like yours changed or removed, [tell us](/contact).',
        'Compiled by Good Practice Supply, an Australian supplier of medical consumables. We '
        'are not affiliated with any organisation listed.']))
    a('    <div data-d="shell" style="display:block">\n<div data-d="main">\n%s</div>\n    </div>\n\n' % ''.join(blocks))
    a('  </main>')
    return path, title, desc, ''.join(m), head(path, title, desc,
                                               [('Home', '/'), ('Directory', path)],
                                               kind='CollectionPage')


# What the rest of the build needs to know about: sitemap, llms.txt, site search.
def pages():
    out = [('/directory', HUB_TITLE, HUB_DESCRIPTION)]
    out += [(href, name, line) for href, name, line, _, _ in listing()]
    if nsp_data():
        out += nsp_page_meta(nsp_data())
    out += waste_state_meta(load('clinical-waste-collectors.json'))
    return out


# The person who agrees to link is rarely the person who edits the website.
# This is the part of the page they forward: the address, the words, and one
# line of code, with nothing to work out.
def link_note(path, title):
    url = SEO.ORIGIN + path
    name = 'The Good Practice Supply directory' if path == '/directory' else title
    code = '<a href="%s">%s</a>' % (url, name)
    cells = ''.join('<div><span data-d="lab">%s</span><code>%s</code></div>\n' % (label, E(value))
                    for label, value in (('The address', url), ('Suggested words for the link', name),
                                         ('Or as one line of code', code)))
    return ('    <section data-d="linknote">\n<h2>Linking to this page</h2>\n'
            '<p>You are welcome to link here from your own website, and you do not need to ask. '
            'If somebody else looks after your site, send them this.</p>\n'
            '<div data-d="linkgrid">\n%s</div>\n    </section>\n\n' % cells)


def main():
    out = DOCS + '/directory'
    if not os.path.isdir(out):
        os.makedirs(out)
    script = SCRIPT % (SCRIPT_OPEN, REVEAL, HEADER_VALS, LEARNCOLS, MENUCOLS)
    nsp = nsp_data()
    nsp_states = [g for g in nsp['groups'] if g != 'National'
                  and any(r['group'] == g for r in nsp['services'])] if nsp else []
    makers = [hub_page,
              *[(lambda k=k: sharps_page(k)) for k in SHARPS_REGIONS],
              canberra_page,
              lambda: support_page(load('support-organisations.json'), 'support-organisations'),
              lambda: travel_page(load('flying-with-needles.json'), 'flying-with-needles'),
              lambda: wound_page(load('wound-care-services.json'), 'wound-care-services'),
              lambda: waste_page(load('clinical-waste-collectors.json'), 'clinical-waste-collectors'),
              lambda: donate_page(load('donate-medical-supplies.json'), 'donate-medical-supplies'),
              lambda: stoma_page(load('stoma-associations.json'), 'stoma-associations'),
              *[(lambda g=g: waste_state_page(load('clinical-waste-collectors.json'), g)) for g in WASTE_STATES],
              *([lambda: machines_page(nsp)] if nsp else []),
              lambda: schemes_page(load('consumables-schemes.json'), 'consumables-schemes'),
              lambda: rules_page(load('sharps-rules-by-state.json'), 'sharps-rules-by-state'),
              *([lambda: nsp_national_page(nsp)] if nsp else []),
              *[(lambda g=g: nsp_state_page(nsp, g)) for g in nsp_states],
              *[(lambda k=k, r=r: council_page(k, r))
                for k, c in SHARPS_REGIONS.items() for r in load(c['file'])['councils']]]
    built, index = [], []
    for make in makers:
        start = U.begin()
        made = make()
        built.append(made)
        for row in U.LOG[start:]:
            index.append({'n': row['n'], 'p': '%s#%s' % (made[0], row['id']), 'l': made[1],
                          's': row['s'], 't': row['t']})
    io.open(DOCS + '/directory-index.json', 'w', encoding='utf-8').write(
        json.dumps(index, ensure_ascii=False, separators=(',', ':')))
    print('%d entries in the search index' % len(index))
    write_suburb_index()
    for path, title, desc, body, extra in built:
        assert 70 <= len(desc) <= 170, (path, len(desc))
        signup = CAPTURE.block(
            source=path, interest='directory', heading='New lists and guides, by email',
            lead='Leave an email address to register your interest.',
            purpose='Directory and guide updates.', bg='background:#EDEDEB;border-top:1px solid #E3E3E1;')
        body = U.number(body.replace('  </main>', signup + link_note(path, title) + '  </main>'))
        doc = page(title, body, script, extra, path)
        target = DOCS + ('/directory.html' if path == '/directory' else path + '.html')
        if not os.path.isdir(os.path.dirname(target)):
            os.makedirs(os.path.dirname(target))
        io.open(target, 'w', encoding='utf-8').write(doc)
        print('%-40s %6d bytes' % (path, len(doc)))
    print('%d directory pages written' % len(built))


if __name__ == '__main__':
    main()
