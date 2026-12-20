"""Publish the same visible catalogue and counts on home and shop, without JS."""
from html import escape
from pathlib import Path
import re

from catalogue import CATEGORIES, TOTAL
import stockroutes

START, END = '<!-- gen:home-products -->', '<!-- /gen:home-products -->'
SHORTCUTS = (
    ('u-100-insulin-syringes', 'Insulin syringes'),
    ('sharps-container-bench', 'Bench sharps containers'),
    ('alcohol-swabs', 'Alcohol swabs'),
    ('hydrocolloid-foam-dressings', 'Hydrocolloid and foam dressings'),
    ('pen-needles', 'Pen needles'),
    ('hypodermic-needles', 'Hypodermic needles'),
    ('luer-lock-syringes', 'Luer lock syringes'),
    ('sterile-gauze-swabs', 'Sterile gauze swabs'),
)


def products():
    catalogue = {p['slug']: '/shop/' + c['slug'] + '/' + p['slug']
                 for c in CATEGORIES for p in c['products']}
    if len(catalogue) != TOTAL:
        raise ValueError('Catalogue product slugs must be unique')
    links = '\n'.join(f'          <a href="{catalogue[key]}" data-chip>{escape(label)}</a>'
                      for key, label in SHORTCUTS)
    cards = []
    for c in CATEGORIES:
        cards.append(f"""          <a href="/shop/{c['slug']}" data-card>
            <span class="gp-cat-image"><img src="{escape(c['img'])}" alt="{escape(c['alt'])}" loading="lazy" decoding="async"></span>
            <span class="gp-cat-title">{escape(c['name'])}<small>{len(c['products'])}</small></span>
          </a>""")
    grid = '\n'.join(cards)
    return f"""    <section id="shop">
      <div class="home-range">
        <div class="home-head">
          <h2>Browse the range</h2>
          <a href="/shop" data-link>View all {TOTAL} products <span data-arrow aria-hidden="true">→</span></a>
        </div>
        <div class="home-categories">
{grid}
        </div>
        <h3>Find a product</h3>
        <div class="home-shortcuts">
{links}
        </div>
        {stockroutes.toolbox()}
      </div>
    </section>"""


def refresh(path):
    s = Path(path).read_text(encoding='utf8')
    start, end = s.index(START) + len(START), s.index(END)
    s = s[:start] + '\n' + products() + '\n    ' + s[end:]
    return re.sub(r"Shop all [0-9]+(?=')", "Shop all %s" % TOTAL, s)
