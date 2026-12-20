import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import test from 'node:test';
import {runInNewContext} from 'node:vm';

const html = execFileSync('python3', ['-B', '-c',
  "import sys;sys.path.insert(0,'gen');import supplylist;print(supplylist.block())"],
  {encoding:'utf8'});
const script = html.match(/<script data-supply-list>([\s\S]*?)<\/script>/)[1];

test('product choices open existing pack selectors and requests never point to substitutes', () => {
  const rows = [...html.matchAll(/<div class="sl-row" data-kind="(listed|request)">([\s\S]*?)<\/div>/g)];
  assert.equal(rows.length,40);
  assert.equal(rows.filter(([,kind]) => kind === 'request').length,10);
  for (const [,kind,body] of rows) {
    assert.doesNotMatch(body, / (checked|value)(=| |>)/);
    if (kind === 'request') {
      assert.match(body, /Request only/);
      assert.doesNotMatch(body, /href=/);
    } else {
      const path = body.match(/href="(\/shop\/[^"#]+)#buy"/)[1];
      assert.match(readFileSync('docs'+path+'.html','utf8'), /id="buy"/);
    }
  }
  assert.match(html, /href="\/contact"/);
  assert.doesNotMatch(html, /fetch\(|sendBeacon|XMLHttpRequest|localStorage|sessionStorage|<form|href="[^"]*\?/);
});

function panel(writeText) {
  const handlers = {};
  const message = {focus(){this.focused=true;},select(){this.selected=true;}};
  const fields = {'#sl-message':message,'[data-sl-note]':{},'[data-sl-total]':{}};
  const groups = [...html.matchAll(/<details[^>]*>([\s\S]*?)<\/details>/g)].map(([,body]) => {
    const items = [...body.matchAll(/data-sl-item="([^"]+)" data-sl-type="([^"]+)"/g)]
      .map(([,slItem,slType]) => ({dataset:{slItem,slType},checked:false}));
    const count = {};
    return {items,count,querySelector:()=>count,querySelectorAll:()=>items.filter(box=>box.checked)};
  });
  const all = groups.flatMap(group=>group.items);
  const root = {querySelector:key=>fields[key],querySelectorAll:key=>key==='details'?groups:
    key==='[data-sl-item]'?all:all.filter(box=>box.checked)};
  const context = {navigator:{clipboard:{writeText}},window:{},document:{
    addEventListener(type,fn){handlers[type]=fn;}
  }};
  runInNewContext(script,context);
  const select = (name,state=true) => {
    const item = all.find(box=>box.dataset.slItem===name);
    item.checked=state;
    handlers.change({target:{closest:()=>({closest:()=>root})}});
  };
  const click = action => handlers.click({target:{closest:()=>({
    closest:()=>root,hasAttribute:key=>key==='data-sl-'+action
  })}});
  return {groups,message,select,click,notice:fields['[data-sl-note]'],total:fields['[data-sl-total]']};
}

test('draft separates catalogue items from requests and copies only on a deliberate click',async()=>{
  const copied=[];
  const ui=panel(t=>copied.push(t));
  await ui.click('copy');
  assert.match(ui.notice.textContent,/Select at least/);
  ui.select('Knee support');
  ui.select('Clinical surface wipes');
  assert.equal(ui.groups[0].count.textContent,'1 added');
  assert.equal(ui.total.textContent,'2 items selected');
  assert.match(ui.message.value,/proposed packs[\s\S]*Clinical surface wipes[\s\S]*consider[\s\S]*Knee support/);
  assert.equal(copied.length,0);
  await ui.click('copy');
  assert.deepEqual(copied,[ui.message.value]);
  ui.select('Knee support',false);
  assert.doesNotMatch(ui.message.value,/consider|Knee support/);
  assert.equal(ui.total.textContent,'1 item selected');
  assert.equal(ui.notice.textContent,'');
  await ui.click('clear');
  assert.equal(ui.message.value,'');
  assert.equal(ui.total.textContent,'No items selected');
});

test('manual selection is available if clipboard access is absent or denied',async()=>{
  for (const copy of [undefined,async()=>{throw new Error('permission denied');}]) {
    const ui=panel(copy);
    ui.select('Instant ice packs');
    await ui.click('copy');
    assert.ok(ui.message.focused && ui.message.selected);
    assert.match(ui.notice.textContent,/selected/);
    assert.doesNotMatch(ui.message.value,/proposed packs/);
  }
});
