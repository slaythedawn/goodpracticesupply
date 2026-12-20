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
