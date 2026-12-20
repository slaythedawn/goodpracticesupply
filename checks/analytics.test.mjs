// Run from the repository root: node --test checks/analytics.test.mjs
// The collector is an in-memory queue. The DOM, network and provider are
// isolated doubles, so tests cannot create contacts or report to GA4.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import { setImmediate as settle } from 'node:timers/promises';

const read = path => readFileSync(new URL('../' + path, import.meta.url), 'utf8');
const providerHelpers = createRequire(import.meta.url)('../api/_lib.js');
const script = read('docs/gp-analytics.js');
const forms = JSON.parse(execFileSync('python3', ['-B','-c', `
import sys,json
sys.path.insert(0,'gen')
import analytics,capture
tag=analytics.apply('<head></head>', 'G-TEST12345')
assert analytics.apply(tag, 'G-TEST12345')==tag
assert analytics.apply(tag,'')=='<head></head>'
print(json.dumps([tag,capture.block('/'),capture.interest('Test','/shop/a/b',True)]))
`], {encoding:'utf8'}));
const host = forms[0].match(/data-host="([^"]+)"/)[1];
const measurement = forms[0].match(/data-measurement="([^"]+)"/)[1];
const tick = () => settle();
const asJSON = v => JSON.parse(JSON.stringify(v));

function page(path, hostname = host) {
  const listeners = {}, scripts = [], location = new URL('https://' + hostname + path);
  const document = {
    currentScript: {dataset: {host, measurement}},
    referrer: 'https://example.org/unknown?postcode=2112',
    head: {appendChild(s) { scripts.push(s); }},
    documentElement: { setAttribute() {} },
    createElement() { return {}; },
    querySelector(selector) { return selector === 'link[rel="canonical"]' ? location : null; },
    querySelectorAll() { return []; },
    addEventListener(type, fn) { (listeners[type] ??= []).push(fn); }
  };
  const ctx = {document, URL, location, addEventListener() {}};
  ctx.window = ctx;
  function run(src) { return runInNewContext(src, ctx); }
  run(script);
  function dispatch(type, target) {
    for (const fn of listeners[type] || []) fn({ target, preventDefault() {} });
  }
  function events() {
    return asJSON((ctx.dataLayer || []).filter(row => row[0] === 'event').map(row => [...row].slice(1)));
  }
  return {ctx, run, scripts, dispatch, events};
}

test('the production tag runs once and excludes URL queries, fragments and referrer paths', () => {
  assert.match(forms[0],/defer src="\/gp-analytics.js"/);
  const p = page('/directory?email=person@example.com#test');
  p.run(script);
  assert.equal(p.scripts.length, 1);
  assert.equal(p.ctx.dataLayer[1][1], measurement);
  assert.equal(p.ctx.dataLayer[1][2].page_location, 'https://' + host + '/directory');
  assert.equal(p.ctx.dataLayer[1][2].page_referrer, 'https://example.org');
  assert.doesNotMatch(JSON.stringify(p.ctx.dataLayer), /person|2112|unknown|#test/);
  for (const other of ['localhost','127.0.0.1','preview.vercel.app',host + '.example.com']) {
    const q = page('/', other);
    assert.equal(q.scripts.length, 0);
    assert.equal(q.ctx.gpTrack, undefined);
  }
});

test('only known actions and coarse labels are accepted', () => {
  const p = page('/directory');
  const data = {email:'private', by:'postcode',action:'map',source:'private',interest:'private'};
  p.ctx.gpTrack('directory_action',data);
  p.ctx.gpTrack('chart_action',{...data,action:'share'});
  p.ctx.gpTrack('council_lookup',data);
  p.ctx.gpTrack('council_lookup',{by:'private'});
  p.ctx.gpTrack('directory_action',{action:'private'});
  p.ctx.gpTrack('private',data);
  assert.deepEqual(p.events(),[
    ['directory_action',{page_area:'directory',action:'map'}],
    ['chart_action',{page_area:'directory',action:'share'}],
    ['council_lookup',{page_area:'directory',by:'postcode'}]
  ]);
});

test('contextual catalogue links and product alert jumps exclude external and global navigation', () => {
  for (const [from,to,area,action] of [
    ['/learn/item','/shop/a/b#product-alert','guide','product'],
    ['/gauge-finder','/shop/b','finder','category'],
    ['/directory','/shop','directory','range']
  ]) {
    const p = page(from);
    const click = (href,main=true) => p.dispatch('click',{closest: s =>
      main && s==='main a[href]' ? new URL(href,p.ctx.location) : null});
    click('https://example.org/shop');
    click('/shop',false);
    click('/learn/item');
    click(to);
    assert.deepEqual(p.events(),[['catalogue_click',{page_area:area,action}]]);
  }
  const p=page('/shop/a/b');
  p.dispatch('click',{closest:()=>new URL('#product-alert',p.ctx.location)});
  assert.deepEqual(p.events(),[['product_alert_jump',{page_area:'product'}]]);
});

async function submit({product=false, hostname=host, email='sample@example.invalid',
                       trap='', status=200, data={ok:true}, network=false, malformed=false,
                       collectorError=false}={}) {
  const p=page(product?'/shop/a/b':'/',hostname);
  const calls=[];
  p.ctx.fetch = async (url, options) => {
    calls.push({url,options});
    if (network) throw new Error('offline');
    return {ok:status===200,json:async()=>{ if(malformed) throw new Error('bad data');return data; }};
  };
  if (collectorError) p.ctx.gpTrack = () => {throw new Error('collector');};
  const formText = forms[product?2:1];
  assert.match(formText, /<form [^>]*method="post" action="\/api\/subscribe"/);
  const src=formText.match(/<script>([\s\S]+?)<\/script>/)[1];
  p.run(src);
  p.run(src);
  const items = {'[name=email]':{value:email},'[name=website]':{value:trap},
    '[data-gp-status]':{style:{}},button:{disabled:false}};
  const form={closest:()=>form, querySelector:k=>items[k],
    getAttribute:k=>k==='data-gp-done'?'Confirmed':null,
    hasAttribute:k=>product && k==='data-gp-product'};
  p.dispatch('submit',form);
  p.dispatch('submit',form);
  await tick();
  assert.equal(items.button.disabled,false);
  return {calls,events:p.events(),msg:items['[data-gp-status]'].textContent};
}

test('confirmed subscriptions count once per submission, including repeated Enter while pending',async()=>{
  for(const product of [false,true]) {
    const r=await submit({product});
    assert.equal(r.calls.length,1);
    assert.equal(r.calls[0].url,'/api/subscribe');
    assert.equal(r.calls[0].options.method,'POST');
    assert.deepEqual(r.events,[[product?'product_interest':'sign_up',{page_area:product?'product':'home'}]]);
    assert.equal(r.msg,'Confirmed');
  }
  assert.equal((await submit({collectorError:true})).msg,'Confirmed');
});

test('preview, invalid, honeypot, rejected and ambiguous responses never count',async()=>{
  for(const opts of [{hostname:'preview.vercel.app'},{email:'invalid'},{trap:'bot'},
    {data:{ok:false}},{status:503},{network:true},{malformed:true},{data:{ok:'true'}}]) {
    const r=await submit(opts);
    assert.deepEqual(r.events,[]);
    if (opts.hostname || opts.email) assert.equal(r.calls.length,0);
    if(!opts.trap) assert.notEqual(r.msg,'Confirmed');
  }
});

test('finder completion excludes partial and edited answers, then counts a fresh start',()=>{
  const p=page('/gauge-finder');
  p.ctx.DCLogic = class { setState(patch) { this.state={...this.state,...patch}; } };
  const src = read('docs/gauge-finder.html').match(/<script[^>]*data-dc-script[^>]*>([\s\S]+?)<\/script>/)[1];
  const finder=p.run(src+'\nnew Component()');
  const pick=(step,i=0)=>finder.renderVals().steps[step].options[i].pick();
  pick(0);pick(1);
  assert.equal(p.events().length,0);
  pick(2);pick(2,1);pick(1,1);
  assert.deepEqual(p.events(),[['gauge_finder_complete',{page_area:'finder'}]]);
  finder.renderVals().reset();
  pick(2);pick(0);pick(1);
  assert.equal(p.events().length,2);
});

test('real directory listener only measures a matching suburb or postcode, once per page',async()=>{
  for(const [value,by] of [['2112','postcode'],['Ryde','suburb']]) {
    const p=page('/directory');
    p.ctx.fetch = async()=>({ok:true,json:async()=>({
      c:[['Ryde','NSW','/directory/council']],s:[['Ryde','NSW','2112',[[0,100]]]],p:{'2112':[[0,100]],'4321':[['Outside',100]]}
    })});
    p.run(read('docs/directory.js'));
    const out={querySelector:()=>out.innerHTML.includes('<a data-d="hit"')},hint={getAttribute:()=>''};
    const wrap={querySelector:s=>s.includes('results')?out:hint};
    const input={getAttribute:k=>k==='data-d'?'subq':'',closest:()=>wrap,value:'1234'};
    p.dispatch('input',input);await tick();
    assert.deepEqual(p.events(),[]);
    input.value='4321';
    p.dispatch('input',input);
    assert.deepEqual(p.events(),[]);
    input.value=value;
    p.dispatch('input',input);p.dispatch('input',input);
    await tick();
    assert.match(out.innerHTML,/Ryde/);
    assert.deepEqual(p.events(),[['council_lookup',{page_area:'directory',by}]]);
  }
});

test('a council action counts separately from a lookup and omits the destination',()=>{
  const p=page('/directory');
  p.run(read('docs/directory.js'));
  for (const [kind,href] of [['hit','/directory/somewhere'],['act','tel:5551234'],['site-map','https://www.google.com/maps/?q=private']]) {
    const target={getAttribute:k=>k==='data-d'?kind:href,
      closest:s=>s==='main a[href]'?null:target};
    p.dispatch('click',target);
  }
  assert.deepEqual(p.events(),['council_result','call','map'].map(action=>
    ['directory_action',{page_area:'directory',action}]));
});

async function providerCase(replies, env='production') {
  const calls=[];
  const ctx={module:{},require:()=>providerHelpers,process:{env:{
    RESEND_API_KEY:'test',RESEND_SEGMENT_ID:'test-segment',VERCEL_ENV:env
  }}, fetch:async(url,opts)=>{
    calls.push({url,opts});
    const [status,body]=replies.shift()||[];
    if (!status) throw new Error('offline');
    return {ok:status<300,status,json:async()=>body};
  }};
  runInNewContext(read('api/subscribe.js'),ctx);
  const res={status(s){this.code=s;return this;},json(o){this.payload=o;}};
  await ctx.module.exports({method:'POST',body:{email:'sample@example.invalid',source:'/shop/cat/demo',pack:'Box'}},res);
  return {calls,ok:res.payload.ok,code:res.code};
}

test('provider failures cannot look successful or turn a failed lookup into a contact overwrite',async()=>{
  const held=[200,{id:'x'}];
  for(const replies of [[[429]],[[200,{}]],[[0]],[held,[503]],[held,[200],[400]],[[404],[409]]]) {
    const n=replies.length;
    const result=await providerCase(replies);
    assert.equal(result.ok,false);
    assert.equal(result.calls.length,n);
  }
  const preview=await providerCase([], 'preview');
  assert.equal(preview.ok,false);
  assert.equal(preview.calls.length,0);
});

test('existing and new signups still use their intended segment and keep earlier products',async()=>{
  const existing=await providerCase([[200,{id:'x',properties:{products:'existing'}}],[200],[200]]);
  assert.equal(existing.ok,true);
  assert.ok(existing.calls[1].url.endsWith('/segments/test-segment'));
  assert.equal(existing.calls[2].opts.method,'PATCH');
  assert.equal(JSON.parse(existing.calls[2].opts.body).properties.products,'existing; demo (Box)');
  const fresh=await providerCase([[404],[201]]);
  assert.equal(fresh.ok,true);
  assert.deepEqual(JSON.parse(fresh.calls[1].opts.body).segments,[{id:'test-segment'}]);
});
