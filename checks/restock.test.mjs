import test from 'node:test';
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';

const [kit, clinic] = JSON.parse(execFileSync('python3', ['-B', '-c',
  "import json,sys;sys.path.insert(0,'gen');import restock;print(json.dumps([restock.block(m) for m in ('kit','clinic')]))"
], {encoding:'utf8'}));

test('the two printable stocktakes have blank count fields and real product paths', () => {
  for (const [panel, expected] of [[kit,7],[clinic,8]]) {
    const paths = Array.from(panel.matchAll(/href="(\/shop\/[^"]+)"/g), m => m[1]);
    assert.equal(new Set(paths).size, expected);
    for (const path of paths) {
      assert.match(readFileSync('docs' + path + '.html', 'utf8'), /id="product-alert"/);
    }
    assert.match(panel, /@media print/);
    assert.equal((panel.match(/<input /g) || []).length, expected * 2);
    assert.doesNotMatch(panel, /<input[^>]* (?:name|value)=|fetch\(|localStorage|sessionStorage/);
  }
  assert.match(kit, /Box of 100 plasters/);
  assert.match(kit, /Pack of 12 rolls/);
  assert.match(clinic, /Box of 200 swabs/);
  assert.match(clinic, /Bag of 500 balls/);
});

function fixture() {
  const actions = {}, status = {};
  let printed = 0;
  const script = kit.match(/<script>([\s\S]*?)<\/script>/)[1];
  const context = {window:{print(){printed++}}, document:{addEventListener(type,fn){actions[type]=fn}}};
  runInNewContext(script, context);
  function row(kind, size) {
    const fields = [0,1].map(() => ({value:'', setAttribute(k,v){this[k]=v}}));
    const output = {};
    return {fields, output, dataset:{kind,size}, querySelectorAll:()=>fields,
      querySelector:()=>output, set(target, have){
        fields[0].value = target; fields[1].value = have;
        actions.input({target:{closest:()=>panel}});
        return output.textContent;
      }};
  }
  const rows = [row('box',100),row('pack',12),row('bag',500)];
  const panel = {querySelector:()=>status,querySelectorAll:selector=>
    selector === 'input' ? rows.flatMap(r=>r.fields) : rows};
  const click = attribute => actions.click({target:{closest:()=>({
    hasAttribute:a=>a===attribute, closest:()=>panel
  })}});
  return {rows,status,click,prints:()=>printed};
}

test('targets, surplus stock, whole packs, printing and reset stay independent', () => {
  const {rows:[box,pack,bag], status, click, prints} = fixture();
  assert.equal(box.set('100','0'),'100 short · 1 box · 0 spare');
  assert.equal(pack.set('25','12'),'13 short · 2 packs · 11 spare');
  assert.equal(bag.set('1100','50'),'1,050 short · 3 bags · 450 spare');
  assert.equal(box.set('201','100'),'101 short · 2 boxes · 99 spare');
  assert.equal(pack.set('4','4'),'Target met');
  assert.equal(bag.set('0','30'),'30 above target');
  assert.equal(status.textContent,'3 counted · 1 to refill');
  click('data-rs-print');
  assert.equal(prints(),1);
  assert.equal(box.fields[0].value,'201');
  click('data-rs-clear');
  assert.equal(status.textContent,'No items counted yet');
  for (const row of [box,pack,bag]) {
    assert.equal(row.output.textContent,'');
    assert.ok(row.fields.every(field=>field.value===''));
  }
});

test('no assumed quantities or misleading totals on partial or invalid counts', () => {
  const {rows:[box],status} = fixture();
  assert.equal(box.set('',''),'');
  assert.match(box.set('0',''),/on hand/);
  assert.match(box.set('','0'),/target/);
  assert.equal(status.textContent,'1 incomplete');
  for (const bad of ['-1','1.5','2e3','1000000','0x07','+1']) {
    assert.match(box.set('100',bad),/whole numbers/);
    assert.equal(box.fields[1]['aria-invalid'],'true');
    assert.equal(status.textContent,'1 to check');
  }
  assert.equal(box.set('999999','0'),'999,999 short · 10,000 boxes · 1 spare');
  assert.equal(box.fields[1]['aria-invalid'],'false');
});
