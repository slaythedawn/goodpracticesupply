import assert from 'node:assert/strict';
import {test} from 'node:test';
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';

// Expose the closure's pure functions in this VM only. No DOM or GPU needed.
const source=readFileSync('docs/assembly-render.js','utf8');
const {geometry,camera,software}=runInNewContext(
  source.replace(/\bfunction software\s*\(/,'return {geometry,camera,software}; $&')
);

// The longest solid triangle touching the tip runs down the shaft. Undo the
// camera framing by comparing it to the radius of the same device family.
function shaft(device,size) {
  const {buffer:b,count,radius}=geometry({device,size});
  let tip=-Infinity,length=0,width=0;
  for(let i=0;i<count*12;i+=12) tip=Math.max(tip,b[i]);
  for(let i=0;i<count*12;i+=36){
    if(Math.max(b[i],b[i+12],b[i+24])!==tip) continue;
    const span=tip-Math.min(b[i],b[i+12],b[i+24]);
    if(span>length){length=span;width=2*Math.hypot(b[i+1],b[i+2]);}
  }
  assert.ok(length>width && width>0);
  return {length:length/radius,width:width/radius};
}

test('gauge, length and fractional inches change actual mesh dimensions independently',()=>{
  const a=shaft('fixed','27G × 13mm'), b=shaft('fixed','29G × 13mm');
  assert.ok(a.width>b.width && Math.abs(a.length-b.length)<1e-5);
  const c=shaft('pen','31G × 5mm'), d=shaft('pen','31G × 8mm');
  assert.ok(c.length<d.length && Math.abs(c.width-d.width)<1e-5);
  const ratio=shaft('separate','23G × 1.5in').length/shaft('separate','27G × 1/2in').length;
  assert.ok(Math.abs(ratio-3)<.1);
});

function inspect(mesh) {
  let frame;
  const width=560,height=320;
  const renderer=software({width,height,getContext:()=>({
    createImageData:(w,h)=>({width:w,height:h,data:new Uint8ClampedArray(4*w*h)}),
    putImageData:image=>{frame=image.data;}
  })});
  assert.equal(mesh.buffer.length%36,0);
  assert.ok(mesh.buffer.every(Number.isFinite));
  renderer.upload(mesh.buffer,mesh.count);
  return (yaw=0,open=0,bank=0)=>{
    renderer.draw(camera(yaw,0,bank),open,128);
    const columns=new Set(),rows=new Set();
    let pixels=0;
    for(let i=3;i<frame.length;i+=4) if(frame[i]){
      columns.add((i>>2)%width);rows.add(Math.floor((i>>2)/width));pixels++;
    }
    assert.ok(pixels>0);
    const span=Math.max(...columns)-Math.min(...columns)+1;
    let pieces=0;
    for(const col of columns)if(!columns.has(col-1))pieces++;
    return {span,height:rows.size,gaps:span-columns.size,pixels,pieces};
  };
}

test('an end view has depth, a quarter turn swaps axes and perspective changes apparent size',()=>{
  const view=inspect(geometry({device:'fixed',size:'31G × 6mm'}));
  const side=view(), upright=view(0,0,Math.PI/2);
  assert.ok(Math.abs(side.span-upright.height)<=1);
  const tip=view(Math.PI/2),thumb=view(-Math.PI/2);
  assert.ok(tip.span<side.span/2 && tip.span>side.height/2);
  assert.ok(thumb.pixels>tip.pixels);
});

test('the selected barrel joins the hub and can be separated and rebuilt',()=>{
  const kit={device:'separate',size:'25G × 1in',capacity:'3mL'};
  const needle=geometry({...kit,capacity:''});
  assert.equal(geometry({...kit,connector:'lock',capacity:''}).count,needle.count);
  const slip=geometry({...kit,connector:'slip'}), lock=geometry({...kit,connector:'lock'});
  assert.ok(slip.count>needle.count);
  assert.ok(geometry({...kit,connector:'slip',capacity:'10mL'}).radius>slip.radius);
  assert.ok(lock.count!==slip.count || lock.buffer.some((v,i)=>i%12<3 && v!==slip.buffer[i]));
  for(const mesh of [slip,lock]){
    const view=inspect(mesh),joined=view(),apart=view(0,1);
    assert.equal(joined.gaps,0);
    assert.ok(apart.gaps>0 && apart.span>joined.span);
    assert.deepEqual(view(),joined);
  }
});

test('fixed barrels change girth independently of the needle and keep a fixed joint',()=>{
  for(const size of ['27G × 13mm','31G × 6mm']){
    const barrel=capacity=>geometry({device:'fixed',size,capacity});
    const small=barrel('0.5mL'),large=barrel('1mL');
    assert.ok(small.radius<large.radius);
    assert.ok(inspect(small)().height<inspect(large)().height);
    const shaft=[];
    for(const {buffer,count,left,right} of [small,large]){
      const tip=[];
      // Only the steel shaft has a full metallic finish. The cover slides.
      for(let i=0;i<count*12;i+=12)if(buffer[i+10]===1){
        tip.push(buffer[i],buffer[i+1],buffer[i+2]);
        // The reference is the stationary barrel in the centred model.
        assert.ok(Math.abs(buffer[i+11]+(left+right)/2)<1e-6);
      }
      assert.ok(tip.length>24);
      shaft.push(tip);
    }
    assert.deepEqual(shaft[0],shaft[1]);
  }
});

test('each pen tip fits the illustration and separates from the body and cover',()=>{
  for(const size of ['32G × 4mm','31G × 5mm','31G × 8mm']){
    const full=geometry({device:'pen',size}), tip=geometry({device:'pen',size,tipOnly:true});
    assert.ok(full.count>tip.count && full.left<0 && tip.left===0);
    const penView=inspect(full), tipView=inspect(tip);
    const joined=penView(), close=tipView();
    assert.equal(joined.pieces,1);
    assert.equal(close.pieces,1);
    assert.ok(close.height>joined.height*2);
    assert.equal(penView(0,1).pieces,3);
    assert.equal(tipView(0,1).pieces,2);
    assert.deepEqual(penView(),joined);
    assert.deepEqual(tipView(),close);
  }
});

test('the only colour accent on the models belongs to the pen hub',()=>{
  for(const device of ['fixed','separate','barrel','pen']){
    const {buffer:b,left,right}=geometry({device,size:''});
    let blue=false;
    for(let i=0;i<b.length;i+=12){
      const r=b[i+6],g=b[i+7],v=b[i+8];
      if(r===g && g===v)continue;
      assert.ok(r<g && g<v && v<.6);
      // The hub stays in the centre while the pen and cover move apart.
      assert.ok(Math.abs(b[i+11]+(left+right)/2)<1e-6);
      blue=true;
    }
    assert.equal(blue,device==='pen');
  }
});
