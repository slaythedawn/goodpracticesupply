"""Add buying comparisons after the standard chart and catalogue builds.

The product options, account forms, chart measurements and FAQs belong to
the core generators. Read their output and insert the comparison alongside
it. Stop on an unexpected template rather than publishing a partial page.
"""
from html import escape
import json
import re

import adjacentranges
import categorylayout
from catalogue import CATEGORIES
import dressingpacks
import gaugepair
import gauzechoices
import seo
import stockroutes
import syringepacks
import tapestock
import toolpages
import visualchoices


META = {
    'syringes-needles': dict(title='Syringes, insulin needles and Luer fittings'),
    'gloves-ppe': dict(title='Disposable gloves, nitrile gloves and surgical masks',
        desc='Compare planned nitrile gloves, latex gloves, surgical face masks and isolation gowns. Check proposed sizes and register interest in a pack.'),
    'taping-supports': dict(title='Sports tape, strapping tape and kinesiology tape',
        desc='Compare rigid strapping tape, elastic adhesive bandages and kinesiology tape. Calculate how many rolls, boxes or cartons your club needs to restock.'),
}


def replace_once(html, old, new):
    if html.count(old) != 1:
        raise ValueError('Review template around ' + old[:65])
    return html.replace(old, new, 1)


def insert_before_section(html, label, block):
    if not block or block in html:
        return html
    if html.count(label) != 1:
        raise ValueError('Review section label ' + label)
    index = html.rindex('    <section ', html.index('<main'), html.index(label))
    return html[:index] + block + html[index:]


def metadata(html, slug):
    head, body = html.split('</head>', 1)
    for key, new in META.get(slug, {}).items():
        old = seo.CATEGORY_SEO[slug][key]
        if escape(new) in head:
            continue
        # Limit the update to the category title, descriptions and schema.
        lines = []
        for line in head.splitlines(keepends=True):
            if line.startswith(('<title>', '<meta ')):
                line = line.replace(escape(old), escape(new))
            elif '"@type":"CollectionPage"' in line:
                line = line.replace(json.dumps(old), json.dumps(new))
            lines.append(line)
        head = ''.join(lines)
        if escape(new) not in head or json.dumps(new) not in head:
            raise ValueError('Missing category metadata for ' + slug)
    return head + '</head>' + body


def category_page(file, category, path):
    slug = category['slug']
    html = metadata(file.read_text(encoding='utf-8'), slug)
    html = categorylayout.layout(html, category)
    jump = stockroutes.jump(path)
    if jump and jump not in html:
        start = html.index('<h1', html.index('<main'))
        end = html.index('</p>', html.index('</h1>', start)) + 4
        html = html[:end] + jump + html[end:]
    panels = ''
    if slug == 'taping-supports':
        panels = tapestock.block()
    if slug == 'syringes-needles':
        panels = syringepacks.block()
    panels += dressingpacks.block(path) + adjacentranges.block(path)
    if panels and panels not in html:
        anchor = '    <section style="background:#1C4034;color:#FAFAFA">'
        html = replace_once(html, anchor, panels + anchor)
    file.write_text(html, encoding='utf-8')


def product_page(file, product, path):
    slug = product['slug']
    original = file.read_text(encoding='utf-8')
    draw = gauzechoices if slug == 'sterile-gauze-swabs' else visualchoices
    with_choices = draw.decorate(original, product)
    if slug == 'pen-needles':
        theme = '<link rel="stylesheet" href="/finder-shell.css">'
        if theme not in with_choices:
            with_choices = replace_once(with_choices, '</head>', theme + '\n</head>')
    if with_choices != original:
        file.write_text(with_choices, encoding='utf-8')
    panels = (syringepacks.product(slug) + dressingpacks.block(path)
              + adjacentranges.block(path) + stockroutes.product(slug))
    if not panels:
        return
    label = '>' + escape('Questions about ' + seo.lower_name(product['name'])) + '</h2>'
    html = insert_before_section(file.read_text(encoding='utf-8'), label, panels)
    file.write_text(html, encoding='utf-8')


def gauge_comparison(file):
    html = file.read_text(encoding='utf-8')
    if 'id="compare-gauges"' in html:
        return
    rows, colours = [], {}
    for row in re.findall(r'<tr [^>]*data-gauge="[^"]+".*?</tr>', html, re.S):
        name, colour = re.search(r'data-gauge="([^"]+)" data-hub="([^"]+)"', row).groups()
        outer, inner = re.findall(r'<td>([\d.]+)</td>', row)
        colours[colour] = re.search(r'class="gc-dot" style="background:([^"]+)"', row).group(1)
        rows.append((name, outer, inner, colour))
    if len(rows) != html.count('data-gauge="') or len(rows) != 25:
        raise ValueError('Review chart rows and measurements')
    # Keep the label matcher next to the lookup without passing on the search.
    controls = '<div class="gc-controls" role="search"'
    finder = stockroutes.links([('Match my label in Gauge Finder', '/gauge-finder')])
    html = replace_once(html, controls, finder + '\n          ' + controls)
    source = '>Sources and scope</a></p>'
    html = replace_once(html, source, '>Sources and scope</a> · <a class="gc-link" href="#compare-gauges">Compare two gauges</a></p>')
    html = insert_before_section(html, '>Needles and syringes by size</h2>', gaugepair.block(rows, colours))
    file.write_text(html, encoding='utf-8')


def extend_pages(docs):
    toolpages.write_tools(docs)
    gauge_comparison(docs / 'learn/needle-gauge-chart.html')
    for cat in CATEGORIES:
        path = '/shop/' + cat['slug']
        category_page(docs / (path[1:] + '.html'), cat, path)
        for product in cat['products']:
            url = path + '/' + product['slug']
            product_page(docs / (url[1:] + '.html'), product, url)
