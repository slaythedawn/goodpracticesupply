"""The six legal pages, from the text in legal/.

Does nothing while SEO.LEGAL_LIVE is False, which is its normal state. The
documents arrived from the lawyer as drafts on 27 October 2026 with highlighted
sections that are open questions about how the business actually operates, and
his covering email says they are to be settled before they go live. legal/ is
never served; this is the only thing that copies any of it into docs/.

Three ways this refuses to run, all of them deliberate:

  a missing source file      the switch is on and a document has not arrived
  a surviving !! highlight   an open question would reach a published page
  an empty document          a page that exists and says nothing is worse than
                             no page, because the footer links to it

A legal page is the one kind of page where being absent is better than being
wrong. So every failure here is a hard exit rather than a warning, and the build
stops instead of shipping half a policy.
"""

import io
import os
import pathlib
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo as SEO
import pagemeta as META
from shop import page, prose, WRAP, H1, MONO, crumbs, E

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'legal'
DOCS = str(ROOT / 'docs')

HIGHLIGHT = '!!'


def parse(text, slug):
    """Plain text to [(heading, [paragraph, ...])].

    `# ` opens a section, `## ` a subsection, a blank line separates paragraphs,
    and a line opening with !! is an unresolved highlight carried over from the
    Word document.
    """
    sections, heading, paras, buf, highlights = [], None, [], [], []

    def flush_para():
        if buf:
            paras.append(' '.join(buf).strip())
            del buf[:]

    def flush_section():
        flush_para()
        if heading is not None or paras:
            sections.append((heading or '', list(paras)))
        del paras[:]

    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith(HIGHLIGHT):
            highlights.append(line[len(HIGHLIGHT):].strip())
            continue
        if not line:
            flush_para()
            continue
        if line.startswith('## ') or line.startswith('# '):
            # Both open a section. prose() renders a heading and paragraphs and
            # nothing else: it escapes its input, so a "### Why" pushed into a
            # paragraph renders as the literal characters, which is what the
            # first version of this did. Legal documents are flat numbered
            # clauses in practice, so one heading level loses nothing.
            flush_section()
            heading = line.lstrip('#').strip()
            continue
        buf.append(line)
    flush_section()
    return sections, highlights


def build_one(slug, title, blurb):
    f = SRC / ('%s.txt' % slug)
    if not f.is_file():
        raise SystemExit(
            'legal: %s is missing. SEO.LEGAL_LIVE is on, so every one of the six '
            'documents has to be present. See legal/README.md for the format and '
            'for how to get the text out of the Word files.' % f)

    text = f.read_text(encoding='utf-8')
    sections, highlights = parse(text, slug)

    if highlights:
        raise SystemExit(
            'legal: %s still has %d unresolved highlight%s, and the first is:\n'
            '  %s\n'
            'These are the sections the lawyer marked for discussion because they '
            'have to match how the business actually works. Settle them and remove '
            'the !! lines. Publishing one is publishing a statement about this '
            'business that may not be true.'
            % (slug, len(highlights), '' if len(highlights) == 1 else 's',
               highlights[0][:160]))

    if not any(paras for _, paras in sections):
        raise SystemExit('legal: %s has no content. A page the footer links to '
                         'that says nothing is worse than no page.' % slug)

    path = '/' + slug
    m = []
    a = m.append
    a('<main>\n')
    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n' % WRAP)
    a('        %s\n' % crumbs([('Home', '/'), (title, path)]))
    a('        <h1 style="%s;max-width:26ch">%s</h1>\n' % (H1, E(title)))
    a('        <p style="margin:16px 0 0;font-size:17px;line-height:1.6;color:#3A3A38;'
      'max-width:62ch">%s</p>\n' % E(blurb))
    a('      </div>\n    </section>\n\n')
    a(prose(sections))
    a('  </main>')

    return page(title, ''.join(m), '',
                head_extra=META.blocks(path, META.legal(title, blurb, path)),
                path=path)


# The privacy notice that stands until the six documents are settled.
#
# The owner asked for it on 7 December 2026, the day page counting was switched
# on, so that the site says what it collects. It is not the lawyer's privacy
# policy and makes none of that document's undertakings. It is a list of what
# this website does today, and every sentence was checked against the code on
# the day it was written:
#
#   - no cookie and no browser storage is set anywhere under docs/
#   - docs/search.js loads Vercel Web Analytics, drops everything after the
#     path, and stands down for Do Not Track and Global Privacy Control
#   - api/subscribe.js sends an address, the page and its topic to Resend
#   - api/contact.js and api/apply.js send the form to one mailbox by email
#   - the pages load code from unpkg and fonts from Google Fonts
#
# Change the code and this has to change in the same commit, for the same
# reason as the Gauge Finder's promises. When LEGAL_LIVE is switched on the
# lawyer's privacy policy is written to the same address and replaces it.
PRIVACY_UPDATED = '7 December 2026'
PRIVACY_BLURB = ('What this website collects when you visit, sign up or send us a message, '
                 'and what happens to it. No cookies and no advertising.')
PRIVACY = [
    ('The short version', [
        'We collect as little as we can. This website sets no cookies, shows no advertising '
        'and does not sell or share personal information. This page describes the website as '
        'it works today and was last updated on %s.' % PRIVACY_UPDATED,
    ]),
    ('When you visit', [
        'We count page views with Vercel Web Analytics. It uses no cookies and does not follow '
        'you from one website to another. It records the page viewed, the website you came '
        'from, the kind of device and browser, and the country. When you follow a link to '
        'another website, we count the click and the name of that website.',
        'Anything after the page address, such as a search term, is removed before a count is '
        'sent. If your browser sends a Do Not Track or Global Privacy Control signal, nothing '
        'is counted.',
        'The website is hosted by Vercel. Like any web host, it receives your IP address in '
        'order to deliver a page, and its servers may be outside Australia. Fonts are loaded '
        'from Google Fonts and some of the code that runs the pages from a public content '
        'delivery network, so your browser makes requests to those services as well.',
    ]),
    ('The Gauge Finder, the calculator and search', [
        'The Gauge Finder and the reconstitution calculator run in your browser. What you '
        'enter stays in that browser tab. It is not sent to us and it is not stored.',
        'The search on this website and the search in the directory also run in your browser. '
        'What you type is not sent to us.',
    ]),
    ('When you give us your email address', [
        'If you leave an email address in a sign-up box, we keep the address, the page you '
        'were on and what that page was about. We use it to send restock notices and new '
        'guides, two or three emails a month at most. Every email has a link that stops them.',
        'The list is held by Resend, the service that sends our email. We do not sell it or '
        'share it with anyone else.',
    ]),
    ('When you send us a message', [
        'If you use the contact form or apply for a clinic account, what you put in the form '
        'reaches us by email: your name, your email address, the name of your practice and '
        'its ABN if you gave them, and your message. We use it to answer you.',
    ]),
    ('Orders, payments and health information', [
        'This website does not take orders or payments yet, so we hold no order, delivery or '
        'payment details. This page will be updated before that changes.',
        'We do not ask what you are treating or what you have been prescribed, and nothing on '
        'this website needs you to tell us.',
    ]),
    ('Seeing, correcting or deleting what we hold', [
        'Write to hello@gpsupply.com.au and we will tell you what we hold about you, correct '
        'it or delete it. To stop our emails, use the link in any of them or write to the '
        'same address.',
    ]),
]


def interim_privacy():
    path, title = '/privacy', 'Privacy'
    m = []
    a = m.append
    a('<main>\n')
    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n' % WRAP)
    a('        %s\n' % crumbs([('Home', '/'), (title, path)]))
    a('        <h1 style="%s;max-width:26ch">%s</h1>\n' % (H1, E(title)))
    a('        <p style="margin:16px 0 0;font-size:17px;line-height:1.6;color:#3A3A38;'
      'max-width:62ch">%s</p>\n' % E(PRIVACY_BLURB))
    a('      </div>\n    </section>\n\n')
    a(prose(PRIVACY))
    a('  </main>')
    # The header menus are part of the page component, so the page needs the
    # same component script every other generated page carries.
    from shop import LEARNCOLS, MENUCOLS, HEADER_VALS, REVEAL, SCRIPT_OPEN
    from guides import SCRIPT
    script = SCRIPT % (SCRIPT_OPEN, REVEAL, HEADER_VALS, LEARNCOLS, MENUCOLS)
    head = '\n'.join([META.blocks(path, META.legal(title, PRIVACY_BLURB, path)),
                      SEO.jsonld(SEO.breadcrumbs([('Home', '/'), (title, path)]))])
    return page(title, ''.join(m), script, head_extra=head, path=path)


def main():
    if not SEO.LEGAL_LIVE:
        io.open(os.path.join(DOCS, 'privacy.html'), 'w', encoding='utf-8').write(interim_privacy())
        print('legal: LEGAL_LIVE is off. The six documents are drafts, see legal/README.md, '
              'so only the short privacy notice was written.')
        return 0
    # Build all six, then write all six. Two reasons, and the first one bit.
    #
    # io.open(path, 'w') truncates before the expression that produces the
    # content runs, so writing as it went left a zero byte docs/terms.html
    # behind when the first document was refused, and footer.py then died
    # trying to patch a page with no footer in it.
    #
    # The second is the real one: the footer links to all six, so six pages or
    # none. Five live policies and one 404 is worse than no policies.
    built = []
    for slug, title, blurb in SEO.LEGAL_PAGES:
        built.append((slug, title, build_one(slug, title, blurb)))
    for slug, title, html in built:
        io.open('%s/%s.html' % (DOCS, slug), 'w', encoding='utf-8').write(html)
        print('  %-14s %s' % (slug, title))
    print('legal: wrote %d pages' % len(built))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
