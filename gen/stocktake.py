"""Compare a physical count with the stock record for each catalogue size."""
from html import escape
import re

from catalogue import CATEGORIES, SOURCING
from stockroutes import ASK


PATH = '/tools/stocktake-template'
HEADING = 'Stocktake template for clinics and sports clubs'
INTRO = ('Check the quantities in your stock records against the boxes and loose items on your shelves. '
         'Print a blank count sheet for the cupboard or enter your figures here and download a CSV '
         'to open in a spreadsheet.')
EXAMPLES = (
    ('A clinic cupboard with two open boxes',
     'The stock register shows 240 gauze swabs measuring 5 × 5 cm. You find two full boxes of '
     '100 swabs and two open boxes with 19 and 13 left. Enter 2 under Full boxes and 32 under '
     'Loose items. The physical count is 232 swabs. Enter 240 under Recorded to see a variance '
     'of −8. Before changing the register, check whether someone moved eight swabs to a trolley '
     'that belongs in the same count.'),
    ('A club kit returned after training',
     'Your club records 16 rolls of 38 mm rigid strapping tape. There are two full boxes of eight '
     'in the storeroom and three loose rolls in the kit. If the record covers both locations, count '
     'all 19 rolls together. The variance is +3. If the club keeps a separate register for the kit, '
     'leave those three rolls off the storeroom sheet. Enter any 50 mm rolls on their own line, '
     'even if they came back in the same bag.'),
    ('Two sizes with opposite variances',
     'A clinic counts 45 square underpads against a record of 50 and 55 rectangular underpads '
     'against a record of 50. A single total of 100 pads would look right. The two rows show five '
     'fewer pads in one size and five extra in the other. Recount each stack and check the dimensions '
     'on the last delivery docket. A box entered against the wrong size can affect both records.'),
)

# The examples use these proposed pack sizes. Flag changes to the source
# labels for review instead of silently applying stale arithmetic to a row.
_LINES = (
    ('sterile-gauze-swabs', 'swabs', 100),
    ('blueys-underpads', 'pads', 50),
    ('rigid-strapping-tape', 'rolls', 8),
    ('elastic-adhesive-bandage', 'rolls', 6),
)


def _rows():
    products = {p['slug']: (p, c['slug']) for c in CATEGORIES for p in c['products']}
    for slug, unit, expected in _LINES:
        product, category = products[slug]
        boxes = [match for label, _ in product['packs']
                 if (match := re.fullmatch(r'Box of ([1-9]\d*)', label))]
        if slug not in SOURCING or len(boxes) != 1 or int(boxes[0][1]) != expected:
            raise ValueError('Review the stocktake sheet and examples for ' + slug)
        box, count = boxes[0][0], boxes[0][1]
        name = escape(product['name'])
        for index, (variant, _) in enumerate(product['variants']):
            size = escape(variant)
            key = f'st-{slug}-{index}'
            fields = []
            for field, label in [('boxes', 'Full boxes'), ('loose', 'Loose items'), ('record', 'Recorded')]:
                desc = 'full boxes' if field == 'boxes' else label.split()[0].lower() + ' ' + unit
                fields.append(f'''<td><label><span>{label}</span>
                  <input id="{key}-{field}" type="text" inputmode="numeric" autocomplete="off"
                    aria-label="{name}, {size}, {desc}" aria-describedby="st-help {key}-variance"></label></td>''')
            yield f'''<tr data-box="{count}" data-unit="{unit}">
              <th scope="row"><a href="/shop/{category}/{slug}#buy" target="_blank" rel="noopener">{name}</a>
                <small><b>{size}</b> · {box} {unit}</small></th>
              {''.join(fields)}
              <td><span>Counted</span><output for="{key}-boxes {key}-loose"
                aria-label="{name}, {size}, counted {unit}"></output></td>
              <td><span>Variance</span><output id="{key}-variance" for="{key}-boxes {key}-loose {key}-record"
                aria-label="{name}, {size}, variance in {unit}"></output></td>
            </tr>'''


def block():
    return f'''<section id="stocktake" aria-labelledby="st-title">
      {STYLE}
      <div class="st-top">
        <h2 id="st-title">Stocktake count sheet</h2>
        <div class="st-actions">
          <button type="button" data-st="print">Print sheet</button>
          <button type="button" data-st="csv">Download CSV</button>
          <button type="button" data-st="clear">Clear counts</button>
        </div>
      </div>
      <p class="st-paper">Date and time ___________________ &nbsp; Location ___________________ &nbsp; Counted by ______________</p>
      <p id="st-help">Check the size and proposed box quantity against your label. Count full boxes first,
        then add the individual items left in all open boxes. Enter 0 for none. Leave unused rows blank.
        Under <strong>Recorded</strong>, enter the number of individual items in your stock register.</p>
      <noscript>Use your browser to print this sheet. Enable JavaScript to calculate variances and download a CSV.</noscript>
      <div class="st-sheet">
        <table aria-labelledby="st-title">
          <thead><tr><th scope="col">Product and size</th><th scope="col">Full boxes</th>
            <th scope="col">Loose items</th><th scope="col">Recorded</th>
            <th scope="col">Counted</th><th scope="col">Variance</th></tr></thead>
          <tbody>{''.join(_rows())}</tbody>
        </table>
        <div class="st-summary"><strong role="status">No rows counted yet</strong>
          <span>Variance equals the physical count less the recorded quantity.</span></div>
      </div>
      <p class="st-paper">Counted = full boxes × items per box + loose items. Variance = counted − recorded.
        <br><br>Recount notes __________________________________________________________________________</p>
      <div class="st-notes">
        <div><h3>Before you count</h3>
          <p>Choose a time and list the cupboards, trolleys or kits covered by your register.
            Note any stock moved during the count so a delivery or transfer appears only once.
            For help organising a count sheet, see the
            <a href="https://business.gov.au/products-and-services/inventory-management/prepare-for-stocktake" target="_blank" rel="noopener">business.gov.au stocktake guide</a>.</p>
          <p>If a box contains a different quantity from the one shown, count its contents as individual
            items in the loose column. Include only matching boxes in the full box column.</p></div>
        <div><h3>Reading your results</h3>
          <p>A positive variance means you counted more than the register shows. A negative variance means
            you counted fewer. Zero means the figures match. Check each difference before updating your records.</p>
          <p>Print or download before leaving. The CSV includes every row, with blanks for missing counts.
            Product links open the proposed pack choices in a new tab. To ask about another size,
            <a href="{ASK}" target="_blank" rel="noopener">prepare a supply enquiry</a>.</p></div>
      </div>
      {SCRIPT}
    </section>'''


STYLE = '''<style>
#stocktake{max-width:1440px;margin:auto;padding:clamp(32px,5vw,68px) clamp(20px,5vw,72px) 12px;color:#143026}
#stocktake h2{font:600 clamp(26px,3vw,38px)/1.12 Archivo,sans-serif;letter-spacing:-.035em;margin:0}
#stocktake h3{font-size:21px;letter-spacing:-.02em;margin:0}
#stocktake p{font-size:16px;line-height:1.55;color:#40594e;margin:12px 0 0}
#stocktake #st-help{max-width:88ch;margin:16px 0 22px}
#stocktake .st-top,#stocktake .st-actions,#stocktake .st-summary{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between}
#stocktake .st-actions{gap:8px;justify-content:start}
#stocktake button{cursor:pointer;min-height:44px;border:1px solid #98afa3;padding:12px 16px;
  border-radius:28px;background:none;color:inherit;font:600 15px/1.25 Archivo,sans-serif}
#stocktake [data-st=csv]{background:#1c4034;border-color:#1c4034;color:#fff}
#stocktake [data-st=clear]{border-color:transparent;text-decoration:underline;text-underline-offset:4px}
#stocktake button:hover{background:#d8eb95;color:#143026}
#stocktake a{color:#1c4034;text-decoration:underline;text-underline-offset:3px;text-decoration-color:#73a48b}
#stocktake a:hover{text-decoration-color:currentColor}
#stocktake :focus-visible{outline:3px solid #39795b;outline-offset:3px}
#stocktake .st-sheet{border:1px solid #cfddd5;border-radius:18px;overflow:hidden;background:#fff}
#stocktake table{border-collapse:collapse;table-layout:fixed;width:100%;text-align:left}
#stocktake th,#stocktake td{padding:14px clamp(8px,1.3vw,19px);text-align:left;vertical-align:middle}
#stocktake thead{background:#e5eee8}
#stocktake thead th{font:500 13px/1.45 'IBM Plex Mono',monospace;letter-spacing:.03em;text-transform:uppercase}
#stocktake thead th:first-child{width:30%}
#stocktake tbody tr{border-top:1px solid #dfe8e2}
#stocktake tbody th{font:600 16px/1.4 Archivo,sans-serif}
#stocktake small{display:block;font:400 14px/1.35 Archivo,sans-serif;color:#42594f;margin-top:4px}
#stocktake td span,#stocktake .st-paper{display:none}
#stocktake input{display:block;width:100%;min-width:0;box-sizing:border-box;min-height:44px;border:1px solid #98afa3;
  padding:9px;border-radius:9px;background:#fafbf9;font:500 16px/1.4 'IBM Plex Mono',monospace;color:inherit;
  scroll-margin-top:calc(var(--gp-header-h,132px) + 60px)}
#stocktake output{font:600 16px/1.4 Archivo,sans-serif;font-variant-numeric:tabular-nums;overflow-wrap:anywhere}
#stocktake [data-state=more] td:last-child{color:#16533d;background:#edf6ed}
#stocktake [data-state=fewer] td:last-child{color:#8a3f16;background:#fff5e7}
#stocktake [aria-invalid=true]{border-color:#94362d;background:#fff5f3}
#stocktake [data-state=error] td:last-child output{color:#94362d;font:500 14px/1.4 Archivo,sans-serif}
#stocktake .st-summary{color:#fff;background:#183e31;padding:18px 20px;font-size:15px;line-height:1.4}
#stocktake .st-summary strong{color:#d8eb95;font-size:17px}
#stocktake .st-notes{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr));gap:28px 56px;margin:30px 0 0}
@media screen and (max-width:860px){
  #stocktake :is(table,tbody,th,td){display:block}
  #stocktake thead{display:none}
  #stocktake tbody tr{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:12px;padding:16px}
  #stocktake tbody tr:first-child{border-top:0}
  #stocktake tbody th{grid-column:1/-1;padding:0}
  #stocktake td{grid-column:span 2;padding:0}
  #stocktake td:nth-last-child(-n+2){display:flex;flex-wrap:wrap;align-items:baseline;gap:6px;grid-column:span 3;
    background:#f2f6f3;border-radius:8px;padding:8px}
  #stocktake td span{display:block;font:500 13px/1.4 Archivo,sans-serif;margin-bottom:4px}
  #stocktake input{padding:6px}
}
@media print{
  body:has(#stocktake) :is([data-gp-header],[data-gp-spacer],footer),main:has(#stocktake)>:not(#stocktake),
  #stocktake :is(.st-actions,.st-notes,.st-summary,noscript){display:none!important}
  #stocktake{max-width:none;padding:0;color:black}
  #stocktake h2{font-size:17pt}
  #stocktake p,#stocktake #st-help,#stocktake .st-paper{display:block;margin:9pt 0;font-size:10pt;color:black;max-width:none}
  #stocktake .st-sheet{border:0;border-radius:0;overflow:visible}
  #stocktake tr{break-inside:avoid}
  #stocktake th,#stocktake td{border:1px solid #949494;padding:6pt 4pt}
  #stocktake :is(thead th,tbody th,small,input,output,a){font:9pt/1.25 Arial,sans-serif;color:black;letter-spacing:0;
    text-decoration:none;text-transform:none}
  #stocktake input{padding:0;min-height:0;background:none;border:0}
}
</style>
<noscript><style>#stocktake .st-actions,#stocktake .st-summary{display:none}</style></noscript>'''


SCRIPT = r'''<script data-stocktake>
(function () {
  'use strict';
  if (window.__gpStocktake) return;
  window.__gpStocktake = true;

  function calculate(row) {
    const fields = Array.from(row.querySelectorAll('input'));
    const values = fields.map(field => {
      const raw = field.value.trim();
      const valid = !raw || /^\d{1,6}$/.test(raw);
      field.setAttribute('aria-invalid', String(!valid));
      return !valid ? NaN : raw ? Number(raw) : null;
    });
    const [boxes, loose, recorded] = values;
    const [total, difference] = row.querySelectorAll('output');
    const counted = Number.isInteger(boxes) && Number.isInteger(loose) ? boxes * Number(row.dataset.box) + loose : null;
    const variance = counted !== null && Number.isInteger(recorded) ? counted - recorded : null;
    const invalid = values.some(Number.isNaN);
    const state = invalid ? 'error' : values.every(n => n === null) ? 'blank' :
      variance === null ? 'partial' : variance > 0 ? 'more' : variance < 0 ? 'fewer' : 'match';
    row.dataset.state = state;
    total.textContent = counted === null ? '' : counted.toLocaleString('en-AU');
    difference.textContent = invalid ? 'Use whole numbers from 0 to 999,999.' :
      variance === null ? '' : (variance > 0 ? '+' : '') + variance.toLocaleString('en-AU');
    return {row, state, values:[boxes, loose, recorded, counted, variance]};
  }

  function refresh(sheet) {
    const rows = Array.from(sheet.querySelectorAll('tbody tr'), calculate);
    const tally = {blank:0, partial:0, error:0, match:0, more:0, fewer:0};
    rows.forEach(({state}) => tally[state]++);
    const compared = tally.match + tally.more + tally.fewer;
    const summary = [];
    if (compared) summary.push(compared + ' compared', (tally.more + tally.fewer) + ' with a difference');
    if (tally.partial) summary.push(tally.partial + ' incomplete');
    if (tally.error) summary.push(tally.error + ' to correct');
    sheet.querySelector('[role=status]').textContent = summary.join(' · ') || 'No rows counted yet';
    return rows;
  }

  function download(rows) {
    const quote = text => '"' + text.replace(/"/g, '""') + '"';
    const csv = ['Product,Size,Unit,Items per box,Full boxes,Loose items,Recorded,Counted,Variance'];
    for (const {row, values} of rows) {
      csv.push([quote(row.querySelector('a').textContent), quote(row.querySelector('b').textContent),
        row.dataset.unit, row.dataset.box, ...values].join(','));
    }
    const blob = new Blob(['\uFEFF', csv.join('\r\n'), '\r\n'], {type:'text/csv;charset=utf-8'});
    const link = document.createElement('a');
    link.href = URL.createObjectURL(blob);
    link.download = 'stocktake.csv';
    document.body.appendChild(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(link.href), 1000);
  }

  // The shared runtime replaces the original markup on mount.
  document.addEventListener('input', event => {
    const sheet = event.target.closest('#stocktake');
    if (sheet) refresh(sheet);
  });
  document.addEventListener('click', event => {
    const button = event.target.closest('#stocktake button[data-st]');
    if (!button) return;
    const sheet = button.closest('#stocktake');
    const action = button.dataset.st;
    const rows = refresh(sheet);
    if (action === 'clear') {
      if (!rows.every(item => item.state === 'blank') && !window.confirm('Clear all counts from this sheet?')) return;
      sheet.querySelectorAll('input').forEach(field => { field.value = ''; });
      refresh(sheet);
      return;
    }
    const error = sheet.querySelector('[aria-invalid=true]');
    if (error) {
      error.focus();
      return;
    }
    if (action === 'print') window.print();
    if (action === 'csv') download(rows);
  });
})();
</script>'''
