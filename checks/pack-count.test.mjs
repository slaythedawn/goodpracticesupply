import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';

test('gauze guide has a readable static example, cross links and product alert', () => {
  const page = readFileSync('docs/learn/gauze-swabs-explained.html','utf8');
  const product = readFileSync('docs/shop/wound-care/sterile-gauze-swabs.html','utf8');
  for (const term of ['25 cm²', '56.25 cm²', '100 cm²', 'href="#pack-count"', '>500</output>',
    'src="/pack-count.js"', 'href="/shop/wound-care/sterile-gauze-swabs"']) assert.ok(page.includes(term), term);
  assert.doesNotMatch(page, /id="pack-(?:items|box)"[^>]* value=/);
  assert.match(product, /href="\/learn\/gauze-swabs-explained"/);
  assert.match(product, /id="product-alert"/);
});

test('pack counter rejects fractional, oversized and incomplete counts and recovers', () => {
  let handle;
  runInNewContext(readFileSync('docs/pack-count.js','utf8'), {
    document:{addEventListener(type,fn){assert.equal(type,'input');handle=fn;}}
  });
  const output = {};
  const fields = ['5', '100'].map(value => ({value,setAttribute(key,flag){this[key]=flag;}}));
  const panel = {querySelectorAll:()=>fields,querySelector:()=>output};
  const update = () => handle({target:{closest:()=>panel}});
  update();
  assert.equal(output.textContent,'500');
  for(const bad of ['','-1','0','0.1','3e3','10000','1a','+1']){
    fields[0].value=bad;
    update();
    assert.equal(fields[0]['aria-invalid'],'true');
    assert.match(output.textContent,/whole numbers/);
  }
  fields[0].value='10';
  update();
  assert.equal(output.textContent,'1,000');
  assert.equal(fields[0]['aria-invalid'],'false');
});
