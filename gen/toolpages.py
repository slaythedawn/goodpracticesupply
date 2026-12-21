"""Public stocktaking and product enquiry tools. No new data endpoints."""
from pathlib import Path

import pagemeta as meta
import restock, supplylist, stockroutes, stocktake
from catalogue import CATEGORIES
from shop import (page, crumbs, H1, LEAD, SCRIPT_OPEN, HEADER_VALS,
                  LEARNCOLS, MENUCOLS, E)

# The shared page runtime replaces the initial DOM. Each tool delegates
# its controls at document level so they work after the page has mounted.
SCRIPT = """%s
class Component extends DCLogic {
  state = { menu: null };
  renderVals() {
    return {
%s
%s
%s
    };
  }
}
</script>""" % (SCRIPT_OPEN, HEADER_VALS, LEARNCOLS, MENUCOLS)


EXAMPLES = {
    stockroutes.KIT: (
        ('How to count an open box',
         'Suppose your kit list calls for 120 plasters. One sealed box of 100 and 14 loose plasters give you 114 on hand. Enter 120 as the target and 114 as the count. The gap is six. With the proposed box of 100, you would have 94 spare after refilling the kit.'),
        ('Checking several kits',
         'Print a separate sheet for each location. Write down the shortfall for each item before rounding to full boxes. If two kits each need six of the same plaster, one box of 100 covers the combined shortfall of 12. Keep different sizes on separate lines. Check the product link for other pack sizes before you register interest.')),
    stockroutes.ASK: (
        ('What to put in a club supply enquiry',
         'Give the number of rolls and the width for each tape. For example, a club after 16 rolls of 38 mm rigid strapping tape and six 5 m rolls of kinesiology tape can ask about two boxes of rigid tape and one box of kinesiology tape. If the club also needs ankle supports, add those as a separate request.'),
        ('Matching a clinic stock list',
         'Copy the product code and size from each box. Include the unit you counted, especially for items such as gloves, where a count might mean individual gloves or boxes. For a mixed order, put each size on its own line. Check how many items the proposed pack contains before converting your count into boxes.'),
        ('When you need a different format',
         'Use the request option for the exact item you want. A hydrocolloid roll, a patch and a boxed dressing are different formats. For compression socks, include the size and label details in your question. A request lets us know what you are looking for.'))
}


EXAMPLES[stocktake.PATH] = stocktake.EXAMPLES


def tool(path, category, heading, intro, body, next_links):
    art = next(c for c in CATEGORIES if c['slug'] == category)
    data = dict(meta.FIXED[path], image=art['img'])
    trail = crumbs([('Home', '/'), ('Guides', '/learn'), (heading, None)])
    examples = ''.join(f'<article><h2 style="font-size:23px;margin:0 0 10px">{E(t)}</h2>'
                       f'<p style="font-size:16px;line-height:1.55;margin:0">{E(p)}</p></article>'
                       for t, p in EXAMPLES[path])
    main = f"""<main>
    <section style="border-bottom:1px solid #e3e3e1">
      <div data-gp-pagehead style="max-width:1440px;margin:auto;padding:clamp(24px,4vw,52px) clamp(20px,5vw,72px)">
        {trail}
        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr));gap:24px;align-items:center">
          <div><h1 style="{H1}">{E(heading)}</h1><p style="{LEAD}">{E(intro)}</p></div>
          <img src="{E(art['img'])}" alt="{E(art['alt'])}" fetchpriority="high"
            style="display:block;width:100%;object-fit:cover;max-height:222px;aspect-ratio:3/1;border-radius:22px">
        </div>
      </div>
    </section>
    {body}
    <section style="max-width:1440px;margin:auto;padding:32px clamp(20px,5vw,72px) 56px">
      <div style="display:grid;gap:28px;grid-template-columns:repeat(auto-fit,minmax(min(290px,100%),1fr));margin-bottom:36px">{examples}</div>
      <h2 style="font-size:clamp(22px,2.5vw,30px);letter-spacing:-.03em">Compare more supplies</h2>
      {stockroutes.links(next_links)}
    </section>
  </main>"""
    return page(data['title'], main, SCRIPT, head_extra=meta.blocks(path, data), path=path)


def write_tools(docs):
    countsheet = tool(stocktake.PATH, 'taping-supports', stocktake.HEADING, stocktake.INTRO,
        stocktake.block(), [('Prepare a supply enquiry', stockroutes.ASK),
            ('Calculate clinic refills', stockroutes.CLINIC), ('Check first aid kits', stockroutes.KIT)])
    checklist = tool(stockroutes.KIT, 'wound-care', 'First aid kit checklist',
        'Count the items in your kit, work out how many refill packs you need and print a sheet for your next check. Use your own kit list to decide what belongs in it.',
        restock.block('kit'), [('Browse bandages and dressings', '/shop/wound-care'),
            ('Compare gauze sizes', '/learn/gauze-swabs-explained'),
            ('Ask about other items', stockroutes.ASK)])
    enquiry = tool(stockroutes.ASK, 'taping-supports', 'Medical supplies enquiry list',
        'Build a list for your clinic or sports club. Open a product to register interest, or copy your list into a product enquiry.',
        supplylist.block(), [('Sports tape calculator', stockroutes.ROLLS),
            ('Clinic stocktake', stockroutes.CLINIC), ('First aid kit checklist',stockroutes.KIT)])
    for path, content in [(stocktake.PATH, countsheet), (stockroutes.KIT, checklist), (stockroutes.ASK, enquiry)]:
        (Path(docs) / (path[1:] + '.html')).write_text(content, encoding='utf-8')

