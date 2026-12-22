"""Build an enquiry from catalogue links and separately labelled requests.

Only predefined item names can enter the draft. The visitor decides whether
to copy it and paste it into the existing product question form.
"""
from html import escape

from catalogue import CATEGORIES, SOURCING
import seo as SEO


PRODUCTS = {p['slug']: '/shop/' + c['slug'] + '/' + p['slug']
            for c in CATEGORIES for p in c['products']}

# None means a request, never a substitute or a claim of planned supply.
GROUPS = (
    ('Clinic cleaning', (
        ('Liquid hand wash', 'hand-soap'),
        ('Interleaved hand towels', 'hand-towels'),
        ('Clinical surface wipes', 'surface-wipes-clinical'),
        ('Nitrile gloves', 'nitrile-examination-gloves'),
        ('Hand sanitiser', None),
        ('Disinfectant wipes', None),
    )),
    ('Sports clubs', (
        ('Rigid strapping tape', 'rigid-strapping-tape'),
        ('Kinesiology tape', 'kinesiology-tape'),
        ('Elastic adhesive bandage', 'elastic-adhesive-bandage'),
        ('Compression stockings', 'compression-stockings'),
        ('Compression socks', None),
        ('Knee support', None),
        ('Ankle support', None),
        ('Instant ice packs', None),
    )),
    ('First aid kit supplies', (
        ('Sterile gauze swabs', 'sterile-gauze-swabs'),
        ('Adhesive plasters', 'adhesive-plasters'),
        ('Crepe bandages', 'crepe-bandages'),
        ('Island dressings', 'island-dressings'),
        ('Hydrocolloid and foam dressings', 'hydrocolloid-foam-dressings'),
        ('Hydrocolloid rolls', None),
        ('Hydrocolloid patches', None),
        ('Combine dressing', None),
    )),
    ('Clinic restocking', (
        ('Alcohol swabs', 'alcohol-swabs'),
        ('Underpads', 'blueys-underpads'),
        ('Cotton wool balls', 'cotton-wool-balls'),
        ('Surgical masks', 'surgical-masks-level-2'),
        ('Tongue depressors', 'tongue-depressors'),
        ('Isolation gowns', 'isolation-gowns'),
        ('Bench sharps containers', 'sharps-container-bench'),
        ('Wall mounted sharps containers', 'sharps-container-wall-mount'),
    )),
    ('Syringes and needles', (
        ('Luer lock syringes', 'luer-lock-syringes'),
        ('Luer slip syringes', 'luer-slip-syringes'),
        ('Insulin syringes', 'u-100-insulin-syringes'),
        ('Pen needles', 'pen-needles'),
        ('Hypodermic needles', 'hypodermic-needles'),
        ('Drawing up needles', 'drawing-up-needles'),
    )),
    ('Monitoring equipment', (
        ('Blood glucose meter', 'blood-glucose-meter'),
        ('Blood glucose test strips', 'blood-glucose-test-strips'),
        ('Safety lancets', 'safety-lancets'),
        ('Blood pressure monitors', None),
    )),
)


def _row(label, slug):
    name = escape(label)
    if slug is None:
        status = 'Request only'
        action = ''
    else:
        status = ('Catalogue' if SEO.PURCHASABLE else
                  'Being sourced' if slug in SOURCING else 'Outside the first range')
        action = (f'<a href="{PRODUCTS[slug]}#buy" target="_blank" rel="noopener" '
                  f'aria-label="View {name} in a new tab">View item <span aria-hidden="true">↗</span></a>')
    mode = 'request' if slug is None else 'listed'
    return f'''<div class="sl-row" data-kind="{mode}">
      <label><input type="checkbox" autocomplete="off" data-sl-item="{name}" data-sl-type="{mode}">
        <span>{name}<small>{status}</small></span>
      </label>{action}
    </div>'''


def _group(n, title, items):
    rows = ''.join(_row(label, slug) for label, slug in items)
    if title == 'Syringes and needles':
        rows = ('<a class="sl-finder" href="/gauge-finder" target="_blank" rel="noopener" '
                'aria-label="Check a size in Gauge Finder in a new tab">'
                'Check a size in Gauge Finder <span aria-hidden="true">↗</span></a>' + rows)
    expanded = ' open' if n == 0 else ''
    return f'''<details{expanded}>
      <summary><span>{escape(title)}</span><span data-sl-count=""></span></summary>
      {rows}
    </details>'''


def block():
    groups = ''.join(_group(i, group, items)
                     for i, (group, items) in enumerate(GROUPS))
    intro = '' if SEO.PURCHASABLE else 'Ordering is closed. '
    return f'''<section id="supply-list" aria-labelledby="sl-title">
      {STYLE}
      <div class="sl-choices">
        <h2 id="sl-title">Select your items</h2>
        <p>{intro}Open each group to add items. Product links open in a new tab.
          <strong>Request only</strong> items are outside our catalogue. We have no supply plans to confirm for them.</p>
        <noscript>Enable JavaScript to prepare a list, or use the product links and contact form directly.</noscript>
        {groups}
      </div>
      <div class="sl-side">
        <div class="sl-draft">
          <h2><label for="sl-message">Your enquiry</label></h2>
          <div class="sl-head"><span data-sl-total="" role="status">No items selected</span>
            <button type="button" data-sl-clear="">Clear list</button>
          </div>
          <textarea id="sl-message" readonly rows="8" autocomplete="off"
            placeholder="Selected items will appear here."></textarea>
          <button type="button" data-sl-copy="">Copy enquiry</button>
          <div data-sl-note="" role="status"></div>
        </div>
        <p>Copy your list, open the contact form and choose <strong>Product question</strong>.
          Paste the text and add any sizes or quantities you need. Nothing is sent from this page.</p>
        <a class="sl-contact" href="/contact" target="_blank" rel="noopener">Open contact form <span aria-hidden="true">↗</span></a>
      </div>
      {SCRIPT}
    </section>'''


STYLE = '''<style>
#supply-list {display:grid;grid-template-columns:minmax(0,6fr) minmax(0,4fr);
  gap:clamp(28px,6vw,86px);align-items:start;max-width:1440px;margin:auto;
  padding:clamp(32px,5vw,70px) clamp(20px,5vw,72px);color:#143026}
#supply-list h2,#supply-list h2 label {font:600 clamp(25px,3vw,38px)/1.1 Archivo,sans-serif;
  margin:0;letter-spacing:-.035em;color:inherit}
#supply-list p,#supply-list noscript {font-size:16px;line-height:1.55;margin:13px 0 21px;color:#42594f}
#supply-list details {border-top:1px solid #ccd9d0}
#supply-list details:last-of-type {border-bottom:1px solid #ccd9d0}
#supply-list summary {display:flex;align-items:center;justify-content:space-between;gap:10px;
  cursor:pointer;padding:18px 0;font:600 19px/1.26 Archivo,sans-serif;letter-spacing:-.02em;list-style:none}
#supply-list summary::-webkit-details-marker {display:none}
#supply-list summary:after {content:'+';font-weight:400;font-size:24px;line-height:1}
#supply-list details[open]>summary:after {content:'−'}
#supply-list [data-sl-count] {margin-left:auto;color:#2f674e;font-size:14px;white-space:nowrap}
#supply-list .sl-row {display:flex;align-items:center;gap:10px;border-top:1px solid #e2eae4;
  padding:0 12px;background:#fff}
#supply-list .sl-row:has(input:checked) {background:#e6f2eb}
#supply-list .sl-row label {display:flex;align-items:center;gap:13px;flex:1;
  font:600 16px/1.3 Archivo,sans-serif;margin:0;padding:14px 0;cursor:pointer}
#supply-list input {width:20px;height:20px;margin:0;flex:none;padding:0;accent-color:#1c4034;cursor:pointer}
#supply-list small {display:block;font:400 13px/1.3 Archivo,sans-serif;color:#486157;margin-top:4px}
#supply-list [data-kind="request"] small {color:#7d5317;font-weight:600}
#supply-list a {color:#1c4034;font:600 15px/1.4 Archivo,sans-serif;
  text-decoration:underline;text-decoration-color:#8fbfa6;text-underline-offset:4px;
  display:inline-flex;gap:5px;align-items:center;min-height:44px}
#supply-list .sl-row a {flex:none;font-size:14px}
#supply-list .sl-finder {padding:10px 16px;margin:0 0 14px;border-radius:24px;
  text-decoration:none;background:#171717;color:#fff;gap:10px}
#supply-list .sl-finder:hover {background:#343434}
#supply-list a:hover {text-decoration-color:currentColor}
#supply-list :focus-visible {outline:3px solid #39795b;outline-offset:3px}
#supply-list .sl-side {border-radius:24px;background:#183e31;color:#fff;padding:clamp(20px,3vw,35px)}
#supply-list .sl-head {display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;
  gap:6px;color:#c6dfcf;font-size:14px;margin:6px 0}
#supply-list button {min-height:44px;cursor:pointer;font:600 15px/1.3 Archivo,sans-serif}
#supply-list [data-sl-clear] {border:none;background:none;color:#fff;text-decoration:underline;
  text-underline-offset:4px;padding:0 2px;font-size:14px}
#supply-list textarea {width:100%;box-sizing:border-box;resize:vertical;
  color:#143026;background:#fafbf9;border:none;border-radius:14px;padding:15px;
  font:400 16px/1.45 Archivo,sans-serif;display:block}
#supply-list [data-sl-copy] {padding:14px 22px;background:#d8eb95;color:#143026;border:0;
  border-radius:100px;margin-top:17px;width:100%}
#supply-list [data-sl-copy]:hover {background:#e9f7bc}
#supply-list [data-sl-note]:not(:empty) {color:#d8eb95;font-size:15px;line-height:1.5;margin-top:12px}
#supply-list .sl-side :focus-visible {outline-color:#d8eb95}
#supply-list .sl-side p {font-size:15px;color:#e2eee6;margin:17px 0 0}
#supply-list .sl-contact {color:#fff;font-size:16px}
@media(min-width:841px) and (min-height:830px){
  #supply-list .sl-side {position:sticky;top:calc(var(--gp-header-h,132px) + 16px)}
}
@media(max-width:840px){
  #supply-list {grid-template-columns:minmax(0,1fr)}
  #supply-list .sl-row {padding:0 8px}
}
</style>
<noscript><style>#supply-list .sl-draft,#supply-list .sl-row input,#supply-list .sl-side p{display:none}</style></noscript>'''


SCRIPT = r'''<script data-supply-list>
(function () {
  'use strict';
  if (window.__gpSupplyList) return;
  window.__gpSupplyList = true;

  function update(section) {
    const selected = Array.from(section.querySelectorAll('[data-sl-item]:checked'));
    const parts = ['Hello, could you help me with this supply enquiry?'];
    for (const [kind, heading] of [['listed', 'Please confirm the proposed packs for these items.'],
                                   ['request', 'Would you consider these items for your range?']]) {
      const items = selected.filter(box => box.dataset.slType === kind);
      if (items.length) parts.push(heading + '\n' + items.map(box => '• ' + box.dataset.slItem).join('\n'));
    }
    const message = section.querySelector('#sl-message');
    message.value = selected.length ? parts.join('\n\n') : '';
    section.querySelectorAll('details').forEach(group => {
      const size = group.querySelectorAll('[data-sl-item]:checked').length;
      group.querySelector('[data-sl-count]').textContent = size ? size + ' added' : '';
    });
    section.querySelector('[data-sl-total]').textContent = selected.length
      ? selected.length + (selected.length === 1 ? ' item selected' : ' items selected')
      : 'No items selected';
    section.querySelector('[data-sl-note]').textContent = '';
    return message;
  }

  document.addEventListener('change', event => {
    const item = event.target.closest('#supply-list [data-sl-item]');
    if (item) update(item.closest('#supply-list'));
  });
  document.addEventListener('click', async event => {
    const button = event.target.closest('#supply-list button');
    if (!button) return;
    const section = button.closest('#supply-list');
    if (button.hasAttribute('data-sl-clear')) {
      section.querySelectorAll('[data-sl-item]').forEach(box => { box.checked = false; });
      update(section);
      return;
    }
    if (!button.hasAttribute('data-sl-copy')) return;
    const message = update(section);
    const note = section.querySelector('[data-sl-note]');
    const text = message.value;
    if (!text) {
      note.textContent = 'Select at least one item first.';
      return;
    }
    try {
      await navigator.clipboard.writeText(text);
      if (text === message.value) note.textContent = 'Copied. Paste your list into Product question.';
    } catch (_) {
      if (text !== message.value) return;
      message.focus();
      message.select();
      note.textContent = 'Your text is selected. Use Copy on your device, then paste it into Product question.';
    }
  });
})();
</script>'''
