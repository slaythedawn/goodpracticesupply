"""A roll and pack comparison for the taping category, using proposed pack counts."""
from html import escape

from catalogue import CATEGORIES
import seo as SEO


def options():
    """Check labels against the countable packs. Never count a bulk length as a carton."""
    category = next(c for c in CATEGORIES if c['slug'] == 'taping-supports')
    products = {p['slug']: p for p in category['products']}
    formats = [
        ('rigid-strapping-tape', 8, 48),
        ('elastic-adhesive-bandage', 6, 36),
        ('kinesiology-tape', 6, 0),
    ]
    rows = []
    for slug, box, carton in formats:
        p = products[slug]
        labels = [label for label, _ in p['packs']]
        expected = (['Each', f'Box of {box}', f'Carton of {carton}'] if carton else
                    ['Roll', f'Box of {box} rolls', 'Bulk roll, 31.5m'])
        if labels != expected or carton % box:
            raise ValueError(f'Review the sports tape pack calculator for {slug}')
        rows.append(f'<option value="{slug}" data-box="{box}" data-carton="{carton}">'
                    f'{escape(p["name"])}</option>')
    return ''.join(rows)


STYLE = """<style>
#sports-tape-calculator {scroll-margin-top:var(--gp-header-h,132px);background:#e5eee8;color:#143026}
#sports-tape-calculator .ts-wrap {max-width:1440px;margin:auto;padding:clamp(38px,6vw,80px) clamp(20px,5vw,72px)}
#sports-tape-calculator h2 {font:600 clamp(26px,3vw,40px)/1.08 'Archivo',sans-serif;letter-spacing:-.035em;margin:0 0 14px}
#sports-tape-calculator p {font-size:16px;line-height:1.55;margin:0;max-width:63ch}
#sports-tape-calculator .ts-grid {display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:26px 0 16px}
#sports-tape-calculator .ts-grid>div {padding:clamp(20px,3vw,38px);border-radius:22px;min-width:0}
#sports-tape-calculator .ts-fields {display:grid;align-content:center;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;background:#fafafa}
#sports-tape-calculator label {display:grid;align-content:space-between;gap:9px;min-width:0;font-size:16px;font-weight:600;line-height:1.3}
#sports-tape-calculator label:first-child,#sports-tape-calculator .ts-actions {grid-column:1/-1}
#sports-tape-calculator :is(input,select) {display:block;width:100%;min-width:0;min-height:48px;
  font:500 16px 'Archivo',sans-serif;color:#143026;background:#fff;border:1px solid #95ada1;border-radius:12px;padding:12px}
#sports-tape-calculator input {font:500 21px 'IBM Plex Mono',monospace}
#sports-tape-calculator input[aria-invalid="true"] {border-color:#9b301f}
#sports-tape-calculator .ts-actions {display:flex;gap:4px 20px;flex-wrap:wrap}
#sports-tape-calculator button {cursor:pointer;font:500 15px 'Archivo',sans-serif;min-height:44px;
  background:none;border:0;padding:0;color:#1c4034;text-decoration:underline;text-underline-offset:4px}
#sports-tape-calculator .ts-result {background:#183e31;color:#fafafa;display:flex;flex-direction:column;gap:15px;justify-content:center}
#sports-tape-calculator output {display:block;color:#d8eb95;font-size:clamp(25px,3vw,38px);font-weight:600;line-height:1.1;letter-spacing:-.03em;overflow-wrap:anywhere}
#sports-tape-calculator .ts-result p {border-top:1px solid #ffffff45;padding-top:12px;margin-top:12px}
#sports-tape-calculator .ts-result b {display:block;font:500 12px/1.5 'IBM Plex Mono',monospace;
  letter-spacing:.08em;text-transform:uppercase;color:#c4dccf;margin-bottom:4px}
#sports-tape-calculator a {color:#143026;text-decoration:underline;text-underline-offset:3px}
#sports-tape-calculator .ts-result a {display:inline-flex;justify-content:center;align-items:center;
  min-height:48px;align-self:flex-start;background:#d8eb95;text-decoration:none;font-weight:600;
  font-size:16px;line-height:1.35;padding:13px 22px;border-radius:28px}
#sports-tape-calculator .ts-result a:hover {background:#ebffc2}
#sports-tape-calculator .ts-result a:focus-visible {outline-color:white}
#sports-tape-calculator .ts-note {font-size:14px;max-width:84ch}
@media(max-width:760px){
  #sports-tape-calculator .ts-grid {grid-template-columns:minmax(0,1fr);gap:12px}
  #sports-tape-calculator .ts-fields {gap:14px 10px}
  #sports-tape-calculator label {font-size:15px}
  #sports-tape-calculator .ts-result a {width:100%;text-align:center}
}
</style>
<noscript><style>#sports-tape-calculator .ts-grid {display:none}</style></noscript>"""


# Delegate on the document because the page renderer replaces the original markup.
# The controls are uncontrolled so category filters never overwrite a typed count.
SCRIPT = r"""<script data-tape-stock>
(function () {
  'use strict';
  function count(n, word, plural = word + 's') {
    return n.toLocaleString('en-AU') + ' ' + (n === 1 ? word : plural);
  }

  function calculate(needed, box, carton) {
    if (!needed) return ['Target covered', 'No more rolls needed.', 'No extra packs needed.'];
    const cartons = carton ? Math.floor(needed / carton) : 0;
    const boxes = Math.floor((needed - cartons * carton) / box);
    const singles = needed % box;
    const parts = [];
    if (cartons) parts.push(count(cartons, 'carton') + ' of ' + carton);
    if (boxes) parts.push(count(boxes, 'box', 'boxes') + ' of ' + box);
    if (singles) parts.push(count(singles, 'single roll'));
    const exact = parts.length === 1 ? parts[0] : parts.slice(0,-1).join(', ') + ' and ' + parts.at(-1);
    function packs(size, name, plural) {
      const units = Math.ceil(needed / size);
      return count(units, name, plural) + ' of ' + size + (units === 1 ? ' gives ' : ' give ') +
        count(units * size, 'roll') + ', with ' + (units * size - needed) + ' spare.';
    }
    const full = [packs(box, 'box', 'boxes')];
    if (carton) full.push(packs(carton, 'carton', 'cartons'));
    return [count(needed, 'roll') + ' needed', exact + '.', full.join(' ')];
  }

  function update(event) {
    const section = event.target.closest('#sports-tape-calculator');
    if (!section) return;
    const select = section.querySelector('select');
    const target = section.querySelector('#ts-target');
    const have = section.querySelector('#ts-have');
    if (event.type === 'click') {
      const button = event.target.closest('[data-tape-action]');
      if (!button) return;
      const example = button.dataset.tapeAction === 'example';
      target.value = example ? '65' : '';
      have.value = example ? '8' : '';
      if (!example) target.focus();
    }
    const option = select.options[select.selectedIndex];
    const box = Number(option.dataset.box);
    const carton = Number(option.dataset.carton);
    const link = section.querySelector('[data-tape-product]');
    var categoryPath = '/shop/taping-supports/';
    link.href = categoryPath + option.value + '#buy';
    link.textContent = 'See ' + option.textContent.toLowerCase() + ' packs';
    const a = target.value.trim(), b = have.value.trim();
    const valid = s => /^\d{1,5}$/.test(s);
    target.setAttribute('aria-invalid', String(!!a && !valid(a)));
    have.setAttribute('aria-invalid', String(!!b && !valid(b)));
    const bad = (a && !valid(a)) || (b && !valid(b));
    const packText = 'Single rolls and boxes of ' + box + (carton ? ' or cartons of ' + carton : '') + '.';
    const lines = (valid(a) && valid(b)) ? calculate(Math.max(0, Number(a) - Number(b)), box, carton) :
      [bad ? 'Check your counts' : 'Rolls needed', bad ? 'Use whole numbers from 0 to 99,999.' :
        'Enter both counts to see a mix of packs and singles.', packText];
    const outputs = section.querySelectorAll('[data-tape-output]');
    lines.forEach((text, index) => { outputs[index].textContent = text; });
  }
  document.addEventListener('input', update);
  document.addEventListener('click', update);
})();
</script>"""


def block():
    """Render the one category section. The links remain useful without JavaScript."""
    next_step = ('Choose a pack on the product page.' if SEO.PURCHASABLE or SEO.SHOW_PRICES
                 else 'Choose a pack on the product page to register interest. Ordering is closed.')
    return f"""    <section id="sports-tape-calculator" aria-labelledby="ts-heading">
      {STYLE}
      <div class="ts-wrap">
        <h2 id="ts-heading">Sports tape restock calculator</h2>
        <p>Count one width and type of tape at a time. Enter how many rolls your club or clinic
          wants to keep and how many are left. Use 0 for an empty shelf.</p>
        <div class="ts-grid">
          <div class="ts-fields">
            <label>Tape type<select id="ts-type">{options()}</select></label>
            <label>Target rolls<input id="ts-target" type="text" inputmode="numeric" placeholder="e.g. 65" autocomplete="off"></label>
            <label>Rolls on hand<input id="ts-have" type="text" inputmode="numeric" placeholder="e.g. 8" autocomplete="off"></label>
            <div class="ts-actions">
              <button type="button" data-tape-action="example">Try an example</button>
              <button type="button" data-tape-action="clear">Clear counts</button>
            </div>
          </div>
          <div class="ts-result">
            <div aria-live="polite" aria-atomic="true">
              <output data-tape-output="" for="ts-type ts-target ts-have">Rolls needed</output>
              <p><b>Exact quantity</b><span data-tape-output="">Enter both counts to see a mix of packs and singles.</span></p>
              <p><b>Full packs only</b><span data-tape-output="">Single rolls and boxes of 8 or cartons of 48.</span></p>
            </div>
            <a data-tape-product="" href="/shop/taping-supports/rigid-strapping-tape#buy">See rigid strapping tape packs</a>
            <span>{next_step}</span>
          </div>
        </div>
        <p class="ts-note">Pack sizes are proposed and may change. The calculator counts single rolls, plus boxes of 8 and cartons of 48 for
          <a href="/shop/taping-supports/rigid-strapping-tape#buy">rigid strapping tape</a> or boxes of 6 and cartons of 36 for
          <a href="/shop/taping-supports/elastic-adhesive-bandage#buy">elastic adhesive bandage</a>.
          For <a href="/shop/taping-supports/kinesiology-tape#buy">kinesiology tape</a>, count standard rolls individually or in boxes of 6.
          The 31.5 m bulk roll and pre-cut strips are excluded.</p>
      </div>
      {SCRIPT}
    </section>
"""
