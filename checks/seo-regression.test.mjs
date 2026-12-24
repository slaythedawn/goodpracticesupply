// Offline fixtures for the same checks that run against the generated site.
import test from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, mkdirSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { openRendered, sourceHeadingCount } from './browser.mjs';

test('retry an incomplete render once, fail persistent blanks and broken responses', async () => {
  let visits = 0;
  const page = {
    async goto(url) { visits++; return { ok: () => true, url: () => url }; },
    async waitForFunction() { if (visits === 1) throw Error('not ready'); },
  };
  await openRendered(page, '/index.html');
  assert.equal(visits, 2);
  page.waitForFunction = async () => { throw Error('blank'); };
  await assert.rejects(openRendered(page, '/index.html'), /failed twice: blank/);
  assert.equal(visits, 4);
  page.goto = async () => ({ ok: () => false, status: () => 404 });
  await assert.rejects(openRendered(page, '/missing.html'), /unexpected response 404/);
});

test('count source headings independently of scripts and comments', () => {
  assert.equal(sourceHeadingCount('<!-- <h1> --><script>"<h1>"</script>'), 0);
  assert.equal(sourceHeadingCount('<h1 id="title">Title</h1><H1>Other</H1>'), 2);
});

test('reject unresolved URLs before rendering, but allow deferred component bindings', t => {
  const cwd = mkdtempSync(join(tmpdir(), 'gp-templates-'));
  t.after(() => rmSync(cwd, { recursive: true, force: true }));
  mkdirSync(join(cwd, 'docs'));
  const script = fileURLToPath(new URL('./linkcheck.mjs', import.meta.url));
  function check(markup) {
    writeFileSync(join(cwd, 'docs', 'index.html'), markup);
    return spawnSync(process.execPath, [script], { cwd, encoding: 'utf8' });
  }
  for (const html of ['<a href="{{ l.href }}">Link</a>', "<img src='{{ art }}'>"]) {
    const bad = check(html);
    assert.equal(bad.status, 1);
    assert.match(bad.stdout, /UNRESOLVED.*index\.html/);
  }
  assert.equal(check('<a sc-camel-href="{{ l.href }}"><img sc-camel-src="{{ art }}"></a>').status, 0);
});

test('missing query links and pages linked only to themselves fail the build', t => {
  const cwd = mkdtempSync(join(tmpdir(), 'gp-links-'));
  t.after(() => rmSync(cwd, { recursive: true, force: true }));
  const docs = join(cwd, 'docs');
  mkdirSync(docs);
  const script = fileURLToPath(new URL('./linkcheck.mjs', import.meta.url));
  const check = href => {
    writeFileSync(join(docs, 'index.html'), "<a href='" + href + "'>Visit</a>");
    return spawnSync(process.execPath, [script], { cwd, encoding: 'utf8' });
  };
  writeFileSync(join(docs, 'shop.html'), '<a href="/shop">Self</a>');
  assert.equal(check('/shop?via=nav#anchor').status, 0);
  assert.equal(check('/').status, 1);
  const missing = check('/missing?query=1');
  assert.equal(missing.status, 1);
  assert.match(missing.stdout, /BROKEN \/missing/);
});
