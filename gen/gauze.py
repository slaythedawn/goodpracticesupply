"""A scale comparison and a pack counter for the gauze label guide."""
from html import escape

import images
from catalogue import CATEGORIES

STYLES = """<style>
.gauze-grid {max-width:1440px;margin:auto;padding:0 clamp(20px,5vw,72px);display:grid;
  grid-template-columns:1fr 1.3fr;gap:16px;color:#143026}
.gauze-grid img {display:block;width:100%;height:100%;max-height:440px;min-height:0;
  object-fit:cover;border-radius:24px;align-self:center}
.gauze-grid figure,.pack-panel {margin:0;padding:clamp(18px,3vw,40px);border-radius:24px;background:#e5eee8}
.gauze-grid h2,.pack-panel h2 {font-size:clamp(24px,3vw,38px);line-height:1.1;letter-spacing:-.04em;margin:0 0 12px}
.gauze-grid figcaption,.pack-panel p {font-size:16px;line-height:1.5;margin:0}
.gauze-scale {display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;
  text-align:center;align-items:end;max-width:510px;margin:32px auto 0}
.gauze-scale span {font:500 clamp(12px,1.3vw,16px)/1.5 'IBM Plex Mono',monospace}
.gauze-scale i {display:block;aspect-ratio:1;margin:0 auto 12px;border:1px solid #57816b;
  border-radius:3px;background-color:#fafdfa;
  background-image:linear-gradient(90deg,#39705340 1px,transparent 1px),linear-gradient(#39705340 1px,transparent 1px);
  background-size:6px 6px;box-shadow:0 3px 0 #b8cfbf,0 6px 0 #fff}
#pack-count {max-width:1440px;margin:auto;padding:36px clamp(20px,5vw,72px) 0;scroll-margin-top:var(--gp-header-h,132px)}
.pack-panel {color:#fafafa;background:#183e31}
.pack-inputs {display:grid;grid-template-columns:1fr 1fr 1.5fr;align-items:end;gap:20px;margin-top:26px}
.pack-inputs input,.pack-inputs output {display:block;width:100%;box-sizing:border-box;
  border:0;border-radius:14px;font:500 24px/1.3 'IBM Plex Mono',monospace;padding:14px;margin-top:9px}
.pack-inputs input {color:#143026;background:#fafafa}
.pack-inputs input:focus-visible {outline:3px solid #d8eb95;outline-offset:4px}
.pack-inputs output {background:#d8eb95;color:#143026;overflow-wrap:anywhere}
.pack-panel a {display:inline-flex;align-items:center;min-height:44px;color:#fff;
  text-underline-offset:4px;margin-top:16px;line-height:1.5}
@media(max-width:760px){
  .gauze-grid {grid-template-columns:minmax(0,1fr)}
  .gauze-grid img {aspect-ratio:2/1;height:auto}
  .pack-inputs {grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;font-size:14px}
  .pack-inputs div {grid-column:1/-1}
  .pack-inputs input {font-size:19px;padding:12px 8px}
}
</style>
<noscript><style>.pack-inputs,.pack-intro{display:none}</style></noscript>"""


def comparison(url, alt):
    product = next(p for c in CATEGORIES for p in c['products'] if p['slug'] == 'sterile-gauze-swabs')
    # Fail if the catalogue no longer matches the worked examples.
    sizes = [5, 7.5, 10]
    assert [v for v, _ in product['variants']] == [f'{n} × {n}cm' for n in sizes]
    assert [v for v, _ in product['packs']] == ['Box of 100', 'Carton of 10 boxes']
    assert ('Ply', '8') in product['extra']
    squares = ''.join(
        f'<span><i aria-hidden="true" style="width:{n * 10:g}%"></i>{n} cm<br>{n*n:g} cm²</span>'
        for n in sizes)
    return f"""    <section class="gauze-grid">
      <img src="{images.optimised(url, 1440)}"{images.srcset(url)} alt="{escape(alt)}"
        fetchpriority="high" decoding="async">
      <figure>
        <figcaption><h2>Compare gauze swab sizes</h2>
        Each label shows the side length and area of one square. The drawings show relative sizes only.</figcaption>
        <div class="gauze-scale">{squares}</div>
      </figure>
    </section>
"""


def calculator():
    return """    <section id="pack-count" aria-labelledby="pack-title">
      <div class="pack-panel">
        <h2 id="pack-title">Gauze swab pack calculator</h2>
        <p class="pack-intro">Enter the two counts from your label. For individually wrapped swabs, use 1 swab per pack.</p>
        <div class="pack-inputs">
          <label>Swabs per pack<input id="pack-items" type="text" data-initial="5" inputmode="numeric" autocomplete="off"></label>
          <label>Packs per box<input id="pack-box" type="text" data-initial="100" inputmode="numeric" autocomplete="off"></label>
          <div><span id="pack-label">Swabs per box</span>
            <output aria-labelledby="pack-label" for="pack-items pack-box" aria-live="polite">500</output></div>
        </div>
        <a href="/shop/wound-care/sterile-gauze-swabs">See proposed gauze sizes and packs &nbsp; &rarr;</a>
      </div>
    </section>
"""


# The renderer treats a literal value as controlled and would reset it
# to the example after each keystroke. Initialise these inputs only once.
MOUNT = '''    document.querySelectorAll('#pack-count input').forEach(input => {
      input.defaultValue = input.dataset.initial;
    });
'''
