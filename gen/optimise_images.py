"""Point every photograph at the image optimiser, sitewide.

A post-pass rather than an edit at each of the dozen places an <img> is written,
for the same reason footer.py is a post-pass: the tags are scattered across
shop.py, build.py, tools.py and five hand-written pages, and a rule applied in
one place cannot drift from a rule applied in another.

Run it after everything that writes HTML. It is idempotent: a src already
pointing at the optimiser is left alone.
"""

import glob
import io
import os
import pathlib
import re
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from images import HOSTS, OPTIMISE, optimised, srcset

DOCS = str(pathlib.Path(__file__).resolve().parent.parent / 'docs')

# A photograph in a card or a gallery is never full width on a large screen, so
# telling the browser roughly how wide it will be stops it choosing the largest
# candidate every time.
SIZES_ATTR = ' sizes="(max-width: 700px) 100vw, (max-width: 1200px) 50vw, 33vw"'

# The photograph at the head of a page is the one marked fetchpriority="high".
# It fills about half the page on a desktop, not a third. Under the card rule a
# 1440 pixel screen was sent the 480 pixel file for a 650 pixel slot.
HEAD_SIZES = ' sizes="(max-width: 900px) 100vw, 50vw"'

# The home page hero is full bleed and says so with a data-hero attribute. It
# was under the card rule too, which is why it looked soft on a desktop: the
# browser was told it filled a third of the screen and fetched a file to match.
FULL_SIZES = ' sizes="100vw"'
# The widths above 1920 are for high density screens: a 1440 point laptop at
# two device pixels a point wants 2880. The source photograph has to be that
# wide for them to mean anything, and the hero's is 4096.
FULL_WIDTHS = (640, 1080, 1440, 1920, 2560, 3200, 3840)
SOURCE_WIDTHS = (480, 828, 1080, 1440)

_IMG = re.compile(r'<img\b[^>]*>')
_SOURCE = re.compile(r'<source\b[^>]*>')
_SRC = re.compile(r'src="(https://[^"]+)"')
_ANYSRC = re.compile(r'\ssrc="[^"]*"')
_SRCSET = re.compile(r'\ssrcset="[^"]*"')
_SIZES = re.compile(r'\ssizes="[^"]*"')
_OPT = re.compile(r'/_vercel/image\?url=([^&"]+)&')
_RAWSET = re.compile(r'srcset="(https://[^"\s]+)"')


def _original(tag):
    """The CloudFront address a tag started from, optimised already or not."""
    m = _SRC.search(tag)
    if m:
        return m.group(1)
    m = _OPT.search(tag)
    return urllib.parse.unquote(m.group(1)) if m else None


def _full(tag):
    url = _original(tag)
    if not url or not any(h in url for h in HOSTS):
        return tag
    bare = _SIZES.sub('', _SRCSET.sub('', tag))
    bare = _ANYSRC.sub(' src="%s"' % optimised(url, 1920), bare, count=1)
    return bare[:-1].rstrip() + srcset(url, FULL_WIDTHS) + FULL_SIZES + '>'


def rewrite(tag):
    if 'data-hero' in tag:
        return _full(tag)
    if 'srcset=' in tag or '/_vercel/image' in tag:
        # Already done. The one thing to put right is a head photograph that
        # was given the card rule before the head rule existed.
        if 'fetchpriority="high"' in tag and SIZES_ATTR in tag:
            return tag.replace(SIZES_ATTR, HEAD_SIZES)
        return tag
    m = _SRC.search(tag)
    if not m:
        return tag
    url = m.group(1)
    if not any(h in url for h in HOSTS):
        return tag
    out = tag.replace(m.group(0), 'src="%s"' % optimised(url, 1080))
    ss = srcset(url)
    if ss:
        sizes = HEAD_SIZES if 'fetchpriority="high"' in tag else SIZES_ATTR
        out = out[:-1].rstrip() + ss + sizes + '>'
    return out


def rewrite_source(tag):
    """A <source> in a <picture>. The home page's phone crop was a raw 4.7MB PNG."""
    m = _RAWSET.search(tag)
    if not m or '/_vercel/image' in tag:
        return tag
    url = m.group(1)
    if not any(h in url for h in HOSTS):
        return tag
    out = tag.replace(m.group(0), srcset(url, SOURCE_WIDTHS).strip())
    if 'sizes=' not in out:
        out = out[:-1].rstrip() + FULL_SIZES + '>'
    return out


def rewrite_html(s):
    """Every photograph in a page, pointed at the optimiser. Returns (html, count).

    shop.py calls this on each page as it writes it. The shop is rebuilt
    whenever another generator imports shop.py, and three of them run after
    this pass, so from 2 December 2026 every shop and product page shipped raw
    multi-megabyte PNGs while the build still looked clean.
    """
    if not OPTIMISE:
        return s, 0
    n = [0]

    def sub(fn):
        def inner(m):
            out = fn(m.group(0))
            if out != m.group(0):
                n[0] += 1
            return out
        return inner

    s = _IMG.sub(sub(rewrite), s)
    s = _SOURCE.sub(sub(rewrite_source), s)
    return s, n[0]


def main():
    if not OPTIMISE:
        print('image optimisation off, nothing rewritten')
        return
    os.chdir(DOCS)
    pages = touched = tags = 0
    for pat in ['*.html', 'for/*.html', 'shop/*.html', 'shop/*/*.html',
                'tools/*.html', 'learn/*.html']:
        for f in sorted(glob.glob(pat)):
            s = io.open(f, encoding='utf-8').read()
            pages += 1
            s2, n = rewrite_html(s)
            if s2 != s:
                io.open(f, 'w', encoding='utf-8').write(s2)
                touched += 1
                tags += n
    print('image optimiser: %d tags rewritten across %d of %d pages'
          % (tags, touched, pages))


if __name__ == '__main__':
    main()
