# The parts every directory page is built from.
#
# The first directory pages were written as articles: a tall heading, a screen
# of prose about how to read the list, then every entry as an equal card with
# all of its detail showing. Nobody could find anything on them. A directory is
# looked things up in, so it is laid out for that:
#
#   - The heading and the short answer share one row.
#   - A side column carries a search box, filters and a link to each section,
#     and stays in view on a wide screen.
#   - An entry is one row: the name and what kind of thing it is on the left,
#     one or two lines on the right, and everything else behind "More".
#   - The entries a reader should start with (the official program, the finder,
#     the rule) are set apart at the top and look different.
#   - How the list was made is one closed line, not a section to scroll past.
#
# Every entry is in the HTML whether or not the script runs, so a crawler and a
# reader without JavaScript both get the whole list. docs/directory.js only
# hides what does not match. docs/directory.css holds the styles, and the three
# files have to agree on the data-d names.

import io, json, re, sys, os, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shop import crumbs, E
import images as IMG
from inline import EL

HEAD_EXTRA = ('<link rel="stylesheet" href="/directory.css">\n'
              '<script src="/directory.js" defer></script>')


# What main() needs to know about the entries on the page being built: the
# ids already used on it, and a line for each entry for the search on the hub.
SEEN = set()
LOG = []


def begin():
    """Call before building a page. Returns where its entries start in LOG."""
    SEEN.clear()
    return len(LOG)


def norm(text):
    """The same folding docs/directory.js applies to what is typed."""
    text = re.sub(r'<[^>]+>', ' ', text or '')
    text = text.replace('&ldquo;', ' ').replace('&rdquo;', ' ').replace('&amp;', ' ')
    text = text.lower().replace('\u2018', '').replace('\u2019', '').replace("'", '')
    return re.sub(r'[^a-z0-9]+', ' ', text).strip()


# A 1300 or 1800 number is printed with its six digits grouped every way there
# is: 1300 052 334, 1300 22 33 22, 1300 36 2170. Until 8 December 2026 only the
# first grouping was read, and the others fell through to the six digit pattern,
# which took "1300 36" and made a Call button that dialled 130036.
_PHONE = re.compile(r'(?<!\d)(?:\(0\d\)\s?\d{4}\s?\d{4}|0\d\s?\d{4}\s?\d{4}|04\d{2}\s?\d{3}\s?\d{3}'
                    r'|1[38]00(?:\s?\d){6}|13(?!00)\s?\d{2}\s?\d{2}|13\d\s\d{3})(?!\d)')


def phone_of(text):
    """The first telephone number in a line as a page published it, or None."""
    m = _PHONE.search(text or '')
    return m.group(0) if m else None


def actions(url, site='Website', phone=None, place=None, more=None, phone_first=False):
    """The row of things to do with an entry.

    place is a name and suburb to hand to a map search. It is a search, and the
    button says so, because no street address has been checked for it.
    """
    o = ['<a data-d="act" href="%s" target="_blank" rel="noopener">%s</a>' % (E(url), E(site))]
    number = phone_of(phone)
    if number:
        o.insert(0 if phone_first else 1,
                 '<a data-d="act" href="tel:%s">Call %s</a>' % (re.sub(r'[^0-9]', '', number), E(number)))
    if place:
        o.append('<a data-d="act" href="https://www.google.com/maps/search/?api=1&amp;query=%s" '
                 'target="_blank" rel="noopener">'
                 'Search on a map</a>' % E(urllib.parse.quote_plus(place)))
    if more:
        o.append('<a data-d="act" href="%s">%s</a>' % (more[1], E(more[0])))
    o.append('<a data-d="act-q" href="/contact">Report a change</a>')
    return '<div data-d="acts">%s</div>\n' % ''.join(o)


def stats(rows):
    """A strip of figures at the head of a list. rows are (figure, label)."""
    return ('<div data-d="stats">\n%s</div>\n' % ''.join(
        '<div><b>%s</b><span>%s</span></div>\n' % (E(str(n)), E(label)) for n, label in rows))


ICONS = {
    'pin': '<path d="M12 21s-6-5.300-6-10a6 6 0 1 1 12 0c0 4.700-6 10-6 10z"/><circle cx="12" cy="11" r="2.200"/>',
    'container': '<path d="M7 8h10l-1 12H8L7 8z"/><path d="M5.500 8h13M10 5h4v3h-4z"/>',
    'people': '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.300 2.700-6 6-6s6 2.700 6 6"/>'
              '<circle cx="17" cy="9" r="2.300"/><path d="M16.500 14.200c2.600.500 4.500 2.800 4.500 5.800"/>',
    'plus': '<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M12 8v8M8 12h8"/>',
    'plane': '<path d="M3 12.500l18-8.500-6.500 17-3-6.500L3 12.500z"/><path d="M11.500 14.500L21 4"/>',
    'coin': '<circle cx="12" cy="12" r="8.500"/><path d="M12 7v10M14.500 9.600c-.400-.800-1.300-1.300-2.500-1.300'
            '-1.400 0-2.400.700-2.400 1.800 0 2.700 5 1.300 5 4 0 1.100-1.100 1.900-2.600 1.900-1.200 0-2.200-.500-2.600-1.400"/>',
    'box': '<path d="M4 8l8-4 8 4v8l-8 4-8-4V8z"/><path d="M4 8l8 4 8-4M12 12v8"/>',
    'truck': '<path d="M3 7h11v9H3zM14 10h4l3 3v3h-7z"/><circle cx="7.500" cy="17.500" r="1.800"/>'
             '<circle cx="17.500" cy="17.500" r="1.800"/>',
    'doc': '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
}


def icon(name):
    return ('<svg data-d="ico" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" '
            'stroke-width="1.500" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'
            % ICONS[name])


def xlink(url, label):
    """A link to somebody else's site. It opens in a new tab: a reader working
    down a list of councils should not lose the list each time they check one."""
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (E(url), E(label))


def tag(text, tone=''):
    return '<span data-d="tag"%s>%s</span>' % (' data-tone="%s"' % tone if tone else '', E(text))


def kv(label, value, raw=False):
    """A labelled line. value is escaped unless raw."""
    return '<p><span data-d="k">%s:</span> %s</p>' % (E(label), value if raw else E(value))


def para(text, raw=False):
    return '<p>%s</p>' % (text if raw else E(text))


def quote(label, text):
    lead = '<span data-d="k">%s:</span> ' % E(label) if label else ''
    return '<p data-d="quote">%s&ldquo;%s&rdquo;</p>' % (lead, E(text))


def fine(text, raw=False):
    return '<p data-d="fine">%s</p>' % (text if raw else E(text))


def sites(rows, label='Where to go'):
    """Street addresses for the places an entry can be visited.

    rows are dicts with label, address and, where it differs, phone. Each
    address was printed on the service's own page, so the map link is to the
    address and not a search for a name. A row with a town leads with it, for
    the long lists that are read by town.
    """
    o = []
    for r in rows:
        name = r.get('label') or ''
        addr = r['address']
        text = addr if not name or name.lower() in addr.lower() else '%s, %s' % (name, addr)
        o.append('<li><span data-d="site-pin">%s</span><span data-d="site-text">%s%s%s</span>'
                 '<a data-d="site-map" href="https://www.google.com/maps/search/?api=1&amp;query=%s" '
                 'target="_blank" rel="noopener" aria-label="Map of %s">Map</a></li>\n'
                 % (icon('pin'),
                    '<b data-d="site-town">%s</b> ' % E(r['town']) if r.get('town') else '', E(text),
                    ' <span data-d="site-kind">%s</span>' % E(r['kind_note']) if r.get('kind_note') else '',
                    E(urllib.parse.quote_plus(r.get('map') or addr)), E(text)))
    return ('<div data-d="sites"><p data-d="k">%s</p>\n<ul>\n%s</ul></div>\n' % (E(label), ''.join(o)))


def anchor(name):
    return re.sub(r'-+', '-', ''.join(ch if ch.isalnum() else '-' for ch in name.lower())).strip('-')


def item(name, url=None, tags=(), meta='', summary='', more='', more_label='More from its page',
         facets=None, ident=None, feature=False, acts='', index=True):
    """One entry.

    summary and more are HTML. facets maps a facet to the values this entry
    answers to, and has to use the same words as the chips in the side column.
    """
    attrs = ['data-d="%s"' % ('feature' if feature else 'item'), 'data-i']
    ident = ident or anchor(name)
    while ident in SEEN:
        ident += '-2'
    SEEN.add(ident)
    attrs.append('id="%s"' % E(ident))
    labels = [t[0] if isinstance(t, tuple) else t for t in tags]
    if index:
        LOG.append({'n': name, 'id': ident, 's': meta or ', '.join(labels),
                    't': norm(' '.join([name, meta, ' '.join(labels), summary]))[:260]})
    for k, vals in sorted((facets or {}).items()):
        vals = [v for v in vals if v]
        if vals:
            attrs.append('data-f-%s="%s"' % (k, E('|'.join(vals))))
    o = ['<article %s>\n<div>\n' % ' '.join(attrs),
         '<h3 data-d="name">%s</h3>\n' % (xlink(url, name) if url else E(name))]
    if meta:
        o.append('<div data-d="meta">%s</div>\n' % E(meta))
    if tags:
        o.append('<div data-d="tags">%s</div>\n'
                 % ''.join(tag(*t) if isinstance(t, tuple) else tag(t) for t in tags))
    o.append('</div>\n<div>\n')
    if summary:
        o.append('<div data-d="sum">%s</div>\n' % summary)
    if acts:
        o.append(acts)
    if more:
        o.append('<details data-d="more"><summary>%s</summary>\n<div data-d="more-body">%s</div>\n</details>\n'
                 % (E(more_label), more))
    o.append('</div>\n</article>\n')
    return ''.join(o)


def section(title, items, key=None, lead='', feature=False, aside=None, count=True):
    """A headed run of entries. items is a list of item() strings.

    aside is an optional (label, href) shown at the right of the heading.
    """
    key = key or anchor(title)
    link = '<a data-d="sec-a" href="%s">%s</a>' % (aside[1], E(aside[0])) if aside else ''
    o = ['<section data-d="sec" data-s="%s" data-n="%d" id="%s">\n' % (key, len(items), key),
         '<h2 data-d="sec-h">%s%s%s</h2>\n'
         % (E(title), ' <span data-d="sec-n">%d</span>' % len(items) if count else '', link)]
    if lead:
        o.append('<p data-d="lead">%s</p>\n' % lead)
    o.append('<div data-d="%s">\n%s</div>\n</section>\n' % ('features' if feature else 'list', ''.join(items)))
    return ''.join(o)


def about(label, paras):
    """How the list was made, closed until it is asked for. paras are HTML or text."""
    body = ''.join(p if p.lstrip().startswith('<') else '<p>%s</p>\n' % EL(p) for p in paras)
    return ('<details data-d="about"><summary>%s</summary>\n<div data-d="about-body">%s</div>\n</details>\n'
            % (E(label), body))


def prose(heading, paras, key=None):
    body = ''.join(p if p.lstrip().startswith('<p') else '<p>%s</p>\n' % (p if p.lstrip().startswith('<') else EL(p))
                   for p in paras)
    return ('<section data-d="prose" id="%s" style="scroll-margin-top:136px">\n<h2 data-d="sec-h">%s</h2>\n%s</section>\n'
            % (key or anchor(heading), E(heading), body))


def tiles(rows, wide=False):
    """Big links to other pages. rows are (href, eyebrow, name, line) and may
    end with the name of an icon."""
    out = []
    for row in rows:
        href, eyebrow, name, line = row[:4]
        pic = row[5] if len(row) > 5 else None
        if pic:
            out.append('<a data-d="tile" data-pic href="%s"><i>%s</i><div>%s<b>%s</b>%s</div></a>\n'
                       % (href, photo(pic[0], pic[1], 640),
                          '<em>%s</em>' % E(eyebrow) if eyebrow else '', E(name),
                          '<span>%s</span>' % E(line) if line else ''))
            continue
        out.append('<a data-d="tile" href="%s">%s%s<b>%s</b>%s</a>\n'
                   % (href, icon(row[4]) if len(row) > 4 and row[4] else '',
                      '<em>%s</em>' % E(eyebrow) if eyebrow else '', E(name),
                      '<span>%s</span>' % E(line) if line else ''))
    return '<div data-d="tiles"%s>\n%s</div>\n' % (' data-wide' if wide else '', ''.join(out))


def related(rows):
    """Where to go next on this site. rows are (href, kind, name, line, icon)."""
    if not rows:
        return ''
    return ('<section data-d="prose" id="related" style="scroll-margin-top:136px">\n'
            '<h2 data-d="sec-h">Related on this site</h2>\n%s</section>\n' % tiles(rows, wide=True))


def empty(noun):
    return ('<div data-d="empty">No %s match that. Try fewer words, or '
            '<button type="button" data-d="clear">clear the search and filters</button>.</div>\n' % E(noun))


def sidebar(noun, total, placeholder='', filters=(), nav=(), links=(), expandable=True, search=True):
    """The side column.

    filters: (facet, label, [(value, count), ...])
    nav:     (label, section key, count) for each section of entries on the page
    links:   (heading, [(label, href), ...]) for other pages
    """
    o = ['<aside data-d="side">\n']
    if search:
        o.append('<div data-d="tools">\n<label data-d="lab" for="dir-q">Search this list</label>\n'
                 '<input data-d="q" id="dir-q" type="search" autocomplete="off" placeholder="%s">\n</div>\n'
                 % E(placeholder or 'Name, place or word'))
    for facet, label, values in filters:
        values = [(v, n) for v, n in values if n]
        if not values:
            continue
        o.append('<div data-d="tools">\n<span data-d="lab">%s</span>\n<div data-d="chips">\n' % E(label))
        for v, n in values:
            o.append('<button type="button" data-d="chip" data-c data-facet="%s" data-value="%s" '
                     'aria-pressed="false">%s<i>%d</i></button>\n' % (facet, E(v), E(v), n))
        o.append('</div>\n</div>\n')
    if search:
        o.append('<div data-d="tools">\n<div data-d="status"><strong data-d="count" data-noun="%s">%d %s</strong>'
                 '<span>%s<button type="button" data-d="clear">Clear</button></span></div>\n</div>\n'
                 % (E(noun), total, E(noun),
                    '<button type="button" data-d="expand">Open all</button> ' if expandable else ''))
    if len(nav) > 1:
        o.append('<div data-more>\n<span data-d="lab">On this page</span>\n<nav data-d="nav" aria-label="Sections">\n')
        for label, key, n in nav:
            o.append('<a href="#%s" data-nav="%s">%s%s</a>\n'
                     % (key, key, E(label), ' <span>%d</span>' % n if n is not None else ''))
        o.append('</nav>\n</div>\n')
    for heading, rows in links:
        if not rows:
            continue
        o.append('<div data-more>\n<span data-d="lab">%s</span>\n<nav data-d="nav" aria-label="%s">\n' % (E(heading), E(heading)))
        for label, href in rows:
            o.append('<a href="%s">%s</a>\n' % (href, E(label)))
        o.append('</nav>\n</div>\n')
    o.append('</aside>\n')
    return ''.join(o)


def finder(region=''):
    """The box that turns a suburb or a postcode into a council.

    People know their suburb and their postcode. Fewer know the name of their
    council, and every sharps list is organised by council. The answers come
    from docs/suburb-index.json, fetched the first time the box is used, and the
    script that fills the results is docs/directory.js. `region` is the address
    of the list the box sits on, so its own councils are shown first.
    """
    councils = len(json.load(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data',
                                                  'suburbs.json'), encoding='utf-8'))['councils'])
    idle = 'Search by suburb or postcode across %d council areas.' % councils
    return ('<div data-d="allbox" data-finder id="find-your-council" style="scroll-margin-top:136px">\n'
            '<label for="dir-sub">Find your council for sharps disposal</label>\n'
            '<input data-d="subq" id="dir-sub" type="search" autocomplete="off" '
            'data-region="%s" placeholder="Suburb or postcode" aria-controls="dir-matches" '
            'aria-describedby="dir-hint">\n'
            '<p id="dir-hint" role="status" data-d="allhint" data-sub data-idle="%s">%s</p>\n'
            '<div id="dir-matches" data-d="results" data-sub></div>\n'
            '<details data-d="subnote"><summary>How the search works</summary>'
            '<p>Council areas are from the Australian Bureau of Statistics. '
            'A suburb that sits across a boundary is shown under each council it touches. '
            'Your rates notice names your council.</p></details>\n</div>\n'
            % (E(region), E(idle), E(idle)))


def photo(url, alt, width=828, lazy=True):
    """A photograph from the site's own library, resized at the edge."""
    return ('<img src="%s"%s alt="%s"%s decoding="async">'
            % (E(IMG.optimised(url, width)), IMG.srcset(url), E(alt), ' loading="lazy"' if lazy else ''))


def page_head(trail, meta, title, answer, note, image=None, alt='', actions=''):
    """The top of a directory page. With an image it is a dark band with the
    photograph beside the heading, and the answer is one plain line under it."""
    if image:
        light = (crumbs(trail).replace('color:#59595A', 'color:rgba(250,250,250,.72)')
                 .replace('color:#0E0E0E', 'color:#FAFAFA'))
        o = ['    <section data-d="band">\n      <div data-gp-pagehead data-d="head">\n', light,
             '        <div data-d="head-grid">\n          <div>\n',
             '            <div data-d="eyebrow">%s</div>\n' % E(meta),
             '            <h1 data-d="h1">%s</h1>\n' % E(title)]
        if answer:
            o.append('            <p data-d="band-lead">%s</p>\n' % E(answer))
        if actions:
            o.append(actions)
        if note:
            o.append('            <p data-d="note">%s</p>\n' % EL(note))
        o.append('          </div>\n          <div data-d="head-pic">%s</div>\n' % photo(image, alt, lazy=False))
        o.append('        </div>\n      </div>\n    </section>\n\n')
        return ''.join(o)
    o = ['    <section>\n      <div data-gp-pagehead data-d="head">\n', crumbs(trail),
         '        <div data-d="head-grid">\n          <div>\n',
         '            <div data-d="eyebrow">%s</div>\n' % E(meta),
         '            <h1 data-d="h1">%s</h1>\n          </div>\n          <div>\n' % E(title)]
    if answer:
        o.append('            <div data-d="answer"><b>The short answer</b>%s</div>\n' % E(answer))
    if actions:
        o.append(actions)
    o.append('            <p data-d="note">%s</p>\n' % EL(note))
    o.append('          </div>\n        </div>\n      </div>\n    </section>\n\n')
    return ''.join(o)


def shell(side, blocks, lead=''):
    return ('    <div data-d="shell">\n%s%s<div data-d="main">\n%s</div>\n    </div>\n\n'
            % (lead, side, ''.join(b for b in blocks if b)))


def number(body):
    """Give every entry and every chip its number.

    The script hides and highlights by number, from a stylesheet, so the
    numbers have to be in the HTML and the same on every build.
    """
    for attr in ('data-i', 'data-c'):
        n = [0]

        def put(m, attr=attr, n=n):
            n[0] += 1
            return '%s="%d"' % (attr, n[0])
        body = re.sub(r'(?<=\s)%s(?=[\s>])' % attr, put, body)
    return body
