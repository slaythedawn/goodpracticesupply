import test from 'node:test';
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {runInNewContext} from 'node:vm';

const panel = execFileSync('python3', ['-B', '-c',
  "import sys;sys.path.insert(0,'gen');import stocktake;print(stocktake.block())"
], {encoding:'utf8'});
const markup = [...panel.matchAll(/<tr data-box="(\d+)" data-unit="(\w+)">([\s\S]*?)<\/tr>/g)];

test('separate rows for each proposed size with local, blank count fields', () => {
  assert.equal(markup.length, 10);
  const choices = new Set();
  for (const [, box, unit, row] of markup) {
    const path = row.match(/href="(\/shop\/[^"]+#buy)"/)[1];
    const size = row.match(/<b>([^<]+)<\/b>/)[1];
    choices.add([path, size].join(' '));
    assert.ok(row.includes('Box of ' + box + ' ' + unit));
    assert.equal((row.match(/<input /g) || []).length, 3);
  }
  assert.equal(choices.size, markup.length);
  assert.match(panel, /href="\/tools\/supply-list"/);
  assert.match(panel, /@media print/);
  assert.doesNotMatch(panel, /<input[^>]* (?:name|value)=|fetch\(|localStorage|sessionStorage|sendBeacon/);
});

function fixture() {
  const events = {}, status = {}, downloads = [], revoked = [];
  let printed = 0, approved = false;
  const rows = markup.map(([, box, unit, html]) => {
    const fields = [0,1,2].map(() => ({
      value:'', setAttribute(k, v){this[k] = v}, focus(){this.focused = true}
    }));
    const outputs = [{}, {}];
    const name = html.match(/<a [^>]*>([^<]+)<\/a>/)[1];
    const size = html.match(/<b>([^<]+)<\/b>/)[1];
    return {fields, outputs, name, size, dataset:{box,unit},
      querySelectorAll:selector => selector === 'input' ? fields : outputs,
      querySelector:selector => ({textContent:selector === 'a' ? name : size}),
      enter(...values) {
        fields.forEach((field,i) => field.value = String(values[i] ?? ''));
        events.input({target:{closest:()=>sheet}});
        return outputs.map(o=>o.textContent);
      }};
  });
  const fields = rows.flatMap(row=>row.fields);
  const sheet = {
    querySelectorAll:selector => selector === 'input' ? fields : rows,
    querySelector:selector => selector === '[role=status]' ? status : fields.find(f=>f['aria-invalid']==='true')
  };
  const context = {
    window:{print(){printed++},confirm:()=>approved},
    document:{
      addEventListener(type, fn){events[type] = fn},
      body:{appendChild(){}},
      createElement:()=>({click(){downloads.push(this)}, remove(){}})
    },
    Blob, URL:{createObjectURL:blob=>blob, revokeObjectURL:url=>revoked.push(url)},
    setTimeout:fn=>fn()
  };
  runInNewContext(panel.match(/<script data-stocktake>([\s\S]*?)<\/script>/)[1], context);
  const click = st => events.click({target:{closest:()=>({dataset:{st}, closest:()=>sheet})}});
  return {rows,status,click,downloads,revoked,prints:()=>printed,approve:()=>{approved=true}};
}

test('the three worked examples keep opposite variances and different sizes separate', () => {
  const {rows,status,click,prints,approve} = fixture();
  assert.equal(rows[0].size,'5 × 5cm');
  assert.deepEqual(rows[0].enter(2,32,240),['232','-8']);
  const rigid = rows.find(row => row.size === '38mm');
  assert.deepEqual(rigid.enter(2,3,16),['19','+3']);
  assert.deepEqual(rows.find(row=>row.size==='60 × 60cm').enter(0,45,50),['45','-5']);
  assert.deepEqual(rows.find(row=>row.size==='60 × 90cm').enter(1,5,50),['55','+5']);
  assert.deepEqual(rows.at(-1).enter(2,0,12),['12','0']);
  assert.equal(status.textContent,'5 compared · 4 with a difference');
  click('print');
  assert.equal(prints(),1);
  click('clear');
  assert.equal(rigid.outputs[1].textContent,'+3');
  approve();
  click('clear');
  assert.ok(rows.every(row=>row.fields.every(field=>field.value==='')));
  assert.equal(status.textContent,'No rows counted yet');
});

test('no zero assumption or export of invalid entries', () => {
  const {rows:[row],status,click,downloads} = fixture();
  assert.deepEqual(row.enter(0,0,0),['0','0']);
  assert.deepEqual(row.enter(0,'',1),['','']);
  assert.deepEqual(row.enter('',0,1),['','']);
  assert.deepEqual(row.enter(0,116),['116','']);
  assert.equal(status.textContent,'1 incomplete');
  for (const invalid of ['1e3','-1','1.25','1000000','12,000','=1+1','+1']) {
    assert.match(row.enter(invalid,0,10)[1],/whole numbers/);
    assert.equal(row.outputs[0].textContent,'');
    click('csv');
    assert.ok(row.fields[0].focused);
  }
  assert.equal(downloads.length,0);
  assert.deepEqual(row.enter(999999,999999,999999),['100,999,899','+99,999,900']);
  assert.equal(row.fields[0]['aria-invalid'],'false');
});

test('CSV handles commas, meaningful zeroes, blank fields and unformatted numbers', async () => {
  const {rows,click,downloads,revoked} = fixture();
  click('csv');
  rows[0].enter(12,4,1206);
  rows[3].enter(0,0,0);
  rows[4].enter(1,4);
  rows[6].enter(2,3,16);
  click('csv');
  assert.equal(downloads[1].download,'stocktake.csv');
  assert.deepEqual(revoked,downloads.map(link=>link.href));
  const blank = (await downloads[0].href.text()).trim().split('\r\n');
  assert.equal(blank.length,11);
  assert.ok(blank.slice(1).every(row=>row.endsWith(',,,,,')));
  const csv = (await downloads[1].href.text()).trim().split('\r\n');
  assert.equal(csv[1],'"Sterile gauze swabs","5 × 5cm",swabs,100,12,4,1206,1204,-2');
  assert.equal(csv[4],'"Blueys, underpads","60 × 90cm",pads,50,0,0,0,0,0');
  assert.equal(csv[5],'"Blueys, underpads","60 × 60cm",pads,50,1,4,,54,');
  assert.equal(csv[7],'"Rigid strapping tape","38mm",rolls,8,2,3,16,19,3');
});
