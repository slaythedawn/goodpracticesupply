"""Stock counts for existing kits and clinics, drawn from the proposed range."""
from html import escape
import re

import seo
from catalogue import CATEGORIES, SOURCING

# Keep calculations in individual pieces. The first listed bulk pack gives
# one consistent comparison for each row, even if singles are also listed.
ITEMS = {
    'kit': (
        ('adhesive-plasters', 'plasters'),
        ('sterile-gauze-swabs', 'swabs'),
        ('non-adherent-dressings', 'dressings'),
        ('fixation-tape', 'rolls'),
        ('conforming-bandages', 'rolls'),
        ('crepe-bandages', 'rolls'),
        ('cohesive-bandage', 'rolls'),
    ),
    'clinic': (
        ('alcohol-swabs', 'swabs'),
        ('sterile-gauze-swabs', 'swabs'),
        ('blueys-underpads', 'pads'),
        ('cotton-wool-balls', 'balls'),
        ('tongue-depressors', 'depressors'),
        ('isolation-gowns', 'gowns'),
        ('surgical-masks-level-2', 'masks'),
        ('island-dressings', 'dressings'),
    ),
}
PRODUCTS = {p['slug']: (p, '/shop/' + c['slug'] + '/' + p['slug'])
            for c in CATEGORIES for p in c['products']}


def _row(slug, unit):
    product, href = PRODUCTS[slug]
    if slug not in SOURCING:
        raise ValueError('Review stocktake entry outside the first range: ' + slug)
    pack = next((m for label, _ in product['packs']
                 if (m := re.fullmatch(r'(Box|Bag|Pack) of ([1-9][0-9]*)(?: rolls)?', label))), None)
    if not pack:
        raise ValueError('No countable bulk pack for ' + slug)
    kind, size = pack.groups()
    name = escape(product['name'])
    fields = []
    for key, label in [('target', 'Target'), ('have', 'On hand')]:
        fields.append(f'''<label><span>{label}</span>
        <input type="text" inputmode="numeric" autocomplete="off" id="rs-{slug}-{key}"
          aria-label="{name}, {label.lower()} in {unit}" aria-describedby="rs-counts"></label>''')
    return f'''<div class="rs-line" data-size="{size}" data-kind="{kind.lower()}">
      <div class="rs-item"><a href="{escape(href)}">{name}<span aria-hidden="true"> ↗</span></a>
        <small>{kind} of {size} {unit}</small></div>
      {''.join(fields)}
      <output for="rs-{slug}-target rs-{slug}-have" aria-label="{name} refill"></output>
      <span class="rs-paper"></span>
    </div>'''


def block(mode):
    if mode not in ITEMS:
        raise ValueError('Unknown stocktake mode: ' + mode)
    title = 'First aid kit stocktake' if mode == 'kit' else 'Clinic supplies stocktake'
    intro = ('Start with the list inside your first aid kit. Use the rows that match it and '
             'write any other items on the printed sheet.' if mode == 'kit' else
             'Count one room or cupboard at a time. Keep different sizes on separate sheets '
             'so a box in one size does not count towards another.')
    route = ('Open a product name to compare the other pack sizes.' if seo.PURCHASABLE else
             'Ordering is closed. Open a product name to compare proposed packs and register interest.')
    rows = '\n'.join(_row(*item) for item in ITEMS[mode])
    return f'''<section id="restock" aria-labelledby="rs-title">
    {CSS}
    <div class="rs-top">
      <div><h2 id="rs-title">{title}</h2><p>{intro}</p></div>
      <div class="rs-tools">
        <button type="button" data-rs-print>Print checklist</button>
        <button type="button" data-rs-clear>Clear counts</button>
      </div>
    </div>
    <p class="rs-paper">Good Practice Supply &nbsp; / &nbsp; Date __________________ &nbsp; Kit or room __________________________</p>
    <p id="rs-counts">Enter individual items in whole numbers. Set your own target and count what you have on hand.
      Enter 0 for none or leave both fields blank to skip an item.</p>
    <noscript>Use your browser to print a blank sheet. Enable JavaScript for automatic pack counts.</noscript>
    <div class="rs-list">
      <div class="rs-head" aria-hidden="true"><span>Item and proposed pack</span><span>Target</span>
        <span>On hand</span><span>Refill</span><span class="rs-paper">Next expiry</span></div>
      {rows}
      <div class="rs-paper rs-extra">Other items and expiry dates</div>
      <div class="rs-end">
        <strong data-rs-status role="status">No items counted yet</strong>
        <span>Each line rounds up to the next full pack when needed. Spare items are those above your target.</span>
      </div>
    </div>
    <p class="rs-route">{route} Pack counts come from the listed products.
      Print before leaving this page to keep your figures.</p>
    {SCRIPT}
  </section>'''


CSS = '''<style>
#restock{max-width:1440px;margin:auto;padding:clamp(34px,5vw,70px) clamp(20px,5vw,72px);
  scroll-margin-top:var(--gp-header-h,132px);color:#143026}
#restock h2{margin:0 0 12px;font:600 clamp(26px,3vw,40px)/1.1 Archivo,sans-serif;letter-spacing:-.035em}
#restock p{font-size:16px;line-height:1.55;margin:0;max-width:75ch}
#restock .rs-top,#restock .rs-end{display:flex;justify-content:space-between;flex-wrap:wrap;align-items:center;gap:16px}
#restock .rs-top>div:first-child{flex:1 1 460px}
#restock .rs-tools{display:flex;flex-wrap:wrap;gap:8px}
#restock button{color:#143026;background:transparent;border:1px solid #98afa3;font:600 15px/1.3 Archivo,sans-serif;
  border-radius:100px;padding:12px 16px;min-height:44px;cursor:pointer}
#restock [data-rs-print]{background:#1c4034;color:#fff;border-color:#1c4034}
#restock button:hover{background:#d8eb95;color:#143026}
#restock #rs-counts,#restock .rs-route{font-size:15px;color:#42594f;margin:16px 0 0}
#restock .rs-list{margin-top:20px;border:1px solid #d4e0d9;border-radius:20px;overflow:hidden}
#restock .rs-head,#restock .rs-line{display:grid;grid-template-columns:minmax(0,1.2fr) repeat(2,minmax(92px,.5fr)) minmax(0,1.3fr);
  gap:clamp(12px,2vw,30px);padding:14px clamp(16px,2.5vw,30px);align-items:center}
#restock .rs-head{background:#e5eee8;font:500 12px/1.5 'IBM Plex Mono',monospace;text-transform:uppercase;letter-spacing:.08em}
#restock .rs-line{background:#fff;border-top:1px solid #dfe8e2}
#restock .rs-item a{color:#1c4034;font-weight:600;text-decoration:underline;text-decoration-color:#8fbfa6;
  text-underline-offset:3px;line-height:1.4}
#restock a:hover{text-decoration-color:#1c4034}
#restock .rs-item small,#restock label span{display:block;font-size:14px;color:#486157;line-height:1.35;margin-top:5px}
#restock label span,#restock .rs-paper{display:none}
#restock input{width:100%;min-width:0;box-sizing:border-box;border:1px solid #9baea4;background:#fafbf9;
  border-radius:10px;padding:10px;min-height:44px;font:500 16px/1.4 'IBM Plex Mono',monospace;color:#143026}
#restock input[aria-invalid="true"]{border-color:#94362d;background:#fff5f3}
#restock output{display:block;line-height:1.45;font-size:15px;font-variant-numeric:tabular-nums;overflow-wrap:anywhere}
#restock output:empty:before{content:"Awaiting counts";font-size:14px;color:#52675c}
#restock .rs-line[data-result="short"] output{color:#16533d;font-weight:600}
#restock .rs-line[data-result="error"] output{color:#94362d}
#restock .rs-end{padding:20px clamp(16px,2.5vw,30px);background:#183e31;color:#fff;gap:12px}
#restock .rs-end strong{color:#d8eb95;font-size:18px;font-weight:600}
#restock .rs-end span{font-size:14px;line-height:1.5;max-width:56ch}
@media(max-width:740px){
  #restock .rs-head{display:none}
  #restock .rs-line{grid-template-columns:repeat(2,minmax(0,1fr));gap:9px 14px;padding:17px}
  #restock .rs-item,#restock output{grid-column:1/-1}
  #restock label span{display:block;margin:0 0 5px}
  #restock .rs-line:first-of-type{border:0}
}
@media print{
  body:has(#restock) :is([data-gp-header],[data-gp-spacer],footer),
  main:has(#restock)>:not(#restock){display:none!important}
  #restock{max-width:none;padding:0;color:#000}
  #restock .rs-tools,#restock .rs-top p,#restock .rs-item a span,#restock .rs-route,#restock .rs-end,
  #restock #rs-counts,#restock noscript,#restock label span{display:none}
  #restock .rs-paper{display:block;font-size:10pt}
  #restock h2{font-size:18pt}
  #restock .rs-list{border-radius:0;margin-top:10pt;overflow:visible}
  #restock .rs-head,#restock .rs-line{display:grid;grid-template-columns:1.45fr .65fr .65fr 1.45fr .85fr;
    gap:5pt;padding:7pt;background:none;break-inside:avoid;border-top:1px solid #999}
  #restock .rs-item,#restock output{grid-column:auto}
  #restock .rs-head,#restock output,#restock input,#restock .rs-item a,#restock .rs-item small{
    font-size:9pt;line-height:1.3;text-decoration:none;color:#000;letter-spacing:0}
  #restock input{border:none;min-height:0;padding:0;background:none}
  #restock output:empty:before{content:none}
  #restock .rs-extra{padding:9pt 7pt 42pt;border-top:1px solid #999}
}
</style>
<noscript><style>#restock .rs-tools,#restock output:empty:before{display:none}</style></noscript>'''


# Delegate events to survive the page component replacing the original markup.
SCRIPT = r'''<script>
(function () {
  if (window.__gpRestock) return;
  window.__gpRestock = true;

  function tally(row) {
    const fields = Array.from(row.querySelectorAll('input'));
    const [target, have] = fields.map(field => field.value.trim());
    const valid = fields.map(field => {
      const value = field.value.trim();
      const ok = !value || /^\d{1,6}$/.test(value);
      field.setAttribute('aria-invalid', String(!ok));
      return ok;
    });
    const show = (state, message) => {
      row.dataset.result = state;
      row.querySelector('output').textContent = message;
      return state;
    };
    if (valid.includes(false)) return show('error', 'Enter whole numbers from 0 to 999,999.');
    if (!target && !have) return show('blank', '');
    if (!target || !have) return show('partial', target ? 'Enter the count on hand.' : 'Enter your target.');
    const gap = Number(target) - Number(have);
    const format = n => n.toLocaleString('en-AU');
    if (gap <= 0) return show('met', gap ? format(-gap) + ' above target' : 'Target met');
    const size = Number(row.dataset.size);
    const count = Math.ceil(gap / size);
    const kind = row.dataset.kind;
    const word = count === 1 ? kind : kind === 'box' ? 'boxes' : kind + 's';
    return show('short', format(gap) + ' short · ' + format(count) + ' ' + word +
      ' · ' + format(count * size - gap) + ' spare');
  }

  function update(panel) {
    const totals = {met:0, short:0, partial:0, error:0, blank:0};
    panel.querySelectorAll('.rs-line').forEach(row => totals[tally(row)]++);
    const counted = totals.short + totals.met;
    const parts = [];
    if (counted) parts.push(counted + ' counted', totals.short + ' to refill');
    if (totals.partial) parts.push(totals.partial + ' incomplete');
    if (totals.error) parts.push(totals.error + ' to check');
    panel.querySelector('[data-rs-status]').textContent = parts.join(' · ') || 'No items counted yet';
  }

  document.addEventListener('input', event => {
    const panel = event.target.closest('#restock');
    if (panel) update(panel);
  });
  document.addEventListener('click', event => {
    const button = event.target.closest('#restock button');
    if (!button) return;
    const panel = button.closest('#restock');
    if (button.hasAttribute('data-rs-print')) {
      update(panel);
      window.print();
    } else if (button.hasAttribute('data-rs-clear')) {
      panel.querySelectorAll('input').forEach(input => { input.value = ''; });
      update(panel);
    }
  });
})();
</script>'''
