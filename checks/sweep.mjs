// Layout sweep: high traffic pages and a sample of each build at four widths, looking for horizontal overflow,
// unfilled component holes, JavaScript errors, and a header that has both the
// desktop nav and the burger showing (or neither).
//
// Needs a static server on 8777:  cd docs && python3 -m http.server 8777
//
import { chromium as loadChromium, openRendered } from './browser.mjs';
import { mobilePaths } from './discovery.mjs';
const chromium = await loadChromium();
import { readdirSync, statSync } from 'fs';
const SITE = p => !p.startsWith('/internal/');

function walk(d, base='') { let o=[]; for (const f of readdirSync(d)) { const p=d+'/'+f; if (statSync(p).isDirectory()) o=o.concat(walk(p, base+'/'+f)); else if (f.endsWith('.html')) o.push(base+'/'+f); } return o; }
const all = walk('docs').filter(SITE);
// The seven hand-written pages each carry their own component logic, so they are
// checked every run rather than sampled. A broken one is a broken page, not a
// broken template.
const ALWAYS = ['/tools/stocktake-template.html','/learn/blood-glucose-meter-test-strips.html',
                '/learn/incontinence-products.html','/learn/paper-towel-dispenser-refills.html',
                '/shop/clinic-disposal/blueys-underpads.html',
                '/index.html','/about.html','/contact.html','/learn.html',
                '/gauge-finder.html','/always-stocked.html','/clinic-portal.html',
                '/shop.html','/for/glp-1-injections.html',
                '/shop/taping-supports.html','/tools/first-aid-kit-checklist.html',
                '/tools/supply-list.html','/for/clinic-fit-out.html','/shop/syringes-needles.html',
                '/shop/wound-care.html','/shop/wound-care/island-dressings.html',
                '/shop/wound-care/sterile-gauze-swabs.html',
                '/shop/gloves-ppe.html','/shop/clinic-disposal.html',
                '/shop/taping-supports/rigid-strapping-tape.html',
                '/learn/gauze-swabs-explained.html',
                '/learn/needle-gauge-chart.html','/shop/syringes-needles/u-100-insulin-syringes.html',
                '/directory.html','/directory/sharps-disposal-sydney.html',
                '/directory/sharps-disposal-darwin.html',
                '/directory/sharps-disposal-newcastle/maitland.html',
                '/directory/sharps-disposal-sydney/ryde.html',
                '/directory/sharps-disposal-perth/rockingham.html'];
const pages = all.filter((_,i)=> i%6===0).concat(ALWAYS);
const b=await chromium.launch(); let fails=0, n=0;
for (const [w,h] of [[390,844],[950,700],[1024,800],[1440,900]]) {
  for (const p of [...new Set(pages)]) {
    const pg=await b.newPage({viewport:{width:w,height:h}});
    const errs=[]; pg.on('pageerror',e=>errs.push(String(e).slice(0,90)));
    pg.on('console', m => {
      if (m.type() !== 'error') return;
      const t = m.text();
      if (/net::ERR_|Failed to load resource/.test(t)) return;   // blocked CDN, not our bug
      errs.push('console: ' + t.slice(0,110));
    });
    await openRendered(pg, p);
    // Layout depends on fonts. Late network traffic from an external image
    // host is not evidence that the application has finished rendering.
    await pg.evaluate(() => document.fonts.ready.then(() => new Promise(resolve =>
      requestAnimationFrame(() => requestAnimationFrame(() => resolve())))));
    const r=await pg.evaluate(()=>({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,
      raw:(document.body.innerText.match(/\{\{[^}]*\}\}/g)||[]).length,
      // Links that go nowhere, counted in the rendered DOM. Several are filled
      // in by the page component, so grepping the source misses them, which is
      // how a Learn index advertising nine guides and linking all nine to
      // nothing went unnoticed. The header search control is excluded: it is a
      // button that opens an overlay, not a link.
      stubs:[...document.querySelectorAll('a[href="#"]')]
        .filter(a=>!a.hasAttribute('data-gp-search'))
        .map(a=>(a.innerText||a.getAttribute('aria-label')||'?').split('\n')[0].slice(0,40)),
      burger:!!document.querySelector('[data-gp-burger]') && getComputedStyle(document.querySelector('[data-gp-burger]')).display!=='none',
      nav:!!document.querySelector('[data-gp-nav]') && getComputedStyle(document.querySelector('[data-gp-nav]')).display!=='none'}));
    n++;
    const bad = r.sw>r.cw+1 || r.raw || errs.length || (r.burger===r.nav) || r.stubs.length;
    if (bad) { fails++; console.log('FAIL', w, p, JSON.stringify(r), errs.join('|')); }
    if (w === 390) {
      try { await mobilePaths(pg, p); }
      catch (err) { fails++; console.log('FAIL mobile journey', p, err.message); }
    }
    // The source check rejects unresolved URLs. Confirm the real links appear
    // when the dropdowns open, even on a nested directory page.
    if (w === 1440 && p === '/directory/sharps-disposal-darwin.html') {
      const header = pg.locator('#dc-root header');
      for (const [name, href] of [['Shop', '/shop/wound-care'], ['Learn', '/learn/needle-gauge-chart']]) {
        try {
          await header.getByRole('button', {name, exact:true}).click({timeout:5000});
          await header.locator('a[href="' + href + '"]').first().waitFor({state:'visible', timeout:5000});
        } catch (err) { fails++; console.log('FAIL menu', name, p, err.message); }
      }
    }
    await pg.close();
  }
}
console.log('checked', n, 'page/viewport combinations,', fails, 'failures');
await b.close();
if (fails || !n) process.exitCode = 1;
