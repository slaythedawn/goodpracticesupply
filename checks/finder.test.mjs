// The Finder must offer real product labels, never an inferred substitute.
// Test rendered choices against the catalogue, including every allowed pack.
import assert from 'node:assert/strict';
import {test} from 'node:test';
import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {runInNewContext} from 'node:vm';

const html = readFileSync('docs/gauge-finder.html','utf8');
const src = html.match(/<script[^>]*data-dc-script[^>]*>([\s\S]+?)<\/script>/)[1];
const products = JSON.parse(execFileSync('python3',['-B','-c', [
  "import sys,json; sys.path.insert(0,'gen')",
  'from catalogue import CATEGORIES, SOURCING',
  "print(json.dumps({p['slug']:dict(v=[k for k,_ in p['variants']], p=[k for k,_ in p['packs']])",
  " for c in CATEGORIES if c['slug']=='syringes-needles' for p in c['products'] if p['slug'] in SOURCING}))"
].join('\n')],{encoding:'utf8'}));

function create() {
  const events = [];
  const finder = runInNewContext(src+'\nnew Component()',{
    DCLogic: class { setState(patch) { this.state = {...this.state,...patch}; } },
    window:{gpTrack:(...args)=>events.push(args)}
  });
  return {state:()=>finder.renderVals(),pick:(step,index)=>finder.renderVals().steps[step].options[index].pick(),events};
}
const token = name => name.toLowerCase().replace(/[^a-z0-9]+/g,'-');
test('every kit links to its exact size and pack, with no extra answers in the link or event',()=>{
  let count = 0;
  const labels = ['u-100-insulin-syringes','pen-needles','hypodermic-needles'];
  assert.equal(create().state().steps[0].options.length,labels.length);
  labels.forEach((slug,i)=>{
    const {v,p} = products[slug];
    v.forEach((size,j)=>p.forEach((pack,k)=>{
      const {pick,state,events}=create();
      assert.equal(state().complete,false);
      pick(0,i);
      assert.deepEqual(Array.from(state().sizes,o=>o.label),v);
      assert.deepEqual(Array.from(state().packs,o=>o.label),p);
      pick(1,j);
      assert.equal(state().complete,false);
      assert.equal(events.length,0);
      pick(2,k);
      const url = '/shop/syringes-needles/'+slug+'#kit-'+token(size)+'--'+token(pack);
      assert.equal(state().selection,url);
      assert.equal(state().complete,true);
      for(const action of ['toggleSwabs','toggleBin','toggleSwabs','toggleBin']) {
        state()[action]();
        assert.equal(state().selection,url);
        assert.equal(state().message.includes('Alcohol swabs'),state().swabs);
        assert.equal(state().message.includes('Bench sharps container'),state().bin);
        count++;
      }
      assert.deepEqual(events,[['gauge_finder_complete']]);
    }));
  });
  assert.equal(count,104);
});
test('changing product clears the old size and pack, reset removes the optional items',()=>{
  const {pick,state,events}=create();
  pick(0,0);pick(1,3);pick(2,2);state().toggleBin();
  pick(0,1);
  assert.equal(state().size,'');assert.equal(state().pack,'');
  assert.equal(state().complete,false);assert.equal(state().selection,'/contact');
  pick(1,0);pick(2,1);
  assert.equal(events.length,1);
  state().reset();
  assert.equal(state().bin,false);assert.equal(state().message.trim(),'Product enquiry');
  assert.equal(state().complete,false);
});
test('fractional inch measures and millimetre measures use their own scales',()=>{
  const {pick,state}=create();
  pick(0,2);
  assert.ok(Math.abs(parseFloat(state().sizes[3].width)-100/3)<0.001);
  pick(0,1);
  assert.deepEqual(Array.from(state().sizes,o=>o.width),['50%','62.5%','100%']);
});
