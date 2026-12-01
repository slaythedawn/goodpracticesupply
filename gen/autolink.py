"""Apply the approved internal links to the built pages.

seo/internal_links.py decides which links would help a reader. Applying them was
a manual job, done once by hand, which is why the link graph improved in one
afternoon in September and not since. This closes that gap: the loop suggests on
every run and this puts them in.

It works on built HTML rather than on the Python that generates it, for the same
reason footer.py and optimise_images.py do. The copy lives inside quoted strings
across guidecontent.py, catalogue.py and the CATEGORY_SEO table, and a script
that rewrites source strings to insert markup is a script that will one day put a
link inside a Python literal and take the build down. A post-pass over rendered
HTML can be read, re-run, and reverted by rebuilding.

Rules it will not break:

  Only inside <main>, and only inside a <p>. Headings, tables, nav, the footer
  and anything in an attribute are left alone.
  Never inside an existing <a>. Nested anchors are invalid and the second one
  silently swallows the first.
  One link per target per page. A page that mentions sharps four times gets one
  link, not four.
  Whole words only. The substring trap that put "ear syringe" in the wrong
  cluster applies here too, and here it would be visible.

Idempotent. A page that already links to the target is skipped, so running it
twice changes nothing and the build stays reproducible.

Links are applied from a ledger, seo/internal-links-applied.json, and not from
the day's suggestions. Applying straight from the suggestions made every link
flip on alternate days. The suggester does not suggest a link a page already
has, so the day after a link went in it dropped out of the suggestions, the
rebuild regenerated the page without it, and nothing put it back. The day after
that it was suggested again. Ten pages changed every night for a fortnight with
no change to their copy, and the sitemap stamped each of them as updated each
time. A date that moves when nothing has changed is a date Google learns to
ignore.

So a suggestion is approved once and then stays. Today's suggestions are added
to the ledger if they are new, the ledger is applied in the order it was built,
and a row leaves it only when its page or its anchor text no longer exists.
"""

import html
import io
import json
import os
import pathlib
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inline import LINKSTYLE

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / 'docs'
SUGGESTED = ROOT / 'seo' / 'internal-links-suggested.json'
LEDGER = ROOT / 'seo' / 'internal-links-applied.json'

# Only links the model was confident about. The suggester's own default is 0.75
# and four suggestions once landed at exactly the threshold, so this sits above
# it rather than on it.
THRESHOLD = 0.8

# A page that sprouts links reads as a link farm and helps nobody.
MAX_PER_PAGE = 4

PARA = re.compile(r'(<p\b[^>]*>)(.*?)(</p>)', re.S)
ANCHOR_SPLIT = re.compile(r'(<a\b.*?</a>|<[^>]+>)', re.S)


# seo/internal_links.py writes from / to / confidence. This file was written
# against source / target / score, which no version of the suggester has ever
# emitted. So every row read as score 0, fell below THRESHOLD and was dropped:
# autolink has sat in the build order since September reporting "nothing to
# apply" while 97 suggestions, all of them already above the threshold, sat in
# the file. That is why the link graph has not moved since the one manual
# afternoon the docstring above describes.
#
# Read the names the suggester actually writes, keep the old spellings as a
# fallback in case an older file is still around, and normalise to the names the
# rest of this module uses.
FIELDS = (('source', ('from', 'source')),
          ('target', ('to', 'target')),
          ('score', ('confidence', 'score', 'helps')),
          ('anchor', ('anchor',)))


def load():
    if not SUGGESTED.exists():
        return []
    data = json.loads(SUGGESTED.read_text(encoding='utf-8'))
    rows = data.get('suggestions', data) if isinstance(data, dict) else data
    out = []
    for r in rows:
        row = {}
        for name, spellings in FIELDS:
            for spelling in spellings:
                if r.get(spelling) not in (None, ''):
                    row[name] = r[spelling]
                    break
        # A suggestion with no anchor is one the suggester could not place in the
        # rendered copy. It needs a human to write the sentence, not a regex.
        if not (row.get('source') and row.get('target') and row.get('anchor')):
            continue
        if (row.get('score') or 0) < THRESHOLD:
            continue
        out.append(row)
    return out


def as_path(rel):
    path = rel[:-len('.html')] if rel.endswith('.html') else rel
    if path.endswith('/index'):
        path = path[:-len('/index')] or '/'
    return path or '/'


def main_span(doc):
    m = re.search(r'<main\b.*?</main>', doc, re.S)
    return (m.start(), m.end()) if m else None


def link_once(main_html, anchor, href):
    """Wrap the first free occurrence of `anchor` inside a paragraph."""
    escaped = html.escape(anchor)
    # The boundary has to refuse a hyphen as well as a letter or a digit. With
    # [A-Za-z0-9] alone, the suggested anchor "100 insulin" matched inside
    # "U-100 insulin syringe", because the hyphen counted as a word boundary.
    # That rendered as "U-" followed by a link starting mid-term, splitting a
    # piece of terminology that has to stay whole to stay accurate. An anchor
    # butting against a hyphen on either side is always the wrong span.
    pattern = re.compile(r'(?<![A-Za-z0-9-])' + re.escape(escaped)
                         + r'(?![A-Za-z0-9-])')
    replacement = '<a href="%s" style="%s">%s</a>' % (href, LINKSTYLE, escaped)
    done = [False]

    def do_para(m):
        if done[0]:
            return m.group(0)
        open_tag, body, close_tag = m.groups()
        # Split so that existing anchors and tags are never touched, only the
        # text between them.
        parts = ANCHOR_SPLIT.split(body)
        for i, part in enumerate(parts):
            if part.startswith('<'):
                continue
            new, n = pattern.subn(replacement, part, count=1)
            if n:
                parts[i] = new
                done[0] = True
                break
        return open_tag + ''.join(parts) + close_tag if done[0] else m.group(0)

    out = PARA.sub(do_para, main_html)
    return (out, True) if done[0] else (main_html, False)


def load_ledger():
    if not LEDGER.exists():
        return []
    rows = json.loads(LEDGER.read_text(encoding='utf-8'))
    return [r for r in rows
            if r.get('source') and r.get('target') and r.get('anchor')]


def merge(ledger, rows):
    """Add today's suggestions to the ledger, strongest first, never twice.

    A pair is one source and one target. If the suggester comes back tomorrow
    with a different anchor for a pair that is already in, the first anchor
    stays: changing it would move the link, which is the flapping this ledger
    exists to stop.
    """
    known = set((r['source'], r['target']) for r in ledger)
    added = 0
    for r in sorted(rows, key=lambda r: (-(r.get('score') or 0),
                                         r['source'], r['target'])):
        key = (r['source'], r['target'])
        if key in known:
            continue
        known.add(key)
        ledger.append({'source': r['source'], 'target': r['target'],
                       'anchor': r['anchor']})
        added += 1
    return added


def main():
    ledger = load_ledger()
    added = merge(ledger, load())
    if not ledger:
        print('autolink: no suggestions at or above %.2f and nothing in the '
              'ledger, nothing to apply' % THRESHOLD)
        return 0

    by_source = {}
    for r in ledger:
        by_source.setdefault(r['source'], []).append(r)

    applied = skipped = waiting = 0
    touched = 0
    dead = set()
    for source, items in sorted(by_source.items()):
        path = DOCS / source.lstrip('/')
        if not path.exists():
            print('  no such page, dropped from the ledger: %s' % source)
            dead.update((r['source'], r['target']) for r in items)
            continue
        doc = io.open(path, encoding='utf-8').read()
        span = main_span(doc)
        if not span:
            continue
        head, main_html, tail = doc[:span[0]], doc[span[0]:span[1]], doc[span[1]:]
        before = main_html
        placed = 0
        # Ledger order, which is the order the links were approved in. Sorting
        # by today's score here would let a new suggestion push an old link off
        # a full page, and the page would change with no change to its copy.
        for r in items:
            href = as_path(r['target'])
            if not (DOCS / (r['target'].lstrip('/'))).exists() \
                    and not (DOCS / (r['target'].lstrip('/') + '.html')).exists():
                dead.add((r['source'], r['target']))
                continue
            if 'href="%s"' % href in main_html:
                skipped += 1
                continue
            if placed >= MAX_PER_PAGE:
                waiting += 1
                continue
            main_html, ok = link_once(main_html, r['anchor'], href)
            if ok:
                applied += 1
                placed += 1
            else:
                # The words are no longer in the copy, or an earlier link on
                # this page already covers them. Either way it cannot be
                # placed, and keeping it would only be counted every night.
                dead.add((r['source'], r['target']))
        if main_html != before:
            io.open(path, 'w', encoding='utf-8').write(head + main_html + tail)
            touched += 1

    kept = [r for r in ledger if (r['source'], r['target']) not in dead]
    text = json.dumps(kept, indent=1) + '\n'
    if not LEDGER.exists() or LEDGER.read_text(encoding='utf-8') != text:
        LEDGER.write_text(text, encoding='utf-8')

    print('autolink: %d link%s applied across %d page%s, %d already present, '
          '%d waiting on a full page, %d new in the ledger today, %d dropped, '
          '%d in the ledger'
          % (applied, '' if applied == 1 else 's', touched,
             '' if touched == 1 else 's', skipped, waiting, added, len(dead),
             len(kept)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
