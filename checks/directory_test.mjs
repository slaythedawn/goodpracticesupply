// node --test checks/directory_test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';
import { setImmediate as settle } from 'node:timers/promises';

const script = readFileSync(new URL('../docs/directory.js', import.meta.url), 'utf8');
const ryde = '/directory/sharps-disposal-sydney/ryde';
const index = {
  c: [['Ryde', 'NSW', ryde]],
  p: {2112: [[0, 100]], 9999: [['Outside coverage', 100]]},
  s: [['Ryde', 'NSW', '2112', [[0, 100]]]]
};

function page({offline = false, kind = 'subq'} = {}) {
  const listeners = {}, calls = [], requests = [];
  const doc = {
    documentElement: {setAttribute() {}},
    addEventListener(type, fn) { (listeners[type] ??= []).push(fn); }
  };
  const window = {
    addEventListener() {},
    gpTrack(event, data) { calls.push([event, {...data}]); },
    print() { calls.push('print'); }
  };
  async function fetch(path) {
    requests.push(path);
    const ok = !offline;
    offline = false;
    return { ok, json: async () => kind === 'subq' ? index : [
      { t: 'clinic medical service', n: 'Clinic', l: 'Medical service', p: '/directory/clinic' }
    ] };
  }
  runInNewContext(script, {document: doc, window, fetch});
  const results = {
    innerHTML: '',
    querySelector() { return this.innerHTML.includes('<a data-d="hit"'); }
  };
  const hint = {getAttribute: () => 'Idle'};
  const finder = {
    querySelector(sel) { return sel.includes('results') ? results : hint; }
  };
  const input = {
    getAttribute(key) { return key === 'data-d' ? kind : ''; },
    closest() { return finder; }
  };
  async function search(value) {
    input.value = value;
    listeners.input.forEach(fn => fn({target: input}));
    await settle();
  }
  function click(kind, href, container = '') {
    const target = {
      closest(selector) {
        if (selector.includes('a[href]')) return target;
        return container && selector.includes(container) ? finder : null;
      },
      getAttribute(key) { return key === 'data-d' ? kind : href; }
    };
    listeners.click.forEach(fn => fn({target}));
  }
  return {calls, requests, results, hint, search, click};
}

test('only a covered result counts, once per page, without location data', async () => {
  const {calls, requests, results, search} = page();
  await search('211');
  assert.equal(requests.length, 0);
  await search('9999');
  assert.match(results.innerHTML, /data-off/);
  await search('Not a suburb');
  assert.deepEqual(calls, []);
  await search('2112');
  assert.ok(results.innerHTML.includes(ryde));
  await search('Ryde');
  assert.deepEqual(calls, [['council_lookup', {by: 'postcode'}]]);
  assert.deepEqual(requests, ['/suburb-index.json']);
});

test('a failed fetch offers a retry and never sends the suburb', async () => {
  const {calls, requests, hint, search} = page({offline: true});
  await search('Ry');
  assert.match(hint.textContent, /Try again/);
  assert.deepEqual(calls, []);
  await search('Ryde');
  assert.deepEqual(requests, ['/suburb-index.json', '/suburb-index.json']);
  assert.deepEqual(calls, [['council_lookup', {by: 'suburb'}]]);
});

test('only directory actions are measured, with no URLs or phone numbers', () => {
  const {calls, click} = page();
  click('', 'https://example.com'); // unrelated navigation
  click('act', 'tel:0299528222', '[data-d="acts"]');
  click('act', 'https://www.ryde.nsw.gov.au/', '[data-d="acts"]');
  click('site-map', 'https://www.google.com/maps/search/?query=Ryde');
  click('hit', ryde, '[data-finder]');
  click('hit', '/directory/other');
  click('act-q', '/contact');
  click('print');
  const expected = ['call', 'source', 'map', 'council_result', 'list_result', 'correction', 'print'];
  assert.deepEqual(calls, [...expected.map(action => ['directory_action', {action}]), 'print']);
});

test('the separate services search retries without recording search terms', async () => {
  const {calls, requests, hint, results, search} = page({offline: true, kind: 'allq'});
  await search('clin');
  assert.match(hint.textContent, /Try again/);
  await search('clinic');
  assert.ok(results.innerHTML.includes('/directory/clinic'));
  assert.deepEqual(requests, ['/directory-index.json', '/directory-index.json']);
  assert.deepEqual(calls, []);
});
