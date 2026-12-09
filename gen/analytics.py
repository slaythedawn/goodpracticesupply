"""The analytics tag: on every page, or on none.

Google Analytics 4, switched by one value, SEO.GA_ID. While that is empty this
writes nothing and takes out anything an earlier run wrote, so the site carries
no tag at all until the owner supplies the Measurement ID. The privacy policy at
/privacy already covers analytics and cookies, which is why no page says
otherwise. Do not add a sentence to a page about what is or is not tracked: the
policy is the only place that is stated.

It is called from footer.py, which already runs late in every build, so there is
no new step to remember in the build order. It is fenced and idempotent like the
other passes that write into pages they do not own.

The tag also defines window.gpTrack(name, params). The pages call it at four
moments, and only if it exists, so with the tag off those calls do nothing:

    sign_up                 an email sign-up succeeded (page and interest tag)
    product_interest        the same, from a product page (page and product)
    council_lookup          the suburb or postcode finder returned a council
    gauge_finder_complete   the third Gauge Finder question was answered

None of them carries an email address, a suburb, a postcode or a Gauge Finder
answer. Counting that something happened does not need what was typed.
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
        "<script>(function(){if(location.hostname!=='%s')return;"
        "var s=document.createElement('script');s.async=true;"
        "s.src='https://www.googletagmanager.com/gtag/js?id=%s';document.head.appendChild(s);"
        'window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments);};'
        "gtag('js',new Date());gtag('config','%s');"
        "window.gpTrack=function(n,p){gtag('event',n,p||{});};})();</script>\n"
        '%s\n' % (OPEN, host, ga_id, ga_id, CLOSE))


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
    for f in sorted(glob.glob(DOCS + '/**/*.html', recursive=True)):
        # The photo review sheet is ours, not a visitor's.
        if '/internal/' in f:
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
