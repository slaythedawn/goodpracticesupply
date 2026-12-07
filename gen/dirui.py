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

import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shop import crumbs, E
from inline import EL

HEAD_EXTRA = ('<link rel="stylesheet" href="/directory.css">\n'
              '<script src="/directory.js" defer></script>')


def xlink(url, label):
    return '<a href="%s" rel="noopener">%s</a>' % (E(url), E(label))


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


def anchor(name):
    return re.sub(r'-+', '-', ''.join(ch if ch.isalnum() else '-' for ch in name.lower())).strip('-')


def item(name, url=None, tags=(), meta='', summary='', more='', more_label='More from its page',
         facets=None, ident=None, feature=False):
    """One entry.

    summary and more are HTML. facets maps a facet to the values this entry
    answers to, and has to use the same words as the chips in the side column.
    """
    attrs = ['data-d="%s"' % ('feature' if feature else 'item'), 'data-i']
    if ident:
        attrs.append('id="%s"' % E(ident))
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
    if more:
        o.append('<details data-d="more"><summary>%s</summary>\n<div data-d="more-body">%s</div>\n</details>\n'
                 % (E(more_label), more))
    o.append('</div>\n</article>\n')
    return ''.join(o)


def section(title, items, key=None, lead='', feature=False, aside=None):
    """A headed run of entries. items is a list of item() strings.

    aside is an optional (label, href) shown at the right of the heading.
    """
    key = key or anchor(title)
    link = '<a data-d="sec-a" href="%s">%s</a>' % (aside[1], E(aside[0])) if aside else ''
    o = ['<section data-d="sec" data-s="%s" data-n="%d" id="%s">\n' % (key, len(items), key),
         '<h2 data-d="sec-h">%s <span data-d="sec-n">%d</span>%s</h2>\n' % (E(title), len(items), link)]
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


def tiles(rows):
    """Big links to other pages. rows are (href, eyebrow, name, line)."""
    return ('<div data-d="tiles">\n%s</div>\n' % ''.join(
        '<a data-d="tile" href="%s">%s<b>%s</b>%s</a>\n'
        % (href, '<em>%s</em>' % E(eyebrow) if eyebrow else '', E(name),
           '<span>%s</span>' % E(line) if line else '')
        for href, eyebrow, name, line in rows))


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
        o.append('<div>\n<span data-d="lab">On this page</span>\n<nav data-d="nav" aria-label="Sections">\n')
        for label, key, n in nav:
            o.append('<a href="#%s" data-nav="%s">%s%s</a>\n'
                     % (key, key, E(label), ' <span>%d</span>' % n if n is not None else ''))
        o.append('</nav>\n</div>\n')
    for heading, rows in links:
        if not rows:
            continue
        o.append('<div>\n<span data-d="lab">%s</span>\n<nav data-d="nav" aria-label="%s">\n' % (E(heading), E(heading)))
        for label, href in rows:
            o.append('<a href="%s">%s</a>\n' % (href, E(label)))
        o.append('</nav>\n</div>\n')
    o.append('</aside>\n')
    return ''.join(o)


def page_head(trail, meta, title, answer, note):
    o = ['    <section>\n      <div data-gp-pagehead data-d="head">\n', crumbs(trail),
         '        <div data-d="head-grid">\n          <div>\n',
         '            <div data-d="eyebrow">%s</div>\n' % E(meta),
         '            <h1 data-d="h1">%s</h1>\n          </div>\n          <div>\n' % E(title)]
    if answer:
        o.append('            <div data-d="answer"><b>The short answer</b>%s</div>\n' % E(answer))
    o.append('            <p data-d="note">%s</p>\n' % EL(note))
    o.append('          </div>\n        </div>\n      </div>\n    </section>\n\n')
    return ''.join(o)


def shell(side, blocks):
    return ('    <div data-d="shell">\n%s<div data-d="main">\n%s</div>\n    </div>\n\n'
            % (side, ''.join(b for b in blocks if b)))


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
