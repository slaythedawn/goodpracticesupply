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
    DCLogic: class { setState(patch) {
      this.state = {...this.state,...(typeof patch==='function' ? patch(this.state) : patch)};
    } },
    window:{gpTrack:(...args)=>events.push(args)}
  });
  return {state:()=>finder.renderVals(),pick:(step,index)=>finder.renderVals().steps[step].options[index].pick(),events};
}
const token = name => name.toLowerCase().replace(/[^a-z0-9]+/g,'-');
const choices = [
  ['u-100-insulin-syringes','fixed'],
  ['pen-needles','pen'],
  ['hypodermic-needles','separate'],
  ['luer-lock-syringes','barrel','lock'],
  ['luer-slip-syringes','barrel','slip']
];
test('every kit links to its exact size and pack, with no extra answers in the link or event',()=>{
  let count = 0;
  const destinations = new Set();
  assert.equal(create().state().steps[0].options.length,choices.length);
  choices.forEach(([slug,device,connector],i)=>{
    const {v,p} = products[slug];
    v.forEach((size,j)=>p.forEach((pack,k)=>{
      const {pick,state,events}=create();
      assert.equal(state().complete,false);
      pick(0,i);
      assert.equal(state().device,device);
      if (connector) assert.equal(state().connector,connector);
      assert.deepEqual(Array.from(state().sizes,o=>o.label),v);
      assert.deepEqual(Array.from(state().packs,o=>o.label),p);
      pick(1,j);
      if (connector) assert.equal(state().capacity,size);
      assert.equal(state().complete,false);
      assert.equal(events.length,0);
      pick(2,k);
      const url = '/shop/syringes-needles/'+slug+'#kit-'+token(size)+'--'+token(pack);
      assert.equal(state().selection,url);
      destinations.add(state().selection);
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
  assert.equal(destinations.size,44);
  assert.equal(count,176);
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

function svg(src) {
  assert.ok(src.startsWith('data:image/svg+xml;charset=utf-8,'));
  return decodeURIComponent(src.split(',')[1]);
}
test('the selected profile and the illustrated pack match every option and clear on reset',()=>{
  const distinct = new Set();
  for (let i=0;i<choices.length;i++) {
    const {pick,state}=create();
    pick(0,i);
    for (const [j,size] of state().sizes.entries()) {
      pick(1,j);
      assert.equal(state().sizeArt,size.art);
      assert.ok(svg(size.art).includes('>'+size.label.split(' ')[0]+'</text>'));
      for (const [k,pack] of state().packs.entries()) {
        pick(2,k);
        const kit=state();
        assert.equal(kit.packArt,pack.art);
        const count=Number(pack.label.split(' ').pop());
        const art=svg(kit.packArt);
        assert.ok(art.includes('>'+count+'</text>'));
        assert.equal((art.match(/width="9" height="6" rx="1.5" fill="#111"/g)||[]).length,count/100);
        assert.equal(art.includes('M42 25l23-15h14L56 25v13H42z'),pack.label.startsWith('Carton'));
        distinct.add(kit.sizeArt+kit.packArt);
      }
    }
    pick(0,(i+1)%choices.length);
    assert.equal(state().sizeArt,'');
    assert.equal(state().packArt,'');
    pick(1,0);pick(2,0);state().reset();
    assert.equal(state().sizeArt,'');assert.equal(state().packArt,'');
  }
  assert.equal(distinct.size,44);
});
test('matching capacities never carry across different fittings',()=>{
  const {pick,state}=create();
  pick(0,3);pick(1,1);pick(2,0);
  assert.equal(state().selection,'/shop/syringes-needles/luer-lock-syringes#kit-3ml--box-of-100');
  pick(0,4);
  assert.equal(state().connector,'slip');
  assert.equal(state().size,'');assert.equal(state().pack,'');
  assert.equal(state().complete,false);assert.equal(state().selection,'/contact');
  pick(1,1);pick(2,0);
  assert.equal(state().selection,'/shop/syringes-needles/luer-slip-syringes#kit-3ml--box-of-100');
});
function answers(kit) {
  return [kit.device,kit.connector,kit.capacity,kit.size,kit.pack,kit.swabs,kit.bin,
    kit.complete,kit.selection,kit.message];
}
test('rotating, separating and replaying the illustration leave the kit unchanged',()=>{
  for (let i=0;i<choices.length;i++) {
    const {pick,state,events}=create();
    pick(0,i);pick(1,0);pick(2,1);
    const before=state();
    assert.equal(typeof before.exploded,'boolean');
    state().toggleParts();
    assert.equal(state().exploded,!before.exploded);
    state().toggleParts();
    assert.equal(state().exploded,before.exploded);
    state().turn();
    assert.notEqual(state().angle,before.angle);
    const previous=state().replay;
    state().restartView();
    assert.equal(state().replay,previous+1);
    assert.deepEqual(answers(state()),answers(before));
    assert.deepEqual(events,[['gauge_finder_complete']]);
  }
});
test('layer explanations never choose a product or pass answers into an event',()=>{
  for (const progress of [0,1,2,3]) {
    const {pick,state,events}=create();
    if (progress>0) pick(0,1);
    if (progress>1) pick(1,0);
    if (progress>2) { pick(2,0);state().toggleSwabs(); }
    const before=answers(state());
    const unchanged=()=>{
      assert.deepEqual(answers(state()),before);
      assert.deepEqual(events,progress===3 ? [['gauge_finder_complete']] : []);
    };
    state().ask();
    assert.equal(state().guidance,true);
    assert.equal(state().muscle,false);assert.equal(state().fat,false);
    unchanged();
    state().showMuscle();
    assert.equal(state().muscle,true);assert.equal(state().fat,false);
    unchanged();
    state().showFat();
    assert.equal(state().muscle,false);assert.equal(state().fat,true);
    unchanged();
    state().back();
    assert.equal(state().guidance,false);
    unchanged();
  }
});
test('needle dimensions change independently for same-length and same-gauge pairs',()=>{
  const {pick,state}=create();
  const profiles = i=>{
    pick(0,i);
    return state().sizes.map(o=>{
      const [,top,end,,bottom]=svg(o.art).match(/M134 ([\d.]+)H(\d+)L(\d+) ([\d.]+)H134Z/);
      return {length:Number(end)-134,thickness:Number(bottom)-Number(top)};
    });
  };
  const f=profiles(0),p=profiles(1),s=profiles(2);
  assert.equal(f[0].length,f[1].length);assert.ok(f[0].thickness>f[1].thickness);
  assert.equal(p[1].thickness,p[2].thickness);assert.ok(p[1].length<p[2].length);
  assert.equal(s[0].thickness,s[1].thickness);assert.equal(s[0].length,s[2].length);
  assert.ok(s[0].thickness>s[2].thickness);assert.equal(s[3].length*3,s[1].length);
});

test('a single number narrows choices but never selects a size or triggers a completion',()=>{
  for (const [mark,expected] of [['31G',2],['13mm',1],['1in',1],['3mL',2],['10mL',1]]) {
    const {state,events}=create();
    state().findNumber();
    assert.equal(state().lookup,true);
    state().groups.flatMap(g=>Array.from(g.items)).find(i=>i.label===mark).pick();
    const found=state();
    assert.equal(found.matches.length,expected);
    found.matches[0].pick();
    assert.ok(state().choosingSize);
    assert.ok(state().visible.length>0);
    assert.ok(state().visible.every(o=>o.label.split(' × ').includes(mark)));
    assert.equal(state().size,'');
    assert.equal(state().selection,'/contact');
    assert.equal(events.length,0);
    state().ask();state().showSubstance();
    assert.equal(state().matches.length,0);
    assert.equal(state().selection,'/contact');
    assert.equal(events.length,0);
  }
});

test('a separate syringe needs its own explicit capacity and pack and clears on a fitting change',()=>{
  const {state,pick,events}=create();
  pick(0,2);pick(1,1);
  state().fittings[0].pick();
  state().capacities[1].pick();
  assert.ok(state().paired);
  assert.equal(state().hasPairLink,false);
  state().secondPacks[1].pick();
  assert.equal(state().secondLink,'/shop/syringes-needles/luer-lock-syringes#kit-3ml--box-of-200');
  pick(2,1);
  assert.ok(state().message.includes('Luer lock syringe · 3mL · Box of 200'));
  const main=state().selection;
  state().fittings[1].pick();
  assert.equal(state().paired,false);
  assert.equal(state().hasPairLink,false);
  assert.equal(state().selection,main);
  assert.equal(state().capacity,'');
  state().capacities[3].pick();
  state().secondPacks[2].pick();
  assert.equal(state().secondLink,'/shop/syringes-needles/luer-slip-syringes#kit-10ml--carton-of-1000');
  pick(0,1);
  assert.equal(state().hasPairLink,false);
  assert.equal(state().connector,'');
  assert.equal(state().capacity,'');
  assert.deepEqual(events,[['gauge_finder_complete']]);
});

test('a body area, tissue layer or liquid never populates, filters or shares product choices',()=>{
  const {state,events,pick}=create();
  const initial=answers(state());
  for(const method of ['showSkin','showMuscle','showFat','showArea','showFill','showSubstance']){
    state()[method]();assert.equal(state().guidance,true);
    if(method==='showArea')for(const a of state().areaOptions){
      a.pick();assert.ok(state().areaTitle);assert.deepEqual(answers(state()),initial);
    }
    assert.deepEqual(answers(state()),initial);
    state().back();assert.equal(state().region,'');
  }
  for (let family=0;family<3;family++){
    pick(0,family);
    const sizes=state().visible.map(s=>s.label).join(',');
    for (const liquid of state().liquids){
      liquid.pick();
      assert.equal(state().visible.map(s=>s.label).join(','),sizes);
      assert.ok(state().visible.every(s=>s.detail));
      assert.equal(state().size,'');assert.equal(state().selection,'/contact');
      assert.equal(state().message.trim(),'Product enquiry');
    }
  }
  assert.equal(events.length,0);
});

test('spin, zoom, edit and reset keep the completed model and exact alert in sync',()=>{
  const {state,events,pick}=create();
  pick(0,2);pick(1,0);pick(2,1);
  const url=state().selection;
  state().toggleSpin();assert.equal(state().spin,true);
  state().zoomIn();assert.ok(state().zoom>1);assert.equal(state().selection,url);
  state().restartView();assert.equal(state().spin,false);assert.equal(state().zoom,1);
  state().steps[1].edit();assert.equal(state().showReady,false);
  pick(1,2);assert.equal(state().showReady,true);
  assert.equal(state().selection,'/shop/syringes-needles/hypodermic-needles#kit-25g-1in--box-of-500');
  assert.deepEqual(events,[['gauge_finder_complete']]);
  state().reset();assert.equal(state().complete,false);
});

test('volume bands compare barrel capacity without inferring a needle, pack or unit conversion',()=>{
  const {state,pick,events}=create();
  pick(0,0);
  const both=['0.5 mL','1 mL'];
  const capacities=()=>Array.from(state().fixedChoices,o=>o.label);
  assert.equal(state().choosingVolume,true);
  assert.deepEqual(capacities(),both);
  for(const [index,expected] of [both,['1 mL'],[],[]].entries()){
    const band=state().volumeBands[index];
    band.pick();
    const view=state();
    assert.equal(view.volumeBands[index].on,true);
    assert.deepEqual(capacities(),expected);
    assert.equal(view.capacity,'');
    assert.equal(view.size,'');assert.equal(view.pack,'');
    assert.equal(view.complete,false);assert.equal(view.selection,'/contact');
    assert.equal(view.message.includes(band.label),false);
    assert.doesNotMatch(view.message,/\d+\s*units?\b/i);
    assert.deepEqual(events,[]);
  }
});

test('a requested fixed barrel stays in the enquiry and never becomes a registration variant',()=>{
  for(const [index,label] of [[0,'0.5 mL'],[0,'1 mL'],[1,'1 mL']]){
    const {state,pick,events}=create();
    pick(0,0);
    const band=state().volumeBands[index];
    band.pick();
    state().fixedChoices.find(o=>o.label===label).pick();
    assert.equal(state().choosingSize,true);
    assert.equal(state().capacity,label.replace(' ',''));
    assert.equal(state().size,'');assert.equal(state().pack,'');
    assert.deepEqual(Array.from(state().visible,o=>o.label),products['u-100-insulin-syringes'].v);
    pick(1,3);
    assert.equal(state().complete,false);assert.deepEqual(events,[]);
    pick(2,2);
    assert.equal(state().selection,'/shop/syringes-needles/u-100-insulin-syringes#kit-31g-6mm--carton-of-500');
    assert.ok(state().message.includes(label));
    assert.equal(state().message.includes(band.label),false);
    assert.doesNotMatch(state().message,/\d+\s*units?\b/i);
    assert.deepEqual(events,[['gauge_finder_complete']]);
    pick(0,1);
    assert.equal(state().capacity,'');
    assert.equal(state().message.includes(label),false);
    pick(0,0);
    assert.equal(state().capacity,'');
    assert.equal(state().volumeBands.some(o=>o.on),false);
  }
});

test('a fixed capacity lookup identifies a barrel only and reset discards the preference',()=>{
  for(const [mark,count] of [['0.5mL',1],['1mL',3]]){
    const {state,events}=create();
    state().findNumber();
    state().groups.flatMap(g=>g.items).find(o=>o.label===mark).pick();
    assert.equal(state().matches.length,count);
    assert.equal(state().matches[0].label,'U-100 fixed needle syringe');
    state().matches[0].pick();
    const view=state();
    assert.equal(view.device,'fixed');assert.equal(view.capacity,mark);
    assert.equal(view.choosingSize,true);
    assert.equal(view.size,'');assert.equal(view.pack,'');
    assert.deepEqual(Array.from(view.visible,o=>o.label),products['u-100-insulin-syringes'].v);
    assert.equal(view.selection,'/contact');assert.equal(view.complete,false);
    state().reset();
    assert.equal(state().capacity,'');assert.equal(state().matches.length,0);
    assert.equal(state().message.trim(),'Product enquiry');
    assert.deepEqual(events,[]);
  }
});

test('the illustrative pen and tip views never change the selected product',()=>{
  for(const [j,label] of products['pen-needles'].v.entries()){
    const {pick,state,events}=create();
    pick(0,1);
    assert.ok(state().penModel && state().fullPen && !state().tipOnly);
    assert.match(state().modelAlt,/pen is not included/);
    pick(1,j);pick(2,0);
    const {selection,message}=state();
    assert.equal(state().modelSize,label);
    state().toggleParts();
    state().showTip();
    assert.ok(state().tipOnly && !state().fullPen && !state().exploded);
    assert.equal(state().selection,selection);
    assert.equal(state().message,message);
    assert.equal(state().modelSize,label);
    state().showPen();
    assert.ok(state().fullPen && !state().tipOnly);
    assert.equal(state().selection,selection);
    assert.equal(events.length,1);
    state().showTip();
    pick(0,2);
    assert.ok(!state().penModel && !state().tipOnly);
    pick(0,1);
    assert.ok(state().fullPen && !state().tipOnly);
    state().reset();
    assert.ok(!state().penModel && !state().tipOnly);
  }
});

test('routes change only the tissue comparison at every stage of a pen kit',()=>{
  const {state,pick,events}=create();
  const stable=()=>{
    const v=state();
    return [v.choosingItem,v.choosingSize,v.choosingPack,v.showingKit,v.showReady,v.selection,v.message,
      v.device,v.tipOnly,v.angle,v.spin,v.zoom,v.exploded,v.replay,v.liquidNote,v.filterNote,v.modelAlt];
  };
  for (const stage of [0,1,2,3]){
    if(stage===1){pick(0,1);state().showTip();state().liquids[0].pick();state().filters[0].pick();}
    if(stage===2)pick(1,0);
    if(stage===3){pick(2,1);state().toggleSwabs();}
    state().turn();state().zoomIn();state().toggleParts();state().toggleSpin();
    const before=stable();
    assert.ok(state().choosingItem && state().showingKit);
    assert.equal(state().choosingSize,stage>=1);
    assert.equal(state().choosingPack,stage>=2);
    for(const [fn,term,layer] of [['showFat','Subcutaneous','fat'],['showMuscle','Intramuscular','muscle'],['showSkin','Intradermal','dermis']]){
      state()[fn]();
      assert.equal(state().layerTitle,term);
      assert.ok(state().explanation.toLowerCase().includes(layer));
      assert.deepEqual(stable(),before);
    }
    state().showSkin();
    assert.equal(state().guidance,false);
    assert.deepEqual(stable(),before);
    for (const fn of ['showArea','ask','showFill','showSubstance','findNumber']){
      state()[fn]();
      assert.deepEqual(stable(),before);
      if(fn==='findNumber')state().findNumber();else state().back();
      assert.deepEqual(stable(),before);
    }
    assert.equal(events.length,stage===3?1:0);
  }
});
test('a size or pack update leaves the camera where the shopper put it',()=>{
  const {state,pick}=create();
  pick(0,1);state().turn();state().zoomIn();state().toggleParts();
  const view=()=>[state().angle,state().zoom,state().exploded,state().replay];
  const initial=view();
  for(const [step,index] of [[1,1],[1,2],[2,0],[2,1]]){
    pick(step,index);assert.deepEqual(view(),initial);
  }
  assert.equal(state().selection,'/shop/syringes-needles/pen-needles#kit-31g-8mm--box-of-200');
});
test('route help and label comparison cannot lose the chosen barrel or resurrect a stale pack',()=>{
  const {state,pick}=create();
  pick(0,0);state().fixedChoices[0].pick();pick(1,1);pick(2,1);
  const path=state().selection;
  state().showMuscle();state().findNumber();state().back();state().findNumber();
  assert.equal(state().selection,path);assert.equal(state().capacity,'0.5mL');
  assert.ok(state().choosingVolume && state().choosingSize && state().choosingPack);
  state().volumeBands[1].pick();
  assert.equal(state().capacity,'');assert.equal(state().choosingSize,false);
  assert.equal(state().selection,'/contact');assert.equal(state().choosingPack,false);
  state().fixedChoices[0].pick();
  assert.equal(state().capacity,'1mL');assert.equal(state().size,'');assert.equal(state().pack,'');
});

test('each formulation has its own question and leaves the product, enquiry and event independent',()=>{
  const direct=create();
  direct.state().startProduct();
  direct.pick(0,1);direct.pick(1,1);direct.pick(2,0);
  const questions=new Set(), notes=new Set();
  for (const index of [0,1,2]) {
    const {state,pick,events}=create();
    const before=answers(state());
    assert.equal(state().page,'start');
    state().showSubstance();
    assert.equal(state().page,'liquid');
    state().liquids[index].pick();
    const check=state();
    assert.equal(check.page,'confirmLiquid');
    assert.ok(check.liquidQuestion.trim() && check.liquidNote.trim());
    questions.add(check.liquidQuestion);
    notes.add(check.liquidNote);
    assert.deepEqual(answers(check),before);
    assert.deepEqual(events,[]);
    check.previous();
    assert.equal(state().page,'liquid');
    state().liquids[index].pick();
    assert.equal(state().page,'confirmLiquid');
    state().startProduct();
    assert.equal(state().page,'product');
    assert.deepEqual(answers(state()),before);
    pick(0,1);
    assert.equal(state().page,'size');
    assert.deepEqual(Array.from(state().visible,o=>o.label),products['pen-needles'].v);
    pick(1,1);
    assert.equal(state().page,'pack');
    assert.deepEqual(events,[]);
    pick(2,0);
    assert.equal(state().page,'review');
    assert.equal(state().selection,'/shop/syringes-needles/pen-needles#kit-31g-5mm--box-of-100');
    assert.deepEqual(answers(state()),answers(direct.state()));
    assert.deepEqual(events,[['gauge_finder_complete']]);
    state().reset();
    assert.equal(state().page,'start');
    assert.deepEqual(answers(state()),before);
    assert.ok(state().liquids.every(o=>!o.on));
  }
  assert.equal(questions.size,3);
  assert.equal(notes.size,3);
});

test('Back and selecting the same answer preserve the current model and allow progress',()=>{
  const {state,pick,events}=create();
  state().startProduct();
  pick(0,1);
  state().showTip();state().zoomIn();state().turn();
  const model=()=>[state().device,state().tipOnly,state().zoom,state().angle,state().replay];
  const before=model();
  state().previous();
  assert.equal(state().page,'product');
  assert.deepEqual(model(),before);
  pick(0,1);
  assert.equal(state().page,'size');
  assert.deepEqual(model(),before);
  pick(1,2);
  assert.equal(state().page,'pack');
  state().previous();
  assert.equal(state().page,'size');
  assert.equal(state().modelSize,'31G × 8mm');
  pick(1,2);
  assert.equal(state().page,'pack');
  pick(2,1);
  assert.equal(state().page,'review');
  const kit=answers(state());
  state().previous();
  assert.equal(state().page,'pack');
  assert.deepEqual(answers(state()),kit);
  pick(2,1);
  assert.equal(state().page,'review');
  assert.deepEqual(answers(state()),kit);
  assert.deepEqual(events,[['gauge_finder_complete']]);
});

test('the fixed barrel and separate syringe fitting each have a dedicated decision',()=>{
  const {state,pick,events}=create();
  state().startProduct();
  pick(0,0);
  assert.equal(state().page,'barrel');
  state().fixedChoices[0].pick();
  assert.equal(state().page,'size');
  assert.equal(state().capacity,'0.5mL');
  pick(1,3);
  assert.equal(state().page,'pack');
  for (const page of ['size','barrel','product']) {
    state().previous();
    assert.equal(state().page,page);
  }
  state().chooseBarrel();
  assert.equal(state().page,'tip');
  state().previous();
  assert.equal(state().page,'product');
  state().chooseBarrel();
  state().tips[0].pick();
  assert.equal(state().page,'size');
  assert.equal(state().connector,'lock');
  assert.equal(state().capacity,'');
  assert.equal(state().size,'');
  assert.equal(state().pack,'');
  assert.deepEqual(events,[]);
});

test('review names the exact pack contents and never decides where to inject',()=>{
  const content=[/Needle attached/,/Pen not included/,/Needles only/,/threaded fitting/,/smooth push fitting/];
  for(const [index,[slug]] of choices.entries()){
    const {state,pick,events}=create();
    state().startProduct();
    pick(0,index);
    if(index===0)state().fixedChoices[0].pick();
    pick(1,0);pick(2,0);
    const v=state();
    assert.equal(v.page,'review');
    assert.equal(v.route,false);
    assert.match(v.includes,content[index]);
    assert.ok(v.message.includes(v.reviewProduct));
    assert.ok(v.message.includes(products[slug].v[0]));
    assert.ok(v.message.includes(products[slug].p[0]));
    assert.equal(v.needleGuide,index<3);
    assert.equal(v.barrelGuide,index===0||index>2);
    if(index===0)assert.match(v.includes,/0\.5 mL is a preference only/);
    for(const show of ['showSkin','showFat','showMuscle']){
      state()[show]();
      assert.equal(state().page,'review');
      assert.equal(state().route,true);
      assert.deepEqual(answers(state()),answers(v));
    }
    assert.deepEqual(events,[['gauge_finder_complete']]);
  }
});
test('the additional syringe is a distinct pack and cancelling its edit restores the same list',()=>{
  const {state,pick}=create();
  state().startProduct();pick(0,2);pick(1,2);pick(2,0);
  const single=state();
  state().startPair();state().fittings[0].pick();state().capacities[1].pick();state().secondPacks[0].pick();
  const pair=state();
  assert.equal(pair.page,'review');
  assert.match(pair.includes,/Two separate packs/);
  assert.equal(pair.secondName,'Luer lock syringes');
  assert.equal(pair.secondPack,'Box of 100');
  assert.equal(pair.selection,single.selection);
  assert.ok(pair.needleGuide && pair.barrelGuide);
  state().startPair();state().fittings[1].pick();state().previous();state().previous();
  assert.equal(state().page,'review');
  assert.equal(state().secondLink,pair.secondLink);
  assert.equal(state().message,pair.message);
  state().removePair();assert.equal(state().hasPairLink,false);
  assert.equal(state().message,single.message);
});


test('the preview keeps area, layer and equipment separate through review and back',()=>{
  const {state,pick,events}=create();
  assert.equal(state().pairedView,false);
  state().viewRoutes();
  assert.equal(state().pairedView,true);
  state().showFat();
  state().showArea();
  state().areaOptions[2].pick();
  assert.equal(state().mapView,true);
  assert.equal(state().areaName,'Thigh');
  state().previous();
  assert.equal(state().mapView,false);
  assert.equal(state().anatomyName,'Subcutaneous');
  assert.equal(state().hasProduct,false);
  assert.equal(state().areaName,'Thigh');
  state().startProduct();
  pick(0,1);pick(1,1);pick(2,0);
  state().showTip();state().turn();state().zoomIn();
  const saved=state();
  assert.equal(saved.objectName,'Pen needle');
  assert.equal(saved.registerLabel,'Register for stock alerts');
  for(const [action,key] of [['showMuscle','muscle'],['showSkin','skin'],['showFat','fat']]){
    state()[action]();
    const v=state();
    assert.equal(v.page,'review');
    assert.equal(v.previewLayer,key);
    assert.equal(v.pairedView,true);
    assert.equal(v.areaName,'Thigh');
    for(const k of ['modelSize','tipOnly','zoom','angle','selection','message'])assert.equal(v[k],saved[k]);
  }
  state().showArea();state().areaOptions[0].pick();state().ask();
  assert.equal(state().page,'unsure');
  state().previous();
  assert.equal(state().page,'area');
  state().areaNext();
  assert.equal(state().previewLayer,'fat');
  assert.doesNotMatch(state().anatomyLabel,/\.\./);
  assert.equal(state().page,'review');
  assert.equal(state().areaName,'Upper arm');
  assert.equal(state().selection,saved.selection);
  state().showFat();
  assert.equal(state().mapView,true);
  assert.equal(state().previewLayer,'');
  assert.equal(state().message,saved.message);
  assert.deepEqual(events,[['gauge_finder_complete']]);
  state().reset();
  assert.equal(state().region,'');
  assert.equal(state().pairedView,false);
  assert.equal(state().selection,'/contact');
});

test('an area without a route never implies a layer or a product and alerts stay pack specific',()=>{
  const {state,pick,events}=create();
  state().viewRoutes();state().showArea();state().areaOptions[1].pick();state().areaNext();
  assert.equal(state().page,'product');
  assert.equal(state().mapView,true);
  assert.equal(state().previewLayer,'');
  assert.equal(state().hasProduct,false);
  pick(0,2);pick(1,2);
  assert.equal(state().complete,false);
  pick(2,0);
  const original=state().selection;
  state().startPair();state().fittings[0].pick();state().capacities[1].pick();
  assert.equal(state().objectName,'Needle + 3mL syringe');
  assert.equal(state().hasPairLink,false);
  state().secondPacks[0].pick();
  const pair=state();
  assert.equal(pair.registerLabel,'Register for needle alerts');
  assert.equal(pair.selection,original);
  assert.equal(pair.secondLink,'/shop/syringes-needles/luer-lock-syringes#kit-3ml--box-of-100');
  state().showSkin();
  assert.equal(state().mapView,false);
  assert.equal(state().previewLayer,'skin');
  assert.equal(state().secondLink,pair.secondLink);
  assert.equal(state().message,pair.message);
  state().removePair();
  assert.equal(state().registerLabel,'Register for stock alerts');
  assert.equal(state().hasPairLink,false);
  assert.deepEqual(events,[['gauge_finder_complete']]);
});

test('the last step keeps the exact pack and camera and never infers where to inject',()=>{
  for (const [index,[slug]] of choices.entries()){
    const {state,pick,events}=create();
    state().openInstructions();
    assert.equal(state().page,'start');
    assert.equal(state().showResult,false);
    state().startProduct();pick(0,index);
    if(index===0)state().fixedChoices[0].pick();
    pick(1,0);pick(2,0);state().turn();state().zoomIn();
    const before=state();
    state().openInstructions();
    const v=state();
    assert.equal(v.page,'instructions');
    assert.equal(v.heading,'How and where to inject');
    assert.equal(v.section,'Guide');
    assert.equal(v.progress.every(p=>p.used),true);
    assert.ok(v.showResult && v.pairedView);
    assert.equal(v.previewLayer,'');
    assert.equal(v.areaName,'');
    assert.ok(v.useHeading && v.deviceCheck);
    assert.ok(v.selection.startsWith('/shop/syringes-needles/'+slug+'#kit-'));
    for(const method of ['showFat','showSkin','showMuscle']){
      state()[method]();
      assert.equal(state().guideText,state().explanation);
      assert.equal(state().page,'instructions');
      for (const key of ['selection','message','deviceCheck','angle','zoom','modelSize'])assert.equal(state()[key],before[key]);
    }
    state().showArea();state().areaOptions[2].pick();
    assert.equal(state().section,'Guide');
    assert.equal(state().areaAction,'Back to instructions →');
    state().areaNext();
    assert.equal(state().page,'instructions');
    assert.equal(state().previewLayer,'muscle');
    assert.equal(state().areaName,'Thigh');
    state().previous();
    assert.equal(state().page,'review');
    assert.equal(state().message,before.message);
    assert.equal(state().selection,before.selection);
    assert.deepEqual(events,[['gauge_finder_complete']]);
    state().previous();
    assert.equal(state().page,'pack');
    assert.equal(state().showResult,false);
  }
});

test('the final instructions show both packs, restore a known area and keep it out of registration',()=>{
  const {state,pick,events}=create();
  state().viewRoutes();state().showArea();state().areaOptions[1].pick();state().areaNext();
  pick(0,2);pick(1,2);pick(2,0);
  state().startPair();state().fittings[0].pick();state().capacities[1].pick();state().secondPacks[0].pick();
  const before=state();
  state().openInstructions();
  assert.equal(state().areaName,'Abdomen');
  assert.equal(state().previewLayer,'');
  assert.equal(state().guideText,state().areaNote);
  assert.equal(state().useHeading,'How to use your needle and syringe');
  state().showFat();
  assert.equal(state().guideTitle,'Subcutaneous');
  assert.equal(state().selection,before.selection);
  assert.equal(state().secondLink,before.secondLink);
  assert.equal(state().message,before.message);
  assert.deepEqual(events,[['gauge_finder_complete']]);
  state().reset();
  assert.equal(state().showResult,false);
  assert.equal(state().region,'');
  assert.equal(state().previewLayer,'');
});

test('Finder search titles agree, use a clean canonical and make no offer',()=>{
  const title = 'Needle Gauge Finder &amp; Syringe Size Guide Australia';
  for(const tag of ['<title>'+title+'</title>', 'property="og:title" content="'+title+'"',
    'name="twitter:title" content="'+title+'"','rel="canonical" href="https://goodpracticesupply.com.au/gauge-finder"']) {
    assert.ok(html.includes(tag),tag);
  }
  const app = [...html.matchAll(/<script[^>]*type="application\/ld\+json"[^>]*>([\s\S]+?)<\/script>/g)]
    .map(m=>JSON.parse(m[1])).find(s=>s['@type']==='WebApplication');
  assert.ok(app && !('offers' in app));
  assert.ok(html.includes('name="description" content="'+app.description+'"'));
});

test('contextual Finder buttons precede the chart and link directly from matching guides and products',()=>{
  const group = 'shop/syringes-needles';
  for(const path of ['learn/needle-gauge-chart','learn/reading-a-syringe',group+'/luer-lock-syringes']) {
    const body = readFileSync('docs/'+path+'.html','utf8').split('<main')[1].split('</main>')[0];
    const button = body.match(/<a (?=[^>]*data-cta)(?=[^>]*href="\/gauge-finder")[^>]*>[^<]*Gauge Finder/);
    assert.ok(button,path);
    if (path.endsWith('gauge-chart')) assert.ok(button.index < body.indexOf('id="gc-search"'));
    if (path.endsWith('reading-a-syringe')) assert.ok(body.includes('Compare syringe tips'));
  }
});

test('size checks are visible at the decision point, with one clean link per page',()=>{
  const check = (name, before) => {
    const main = readFileSync('docs/'+name+'.html','utf8').split('<main')[1].split('</main>')[0];
    const links = [...main.matchAll(/<a [^>]*href="\/gauge-finder[^"]*"[^>]*>[^<]*/g)];
    assert.equal(links.length,1,name);
    assert.match(links[0][0],/href="\/gauge-finder"/);
    assert.match(links[0][0],/Gauge Finder/);
    assert.ok(links[0].index < main.indexOf(before),name);
    return links[0][0];
  };
  for (const slug of ['pen-needles','luer-slip-syringes','luer-lock-syringes']) {
    assert.ok(choices.some(([product])=>product===slug));
    check('shop/syringes-needles/'+slug,'data-gp-choice="variants"');
  }
  check('learn/gauge-comparison','How wide is each needle?');
  const list = check('tools/supply-list','data-sl-item="Luer lock syringes"');
  assert.match(list,/target="_blank" rel="noopener"/);
  const source = readFileSync('docs/tools/supply-list.html','utf8');
  assert.ok(source.indexOf('class="sl-finder"') > source.indexOf('<summary><span>Syringes and needles'));
});

test('search surfaces the Finder for catalogue markings without displacing an exact product',()=>{
  const rows = ['search-index','search-buyers'].flatMap(name=>
    JSON.parse(readFileSync('docs/'+name+'.json','utf8')));
  const source = readFileSync('docs/search.js','utf8');
  const search = runInNewContext(source.slice(source.indexOf('  function norm('),source.indexOf('  function esc('))+'\nsearch',{rows});
  const results = term => Array.from(search(term), row=>row.u);
  for(const term of ['pen needles','hypodermic needles','syringe size','needle length','fixed needle',
    '3mL syringe','luer slip','needle gauge','syringes','needles',...choices.flatMap(([slug])=>products[slug].v)]) {
    const hits = results(term);
    assert.equal(hits.filter(h=>h==='/gauge-finder').length,1,term);
    assert.ok(hits.indexOf('/gauge-finder')<2,term);
  }
  for(const slug of ['pen-needles','luer-lock-syringes','luer-slip-syringes','hypodermic-needles']) {
    assert.equal(results(slug.replaceAll('-',' '))[0],'/shop/syringes-needles/'+slug);
  }
  for(const term of ['gauze','needle disposal','tape','nitrile gloves']) {
    assert.ok(!results(term).includes('/gauge-finder'));
  }
});
