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


# One entry per region. The words differ because the arrangements do: New South
# Wales leaves it to each council and most of them use pharmacies, and the other
# states do not. Nothing here is written until the region's data has been read.
def _sydney_answer(n, rows):
    return ('Most Sydney councils take household sharps through participating '
            'pharmacies: %d of the %d councils with a published answer name them, and '
            '%d say the service is free. A few use public sharps bins or hospitals '
            'instead. For %d councils we could find no instructions on the website.'
            % (n['pharmacy'], n['found'], n['free'], n['gaps']))


SHARPS_REGIONS = {
    'sharps-disposal-sydney': dict(
        file='sharps-sydney.json', short='Sydney',
        title='Sharps disposal in Sydney, council by council',
        desc=('Where household sharps go in each of the %d Greater Sydney council areas, '
              'from each council’s own page, checked %s.'),
        answer=_sydney_answer,
        how=('Sharps means used needles, syringes, pen needles and lancets. In New South Wales '
             'the arrangements for getting rid of them are made council by council, and there is '
             'no single list. This page is one: what each Greater Sydney council’s own website '
             'said on %(checked)s.',
             'We record the kinds of place each council names, what it says about the container '
             'and the cost, and a sentence or two in its own words. We do not copy the lists of '
             'pharmacies. They change, and the council’s page is where the current list is.',
             'The councils do not agree with each other. Most say sharps never go in a household '
             'bin, and two say they may in some circumstances. Some accept any puncture proof '
             'container and others only a medical grade one. Follow your own council. What a '
             'sharps container is, and what goes in it, is covered in '
             '[Sharps disposal, state by state](/learn/sharps-disposal-australia).')),
}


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
    a(page_head(trail, 'Directory · %d councils · checked %s' % (n['total'], data['checked']),
                title, answer, SHARPS_NOTE))

    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">How to read this</h2>\n' % H2)
    for para in copy['how'] + ('If something here is out of date, [tell us](/contact) and we will correct it.',):
        a('        <p style="%s">%s</p>\n' % (P, EL(para % {'checked': data['checked']})))
    for extra in copy.get('state_pages', ()):
        a(extra(data))
    a('      </div>\n    </section>\n\n')

    a(sharps_table(rows))

    a('    <section style="border-bottom:1px solid #E3E3E1;background:#F2F2F1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">Council by council</h2>\n' % H2)
    a('        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(420px,100%),1fr));'
      'gap:14px;margin-top:clamp(24px,3vw,36px);align-items:start">\n')
    for r in rows:
        a(sharps_entry(r, data['checked']))
    a('        </div>\n      </div>\n    </section>\n\n')

    others = ['[%s](/directory/%s)' % (c['short'], k) for k, c in SHARPS_REGIONS.items() if k != slug]
    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">Outside %s</h2>\n' % (H2, E(copy['short'])))
    lead = ('The same list exists for %s. ' % ' and '.join(others)) if others else 'Other regions are being added. '
    a('        <p style="%s">%s</p>\n' % (P, EL(
        lead + 'For anywhere else, '
        '[Sharps disposal, state by state](/learn/sharps-disposal-australia) says who '
        'runs the arrangements in each state and territory and who to ask.')))
    a('        <p style="margin:0;%s">Compiled by Good Practice Supply, an Australian '
      'supplier of medical consumables, from each council’s public website. '
      'We are not affiliated with any council.</p>\n' % SMALL)
    a('      </div>\n    </section>\n\n')
    a('  </main>')
    return path, title, desc, ''.join(m), head(path, title, desc,
                                               [('Home', '/'), ('Directory', '/directory'), (title, path)])


# ------------------------------------------------- organisations, grouped by topic

def org_entry(r):
    o = []
    a = o.append
    a('          <div style="padding:16px 0;border-bottom:1px solid #E3E3E1">\n')
    a('            <div style="font-size:17px;font-weight:600;line-height:1.35">%s'
      ' <span style="%s;font-weight:400">%s</span></div>\n'
      % (out_link(r['url'], r['name']), SMALL, E(r['scope'])))
    a('            <div style="margin-top:6px;font-size:15.5px;line-height:1.55;color:#3A3A38;'
      'max-width:74ch">%s</div>\n' % E(r['offers']))
    a('          </div>\n')
    return ''.join(o)


def anchor(name):
    return ''.join(ch if ch.isalnum() else '-' for ch in name.lower()).strip('-').replace('--', '-')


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

    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">Find a group</h2>\n' % H2)
    a('        <p style="%s">%s</p>\n' % (P, EL(
        'Managing treatment at home is easier with people who have done it before you. '
        'These organisations exist for that. Some run a phone line or local meetings, '
        'some lend or supply equipment under a government scheme, and most publish plain '
        'information written by people living with the condition. National bodies are '
        'listed first in each group, then state and local ones in alphabetical order.')))
    a('        <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:8px">\n')
    for g in groups:
        a('          <a href="#%s" style="font-size:14.5px;padding:8px 13px;border:1px solid #C4C4C2;'
          'border-radius:1000px;color:#0E0E0E">%s</a>\n' % (anchor(g), E(g)))
    a('        </div>\n      </div>\n    </section>\n\n')

    for i, g in enumerate(groups):
        mine = sorted([r for r in orgs if r['group'] == g],
                      key=lambda r: (not r['national'], r['scope'].lower(), r['name'].lower()))
        bg = 'background:#F2F2F1;' if i % 2 else ''
        a('    <section id="%s" style="border-bottom:1px solid #E3E3E1;%sscroll-margin-top:130px">\n'
          '      <div style="%s">\n' % (anchor(g), bg, WRAP))
        a('        <h2 style="%s">%s</h2>\n' % (H2, E(g)))
        a('        <div style="border-top:1px solid #E3E3E1;margin-top:clamp(16px,2vw,24px)">\n')
        for r in mine:
            a(org_entry(r))
        a('        </div>\n      </div>\n    </section>\n\n')

    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">Missing, or out of date?</h2>\n' % H2)
    for para in (
        'This list is not complete. Small groups without a website of their own are not '
        'here, and some conditions have no Australian group that we could find. If you run '
        'or belong to one that should be listed, or an entry here is wrong, '
        '[tell us](/contact) and we will add or correct it.',
        'For the equipment itself, the [guides](/learn) explain needles, syringes, '
        'dressings, tape and sharps disposal in plain terms. Your own treating team comes '
        'first on anything about your treatment.'):
        a('        <p style="%s">%s</p>\n' % (P, EL(para)))
    a('        <p style="margin:0;%s">Compiled by Good Practice Supply, an Australian '
      'supplier of medical consumables. Checked %s.</p>\n' % (SMALL, E(data['checked'])))
    a('      </div>\n    </section>\n\n')
    a('  </main>')
    return path, title, desc, ''.join(m), head(path, title, desc,
                                               [('Home', '/'), ('Directory', '/directory'), (title, path)])


# --------------------------------------------------- flying with needles and sharps

def quote_block(parts):
    return ''.join(
        '            <blockquote style="margin:4px 0 12px;padding:2px 0 2px 16px;'
        'border-left:3px solid #C4C4C2;font-size:15.5px;line-height:1.55;color:#3A3A38">%s</blockquote>\n'
        % E(q) for q in parts)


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

    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">The rule at Australian checkpoints</h2>\n' % H2)
    a('        <p style="%s">%s</p>\n' % (P, E(
        'Security screening in Australia is set by the Department of Home Affairs, not by '
        'the airline. Two of its pages cover needles, and they are worded differently, so '
        'both are here with the flights each says it applies to.')))
    a('        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(420px,100%),1fr));'
      'gap:14px;margin-top:clamp(18px,2vw,28px);align-items:start">\n')
    for g in data['government']:
        a('          <article style="%s">\n' % CARD)
        a('            <h3 style="%s">%s</h3>\n' % (H3, E(g['name'])))
        a(quote_block(g['quote']))
        a('            <div style="margin:0 0 14px">\n              <div style="%s">What the page says it applies to</div>\n'
          '              <div style="font-size:15.5px;line-height:1.5;color:#0E0E0E">&ldquo;%s&rdquo;</div>\n'
          '            </div>\n' % (LABEL, E(g['applies_to'])))
        a('            <p style="margin:0 0 6px;font-size:16px">%s</p>\n' % out_link(g['url'], 'Read the page'))
        a('            <p style="margin:0;%s">Checked %s.</p>\n' % (SMALL, E(data['checked'])))
        a('          </article>\n')
    a('        </div>\n      </div>\n    </section>\n\n')

    cell = 'padding:12px 14px;border-bottom:1px solid #E3E3E1;font-size:15px;line-height:1.45;vertical-align:top'
    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">Airlines at a glance</h2>\n' % H2)
    a('        <div style="overflow-x:auto;margin-top:clamp(20px,3vw,32px)">\n')
    a('          <table style="border-collapse:collapse;width:100%;min-width:680px;text-align:left">\n')
    a('            <thead>\n              <tr>\n')
    for h in ('Airline', 'Proof its page asks for', 'Used needles on board', 'Airline page'):
        a('                <th scope="col" style="%s;%s;font-size:11px;letter-spacing:.14em;'
          'text-transform:uppercase;color:#59595A">%s</th>\n' % (cell, MONO, h))
    a('              </tr>\n            </thead>\n            <tbody>\n')
    for r in air:
        a('              <tr>\n')
        a('                <th scope="row" style="%s;font-weight:600"><a href="#%s" style="%s">%s</a></th>\n'
          % (cell, anchor(r['name']), LINKSTYLE, E(r['name'])))
        a('                <td style="%s">%s</td>\n' % (cell, E(r['proof'])))
        a('                <td style="%s">%s</td>\n' % (cell, E(r['used'])))
        a('                <td style="%s">%s</td>\n' % (cell, out_link(r['url'], 'Open')))
        a('              </tr>\n')
    a('            </tbody>\n          </table>\n        </div>\n')
    a('        <p style="margin:18px 0 0;%s">The two middle columns are our short summary. '
      'The airline’s own words are below.</p>\n' % SMALL)
    a('      </div>\n    </section>\n\n')

    a('    <section style="border-bottom:1px solid #E3E3E1;background:#F2F2F1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">In each airline’s own words</h2>\n' % H2)
    a('        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(420px,100%),1fr));'
      'gap:14px;margin-top:clamp(24px,3vw,36px);align-items:start">\n')
    for r in air:
        a('          <article id="%s" style="%s;scroll-margin-top:140px">\n' % (anchor(r['name']), CARD))
        a('            <h3 style="%s">%s</h3>\n' % (H3, E(r['name'])))
        if r.get('section'):
            a('            <div style="%s;margin-bottom:10px">From the section headed %s</div>\n'
              % (LABEL, E(r['section'])))
        a(quote_block(r['quote']))
        if r.get('note'):
            a('            <p style="%s">%s</p>\n' % (P, E(r['note'])))
        a('            <p style="margin:0 0 6px;font-size:16px">%s</p>\n'
          % out_link(r['url'], 'Read it on the airline’s page'))
        a('            <p style="margin:0;%s">Checked %s.</p>\n' % (SMALL, E(data['checked'])))
        a('          </article>\n')
    a('        </div>\n      </div>\n    </section>\n\n')

    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">Pages that say nothing about needles</h2>\n' % H2)
    names = [out_link(x['url'], x['name']) for x in data['silent']]
    a('        <p style="%s">The pages we read for %s and %s do not mention needles, syringes or '
      'sharps at all. That is not the same as a ban. It means the airline has to be asked.</p>\n'
      % (P, ', '.join(names[:-1]), names[-1]))
    a('        <h2 style="%s;margin-top:clamp(36px,5vw,56px)">Airports</h2>\n' % H2)
    a('        <p style="%s">%s</p>\n' % (P, E(
        'Two airports publish their own wording on needles at screening. We found nothing '
        'about sharps disposal bins on the website of any of the ten major airports. That '
        'tells you what the websites say, not what is in the terminals.')))
    a('        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(420px,100%),1fr));'
      'gap:14px;margin-top:clamp(18px,2vw,28px);align-items:start">\n')
    for r in data['airports']:
        a('          <article style="%s">\n            <h3 style="%s">%s</h3>\n' % (CARD, H3, E(r['name'])))
        a(quote_block(r['quote']))
        a('            <p style="margin:0 0 6px;font-size:16px">%s</p>\n' % out_link(r['url'], 'Read the page'))
        a('            <p style="margin:0;%s">Checked %s.</p>\n          </article>\n' % (SMALL, E(data['checked'])))
    a('        </div>\n')
    a('        <p style="margin:18px 0 0;%s">%s</p>\n' % (P, E(
        'The pages we read for %s and %s airports do not mention needles.'
        % (', '.join(data['airports_silent'][:-1]), data['airports_silent'][-1]))))
    a('      </div>\n    </section>\n\n')

    a('    <section style="border-bottom:1px solid #E3E3E1;background:#F2F2F1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">How to read this</h2>\n' % H2)
    for para in (
        'An airline’s page and the screening rule are two different things. The checkpoint '
        'applies the government rule whatever the airline says, and the airline’s conditions '
        'apply once you are on board. Overseas airports apply their own rules, which this page '
        'does not cover.',
        'Where a page is silent on something, the table says not stated. Not stated does '
        'not mean not allowed. No page we read covers a passenger’s own sharps container '
        'on board, and only one names lancets.',
        'What a sharps container is, and where a full one goes once you are home, is in '
        '[Sharps disposal, state by state](/learn/sharps-disposal-australia). What to carry '
        'and how much is a question for your prescriber. If a quote here no longer matches '
        'the airline’s page, [tell us](/contact) and we will correct it.'):
        a('        <p style="%s">%s</p>\n' % (P, EL(para)))
    a('        <p style="margin:0;%s">Compiled by Good Practice Supply, an Australian supplier of '
      'medical consumables. We are not affiliated with any airline or airport.</p>\n' % SMALL)
    a('      </div>\n    </section>\n\n')
    a('  </main>')
    return path, title, desc, ''.join(m), head(path, title, desc,
                                               [('Home', '/'), ('Directory', '/directory'), (title, path)])


# ------------------------------------------------ services and companies, by place

def detail(label, value):
    return ('            <div style="margin-top:8px;font-size:15px;line-height:1.5;color:#3A3A38">'
            '<span style="color:#59595A">%s:</span> %s</div>\n' % (label, E(value)))


def grouped_page(*, path, title, desc, answer, note, meta, crumb, groups, rows, entry,
                 intro, closing):
    used = [g for g in groups if any(r['group'] == g for r in rows)]
    trail = [('Home', '/'), ('Directory', '/directory'), (crumb, None)]
    m = ['<main>\n']
    a = m.append
    a(page_head(trail, meta, title, answer, note))
    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">%s</h2>\n' % (H2, E(intro[0])))
    for para in intro[1:]:
        a('        <p style="%s">%s</p>\n' % (P, EL(para)))
    a('        <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:8px">\n')
    for g in used:
        a('          <a href="#%s" style="font-size:14.5px;padding:8px 13px;border:1px solid #C4C4C2;'
          'border-radius:1000px;color:#0E0E0E">%s</a>\n' % (anchor(g), E(g)))
    a('        </div>\n      </div>\n    </section>\n\n')
    for i, g in enumerate(used):
        mine = sorted([r for r in rows if r['group'] == g], key=lambda r: r['name'].lower())
        bg = 'background:#F2F2F1;' if i % 2 == 0 else ''
        a('    <section id="%s" style="border-bottom:1px solid #E3E3E1;%sscroll-margin-top:130px">\n'
          '      <div style="%s">\n' % (anchor(g), bg, WRAP))
        a('        <h2 style="%s">%s</h2>\n' % (H2, E(g)))
        a('        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(400px,100%),1fr));'
          'gap:14px;margin-top:clamp(18px,2vw,28px);align-items:start">\n')
        for r in mine:
            a('          <article style="%s">\n' % CARD)
            a(entry(r))
            a('          </article>\n')
        a('        </div>\n      </div>\n    </section>\n\n')
    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n' % WRAP)
    a('        <h2 style="%s">%s</h2>\n' % (H2, E(closing[0])))
    for para in closing[1:-1]:
        a('        <p style="%s">%s</p>\n' % (P, EL(para)))
    a('        <p style="margin:0;%s">%s</p>\n' % (SMALL, E(closing[-1])))
    a('      </div>\n    </section>\n\n')
    a('  </main>')
    return path, title, desc, ''.join(m), head(path, title, desc,
                                               [('Home', '/'), ('Directory', '/directory'), (title, path)])


def wound_entry(r):
    o = ['            <h3 style="%s;margin-bottom:6px">%s</h3>\n' % (H3, out_link(r['url'], r['name'])),
         '            <div style="font-size:15.5px;color:#0E0E0E">%s · %s</div>\n' % (E(r['where']), E(r['kind']))]
    if r.get('seen'):
        o.append(detail('How patients are seen', r['seen']))
    if r.get('areas'):
        o.append(detail('Area, as its site puts it', r['areas']))
    if r.get('funding'):
        o.append(detail('Funding its site names', r['funding']))
    if r.get('referral'):
        o.append(detail('Referral', r['referral']))
    return ''.join(o)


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
        intro=('Who these are',
               'A wound that is slow to heal needs somebody to look at it, and outside a '
               'hospital that somebody is often hard to find. These are services whose own '
               'websites say they assess and manage wounds for the public, for aged care '
               'homes or for NDIS participants, and can be contacted directly.',
               'Each entry states what the service’s own site says: who the clinicians '
               'are, how patients are seen, the area it covers and the funding it names. '
               'Where a site does not say, the entry leaves it out. Public hospital clinics '
               'are not listed, and neither are general home care providers that mention '
               'wound care among many services.'),
        closing=('Missing, or out of date?',
                 'Sole practitioners often work under their own name with no website, so '
                 'many are not here. If you run a wound care service that should be listed, '
                 'or your entry is wrong, [tell us](/contact) and we will add or correct it.',
                 'What the different dressings are is in '
                 '[wound dressing types](/learn/wound-dressing-types). Which one a wound '
                 'needs is the decision these services exist to make.',
                 'Compiled by Good Practice Supply, an Australian supplier of medical '
                 'consumables. Checked %s.' % data['checked']))


def waste_entry(r):
    o = ['            <h3 style="%s;margin-bottom:6px">%s</h3>\n' % (H3, out_link(r['url'], r['name'])),
         '            <div style="font-size:15.5px;color:#0E0E0E">%s</div>\n' % E(r['kind'])]
    if r.get('states'):
        o.append(detail('States its page names', r['states']))
    if r.get('waste'):
        o.append(detail('Waste its page names', r['waste']))
    if r.get('model'):
        o.append(detail('How it collects', r['model']))
    if r.get('containers'):
        o.append(detail('Containers', 'Its page says it supplies them'))
    return ''.join(o)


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
        intro=('Who these are',
               'Household sharps go back through a council or pharmacy scheme. A business '
               'cannot use those. A clinic arranges its own collection, and most small '
               'practices do not know who to ring beyond the two or three national names.',
               'Each entry is taken from the company’s own page about clinical or sharps '
               'waste: what kind of operator it is, the states it names, the kinds of waste '
               'it says it takes and how it collects. Some are clinical waste specialists. '
               'Others are washroom hygiene companies whose service is a sharps unit that '
               'is swapped on a schedule, which suits a room that produces a little. '
               'Brokers who arrange a collection through somebody else are not listed.'),
        closing=('Missing, or out of date?',
                 'Local and regional operators are the hardest to find, and we expect many '
                 'are missing. If you run a collection service that should be here, or your '
                 'entry is wrong, [tell us](/contact) and we will add or correct it.',
                 'For households, the council by council answer for Greater Sydney is in '
                 '[sharps disposal in Sydney](/directory/sharps-disposal-sydney), and the '
                 'rest of the country is covered state by state in '
                 '[the sharps disposal guide](/learn/sharps-disposal-australia).',
                 'Compiled by Good Practice Supply, an Australian supplier of medical '
                 'consumables. Checked %s.' % data['checked']))


# ----------------------------------------------------------------------- the hub

# Every directory that is live: path, name, one line, and the count shown on its card.
def listing():
    sharps = load('sharps-sydney.json')
    support = load('support-organisations.json')
    travel = load('flying-with-needles.json')
    wound = load('wound-care-services.json')
    waste = load('clinical-waste-collectors.json')
    return [
        ('/directory/sharps-disposal-sydney', 'Sharps disposal in Sydney, council by council',
         'Where household sharps go in each Greater Sydney council area, from each '
         'council’s own page.',
         '%d councils' % len(sharps['councils']), sharps['checked']),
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
    built = [hub_page(),
             sharps_page('sharps-disposal-sydney'),
             support_page(load('support-organisations.json'), 'support-organisations'),
             travel_page(load('flying-with-needles.json'), 'flying-with-needles'),
             wound_page(load('wound-care-services.json'), 'wound-care-services'),
             waste_page(load('clinical-waste-collectors.json'), 'clinical-waste-collectors')]
    for path, title, desc, body, extra in built:
        assert 70 <= len(desc) <= 170, (path, len(desc))
        doc = page(title, body, script, extra, path)
        target = DOCS + ('/directory.html' if path == '/directory' else path + '.html')
        io.open(target, 'w', encoding='utf-8').write(doc)
        print('%-40s %6d bytes' % (path, len(doc)))
    print('%d directory pages written' % len(built))


if __name__ == '__main__':
    main()
