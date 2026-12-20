"""Compare two rows from the needle gauge chart using the chart's own figures."""
from decimal import Decimal
from html import escape


STYLE = """<style>
#compare-gauges {scroll-margin-top:var(--gp-header-h,132px);background:#e5eee8;color:#143026}
#compare-gauges .pair-wrap {max-width:1440px;margin:auto;padding:clamp(32px,4vw,64px) clamp(16px,5vw,72px)}
#compare-gauges h2 {font:600 clamp(26px,3vw,40px)/1.08 'Archivo',sans-serif;letter-spacing:-.035em;margin:0 0 14px}
#compare-gauges p {margin:0;font-size:16px;line-height:1.5;max-width:76ch}
#compare-gauges .pair-grid {display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:24px}
#compare-gauges .pair-side {background:#fafafa;border-radius:22px;padding:clamp(16px,2.4vw,32px);
  display:grid;grid-template-columns:1fr minmax(0,1.35fr);align-items:center;gap:20px}
#compare-gauges .pair-picture {display:grid;place-items:center;aspect-ratio:1;width:min(100%,180px);margin:auto}
#compare-gauges .pair-circle,#compare-gauges .pair-centre {display:grid;place-items:center;aspect-ratio:1;
  border-radius:50%;background:#1c4034}
#compare-gauges .pair-centre {background:#fafafa}
#compare-gauges label {font-size:15px;font-weight:600;display:block;margin-bottom:7px}
#compare-gauges select {display:block;width:100%;min-width:0;box-sizing:border-box;background:white;
  border:1px solid #889d93;border-radius:12px;padding:10px 11px;min-height:46px;cursor:pointer;
  color:#143026;font:500 18px 'IBM Plex Mono',monospace}
#compare-gauges .pair-hub {display:flex;align-items:center;gap:8px;font-size:15px;line-height:1.25;
  margin:13px 0;flex-wrap:wrap}
#compare-gauges .pair-dot {width:16px;height:16px;border-radius:50%;box-shadow:inset 0 0 0 1px #14302655}
#compare-gauges dl {margin:0}
#compare-gauges dl div {display:flex;align-items:baseline;justify-content:space-between;flex-wrap:wrap;
  gap:3px 8px;border-top:1px solid #d4ded8;padding:8px 0 4px}
#compare-gauges dt {font-size:14px;color:#40594c}
#compare-gauges dd {margin:0;font:500 16px 'IBM Plex Mono',monospace}
#compare-gauges output {display:block;margin:20px 0 8px;font-size:clamp(18px,2vw,24px);font-weight:600;line-height:1.3}
#compare-gauges .pair-note {font-size:14px;color:#364a3f}
#compare-gauges a {color:#1c4034;text-decoration:underline;text-underline-offset:3px}
#compare-gauges .pair-links {display:flex;gap:0 24px;flex-wrap:wrap;margin-top:9px}
#compare-gauges .pair-links a {display:inline-flex;align-items:center;min-height:44px;font-weight:600}
#compare-gauges :is(a,select):focus-visible {outline:3px solid #1c4034;outline-offset:3px}
@media(max-width:850px){
  #compare-gauges .pair-side {grid-template-columns:minmax(0,1fr);gap:14px}
  #compare-gauges .pair-picture {max-width:120px}
}
@media(max-width:480px){
  #compare-gauges .pair-grid {gap:8px}
  #compare-gauges .pair-side {padding:12px;align-content:start;border-radius:15px}
  #compare-gauges .pair-hub {font-size:14px;min-height:36px;gap:5px;margin:6px 0;flex-wrap:nowrap}
  #compare-gauges .pair-dot {width:12px;height:12px;flex:none}
  #compare-gauges dl div {display:grid}
  #compare-gauges dt {font-size:13px}
  #compare-gauges dd {font-size:15px}
}
</style>
<noscript><style>#compare-gauges label,#compare-gauges select {display:none}</style></noscript>"""


# Delegate because the page component replaces the initial HTML. Neither select
# has a controlled value. Keep the separate chart search and its results intact.
SCRIPT = """<script data-gauge-pair>
(function () {
  'use strict';
  document.addEventListener('change', function (event) {
    if (!event.target.matches('#compare-gauges select')) return;
    const panel = event.target.closest('#compare-gauges');
    const sides = Array.from(panel.querySelectorAll('.pair-side'));
    const pair = sides.map(side => {
      const select = side.querySelector('select');
      return select.options[select.selectedIndex];
    });
    const [a, b] = pair;
    const largest = Math.max(a.dataset.outer, b.dataset.outer);
    sides.forEach((side, index) => {
      const row = pair[index].dataset;
      side.querySelector('.pair-dot').style.backgroundColor = row.swatch;
      side.querySelector('.pair-colour').textContent = row.hub;
      side.querySelector('.pair-outer').textContent = row.outer + ' mm';
      side.querySelector('.pair-inner').textContent = row.inner + ' mm';
      side.querySelector('.pair-circle').style.width = (100 * row.outer / largest) + '%';
      side.querySelector('.pair-centre').style.width = (100 * row.inner / row.outer) + '%';
    });
    const diff = Number((Number(a.dataset.outer) - Number(b.dataset.outer)).toFixed(3));
    const [wide, narrow] = diff > 0 ? [a, b] : [b, a];
    panel.querySelector('output').textContent = diff === 0
      ? 'Both outer diameters are about ' + a.dataset.outer + ' mm.'
      : wide.value + ' is about ' + Math.abs(diff) + ' mm wider than ' + narrow.value + ' across the outside.';
  });
})();
</script>"""


def _side(rows, swatches, gauge, label, largest):
    outer, inner, colour = rows[gauge]
    options = []
    # The initial gauge is the first option. User changes then survive a
    # component update, without relying on a selected or value binding.
    for key in [gauge] + [k for k in rows if k != gauge]:
        od, inside, hub = rows[key]
        options.append(f'<option value="{key}" data-outer="{od}" data-inner="{inside}" '
                       f'data-hub="{escape(hub)}" data-swatch="{swatches[hub]}">{key}</option>')
    return f"""<div class="pair-side">
      <div class="pair-picture" aria-hidden="true">
        <span class="pair-circle" style="width:{100 * float(outer) / largest:.6f}%">
          <span class="pair-centre" style="width:{100 * float(inner) / float(outer):.6f}%"></span>
        </span>
      </div>
      <div>
        <label for="pair-{label.lower()}">{label} gauge</label>
        <select id="pair-{label.lower()}" aria-controls="pair-difference" autocomplete="off">{''.join(options)}</select>
        <div class="pair-hub"><span class="pair-dot" aria-hidden="true" style="background-color:{swatches[colour]}"></span>
          <span class="pair-colour">{escape(colour)}</span></div>
        <dl>
          <div><dt>Outer diameter</dt><dd class="pair-outer">{outer} mm</dd></div>
          <div><dt>Inner diameter</dt><dd class="pair-inner">{inner} mm</dd></div>
        </dl>
      </div>
    </div>"""


def block(gauges, swatches):
    rows = {g: (outer, inner, colour) for g, outer, inner, colour in gauges}
    first, second = '23G', '25G'
    a, b = Decimal(rows[first][0]), Decimal(rows[second][0])
    if not a > b > 0 or any(not 0 < float(v[1]) < float(v[0]) for v in rows.values()):
        raise ValueError('Check the diameter data for the gauge comparison')
    return f"""    <section id="compare-gauges" aria-labelledby="pair-title">
      {STYLE}
      <div class="pair-wrap">
        <h2 id="pair-title">Compare two needle gauge sizes</h2>
        <p>Choose two gauges to compare their diameters in millimetres. The circles share a scale
        that adjusts to the wider needle. The centre shows the opening.</p>
        <div class="pair-grid">
          {_side(rows, swatches, first, 'First', float(a))}
          {_side(rows, swatches, second, 'Second', float(a))}
        </div>
        <output id="pair-difference" for="pair-first pair-second" aria-live="polite" aria-atomic="true">{first} is about {a-b} mm wider than {second} across the outside.</output>
        <p class="pair-note">Enlarged diagrams. The figures are approximate and assume a regular wall.
        Hub colours can repeat. Check the gauge on the pack. <a href="#chart-sources">Sources and scope</a></p>
        <div class="pair-links">
          <a href="/shop/syringes-needles/hypodermic-needles#buy">See hypodermic needle packs</a>
          <a href="/shop/syringes-needles/drawing-up-needles#buy">See drawing-up needle packs</a>
        </div>
      </div>
      {SCRIPT}
    </section>
"""
