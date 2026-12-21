# Head tags and structured data for the seven hand-written pages.
#
# index, about, contact, learn, gauge-finder, always-stocked and clinic-portal
# are not generated, so nothing was putting a description, a canonical, Open
# Graph or any structured data on them. They were the only pages open to search,
# which made that the wrong way round.
#
# The block is fenced by a comment pair and replaced wholesale on every run, so
# running this twice is the same as running it once.

import io, os, pathlib, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pagemeta as META
import homepage
import signup
import seo as SEO

DOCS = str(pathlib.Path(__file__).resolve().parent.parent / 'docs')
OPEN, CLOSE = SEO.HEADMETA_OPEN, SEO.HEADMETA_CLOSE

FILES = {
    'index.html': '/', 'about.html': '/about', 'contact.html': '/contact',
    'learn.html': '/learn', 'gauge-finder.html': '/gauge-finder',
    'always-stocked.html': '/always-stocked', 'clinic-portal.html': '/clinic-portal',
}


def finder_metadata(path):
    """Describe the label matcher. There is no offer to purchase a kit."""
    title = 'Needle Gauge Finder & Syringe Size Guide Australia'
    desc = ('Match the gauge, length or capacity on a needle or syringe label. '
            'See the equipment in 3D, compare pack sizes and register for stock alerts.')
    app = SEO.web_application(path=path, name=title, description=desc)
    app.pop('offers', None)
    return '\n'.join([SEO.head_tags(path=path, title=title, description=desc),
                      SEO.jsonld(app), SEO.jsonld(SEO.breadcrumbs(META.CRUMBS[path]))])


def main():
    # Keep forms on the hand-written pages in sync with the shared capture code.
    signup.main()
    for f, path in sorted(FILES.items()):
        # Leave enquiry and registration pages intact, including their existing tag order.
        if f in ('contact.html', 'clinic-portal.html'):
            continue
        p = os.path.join(DOCS, f)
        s = (homepage.refresh(p) if path == '/' else io.open(p, encoding='utf-8').read())
        s = SEO.strip_headmeta(s)
        tags = finder_metadata(path) if path == '/gauge-finder' else META.blocks(path, META.FIXED[path])
        block = '%s\n%s\n%s\n' % (OPEN, tags, CLOSE)
        assert '</head>' in s, f
        s = s.replace('</head>', block + '</head>', 1)
        s = SEO.set_robots(s, path)
        io.open(p, 'w', encoding='utf-8').write(s)
        n = block.count('application/ld+json')
        print('%-22s %-34s %d json-ld block%s' % (f, path, n, '' if n == 1 else 's'))


if __name__ == '__main__':
    main()
