"""Analytics for public non-legal pages.

Google Analytics 4, switched by one value, SEO.GA_ID. While that is empty this
writes nothing and takes out anything an earlier run wrote, so the site carries
no tag at all until the owner supplies the Measurement ID. The privacy policy at
/privacy already covers analytics and cookies, which is why no page says
otherwise. Do not add a sentence to a page about what is or is not tracked: the
policy is the only place that is stated.

It is called from footer.py, which already runs late in every build, so there is
no new step to remember in the build order. It is fenced and idempotent like the
other passes that write into pages they do not own.

The shared script only starts on the production hostname. Its conversion
parameters are an allowlist of coarse labels. Run its isolated collector with
node --test checks/analytics.test.mjs. No test requests reach Google or Resend.
"""

import glob
import io
import os
import pathlib
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo as SEO

DOCS = str(pathlib.Path(__file__).resolve().parent.parent / 'docs')
OPEN, CLOSE = '<!-- gen:analytics -->', '<!-- /gen:analytics -->'
_BLOCK = re.compile(r'[ \t]*' + re.escape(OPEN) + r'.*?' + re.escape(CLOSE) + r'\n?', re.S)


def snippet(ga_id):
    # A wrong ID fails silently in the browser: the tag loads and nothing is
    # ever recorded. So the shape is checked here, where it fails loudly.
    assert re.fullmatch(r'G-[A-Z0-9]{6,14}', ga_id), 'GA_ID does not look like a GA4 Measurement ID: %r' % ga_id
    # The tag loads on the real site only. The same pages are opened hundreds of
    # times a day by the checks, on a local server here and again in CI, and a
    # tag that fired there would fill the reports with visits nobody made.
    host = SEO.ORIGIN.split('//', 1)[1].split('/', 1)[0]
    return (
        '%s\n'
        '<script defer src="/gp-analytics.js" data-host="%s" data-measurement="%s"></script>\n'
        '%s\n' % (OPEN, host, ga_id, CLOSE))


def apply(html, ga_id):
    html = _BLOCK.sub('', html)
    if not ga_id:
        return html
    i = html.find('</head>')
    assert i != -1, 'page has no </head>'
    return html[:i] + snippet(ga_id) + html[i:]


def main(ga_id=None):
    ga_id = SEO.GA_ID if ga_id is None else ga_id
    changed = total = 0
    # Legal pages keep their existing, separately approved markup.
    protected = {DOCS + '/' + slug + '.html' for slug, *_ in SEO.LEGAL_PAGES}
    # Enquiry and trade registration pages keep their existing tracking too.
    protected.update({DOCS + '/contact.html', DOCS + '/clinic-portal.html'})
    for f in sorted(glob.glob(DOCS + '/**/*.html', recursive=True)):
        # The photo review sheet is ours, not a visitor's.
        if '/internal/' in f or f in protected:
            continue
        s = io.open(f, encoding='utf-8').read()
        s2 = apply(s, ga_id)
        total += 1
        if s2 != s:
            io.open(f, 'w', encoding='utf-8').write(s2)
            changed += 1
    print('analytics: %s, %d pages, %d updated' % (ga_id or 'off', total, changed))


if __name__ == '__main__':
    main()
