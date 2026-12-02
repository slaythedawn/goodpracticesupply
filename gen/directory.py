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
#   - No product block and no sign-up box. These pages are reference, and they
#     have to read that way to the people being asked to link to them.
#
# Data lives in gen/data/*.json so a scheduled run can re-check an entry and
# change one value without touching this file.

import io, json, os, pathlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo as SEO
from shop import (LEARNCOLS, MENUCOLS, HEADER_VALS, REVEAL, SCRIPT_OPEN, MONO, WRAP,
                  H1, H2, CARD, crumbs, page, E)
from inline import EL, LINKSTYLE
from guides import SCRIPT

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
    ])


def page_head(trail, meta, title, answer, note):
    o = []
    a = o.append
    a('    <section style="border-bottom:1px solid #E3E3E1">\n')
    a('      <div data-gp-pagehead style="max-width:1440px;margin:0 auto;'
      'padding:clamp(32px,5vw,64px) clamp(20px,5vw,72px) clamp(44px,6vw,80px)">\n')
    a(crumbs(trail))
    a('        <div style="max-width:64ch">\n')
    a('          <div style="%s;font-size:11.5px;letter-spacing:.16em;text-transform:uppercase;'
      'color:#59595A;margin-bottom:16px">%s</div>\n' % (MONO, E(meta)))
    a('          <h1 style="%s">%s</h1>\n' % (H1, E(title)))
    if answer:
        a('          <div style="margin-top:22px;padding:18px 20px;background:#EDEDEB;'
          'border-radius:16px">\n')
        a('            <div style="%s;font-size:11px;letter-spacing:.16em;text-transform:uppercase;'
          'color:#1C4034;margin-bottom:8px">The short answer</div>\n' % MONO)
        a('            <p style="margin:0;font-size:16.5px;line-height:1.5;color:#0E0E0E">%s</p>\n'
          % E(answer))
        a('          </div>\n')
    a('          <p style="margin:18px 0 0;%s">%s</p>\n' % (SMALL, EL(note)))
    a('        </div>\n      </div>\n    </section>\n\n')
    return ''.join(o)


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
        gaps=len(rows) - len(found))


def sharps_table(rows):
    o = []
    a = o.append
    cell = 'padding:12px 14px;border-bottom:1px solid #E3E3E1;font-size:15px;line-height:1.45;vertical-align:top'
    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">Every council at a glance</h2>\n' % H2)
    a('        <div style="overflow-x:auto;margin-top:clamp(20px,3vw,32px)">\n')
    a('          <table style="border-collapse:collapse;width:100%;min-width:640px;text-align:left">\n')
    a('            <thead>\n              <tr>\n')
    for h in ('Council', 'Where its page says sharps go', 'Cost', 'Council page'):
        a('                <th scope="col" style="%s;%s;font-size:11px;letter-spacing:.14em;'
          'text-transform:uppercase;color:#59595A">%s</th>\n' % (cell, MONO, h))
    a('              </tr>\n            </thead>\n            <tbody>\n')
    for r in rows:
        a('              <tr>\n')
        a('                <th scope="row" style="%s;font-weight:600"><a href="#%s" style="%s">%s</a></th>\n'
          % (cell, r['slug'], LINKSTYLE, E(r['council'])))
        if r['status'] == 'found':
            a('                <td style="%s">%s</td>\n' % (cell, E('. '.join(r['routes']))))
            a('                <td style="%s">%s</td>\n' % (cell, E(r['cost'])))
        else:
            a('                <td style="%s;color:#59595A" colspan="2">No instructions found on the council’s website</td>\n' % cell)
        a('                <td style="%s">%s</td>\n' % (cell, out_link(r['url'], 'Open')))
        a('              </tr>\n')
    a('            </tbody>\n          </table>\n        </div>\n')
    a('      </div>\n    </section>\n\n')
    return ''.join(o)


def sharps_entry(r, checked):
    o = []
    a = o.append
    a('          <article id="%s" style="%s;scroll-margin-top:140px">\n' % (r['slug'], CARD))
    a('            <h3 style="%s">%s</h3>\n' % (H3, E(r['council'])))
    if r['status'] != 'found':
        a('            <p style="%s">%s</p>\n' % (P, E(r['note'])))
        a('            <p style="%s">Ring the council, or ask a local pharmacy whether it takes '
          'sharps. The council’s waste page is %s.</p>\n' % (P, out_link(r['url'], 'here')))
        a('            <p style="margin:0;%s">Checked %s.</p>\n' % (SMALL, E(checked)))
        a('          </article>\n')
        return ''.join(o)

    def row(label, value):
        a('            <div style="margin:0 0 14px">\n')
        a('              <div style="%s">%s</div>\n' % (LABEL, label))
        a('              <div style="font-size:16px;line-height:1.5;color:#0E0E0E">%s</div>\n' % value)
        a('            </div>\n')

    where = E('. '.join(r['routes']) + '.')
    if r.get('listed'):
        where += ' <span style="color:#59595A">The page listed %s.</span>' % E(r['listed'])
    row('Where sharps go', where)
    row('Cost', E(r['cost'] + '.'))
    if r.get('who'):
        row('Who it is for', E(r['who']))
    if r.get('container'):
        row('What the page says about the container', '&ldquo;%s&rdquo;' % E(r['container']))
    if r.get('quote'):
        a('            <blockquote style="margin:4px 0 16px;padding:2px 0 2px 16px;'
          'border-left:3px solid #C4C4C2;font-size:15.5px;line-height:1.55;color:#3A3A38">%s</blockquote>\n'
          % E(r['quote']))
    if r.get('note'):
        a('            <p style="%s">%s</p>\n' % (P, E(r['note'])))
    tail = 'Checked %s.' % E(checked)
    if r.get('updated'):
        tail = 'The council’s page is dated %s. ' % E(r['updated']) + tail
    if r.get('phone'):
        tail += ' Council phone as published: %s.' % E(r['phone'])
    a('            <p style="margin:0 0 6px;font-size:16px">%s</p>\n'
      % out_link(r['url'], 'Read it on the council’s page: ' + r['page_title']))
    a('            <p style="margin:0;%s">%s</p>\n' % (SMALL, tail))
    a('          </article>\n')
    return ''.join(o)


def sharps_page(data, slug):
    rows = sorted(data['councils'], key=lambda r: r['council'].replace('City of ', '').replace('The ', ''))
    n = sharps_counts(rows)
    path = '/directory/' + slug
    title = 'Sharps disposal in Sydney, council by council'
    desc = ('Where household sharps go in each of the %d Greater Sydney council areas, '
            'from each council’s own page, checked %s.' % (n['total'], data['checked']))
    answer = ('Most Sydney councils take household sharps through participating '
              'pharmacies: %d of the %d councils with a published answer name them, and '
              '%d say the service is free. A few use public sharps bins or hospitals '
              'instead. For %d councils we could find no instructions on the website.'
              % (n['pharmacy'], n['found'], n['free'], n['gaps']))
    trail = [('Home', '/'), ('Directory', '/directory'), ('Sharps disposal, Sydney', None)]
    m = ['<main>\n']
    a = m.append
    a(page_head(trail, 'Directory · %d councils · checked %s' % (n['total'], data['checked']),
                title, answer, SHARPS_NOTE))

    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">How to read this</h2>\n' % H2)
    for para in (
        'Sharps means used needles, syringes, pen needles and lancets. In New South Wales '
        'the arrangements for getting rid of them are made council by council, and there is '
        'no single list. This page is one: what each Greater Sydney council’s own website '
        'said on %s.' % data['checked'],
        'We record the kinds of place each council names, what it says about the container '
        'and the cost, and a sentence or two in its own words. We do not copy the lists of '
        'pharmacies. They change, and the council’s page is where the current list is.',
        'The councils do not agree with each other. Most say sharps never go in a household '
        'bin, and two say they may in some circumstances. Some accept any puncture proof '
        'container and others only a medical grade one. Follow your own council. What a '
        'sharps container is, and what goes in it, is covered in '
        '[Sharps disposal, state by state](/learn/sharps-disposal-australia).',
        'If something here is out of date, [tell us](/contact) and we will correct it.'):
        a('        <p style="%s">%s</p>\n' % (P, EL(para)))
    a('      </div>\n    </section>\n\n')

    a(sharps_table(rows))

    a('    <section style="border-bottom:1px solid #E3E3E1;background:#F2F2F1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">Council by council</h2>\n' % H2)
    a('        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(420px,100%),1fr));'
      'gap:14px;margin-top:clamp(24px,3vw,36px);align-items:start">\n')
    for r in rows:
        a(sharps_entry(r, data['checked']))
    a('        </div>\n      </div>\n    </section>\n\n')

    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">Outside Sydney</h2>\n' % H2)
    a('        <p style="%s">%s</p>\n' % (P, EL(
        'Other regions are being added. Until yours is here, '
        '[Sharps disposal, state by state](/learn/sharps-disposal-australia) says who '
        'runs the arrangements in each state and territory and who to ask.')))
    a('        <p style="margin:0;%s">Compiled by Good Practice Supply, an Australian '
      'supplier of medical consumables, from each council’s public website. '
      'We are not affiliated with any council.</p>\n' % SMALL)
    a('      </div>\n    </section>\n\n')
    a('  </main>')
    return path, title, desc, ''.join(m), head(path, title, desc,
                                               [('Home', '/'), ('Directory', '/directory'), (title, path)])


# ----------------------------------------------------------------------- the hub

# Every directory that is live: path, name, one line, and the count shown on its card.
def listing():
    sharps = load('sharps-sydney.json')
    return [
        ('/directory/sharps-disposal-sydney', 'Sharps disposal in Sydney, council by council',
         'Where household sharps go in each Greater Sydney council area, from each '
         'council’s own page.',
         '%d councils' % len(sharps['councils']), sharps['checked']),
    ]


def hub_page():
    path, title = '/directory', 'Directory'
    desc = ('Plain reference lists for people who manage treatment at home and the clinics '
            'that supply them: who does what, and where, from each organisation’s own page.')
    trail = [('Home', '/'), ('Directory', None)]
    m = ['<main>\n']
    a = m.append
    a(page_head(trail, 'Directory', 'The directory', None,
                'Every entry is taken from the organisation’s own published page and '
                'links to it. Nothing is rated or ranked. If an entry is wrong or out of '
                'date, [tell us](/contact) and we will correct it.'))
    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n' % WRAP)
    a('        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:14px">\n')
    for href, name, line, count, checked in listing():
        a('          <a href="%s" data-link style="%s;display:block">\n' % (href, CARD))
        a('            <div style="%s;font-size:11px;letter-spacing:.16em;text-transform:uppercase;'
          'color:#59595A;margin-bottom:10px">%s · checked %s</div>\n' % (MONO, E(count), E(checked)))
        a('            <div style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:19px;'
          'letter-spacing:-.02em;margin-bottom:8px">%s</div>\n' % E(name))
        a('            <div style="font-size:15px;line-height:1.55;color:#3A3A38">%s</div>\n' % E(line))
        a('          </a>\n')
    a('        </div>\n      </div>\n    </section>\n\n')

    # How the lists are made. It is the part a council officer or a charity
    # reads before deciding whether to link, so it is on the page, not in a
    # footnote.
    a('    <section style="border-bottom:1px solid #E3E3E1;background:#F2F2F1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">How these lists are made</h2>\n' % H2)
    for para in (
        'Some questions have no single place that answers them. Where does a full sharps '
        'container go in my council area? Who can I ring? The answers exist, spread across '
        'hundreds of separate websites, each written differently and none pointing to the '
        'others. A directory here is one question, asked of every organisation that has an '
        'answer, with the answers put side by side.',
        'Everything in an entry comes from that organisation’s own published page, read on '
        'the date shown beside it. We quote a sentence or two in its own words and link to '
        'the page, which stays the authority. Where a page says nothing, the entry says '
        'that. We do not fill a gap from a neighbouring council or from general knowledge, '
        'because a confident wrong answer is worse than an honest blank.',
        'Nothing is rated, ranked or recommended. Entries are in alphabetical order. '
        'Nobody pays to be listed and nobody can. Lists that change often, such as the '
        'pharmacies in a council scheme, are counted and linked but not copied, so that '
        'this page cannot go on naming a pharmacy that has left.',
        'Each list is checked again on a schedule and the date on it moves when it has '
        'been. If you run one of the organisations listed and something is wrong, or you '
        'would like your entry changed or removed, [tell us](/contact) and we will do it.',
        'The directory is compiled by Good Practice Supply, an Australian supplier of '
        'medical consumables. We are not affiliated with any organisation listed. The '
        'guides that explain the equipment itself are under [Guides](/learn).'):
        a('        <p style="%s">%s</p>\n' % (P, EL(para)))
    a('      </div>\n    </section>\n\n')
    a('  </main>')
    return path, title, desc, ''.join(m), head(path, title, desc,
                                               [('Home', '/'), ('Directory', path)],
                                               kind='CollectionPage')


# What the rest of the build needs to know about: sitemap, llms.txt, site search.
def pages():
    out = [('/directory', 'Directory',
            'Plain reference lists: who does what, and where, from each organisation’s own page.')]
    out += [(href, name, line) for href, name, line, _, _ in listing()]
    return out


def main():
    out = DOCS + '/directory'
    if not os.path.isdir(out):
        os.makedirs(out)
    script = SCRIPT % (SCRIPT_OPEN, REVEAL, HEADER_VALS, LEARNCOLS, MENUCOLS)
    built = [hub_page(), sharps_page(load('sharps-sydney.json'), 'sharps-disposal-sydney')]
    for path, title, desc, body, extra in built:
        assert 70 <= len(desc) <= 170, (path, len(desc))
        doc = page(title, body, script, extra, path)
        target = DOCS + ('/directory.html' if path == '/directory' else path + '.html')
        io.open(target, 'w', encoding='utf-8').write(doc)
        print('%-40s %6d bytes' % (path, len(doc)))
    print('%d directory pages written' % len(built))


if __name__ == '__main__':
    main()
