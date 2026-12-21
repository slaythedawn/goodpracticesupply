// Small-step tests inside the existing Playwright sweep, served by the same
// static server. No signup POST, live account, or Google tag is involved.
import assert from 'node:assert/strict';

export async function mobilePaths(page, path) {
  const aboveFold = async sel => {
    const box = await page.locator(sel).first().boundingBox();
    assert.ok(box && box.width && box.y >= 0, sel + ' missing on ' + path);
    console.log('390x844', path, sel, 'top', Math.round(box.y), 'bottom', Math.round(box.y + box.height));
    assert.ok(box.y + box.height <= 844, sel + ' is below the mobile viewport on ' + path);
  };
  page.setDefaultTimeout(5000);
  if (path === '/index.html' || path === '/directory/sharps-disposal-sydney.html') {
    if (path === '/index.html') {
      await aboveFold('.home-actions a[href="#shop"]');
      assert.equal(await page.locator('.home-categories a').count(),8);
    }
    const query = '[data-d="subq"]';
    await aboveFold(query);
    await page.locator(query).first().fill('2112');
    await page.locator('[data-finder] a[href="/directory/sharps-disposal-sydney/ryde"]').first().waitFor();
  } else if (path === '/shop/taping-supports.html') {
    // Test an inbound search link before interacting with the calculator.
    await page.goto(new URL(path + '#sports-tape-calculator',page.url()).href);
    await page.reload({waitUntil:'domcontentloaded'});
    await page.waitForFunction(() => {
      const h = document.querySelector('#dc-root #sports-tape-calculator h2');
      return h && h.getBoundingClientRect().top >= 90 && h.getBoundingClientRect().bottom < 844;
    },null,{timeout:5000});
    await page.locator('#ts-target').fill('65');
    await page.locator('#ts-have').fill('8');
    const output = page.locator('[data-tape-output]');
    assert.equal(await output.first().innerText(), '57 rolls needed');
    assert.match(await output.nth(1).innerText(), /1 carton of 48, 1 box of 8 and 1 single roll/);
    await page.locator('#ts-type').selectOption('kinesiology-tape');
    assert.equal(await page.locator('[data-tape-product]').getAttribute('href'),
      '/shop/taping-supports/kinesiology-tape#buy');
    assert.match(await output.nth(1).innerText(), /9 boxes of 6/);
  } else if (path === '/tools/first-aid-kit-checklist.html' || path === '/for/clinic-fit-out.html') {
    const row = page.locator('#restock .rs-line').first();
    const count = Number(await row.getAttribute('data-size'));
    await row.locator('input').first().fill(String(count + 3));
    await row.locator('input').last().fill('2');
    assert.match(await row.locator('output').innerText(), /2 boxes/);
    await page.locator('[data-rs-clear]').click();
    assert.equal(await row.locator('input').first().inputValue(),'');
  } else if (path === '/tools/stocktake-template.html') {
    const rows = page.locator('#stocktake tbody tr');
    assert.equal(await rows.count(), 10);
    const first = rows.first();
    const fields = first.locator('input');
    await fields.nth(0).fill('2');
    await fields.nth(1).fill('32');
    await fields.nth(2).fill('240');
    assert.equal(await first.locator('output').first().innerText(), '232');
    assert.equal(await first.locator('output').last().innerText(), '-8');
    assert.equal(await first.locator('a').getAttribute('href'), '/shop/wound-care/sterile-gauze-swabs#buy');
    await fields.nth(1).fill('40');
    assert.equal(await first.locator('output').last().innerText(), '0');
  } else if (path === '/shop/wound-care.html') {
    for (const [label, count] of [['Bandages', 3], ['Tapes', 1]]) {
      await page.getByRole('button', {name:label,exact:true}).click();
      const cards = page.locator('#grid [data-tag]:visible');
      assert.equal(await cards.count(), count);
      assert.equal(await page.locator('#grid [href$="/conforming-bandages"]:visible').count(),
        label === 'Bandages' ? 1 : 0);
    }
  } else if (path === '/shop/clinic-disposal/blueys-underpads.html') {
    const variants = page.locator('[data-gp-choice="variants"]');
    const packs = page.locator('[data-gp-choice="packs"]');
    assert.equal(await variants.locator('svg').count(), 2);
    await variants.last().click();
    await packs.last().click();
    await page.locator('[data-gp-jump]').click();
    assert.equal(await page.locator('#product-alert form').getAttribute('data-gp-option'), '60 × 60cm');
    assert.match(await page.locator('#product-alert form').getAttribute('data-gp-pack'), /4/);
  } else if (['/learn/blood-glucose-meter-test-strips.html', '/learn/incontinence-products.html',
              '/learn/paper-towel-dispenser-refills.html'].includes(path)) {
    const product = page.locator('main a[href^="/shop/"][href$="#buy"]').first();
    assert.ok(await product.isVisible());
    assert.ok(await page.locator('main a[href="/contact"]').count());
  } else if (path === '/tools/supply-list.html') {
    const gloves = page.locator('[data-sl-item="Nitrile gloves"]');
    if (!await gloves.isVisible()) {
      await page.locator('#supply-list summary').filter({hasText:'Clinic cleaning'}).click();
    }
    await gloves.check();
    await page.locator('#supply-list summary').filter({hasText:'Sports clubs'}).click();
    await page.locator('[data-sl-item="Compression socks"]').check();
    assert.match(await page.locator('#sl-message').inputValue(), /Nitrile gloves/);
    assert.match(await page.locator('#sl-message').inputValue(), /Compression socks/);
    await page.locator('[data-sl-clear]').click();
    assert.equal(await page.locator('#sl-message').inputValue(), '');
  } else if (path === '/shop/syringes-needles.html') {
    assert.equal(await page.locator('#syringe-packs svg').count(),3);
    await page.locator('a[href="#syringe-packs"]').first().click();
    assert.ok(page.url().endsWith('#syringe-packs'));
  } else if (path === '/shop/taping-supports/rigid-strapping-tape.html') {
    // Only a local mock can receive this form. No real submission or analytics.
    const posts=[];
    await page.route('**/api/subscribe', async route => {
      posts.push(route.request().postDataJSON());
      await route.fulfill({json:{ok:true}});
    });
    await page.evaluate(() => {window.gpTrack = name => (window.testEvents ||= []).push(name)});
    await page.locator('[data-gp-choice="variants"]').last().click();
    await page.locator('[data-gp-choice="packs"]').last().click();
    const form = page.locator('#product-alert form');
    await form.locator('[name=email]').fill('check@example.invalid');
    await form.locator('button').click();
    await page.waitForFunction(() => window.testEvents?.includes('product_interest'));
    assert.equal(posts.length,1);
    assert.equal(posts[0].pack, 'Carton of 48');
    assert.equal(posts[0].option, '50mm');
    assert.equal(await page.evaluate(() => window.testEvents.filter(n=>n==='product_interest').length),1);
  } else if (path === '/shop/wound-care/sterile-gauze-swabs.html') {
    await aboveFold('[data-gp-jump]');
    const sizes = page.locator('[data-gp-choice="variants"]');
    const packs = page.locator('[data-gp-choice="packs"]');
    assert.equal(await sizes.locator('svg').count(), 3);
    assert.equal(await packs.last().locator('svg rect').count(), 10);
    const box = await packs.last().boundingBox();
    assert.ok(box && box.y > 0 && box.y + box.height <= 844);
    await sizes.nth(1).click();
    await packs.last().click();
    await page.locator('[data-gp-jump]').click();
    const form = page.locator('#product-alert form');
    assert.equal(await form.getAttribute('data-gp-option'), '7.5 × 7.5cm');
    assert.equal(await form.getAttribute('data-gp-pack'), 'Carton of 10 boxes');
    assert.ok(page.url().endsWith('#product-alert'));
    await page.locator('#product-alert a[href="#buy"]').click();
    await packs.first().click();
    assert.equal(await form.getAttribute('data-gp-pack'), 'Box of 100');
    assert.equal(await form.getAttribute('data-gp-option'), '7.5 × 7.5cm');
  } else if (path === '/learn/gauze-swabs-explained.html') {
    const items = page.getByRole('textbox', {name: 'Swabs per pack'});
    const packs = page.getByRole('textbox', {name: 'Packs per box'});
    const total = page.getByRole('status', {name: 'Swabs per box'});
    assert.equal(await items.inputValue(), '5');
    assert.equal(await packs.inputValue(), '100');
    await items.fill('3');
    assert.equal(await total.innerText(), '300');
    await packs.fill('0');
    assert.match(await total.innerText(), /whole numbers/);
    await packs.fill('24');
    assert.equal(await total.innerText(), '72');
    assert.equal(await items.inputValue(), '3');
  } else if (path === '/learn/needle-gauge-chart.html') {
    await aboveFold('#gc-search');
    await page.locator('#pair-first').selectOption('25G');
    assert.match(await page.locator('#pair-difference').innerText(), /Both outer diameters/);
    const rows = page.locator('#gc-results tr:visible');
    assert.equal(await rows.count(),25);
    await page.locator('button[data-colour="Orange"]').click();
    assert.deepEqual(await rows.evaluateAll(trs => trs.map(tr=>tr.id)),['gauge-25g','gauge-34g']);
    await page.locator('#gc-search').fill('23G');
    assert.equal(await rows.count(),1);
    await page.locator('#gc-reset').click();
    assert.equal(await rows.count(),25);
  } else if (path === '/shop/syringes-needles/u-100-insulin-syringes.html') {
    await aboveFold('[data-gp-jump]');
    await page.locator('[data-gp-choice="variants"]').last().click();
    await page.locator('[data-gp-choice="packs"]').last().click();
    await page.locator('[data-gp-jump]').click();
    await page.locator('#product-alert form[data-gp-option*="31G"][data-gp-pack*="500"]').waitFor();
    assert.ok(page.url().endsWith('#product-alert'));
  }
}
