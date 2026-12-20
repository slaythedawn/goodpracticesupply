import io, json, os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pagemeta as META
import seo as SEO
import capture
from shop import HEAD, FOOTER, LEARNCOLS, MENUCOLS, HEADER_VALS, REVEAL, SCRIPT_OPEN, MONO, WRAP, H1, H2, LEAD, CARD, crumbs, page, E, prose, faq_block
import pathlib
DOCS=str(pathlib.Path(__file__).resolve().parent.parent / 'docs')

EYE_L = ('<span style="display:inline-block;%s;font-size:12px;letter-spacing:.16em;text-transform:uppercase;'
         'color:#1C4034;border:1px solid rgba(28,64,52,.3);border-radius:1000px;padding:7px 13px;margin-bottom:20px">%%s</span>'%MONO)

CDN='https://d8j0ntlcm91z4.cloudfront.net/user_302vtY04kC9nbtUjJJAhLoDVMFw/'
SHOT_VIAL=CDN+'hf_20260912_014655_90258385-316a-41e3-ad9d-cb1d75f7eda4.png'
SHOT_NEEDLES=CDN+'hf_20261215_062239_8640134d-1dbf-47c8-9efd-3c1401535759.png'

def head_grid_open():
    return ('        <div data-gp-pagehead-grid style="display:grid;grid-template-columns:'
            'repeat(auto-fit,minmax(min(340px,100%),1fr));gap:clamp(28px,4vw,64px);align-items:center">\n')

def head_shot(src, alt):
    """The tools pages were the only two on the site with no photography at all,
    which made them read as a different product. One shot in the page head."""
    return ('          <div data-reveal style="border-radius:28px;overflow:hidden;background:#E4E4E2;aspect-ratio:3/2">\n'
            '            <img src="' + src + '" alt="' + alt + '" loading="lazy" '
            'style="width:100%;height:100%;object-fit:cover;display:block">\n'
            '          </div>\n        </div>\n')

# ---------------------------------------------------------------- drawn parts
def barrel_svg():
    """A U-100 barrel with the draw point filled live from the calculation."""
    o=['              <svg viewBox="0 0 640 118" width="100%" style="display:block;overflow:visible" role="img" aria-label="A U-100 insulin syringe barrel with the draw point marked">\n']
    a=o.append
    # plunger and flange
    a('                <path d="M10 59h34M14 41v36" stroke="#8FBFA6" stroke-width="3" stroke-linecap="round" fill="none"/>\n')
    a('                <rect x="44" y="47" width="16" height="24" rx="3" fill="#8FBFA6"/>\n')
    # barrel body
    a('                <rect x="60" y="41" width="500" height="36" rx="6" fill="rgba(250,250,250,.05)" stroke="#2A5245" stroke-width="2"/>\n')
    # the drawn volume
    a('                <rect x="60" y="41" width="0" height="36" rx="6" fill="#8FBFA6" opacity=".55" style="width:{{ fillW }}px"/>\n')
    # needle
    a('                <path d="M560 59h34M594 59h34" stroke="#8FBFA6" stroke-width="3" stroke-linecap="round" fill="none"/>\n')
    # graduations, every 10 units, taller and labelled every 20
    for i in range(11):
        x=60+i*50
        major = (i % 2 == 0)
        a('                <path d="M%d 77v%d" stroke="#B7CFC3" stroke-width="%s" opacity="%s"/>\n'
          %(x, 13 if major else 8, '1.6' if major else '1.2', '.85' if major else '.5'))
        if major:
            a('                <text x="%d" y="108" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="12" fill="#B7CFC3">%d</text>\n'%(x,i*10))
    # the marker
    a('                <g style="transform:translateX({{ fillW }}px)">\n')
    a('                  <path d="M60 28v53" stroke="#FAFAFA" stroke-width="2.5" stroke-linecap="round"/>\n')
    a('                  <circle cx="60" cy="26" r="5" fill="#FAFAFA"/>\n')
    a('                </g>\n')
    a('              </svg>\n')
    a('              <div style="%s;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#8FBFA6;text-align:center;margin-top:14px">Draw to the mark</div>\n'%MONO)
    return ''.join(o)

def steps_svg():
    """Three drawn steps with the worked example under each."""
    G='stroke="#1C4034" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    art=[
      # vial plus water going in
      '<path d="M22 14h20M25 14v8a9 9 0 0 0-5 8v22a6 6 0 0 0 6 6h12a6 6 0 0 0 6-6V30a9 9 0 0 0-5-8v-8" %s/><path d="M20 38h24" %s/><path d="M56 12c0 0-7 8-7 12a7 7 0 0 0 14 0c0-4-7-12-7-12z" %s/>'%(G,G,G),
      # vial full, swirled
      '<path d="M22 14h20M25 14v8a9 9 0 0 0-5 8v22a6 6 0 0 0 6 6h12a6 6 0 0 0 6-6V30a9 9 0 0 0-5-8v-8" %s/><path d="M20 34c4 3 8 3 12 0s8-3 12 0" %s/><path d="M20 42c4 3 8 3 12 0s8-3 12 0" %s/>'%(G,G,G),
      # syringe with the mark
      '<path d="M8 32h8M12 24v16" %s/><path d="M16 26h34v12H16z" %s/><path d="M50 32h8M58 32h8" %s/><path d="M24 38v6M31 38v6M38 38v6" %s/><path d="M31 18v8" stroke="#1C4034" stroke-width="2.4" stroke-linecap="round"/><circle cx="31" cy="16" r="3.5" fill="#1C4034"/>'%(G,G,G,G),
    ]
    steps=[
      ('Add the water','Push the bacteriostatic water down the inside wall of the glass, not straight onto the powder.','10mg vial + 2mL water'),
      ('Work out the strength','What is in the vial divided by the water you added. This one number drives everything after it.','5mg per mL'),
      ('Draw to the mark','Your dose divided by the strength, then read off the barrel. A U-100 barrel counts to 100, not in millilitres.','1mg dose = 20 units'),
    ]
    o=['        <div data-reveal style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr));gap:14px">\n']
    a=o.append
    for i,((t,b,ex),g) in enumerate(zip(steps,art)):
        a('          <div style="%s">\n'%CARD)
        a('            <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:18px">\n')
        a('              <svg viewBox="0 0 72 60" width="72" height="60" role="img" aria-label="%s">%s</svg>\n'%(E(t),g))
        a('              <span style="%s;font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:#59595A">Step %d</span>\n'%(MONO,i+1))
        a('            </div>\n')
        a('            <div style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:18px;letter-spacing:-.02em;margin-bottom:9px">%s</div>\n'%E(t))
        a('            <div style="font-size:15.5px;line-height:1.55;color:#3A3A38;margin-bottom:16px">%s</div>\n'%E(b))
        a('            <div style="%s;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:#1C4034;background:#EDEDEB;border-radius:1000px;padding:9px 14px;display:inline-block">%s</div>\n'%(MONO,E(ex)))
        a('          </div>\n')
    a('        </div>\n')
    return ''.join(o)

# ---------------------------------------------------------------- calculator
def reconstitution():
    m=['<main>\n']; a=m.append
    a('    <section style="border-bottom:1px solid #E3E3E1">\n')
    a('      <div data-gp-pagehead style="max-width:1440px;margin:0 auto;padding:clamp(32px,5vw,64px) clamp(20px,5vw,72px) clamp(40px,5vw,56px)">\n')
    a(crumbs([('Home','/'),('Tools','/tools/reconstitution-calculator'),('Peptide reconstitution calculator',None)]))
    a(head_grid_open())
    a('        <div style="max-width:54ch">\n          %s\n'%(EYE_L%'Free tool'))
    a('          <h1 style="%s">Peptide reconstitution calculator</h1>\n'%H1)
    a('          <p style="%s">Enter what is in the vial, how much bacteriostatic water you are adding and the dose you were given. You get the concentration, the volume to draw, and the exact mark to line up on a U-100 insulin syringe.</p>\n'%LEAD)
    a('          <p style="%s;margin-top:14px">We do not decide your dose. Your prescriber does that. This turns the number they gave you into a mark on a barrel.</p>\n        </div>\n'%LEAD)
    a(head_shot(SHOT_VIAL, 'A glass vial beside a carton and foil swab sachets'))
    a('      </div>\n    </section>\n\n')
    # calculator
    a('    <section id="calc" style="border-bottom:1px solid #E3E3E1">\n      <div style="max-width:1440px;margin:0 auto;padding:clamp(28px,4vw,44px) clamp(20px,5vw,72px) clamp(48px,7vw,96px)">\n')
    a('        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(340px,100%),1fr));gap:clamp(20px,3vw,40px);align-items:start">\n')
    a('          <div style="display:flex;flex-direction:column;gap:12px">\n')
    for key,label,count in [('strengths','How much is in the vial?',5),('waters','How much water are you adding?',4)]:
        a('            <div style="border:1px solid #E3E3E1;background:#F2F2F1;border-radius:22px;padding:24px 22px">\n')
        a('              <div style="%s;font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:#1C4034;margin-bottom:14px">%s</div>\n'%(MONO,label))
        a('              <div style="display:flex;flex-wrap:wrap;gap:8px">\n')
        a('                <sc-for list="{{ %s }}" as="o" hint-placeholder-count="%d">\n'%(key,count))
        a('                  <button type="button" onClick="{{ o.pick }}" aria-pressed="{{ o.on }}" style="cursor:pointer;font-family:\'Archivo\',sans-serif;font-size:15px;font-weight:500;border:1px solid {{ o.border }};background:{{ o.bg }};color:{{ o.fg }};border-radius:1000px;padding:11px 18px">{{ o.label }}</button>\n')
        a('                </sc-for>\n              </div>\n            </div>\n')
    # dose stepper
    a('            <div style="border:1px solid #E3E3E1;background:#F2F2F1;border-radius:22px;padding:24px 22px">\n')
    a('              <div style="%s;font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:#1C4034;margin-bottom:6px">The dose you were prescribed</div>\n'%MONO)
    a('              <div style="font-size:15px;line-height:1.55;color:#3A3A38;margin-bottom:16px">Your prescriber sets this. We only convert it.</div>\n')
    a('              <div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap">\n')
    a('                <div style="display:flex;align-items:center;gap:6px;border:1px solid #E3E3E1;border-radius:1000px;padding:6px 10px;background:#FAFAFA">\n')
    a('                  <button type="button" onClick="{{ doseDown }}" aria-label="Smaller dose" style="border:0;background:none;cursor:pointer;font-size:19px;width:34px;height:34px;color:#0E0E0E">&minus;</button>\n')
    a('                  <span style="%s;font-size:15px;min-width:74px;text-align:center">{{ doseLabel }}</span>\n'%MONO)
    a('                  <button type="button" onClick="{{ doseUp }}" aria-label="Larger dose" style="border:0;background:none;cursor:pointer;font-size:19px;width:34px;height:34px;color:#0E0E0E">+</button>\n')
    a('                </div>\n                <span style="%s;font-size:12px;color:#59595A">{{ doseMcg }}</span>\n'%MONO)
    a('              </div>\n            </div>\n          </div>\n')
    # results panel
    a('          <div style="background:#143026;color:#FAFAFA;border-radius:22px;overflow:hidden">\n')
    a('            <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;padding:20px 24px;border-bottom:1px solid #2A5245">\n')
    a('              <span style="%s;font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:#8FBFA6">What to draw</span>\n'%MONO)
    a('              <span style="%s;font-size:11px;color:#B7CFC3">{{ mix }}</span>\n            </div>\n'%MONO)
    a('            <div style="padding:26px 24px 20px;border-bottom:1px solid #2A5245">\n')
    a('              <div style="%s;font-size:clamp(44px,7vw,64px);line-height:1;color:#FAFAFA;text-align:center">{{ units }}</div>\n'%MONO)
    a('              <div style="font-size:15.5px;color:#B7CFC3;margin:10px 0 22px;text-align:center">units on a U-100 insulin syringe</div>\n')
    a(barrel_svg())
    a('            </div>\n')
    a('            <div style="padding:8px 24px 4px">\n')
    a('              <sc-for list="{{ rows }}" as="r" hint-placeholder-count="4">\n')
    a('                <div style="display:flex;justify-content:space-between;gap:20px;padding:16px 0;border-bottom:1px solid #2A5245;align-items:baseline">\n')
    a('                  <span style="font-size:15.5px;color:#B7CFC3">{{ r.k }}</span>\n')
    a('                  <span style="%s;font-size:15px;color:#FAFAFA;text-align:right">{{ r.v }}</span>\n'%MONO)
    a('                </div>\n              </sc-for>\n            </div>\n')
    a('            <div style="padding:22px 24px 26px">\n')
    a('              <div style="font-size:15px;line-height:1.6;color:#B7CFC3;margin-bottom:20px">{{ note }}</div>\n')
    a('              <div style="display:flex;gap:12px;flex-wrap:wrap">\n')
    a('                <a href="/shop/syringes-needles/u-100-insulin-syringes" data-cta style="background:#8FBFA6;color:#143026;border-radius:1000px;padding:14px 26px;font-size:15.5px;font-weight:600">U-100 syringes</a>\n')
    a('                <a href="/shop/syringes-needles/vial-access-devices" data-cta style="border:1px solid rgba(143,191,166,.55);color:#FAFAFA;border-radius:1000px;padding:14px 26px;font-size:15.5px;font-weight:600">Vial adapters</a>\n')
    a('              </div>\n            </div>\n          </div>\n        </div>\n')
    a('        <div style="%s;font-size:11.5px;color:#59595A;margin-top:28px;line-height:1.7;max-width:80ch">Nothing you enter is stored, sent to us or attached to an order. The calculation runs in this browser tab and is gone when you close it. This tool converts a dose you were already given into a volume. It does not suggest a dose, and it is not medical advice.</div>\n'%MONO)
    a('      </div>\n    </section>\n\n')
    # safety layer, which is the whole editorial reason this page exists
    a('    <section style="background:#1C4034;color:#FAFAFA;border-bottom:1px solid #2A5245">\n      <div style="%s">\n'%WRAP)
    a('        <div style="max-width:52ch;margin-bottom:clamp(28px,4vw,40px)">\n')
    a('          <span style="display:inline-block;%s;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#143026;background:#8FBFA6;border-radius:1000px;padding:8px 14px;margin-bottom:22px">Read this first</span>\n'%MONO)
    a('          <h2 style="%s;color:#FAFAFA">The arithmetic is the easy part.</h2>\n'%H2)
    a('          <p style="margin:0;font-size:17px;line-height:1.55;color:#DCE5E1">Every other calculator stops at the number. These are the things that actually go wrong, and none of them are arithmetic.</p>\n        </div>\n')
    a('        <div data-reveal style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(340px,100%),1fr));gap:14px">\n')
    for t,b in [
      ('The maths is only as good as the label',
       'Every number here assumes the vial contains what it says it contains. A vial from outside the regulated supply chain carries no such assurance, and no calculator can tell you otherwise. If you cannot trace what is in it, the output of this tool is meaningless.'),
      ('Bacteriostatic is not sterile water',
       'Bacteriostatic water is preserved with benzyl alcohol, which is what lets a vial be entered more than once. Sterile water has no preservative and is single use the moment you open it. Substituting one for the other is a genuine infection risk, not a technicality.'),
      ('Swab both stoppers, every time',
       'The powder vial and the water vial, and let each one dry. It is the step most often skipped once something becomes routine.'),
      ('Never share a vial or a needle',
       'Not with a partner, not with a friend on the same protocol. A multi-dose vial that more than one person draws from is a bloodborne transmission route. Needles are single use and blunt on first pass.'),
      ('Under two units cannot be read',
       'If your dose lands below about two units on a U-100 barrel, you cannot draw it accurately and neither can anyone else. Adding more water spreads the same dose across more units. The tool flags this when it happens.'),
      ('Used needles are not household waste',
       'A sharps container is not optional and it is not a suggestion. Kerbside disposal is prohibited in every Australian state, and the rules for a full container differ by state.')]:
        a('          <div style="background:#143026;border:1px solid #2A5245;border-radius:22px;padding:26px 24px">\n')
        a('            <div style="font-family:\'Archivo\',sans-serif;font-weight:600;font-size:18px;letter-spacing:-.02em;margin-bottom:10px;color:#FAFAFA">%s</div>\n'%E(t))
        a('            <div style="font-size:15.5px;line-height:1.55;color:#B7CFC3">%s</div>\n          </div>\n'%E(b))
    a('        </div>\n')
    a('        <div style="%s;font-size:12px;color:#B7CFC3;margin-top:28px;line-height:1.8;max-width:80ch">Good Practice Supply sells consumables. We do not supply peptides, hormones or any prescription medicine, and we take no position on what you have been prescribed. Anything you inject should come from your prescriber through a regulated pharmacy. Nothing on this page is medical advice.</div>\n'%MONO)
    a('      </div>\n    </section>\n\n')
    # what we supply
    a('    <section style="background:#F2F2F1;border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n'%WRAP)
    a('        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr));gap:14px">\n')
    for t,b in [('What we supply',SEO.unprice('Insulin syringes, vial adapters, drawing-up needles and swabs. All of it consumables, all priced on the page without an account.')),
                ('What we do not','The water, and whatever goes in the vial. Water for injection is a medicine and comes from a pharmacy. Good Practice Supply does not stock peptides, hormones or any prescription medicine, and this calculator does not care what is in there. It only does the arithmetic.')]:
        a('          <div style="%s">\n            <div style="%s;font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:#1C4034;margin-bottom:16px">%s</div>\n'%(CARD,MONO,E(t)))
        a('            <div style="font-size:15.5px;line-height:1.55;color:#3A3A38">%s</div>\n          </div>\n'%E(b))
    a('        </div>\n      </div>\n    </section>\n\n')
    # how it works, drawn rather than described
    a('    <section style="border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n'%WRAP)
    a('        <div style="max-width:50ch;margin-bottom:clamp(28px,4vw,44px)">\n')
    a('          <h2 style="%s">Three steps, with a worked example.</h2>\n'%H2)
    a('          <p style="%s">A 10mg vial, 2mL of water and a 1mg dose. The numbers under each step are that example.</p>\n        </div>\n'%LEAD)
    a(steps_svg())
    a('      </div>\n    </section>\n\n')
    # cta
    a('    <section style="background:#1C4034;color:#FAFAFA">\n      <div style="%s;display:flex;justify-content:space-between;gap:32px;flex-wrap:wrap;align-items:center">\n'%WRAP)
    a('        <div>\n          <h2 style="%s;color:#FAFAFA">Not sure which syringe reads your dose best?</h2>\n'%H2)
    a('          <p style="margin:0;font-size:16.5px;line-height:1.5;color:#B7CFC3;max-width:46ch">The Gauge Finder covers thickness and length. This one covers what goes in the barrel.</p>\n        </div>\n')
    a('        <a href="/gauge-finder" data-cta style="background:#8FBFA6;color:#143026;border-radius:1000px;padding:16px 30px;font-size:16px;font-weight:600;white-space:nowrap">Open the Gauge Finder</a>\n')
    a('      </div>\n    </section>\n\n')
    a(capture.block('/tools/reconstitution-calculator', 'reconstitution calculator'))
    a('  </main>')

    script="""%s
class Component extends DCLogic {
  state = { menu: null, strength: 2, water: 1, dose: 5 };

%s
  renderVals() {
    const s = this.state;
    const STRENGTHS = [2, 5, 10, 15, 30];          // mg in the vial
    const WATERS = [1, 2, 3, 5];                    // mL of bacteriostatic water
    const DOSES = [0.1, 0.125, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 2, 2.5, 3, 4, 5, 7.5, 10];
    const sel = on => ({
      bg: on ? '#0E0E0E' : '#FAFAFA',
      fg: on ? '#FAFAFA' : '#0E0E0E',
      border: on ? '#0E0E0E' : '#E3E3E1'
    });
    const mg = STRENGTHS[s.strength];
    const mL = WATERS[s.water];
    const dose = DOSES[s.dose];

    const conc = mg / mL;                 // mg per mL
    const volume = dose / conc;           // mL to draw
    const units = volume * 100;           // a U-100 barrel is marked in hundredths of a mL
    const dosesPerVial = Math.floor(mg / dose);
    const trim = n => Number(n.toFixed(2)).toString();

    // A U-100 barrel cannot be read finer than about half a unit.
    const readable = units >= 2 && units <= 100;

    return {
%s
      cartCount: String(this.state.cart || 0),

      strengths: STRENGTHS.map((v, i) => {
        const c = sel(s.strength === i);
        return { label: v + 'mg', on: s.strength === i, bg: c.bg, fg: c.fg, border: c.border,
                 pick: () => this.setState({ strength: i }) };
      }),
      waters: WATERS.map((v, i) => {
        const c = sel(s.water === i);
        return { label: v + 'mL', on: s.water === i, bg: c.bg, fg: c.fg, border: c.border,
                 pick: () => this.setState({ water: i }) };
      }),
      doseLabel: trim(dose) + 'mg',
      doseMcg: (dose * 1000) + ' micrograms',
      doseUp: () => this.setState(p => ({ dose: Math.min(DOSES.length - 1, p.dose + 1) })),
      doseDown: () => this.setState(p => ({ dose: Math.max(0, p.dose - 1) })),

      units: trim(units),
      // barrel geometry: 500 user units of SVG span 0 to 100 on the scale
      fillW: String(Math.max(0, Math.min(1, units / 100)) * 500),
      mix: mg + 'mg in ' + mL + 'mL',
      rows: [
        { k: 'Concentration', v: trim(conc) + 'mg per mL' },
        { k: 'Volume to draw', v: trim(volume) + 'mL' },
        { k: 'Doses in the vial', v: String(dosesPerVial) },
        { k: 'Bacteriostatic water', v: Math.ceil(mL / 10) + ' × 10mL vial' }
      ],
      note: readable
        ? 'Draw to ' + trim(units) + ' on a U-100 barrel. Check it against the markings in good light before you inject.'
        : (units < 2
            ? 'Under two units is too small to read accurately on a U-100 barrel. Adding more water spreads the same dose across more units and makes it readable.'
            : 'Over one hundred units will not fit in a 1mL barrel. Using less water concentrates the dose into a volume you can draw.'),

%s
%s
    };
  }
}
</script>"""%(SCRIPT_OPEN, REVEAL, HEADER_VALS, LEARNCOLS, MENUCOLS)
    return ''.join(m), script

# ---------------------------------------------------------------- gauge chart
# Chart dimensions use the nominal Birmingham gauge table. The ISO colour code
# applies to single use hypodermic needles. Screen swatches are illustrative.
# Keep repeated colours identical and retain the written name for every row.
GAUGES = [
 ('10G','3.40','2.69','Olive brown'),
 ('11G','3.05','2.39','Green-yellow'),
 ('12G','2.77','2.16','Pale blue'),
 ('13G','2.41','1.80','Purple'),
 ('14G','2.11','1.60','Pale green'),
 ('15G','1.83','1.37','Blue-grey'),
 ('16G','1.65','1.19','White'),
 ('17G','1.47','1.07','Red-violet'),
 ('18G','1.27','0.84','Pink'),
 ('19G','1.07','0.69','Cream'),
 ('20G','0.91','0.60','Yellow'),
 ('21G','0.82','0.51','Deep green'),
 ('22G','0.72','0.41','Black'),
 ('23G','0.64','0.34','Deep blue'),
 ('24G','0.57','0.31','Medium purple'),
 ('25G','0.51','0.26','Orange'),
 ('26G','0.46','0.26','Brown'),
 ('27G','0.41','0.21','Medium grey'),
 ('28G','0.36','0.18','Blue-green'),
 ('29G','0.34','0.18','Red'),
 ('30G','0.31','0.16','Yellow'),
 ('31G','0.26','0.13','White'),
 ('32G','0.235','0.11','Deep green'),
 ('33G','0.21','0.11','Black'),
 ('34G','0.18','0.08','Orange'),
]
SWATCHES = {
    'Olive brown':'#756132', 'Green-yellow':'#BDCE3D', 'Pale blue':'#A9D6EF',
    'Purple':'#6B428C', 'Pale green':'#A9D8A3', 'Blue-grey':'#7C93A7',
    'White':'#FFFFFF', 'Red-violet':'#AF327E', 'Pink':'#F298B9', 'Cream':'#F6E6C0',
    'Yellow':'#F7D642', 'Deep green':'#087550', 'Black':'#222523',
    'Deep blue':'#2456AB', 'Medium purple':'#9966BB', 'Orange':'#FA8937',
    'Brown':'#915C3D', 'Medium grey':'#929292', 'Blue-green':'#139C9D', 'Red':'#D7333C',
}

GAUGE_NOTES = [
 ('How to read a needle size', [
  'On a pack marked 25G × 16 mm, the 25G gives the gauge and the 16 mm gives the length. '
  'The outer diameter of a 25G needle is about 0.51 mm. A 25G needle with a different '
  'length has the same nominal outer diameter.',
  'The inner diameter is the width of the opening. Two needles of the same gauge can '
  'have different openings if the wall thickness differs. See '
  '[what the numbers on a needle mean](/learn/needle-numbers-explained) for more on pack labels.',
 ]),
 ('Why more than one gauge can have the same colour', [
  'Five hub colours appear twice in the chart. Yellow marks 20G and 30G, white marks '
  '16G and 31G, deep green marks 21G and 32G, black marks 22G and 33G, and orange '
  'marks 25G and 34G. Always confirm the gauge printed on the pack.',
  'A colour search includes related shades. Searching for blue shows pale blue, blue-grey, '
  'deep blue and blue-green. The written colour in each row gives the specific shade.',
 ]),
]

GAUGE_FAQ = [
 ('What colour is a 25 gauge needle?',
  'A 25G hypodermic needle has an orange hub under ISO 6009. The same orange also appears at 34G.'),
 ('Is a 23 gauge needle bigger than a 25 gauge?',
  'Yes. The outer diameter is about 0.64 mm for 23G and 0.51 mm for 25G. '
  'The lower gauge number means a wider needle.'),
 ('Is a 27 gauge needle smaller than a 25 gauge?',
  'Yes. A 27G needle is about 0.41 mm across, compared with 0.51 mm for a 25G needle.'),
 ('How many millimetres is a 21 gauge needle?',
  'A 21G needle has an outer diameter of about 0.82 mm. Check the separate length printed on the pack.'),
 ('What is the biggest needle in the chart?',
  '10G is the widest at about 3.40 mm. The finest is 34G at about 0.18 mm.'),
 ('How many millimetres is a 16 gauge needle?',
  'About 1.65 mm across the outside. The inner diameter is about 1.19 mm for a regular wall.'),
 ('What gauge is a blue needle?',
  'Deep blue is 23G. Other shades include pale blue at 12G, blue-grey at 15G and blue-green at 28G.'),
 ('What gauge is a green needle?',
  'Deep green is 21G or 32G. Pale green is 14G. The chart also includes green-yellow at 11G '
  'and blue-green at 28G.'),
 ('What gauge is a pink needle?',
  'Pink corresponds to 18G for a hypodermic needle, about 1.27 mm across. '
  'IV cannulas use a different colour code.'),
 ('Which gauge should I use?',
  'Check the specifications with your prescriber. This chart compares physical dimensions and hub colours.'),
]

CHART_CSS = """
<style>
  #chart, #chart-sources, #chart tbody tr {scroll-margin-top:calc(var(--gp-header-h,132px) + 12px)}
  #chart {max-width:1440px;margin:auto;padding:0 clamp(16px,5vw,72px) clamp(40px,6vw,80px)}
  #chart [hidden] {display:none!important}
  #chart .gc-lookup {max-width:900px}
  #chart .gc-controls {visibility:hidden;margin:20px 0 12px}
  #chart[data-ready] .gc-controls {visibility:visible}
  #chart .gc-entry {display:flex;align-items:center;gap:14px}
  #chart input {font:inherit;font-size:16px;min-width:0;flex:1;padding:14px 15px;
    color:#143026;border:1px solid #788F84;background:white;border-radius:12px}
  #chart input::placeholder {color:#586C62;opacity:1}
  #chart button {min-height:44px;border:0;padding:0;background:none;cursor:pointer;
    color:#143026;font:500 15px 'Archivo',sans-serif}
  #chart .gc-quick {display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
  #chart .gc-quick button {display:inline-flex;align-items:center;justify-content:center;
    gap:6px;padding:0 10px;border:1px solid #AFBDB6;border-radius:40px;flex:1}
  #chart .gc-quick button:hover {border-color:#143026}
  #chart .gc-quick [aria-pressed="true"] {background:#143026;color:#fff;border-color:#143026}
  #chart .gc-dot {display:inline-block;width:1em;height:1em;border-radius:50%;flex:none;
    border:1px solid rgba(14,44,30,.3)}
  #chart .gc-quick [aria-pressed="true"] .gc-dot {border-color:#fff}
  #chart .gc-status {margin:12px 0 0;min-height:1.2em;font-size:14px;font-weight:500;color:#1C4034}
  #chart .gc-note {line-height:1.45;color:#3A3A38;font-size:14px;margin:12px 0 16px}
  #chart .gc-link, #chart tbody a {color:#1C4034;text-decoration:underline;text-underline-offset:3px}
  #chart .gc-link:hover, #chart tbody a:hover {color:#000}
  #chart table {width:100%;border-collapse:separate;border-spacing:0;border:1px solid #D3DCD7;
    border-radius:16px;color:#143026;text-align:left;font-size:clamp(14px,1.65vw,16px)}
  #chart thead th {font-weight:500;padding:12px clamp(5px,1.5vw,24px);font-size:.93em;
    line-height:1.3;background:#1C4034;color:#fff}
  #chart thead th:first-child {border-top-left-radius:15px}
  #chart thead th:last-child {border-top-right-radius:15px}
  #chart tbody th, #chart td {padding:0 clamp(5px,1.5vw,24px);border-top:1px solid #DFE6E2;
    font:500 1em 'IBM Plex Mono',monospace}
  #chart tbody th a {min-height:46px;min-width:44px;display:inline-flex;align-items:center}
  #chart th:nth-child(n+3), #chart td:nth-child(n+3) {text-align:right;width:19%}
  #chart td:nth-child(2) {font:inherit}
  #chart .gc-name {display:flex;align-items:center;gap:8px;padding:6px 0}
  #chart tbody tr:hover {background:#EDF3F0}
  #chart tbody tr:target {background:#D3EBDD;box-shadow:inset 4px 0 #1C4034}
  #chart-sources {margin-top:24px;padding:20px;background:#EFF3F0;border-radius:20px;
    color:#3A3A38;font-size:15px;line-height:1.55}
  #chart-sources h2 {margin:0 0 10px;color:#143026;font-size:21px;letter-spacing:-.02em}
  #chart-sources p {margin:8px 0 0}
  #chart-sources img {display:none;width:100%;aspect-ratio:3/2;object-fit:cover;
    margin-bottom:16px;border-radius:12px}
  @media (max-width:389px) {
    #chart .gc-quick button {font-size:14px;padding:0 5px;gap:4px}
    #chart .gc-quick .gc-dot {width:10px;height:10px}
    #chart .gc-name {gap:5px}
    #chart .gc-entry {gap:9px}
  }
  @media (min-width:560px) {
    #chart .gc-quick button {flex:none;padding:0 16px}
    #chart tbody th a {min-width:52px}
  }
  @media (min-width:960px) {
    #chart {display:grid;grid-template-columns:minmax(0,2.1fr) minmax(270px,1fr);
      gap:clamp(28px,4vw,68px);align-items:start}
    #chart-sources {margin:0;padding:clamp(18px,2vw,32px)}
    #chart-sources img {display:block}
  }
</style>
<noscript><style>#chart .gc-controls {display:none}</style></noscript>"""


def gauge_chart():
    m=['<main>\n']; a=m.append
    a('    <section style="border-bottom:1px solid #E3E3E1">\n')
    a('      <div data-gp-pagehead style="max-width:1440px;margin:auto;padding:0 clamp(16px,5vw,72px)">\n')
    a(crumbs([('Home','/'),('Learn','/learn'),('Needle gauge chart',None)]))
    a('      </div>\n')
    a('      <div id="chart">\n        <div class="gc-lookup">\n')
    a('          <h1 style="%s">Needle gauge chart</h1>\n'%H1)
    a('          <p style="%s">Compare 10G to 34G by hub colour and diameter in millimetres. '
      'A higher gauge number means a thinner needle.</p>\n'%LEAD)
    a("""          <div class="gc-controls" role="search" aria-label="Needle gauge chart">
            <label for="gc-search" style="display:block;font-weight:600;margin-bottom:8px">Gauge or hub colour</label>
            <div class="gc-entry">
              <input type="search" id="gc-search" placeholder="Try 25G or orange" autocomplete="off" aria-controls="gc-results">
              <button type="button" class="gc-link" id="gc-reset" aria-controls="gc-results">Show all</button>
            </div>
            <div class="gc-quick" role="group" aria-label="Common colours">
""")
    for label,colour in [('Blue','Deep blue'), ('Green','Deep green'), ('Orange','Orange'), ('Pink','Pink')]:
        a('              <button type="button" aria-controls="gc-results" aria-pressed="false" '
          'data-colour="%s"><span class="gc-dot" style="background:%s" aria-hidden="true"></span>%s</button>\n'
          %(label,SWATCHES[colour],label))
    a("""            </div>
            <p class="gc-status" role="status" aria-live="polite" aria-atomic="true"></p>
          </div>
          <p id="gc-note" class="gc-note"><strong>Check the gauge on the pack.</strong> Some colours repeat.
            This chart covers single use hypodermic needles only. <a class="gc-link" href="#chart-sources">Sources and scope</a></p>
          <table aria-label="Needle gauges, hub colours and approximate diameters in millimetres" aria-describedby="gc-note">
            <thead><tr>
              <th scope="col">Gauge</th><th scope="col">Hub colour</th>
              <th scope="col" aria-label="Outer diameter in millimetres">Outer (mm)</th>
              <th scope="col" aria-label="Inner diameter in millimetres">Inner (mm)</th>
            </tr></thead>
            <tbody id="gc-results">
""")
    for g,od,idm,colour in GAUGES:
        anchor = 'gauge-' + g.lower()
        a('              <tr id="%s" data-gauge="%s" data-hub="%s">\n'%(anchor,g,E(colour)))
        a('                <th scope="row"><a href="#%s" aria-label="Link to %s">%s</a></th>\n'%(anchor,g,g))
        a('                <td><span class="gc-name"><span class="gc-dot" style="background:%s" '
          'aria-hidden="true"></span>%s</span></td>\n'%(SWATCHES[colour],E(colour)))
        a('                <td>%s</td><td>%s</td>\n              </tr>\n'%(od,idm))
    a("""            </tbody>
          </table>
          <p class="gc-note">Select a gauge number to link to that row. Inner diameters assume a regular wall and vary by manufacturer.</p>
        </div>
        <aside id="chart-sources" aria-labelledby="gc-sources-title">
          <img src="%s" loading="lazy" decoding="async" alt="Six needles with different hub colours">
          <h2 id="gc-sources-title">Sources and scope</h2>
          <p><a class="gc-link" href="https://www.iso.org/standard/63277.html">ISO 6009:2016</a> sets out hub colours for single use hypodermic needles. Pen needles and IV cannulas fall outside this chart. Colours on screen are approximate.</p>
          <p>Diameters are rounded from the <a class="gc-link" href="https://en.wikipedia.org/wiki/Birmingham_gauge#Sizes_of_hypodermic_needles">Birmingham gauge table</a>. Check the manufacturer’s specifications for the exact dimensions.</p>
          <p style="font-size:14px;margin-top:16px">Table checked <time datetime="2026-12-20">20 December 2026</time></p>
          <p><a class="gc-link" href="#chart">Back to the chart</a></p>
        </aside>
      </div>
    </section>

"""%SHOT_NEEDLES)
    # shop the gauges
    a('    <section style="background:#F2F2F1;border-bottom:1px solid #E3E3E1">\n      <div style="%s">\n'%WRAP)
    a('        <div style="max-width:48ch;margin-bottom:clamp(28px,4vw,40px)">\n          %s\n'%(EYE_L%'Catalogue'))
    a('          <h2 style="%s">Needles and syringes by size</h2>\n'%H2)
    intro = ('Compare the gauges, lengths and pack sizes listed in our catalogue.' if SEO.PURCHASABLE
             else 'Compare proposed sizes and register interest on each product page. Ordering is closed.')
    a('          <p style="%s">%s</p>\n        </div>\n'%(LEAD,intro))
    a('        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr));gap:14px">\n')
    for name,blurb,href in [
      ('Insulin syringes','Fixed needles in 27G, 29G, 30G and 31G.','/shop/syringes-needles/u-100-insulin-syringes'),
      ('Pen needles','32G in 4 mm and 31G in 5 mm or 8 mm.','/shop/syringes-needles/pen-needles'),
      ('Hypodermic needles','Compare sizes in 23G, 25G and 27G.','/shop/syringes-needles/hypodermic-needles'),
      ('Drawing-up needles','18G blunt fill and 21G sharp fill.','/shop/syringes-needles/drawing-up-needles')]:
        a('          <a href="%s" data-card style="%s;display:block" style-hover="border-color:#0E0E0E">\n'%(href,CARD))
        a('            <span style="display:block;font-family:\'Archivo\',sans-serif;font-weight:600;font-size:17px;letter-spacing:-.02em;margin-bottom:8px">%s</span>\n'%E(name))
        a('            <span style="display:block;font-size:15px;line-height:1.5;color:#3A3A38">%s</span>\n          </a>\n'%E(blurb))
    a('        </div>\n      </div>\n    </section>\n\n')
    a('    <section style="background:#1C4034;color:#FAFAFA">\n      <div style="%s;display:flex;justify-content:space-between;gap:32px;flex-wrap:wrap;align-items:center">\n'%WRAP)
    a('        <div>\n          <h2 style="%s;color:#FAFAFA">Compare gauges and lengths</h2>\n'%H2)
    a('          <p style="margin:0;font-size:16.5px;line-height:1.5;color:#B7CFC3;max-width:46ch">Explore the sizes in the Gauge Finder. Check the specifications with your prescriber.</p>\n        </div>\n')
    a('        <a href="/gauge-finder" data-cta style="background:#8FBFA6;color:#143026;border-radius:1000px;padding:16px 30px;font-size:16px;font-weight:600;white-space:nowrap">Open the Gauge Finder</a>\n')
    a('      </div>\n    </section>\n\n')
    a(prose(GAUGE_NOTES, bg='background:#F2F2F1;'))
    a(faq_block('Questions about gauges', GAUGE_FAQ, bg=''))
    a(capture.block('/learn/needle-gauge-chart', 'gauge chart'))
    a('  </main>')
    script=r"""%s
class Component extends DCLogic {
  state = { menu: null };

  componentDidMount() {
    const chart = document.getElementById('chart');
    const input = chart.querySelector('#gc-search');
    const status = chart.querySelector('.gc-status');
    const rows = Array.from(chart.querySelectorAll('tr[data-gauge]'));
    const colours = Array.from(chart.querySelectorAll('button[data-colour]'));
    const track = action => {
      if (typeof window.gpTrack === 'function') window.gpTrack('chart_action', {action});
    };
    const normalise = text => text.toLowerCase().replace(/gray/g, 'grey')
      .replace(/[-\s]+/g, ' ').trim();
    const filter = () => {
      const query = normalise(input.value);
      const terms = query.replace(/\b(?:gauges?|needles?|hubs?|colou?rs?)\b/g, ' ')
        .replace(/(\d)\s+g\b/g, '$1g').trim().split(/\s+/);
      let count = 0;
      for (const row of rows) {
        const gauge = row.dataset.gauge.toLowerCase();
        const words = normalise(row.dataset.hub).split(' ');
        const match = !query || terms.every(term => term && (
          /^\d+g?$/.test(term) ? gauge === term.replace(/g?$/, 'g') :
          words.some(word => word.startsWith(term))
        ));
        row.hidden = !match;
        if (match) count++;
      }
      colours.forEach(button => button.setAttribute('aria-pressed',
        String(query === normalise(button.dataset.colour))));
      status.textContent = !count ? 'No matches. Try 25G, blue or another hub colour.'
        : count === rows.length ? 'Showing all ' + count + ' gauges'
        : count === 1 ? '1 matching gauge' : count + ' matching gauges';
      return count;
    };
    const choose = value => {
      clearTimeout(this._chartTimer);
      input.value = value;
      filter();
      track(value ? 'colour' : 'reset');
    };
    colours.forEach(button => button.addEventListener('click', () => {
      choose(button.getAttribute('aria-pressed') === 'true' ? '' : button.dataset.colour);
    }));
    chart.querySelector('#gc-reset').addEventListener('click', () => {
      choose('');
      input.focus();
    });
    input.addEventListener('input', () => {
      clearTimeout(this._chartTimer);
      if (filter() && input.value.trim()) {
        const action = /\d/.test(input.value) ? 'gauge' : 'colour';
        this._chartTimer = setTimeout(() => track(action), 650);
      }
    });
    chart.querySelector('tbody').addEventListener('click', event => {
      if (event.target.closest('a')) track('share');
    });

    // A fragment can target a row hidden by a previous search, including on Back.
    this._showGauge = () => {
      const row = rows.find(item => '#' + item.id === window.location.hash);
      if (!row) return;
      if (row.hidden) {
        input.value = '';
        filter();
      }
      row.scrollIntoView({block: 'start'});
    };
    window.addEventListener('hashchange', this._showGauge);
    chart.dataset.ready = 'true';
    filter();
    this._showGauge();
  }

  componentWillUnmount() {
    clearTimeout(this._chartTimer);
    window.removeEventListener('hashchange', this._showGauge);
  }

  renderVals() {
    return {
%s
      cartCount: String(this.state.cart || 0),
%s
%s
    };
  }
}
</script>"""%(SCRIPT_OPEN, HEADER_VALS, LEARNCOLS, MENUCOLS)
    return ''.join(m), script

def main():
    os.makedirs(DOCS+'/tools',exist_ok=True)
    os.makedirs(DOCS+'/learn',exist_ok=True)
    mn,sc=reconstitution()
    io.open(DOCS+'/tools/reconstitution-calculator.html','w',encoding='utf-8').write(
        page('Peptide reconstitution calculator, mg to units',mn,sc,
             head_extra=META.blocks('/tools/reconstitution-calculator',
                 META.FIXED['/tools/reconstitution-calculator']),
             path='/tools/reconstitution-calculator'))
    mn,sc=gauge_chart()
    io.open(DOCS+'/learn/needle-gauge-chart.html','w',encoding='utf-8').write(
        page('Needle gauge chart: colours and sizes in mm',mn,sc,
             head_extra=META.blocks('/learn/needle-gauge-chart',
                 dict(META.FIXED['/learn/needle-gauge-chart'], image=SHOT_NEEDLES)) + CHART_CSS,
             path='/learn/needle-gauge-chart'))
    print('wrote 2 pages')

main()
