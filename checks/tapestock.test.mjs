import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import test from 'node:test';
import {runInNewContext} from 'node:vm';

const page = readFileSync('docs/shop/taping-supports.html','utf8');
const options = [...page.matchAll(/<option value="([^"]+)" data-box="(\d+)" data-carton="(\d+)">([^<]+)<\/option>/g)]
  .map(([,value,box,carton,textContent]) => ({value,dataset:{box,carton},textContent}));

test('sports tape calculator uses the three product pages and proposed packs', () => {
  assert.match(page,/id="sports-tape-calculator"/);
  assert.doesNotMatch(page,/id="ts-(?:target|have)"[^>]* value=/);
  assert.deepEqual(options.map(o => [o.value,o.dataset.box,o.dataset.carton]),[
    ['rigid-strapping-tape','8','48'],['elastic-adhesive-bandage','6','36'],['kinesiology-tape','6','0']
  ]);
  for (const option of options) {
    const url='/shop/taping-supports/'+option.value;
    assert.ok(page.includes('href="'+url+'#buy"'));
    assert.match(readFileSync('docs'+url+'.html','utf8'), /id="buy"/);
  }
});

function panel() {
  const events = {};
  const script = page.match(/<script data-tape-stock>([\s\S]*?)<\/script>/)[1];
  runInNewContext(script,{document:{addEventListener(k,fn) {events[k]=fn;}}});
  const field = () => ({value:'',setAttribute(k,v){this[k]=v;},focus(){this.focused=true;}});
  const want=field(), have=field(), select={options,selectedIndex:0}, link={}, results=[{},{},{}];
  const nodes={'#ts-target':want,'#ts-have':have,select,'[data-tape-product]':link};
  const section={querySelector:k=>nodes[k],querySelectorAll:()=>results};
  function update(action) {
    const type=action?'click':'input';
    events[type]({type,target:{closest:k=>k==='#sports-tape-calculator'?section:{dataset:{tapeAction:action}}}});
    return results.map(o=>o.textContent);
  }
  return {want,have,select,link,update};
}

test('changing tape updates the pack mix, surplus and matching product', () => {
  const {want,have,select,link,update}=panel();
  assert.deepEqual(update('example'),['57 rolls needed','1 carton of 48, 1 box of 8 and 1 single roll.',
    '8 boxes of 8 give 64 rolls, with 7 spare. 2 cartons of 48 give 96 rolls, with 39 spare.']);
  for (const [i,{value}] of options.entries()){
    select.selectedIndex=i;
    const result=update();
    assert.equal(link.href,'/shop/taping-supports/'+value+'#buy');
    if(i===1)assert.equal(result[1],'1 carton of 36, 3 boxes of 6 and 3 single rolls.');
    if(i===2){
      assert.equal(result[1],'9 boxes of 6 and 3 single rolls.');
      assert.equal(result[2],'10 boxes of 6 give 60 rolls, with 3 spare.');
    }
  }
  want.value='14'; assert.equal(update()[1],'1 box of 6.');
  want.value='9'; assert.equal(update()[0],'1 roll needed');
  want.value='8'; assert.equal(update()[0],'Target covered');
  have.value='25'; assert.equal(update()[0],'Target covered');
});

test('invalid or incomplete counts clear the calculation, and the example restores it', () => {
  const {want,have,update}=panel();
  update('example');
  for(const x of ['-2','1.5','1e3','+4','100000','xyz']){
    want.value=x;
    assert.equal(update()[0],'Check your counts');
    assert.equal(want['aria-invalid'],'true');
  }
  want.value='99999';have.value='0';
  assert.equal(update()[0],'99,999 rolls needed');
  assert.equal(want['aria-invalid'],'false');
  have.value=''; assert.equal(update()[0],'Rolls needed');
  update('clear');
  assert.equal(want.value,''); assert.equal(have.value,''); assert.equal(want.focused,true);
  assert.equal(update('example')[0],'57 rolls needed');
});
