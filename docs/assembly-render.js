/* Gauge Finder. An orthographic product illustration, drawn entirely on device.
   Lengths compare labels within a family. Width is exaggerated for visibility. */
(() => {
  'use strict';
  const pi = Math.PI, tau = 2 * pi;
  const clamp = (v, min, max) => Math.max(min, Math.min(max, v));
  const mix = (a, b, t) => a + (b - a) * t;
  const ease = t => 1 - (1 - clamp(t, 0, 1)) ** 3;
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const profiles = {
    glass: ['#5f9f90', '#d7f0e9', '#fdfffe', '#ddf4ef', '#b5d9d0', '#83b6ad', '#d5f2ea', '#68958d'],
    clear: ['#69ac9b', '#c9f8ed', '#ffffff', '#ccece4', '#d1f3ed', '#8ac1b5', '#e2fff9', '#629585'],
    white: ['#7fafa5', '#e6f3ed', '#ffffff', '#fbfdfb', '#e3eee9', '#afcac1', '#dee8e4', '#8aafa5'],
    mint: ['#2a7767', '#97d3bf', '#d3fae9', '#8dd8bc', '#56aa93', '#247760', '#59a184', '#225844'],
    pine: ['#14372e', '#367660', '#659d8a', '#356451', '#174b3b', '#103429', '#39674f', '#142e24'],
    steel: ['#243e42', '#8faba7', '#ffffff', '#c7d9d7', '#728787', '#1e403f', '#ccdcda', '#43565a']
  };
  const stops = [0, .11, .19, .29, .56, .83, .94, 1];
  const needle = (device, label) => {
    const parts = /^(\d+)G\s*×\s*([\d.]+(?:\/\d+)?)(mm|in)$/.exec(label);
    const max = device === 'separate' ? 1.5 : device === 'pen' ? 8 : 13;
    const value = parts ? (parts[2] === '1/2' ? 0.5 : +parts[2]) : max * .75;
    const g = parts ? +parts[1] : 29;
    return {
      length: (device === 'fixed' ? 85 : device === 'pen' ? 90 : 174) * clamp(value / max, .1, 1),
      radius: clamp(.96 + (32 - g) * .42, .9, 5)
    };
  };

  function paint(ctx, w, h, device, length, radius, spread, degrees, connector, capacity) {
    const syringe = device === 'fixed' || device === 'barrel';
    const pen = device === 'pen';
    const bare = device === 'barrel';
    const roll = degrees * pi / 180;
    // Projection of a cylinder whose axis runs along X. The viewer turns it
    // around that axis and sees each end as the camera moves through the arc.
    const yaw = -.24 + .56 * Math.sin(roll);
    const c = Math.cos(yaw), s = Math.sin(yaw);
    const tilt = (pen ? -.27 : -.196) + .062 * Math.sin(roll);
    const rear = syringe ? -185 - 163 * spread : pen ? -106 : -110;
    const tip = syringe ? 115 : 0;
    const shift = syringe ? 0 : (length + 20) * spread;
    const end = bare ? tip : tip + length + 16 + shift;
    // Different barrel silhouettes aid comparison, without suggesting that
    // labelled capacity determines the physical dimensions of a product.
    const girth = bare ? ({1:.71,3:.94,5:1.12,10:1.37}[capacity] || 1) : 1;
    const halfHeight = syringe ? 41*girth : pen ? 53 : 31;
    const ext = (end - rear) * c + Math.abs(s) * (halfHeight + 15);
    const scale = Math.min(w * .90 / ext, h * .89 / (2 * halfHeight + ext * Math.abs(Math.sin(tilt))));
    const px = 1 / scale;
    const centre = (rear + end) * c / 2 + s * (halfHeight - 15) * .23;
    ctx.save();
    ctx.translate(w * .5, h * (pen ? .40 : .472));
    ctx.scale(scale, scale);
    // Diffuse contact shadow on the display surface.
    ctx.save();
    ctx.translate(0, Math.min(h * .36 / scale, halfHeight + ext * .14));
    ctx.scale(ext * .48, halfHeight * .38);
    const shade = ctx.createRadialGradient(0, 0, 0, 0, 0, 1);
    shade.addColorStop(0, 'rgba(27,71,53,.19)');
    shade.addColorStop(.65, 'rgba(38,83,62,.065)');
    shade.addColorStop(1, 'rgba(38,83,62,0)');
    ctx.fillStyle = shade;
    ctx.fillRect(-1,-1,2,2);
    ctx.restore();
    ctx.rotate(tilt);
    ctx.translate(-centre, 0);
    ctx.scale(1,girth);
    ctx.lineJoin = 'round';
    ctx.lineCap = 'round';
    const point = (x, r, a) => [x * c - r * s * Math.cos(a), r * Math.sin(a)];
    function polygon(points, colour, border) {
      ctx.beginPath();
      for (const [x,y] of points) ctx.lineTo(x,y);
      ctx.closePath();
      ctx.fillStyle = colour;
      ctx.fill();
      if (border) stroke(border,.7);
    }
    function stroke(colour, width) {
      ctx.strokeStyle = colour;
      ctx.lineWidth = Math.max(width, px * .8);
      ctx.stroke();
    }
    function line(a,b,colour,width) {
      ctx.beginPath();
      ctx.moveTo(...a);
      ctx.lineTo(...b);
      stroke(colour,width);
    }
    function disc(x, r, fill, edge, height = r) {
      ctx.beginPath();
      ctx.ellipse(x*c,0,Math.abs(r*s),height,0,0,tau);
      if (fill) {
        ctx.fillStyle = fill;
        ctx.fill();
      }
      if (edge) stroke(edge,.8);
    }
    function band(x, start, y, finish, material, opacity = 1, edges = true) {
      const colours = profiles[material];
      const extent = Math.max(start, finish);
      const gradient = ctx.createLinearGradient(0,-extent,0,extent);
      stops.forEach((p,i) => gradient.addColorStop(p,colours[i]));
      ctx.save();
      ctx.globalAlpha *= opacity;
      ctx.beginPath();
      ctx.ellipse(x*c,0,Math.abs(s)*start,start,0,pi/2,pi*1.5);
      ctx.ellipse(y*c,0,Math.abs(s)*finish,finish,0,-pi/2,pi/2);
      ctx.closePath();
      ctx.fillStyle = gradient;
      ctx.fill();
      if (edges) stroke('#1641339c',.72);
      if (edges) {
        const near = s < 0 ? x : y, r = s < 0 ? start : finish;
        disc(near,r,colours[4],'#20473e85');
        disc(near,r*.91,null,'#ffffff76');
      }
      ctx.restore();
    }
    function tube(x,y,r,material,opacity,edges) {
      band(x,r,y,r,material,opacity,edges);
    }
    function ribs(x, y, r, number, pitch = 0) {
      for (let i=0;i<number;i++) {
        const a = roll + tau*i/number;
        if (Math.cos(a) < .08) continue;
        line(point(x,r,a), point(y,r+pitch,a), '#154b416b',1.4);
        line(point(x,r,a-.045), point(y,r+pitch,a-.045), '#f9fffaad',1);
      }
    }
    function graduations() {
      for (let i=0; i<=24; i++) {
        const x = -67 + 5.95*i;
        const width = i%4 === 0 ? .91 : i%2 === 0 ? .52 : .31;
        for (let side=0;side<2;side++) {
          ctx.beginPath();
          let visible = false;
          for(let j=0;j<=10;j++) {
            const a = roll - .57 + width*j/10 + side*pi;
            if (Math.cos(a)<.065) { visible = false; continue; }
            const p = point(x,24,a);
            if (visible) ctx.lineTo(...p);
            else ctx.moveTo(...p);
            visible = true;
          }
          stroke(i%4 ? '#154639c7' : '#0d3f33', i%4 ? .92 : 1.55);
        }
      }
    }
    function plunger() {
      const dx = -163 * spread;
      ctx.save();
      ctx.translate(c*dx,0);
      tube(-179,12,8,'white');
      // Four flutes on the piston stem.
      for (let i=0;i<4;i++) {
        const a = roll + i*pi/2 + .72;
        if (Math.cos(a) < -.25) continue;
        polygon([point(-179,6,a),point(10,6,a),point(10,17,a),point(-179,17,a)],
          Math.sin(a)<0 ? '#f7fffa' : '#b2d2c8','#729f93');
        line(point(-178,16,a),point(8,16,a),'#ffffffdb',1.5);
      }
      tube(-182,-176,25,'white');
      tube(-185,-181,28,'mint');
      band(6,17,10,21,'pine');
      tube(10,31,21,'pine');
      tube(11,14,22,'pine');
      tube(25,29,22,'pine');
      band(30,21,35,9,'pine');
      ctx.restore();
    }
    function barrel() {
      // The finger flange is a rounded elliptical plate rotating in 3D.
      const wings = (x,offset) => Array.from({length:49},(_,i)=>{
        const a=tau*i/48, y=41*Math.sin(a), z=27*Math.cos(a);
        return [x*c - s*(z*Math.cos(roll)-y*Math.sin(roll)) + offset, y*Math.cos(roll)+z*Math.sin(roll)];
      });
      polygon(wings(-80,0),'#89bdae','#548374');
      polygon(wings(-85,0),'#e1f4ed','#78aa9d');
      tube(-84,84,24,'glass',.78);
      band(84,24,93,10,'glass',.92);
      if (bare) {
        band(92,8,115,5,'glass');
        if (connector === 'lock') {
          tube(92,111,15,'clear',.53);
          for (let i=0;i<3;i++) {
            line([c*(92+i*5),-13],[c*(97+i*5),13],'#457865bf',1.65);
          }
          tube(109,112,15.5,'white',.81);
        }
      } else {
        tube(92,108,10,'glass');
        tube(103,110,11,'mint');
        band(110,10,115,4,'mint');
      }
      tube(-87,-80,25,'clear',.78);
      disc(-85,21,'#27524970','#edf8ef');
      plunger();
      // Front wall and rim overlay the stem, leaving it visible through the plastic.
      tube(-81,84,24,'clear',.39,false);
      for (const x of [-81,84]) {
        disc(x,23.8,null,'#37695ec7');
        disc(x+1.4,23,null,'#ffffffcc');
      }
      line(point(-79,24,-.77),point(82,24,-.77),'#ffffffd6',2.55);
      line(point(-79,24,.92),point(82,24,.92),'#4d867871',1.3);
      graduations();
    }
    function hub() {
      if (pen) {
        band(-68,46,-45,28,'white');
        band(-45,28,-29,13,'glass');
        band(-30,13,-3,10,'mint');
        tube(-6,0,11,'mint');
        tube(-102,-67,47,'mint');
        ribs(-99,-69,47,36);
        tube(-106,-100,51,'white');
        disc(-106,43,'#b7d8cc','#578d7e');
        disc(-106,38,'#edf6e7','#ffffff');
        tube(-69,-64,47,'clear',.85);
      } else {
        band(-69,24,-37,13,'mint');
        tube(-39,-7,13,'glass');
        tube(-103,-64,24,'mint');
        ribs(-101,-67,24,14);
        tube(-110,-102,30,'mint');
        disc(-110,20,'#356757','#b4e9d8');
        disc(-110,14,'#1a443a','#739d91');
        tube(-69,-65,25,'mint');
        band(-12,13,0,5,'mint');
      }
    }
    function shield() {
      const a = tip - 10 + shift, b = end - 5;
      const r = pen ? 19 : 13;
      band(a,r,b,r*.7,'clear',.37,false);
      band(b,r*.7,b+5,r*.44,'glass',.68);
      tube(a-1,a+4,r+1.4,'clear',.82);
      for (const t of [-1,1]) {
        line([a*c,t*r],[b*c,t*r*.7],'#418572bb',1.08);
        line([a*c,t*r*.68],[b*c,t*r*.46],t<0?'#ffffffeb':'#90c9bb',t<0?2.1:1.3);
      }
      disc(b,r*.7,null,'#78ab9e');
    }
    if (syringe) barrel();
    else hub();
    if (!bare) {
      const a=tip*c, b=(tip+length)*c;
      const thickness=Math.max(radius,px*1.32);
      tube(tip,tip+length-5,thickness,'steel',1,false);
      polygon([[b-5*c,-thickness],[b,-thickness],[b-5*c,thickness]],'#647d80');
      line([a,thickness*.75],[b-5*c,thickness*.75],'#183e39',.88);
      line([a,-thickness*.84],[b,-thickness*.84],'#2f5050',.72);
      shield();
    }
    ctx.restore();
  }

  // One active viewer. The page component may mount or replace its canvas
  // after this deferred script has loaded.
  let canvas, release;
  function attach() {
    const next = document.getElementById('gp-assembly');
    if (canvas === next) return;
    if (release) release();
    canvas = next;
    if (!canvas || typeof canvas.getContext !== 'function') return;
    const el = canvas, ctx = el.getContext('2d');
    if (!ctx) return;
    let frame = 0, pointer, previous, current, from, start, duration;
    let drag = 0;
    el.style.touchAction = 'pan-y';
    el.style.cursor = 'grab';
    const draw = () => {
      if (!current) return;
      const {device, length, radius, open, angle, connector, capacity} = current;
      const w = el.width, h = el.height;
      if (!w || !h) return;
      ctx.clearRect(0,0,w,h);
      if (device === 'separate' && connector && capacity) {
        // Render distinct catalogue items in nonoverlapping display areas.
        // Their connectors never touch, even during a replay or rotation.
        ctx.save();
        // Keep the two illustrations on one axis without implying a verified fit.
        const slope = Math.tan(-.196 + .062*Math.sin((angle+drag)*pi/180));
        const dy = clamp(w*.5*slope,-h*.28,h*.28);
        ctx.translate(0,-dy*.5);
        paint(ctx,w*.57,h,'barrel',0,0,open,angle+drag,connector,capacity);
        ctx.translate(w*.57,dy);
        paint(ctx,w*.43,h,'separate',length,radius,open,angle+drag);
        ctx.restore();
      } else {
        paint(ctx,w,h,device,length,radius,open,angle+drag,connector,capacity);
      }
    };
    function resize() {
      const ratio = Math.min(3,window.devicePixelRatio||1);
      const width = Math.round(el.clientWidth * ratio), height = Math.round(el.clientHeight * ratio);
      if (!width || !height) return;
      if (el.width !== width) el.width = width;
      if (el.height !== height) el.height = height;
      draw();
    }
    function animate(time) {
      const t = reduced.matches ? 1 : ease((time-start)/duration);
      current = {...previous};
      for (const key of ['open','angle','length','radius']) current[key] = mix(from[key],previous[key],t);
      draw();
      if (t < 1) frame = requestAnimationFrame(animate);
    }
    function change() {
      const d=el.dataset;
      const device = ['fixed','pen','separate','barrel'].includes(d.device) ? d.device : 'fixed';
      const replay = d.replay || '';
      const angle = Number(d.angle)||0;
      const connector = ['lock','slip'].includes(d.connector) ? d.connector : '';
      const capacity = parseInt(d.capacity,10) || 0;
      const target = {device, replay, angle, connector, capacity, ...needle(device,d.size||''), open:d.open==='true'?1:0};
      const fresh = !previous || previous.device !== device || previous.connector !== connector || previous.capacity !== capacity;
      const rebuild = fresh || previous.replay !== replay;
      if (!rebuild && ['angle','open','length','radius'].every(k=>previous[k]===target[k])) return;
      cancelAnimationFrame(frame);
      if (fresh) drag=0;
      from = fresh ? {...target} : {...current};
      if (rebuild) from.open = target.open ? 0 : 1;
      previous = target;
      start = performance.now();
      duration = rebuild ? 700 : 380;
      animate(start);
    }
    const down = e => {
      if (e.button !== 0 || pointer) return;
      pointer = {id:e.pointerId, x:e.clientX, angle:drag};
      el.setPointerCapture(e.pointerId);
      el.style.cursor = 'grabbing';
    };
    const move = e => {
      if (!pointer || e.pointerId !== pointer.id) return;
      drag = pointer.angle + 320 * (e.clientX - pointer.x) / Math.max(1,el.clientWidth);
      draw();
    };
    const up = e => {
      if (pointer && e.pointerId === pointer.id) { pointer=null; el.style.cursor='grab'; }
    };
    const listeners = {pointerdown:down, pointermove:move, pointerup:up, pointercancel:up, lostpointercapture:up};
    for (const [name,fn] of Object.entries(listeners)) el.addEventListener(name,fn);
    const observer = new MutationObserver(change);
    observer.observe(el,{attributes:true,attributeFilter:['data-device','data-size','data-open','data-angle','data-replay','data-connector','data-capacity']});
    const dimensions = new ResizeObserver(resize);
    dimensions.observe(el);
    resize();
    change();
    release = () => {
      cancelAnimationFrame(frame);
      dimensions.disconnect();
      observer.disconnect();
      for (const [name,fn] of Object.entries(listeners)) el.removeEventListener(name,fn);
      release = null;
    };
  }
  new MutationObserver(attach).observe(document.documentElement,{childList:true,subtree:true});
  attach();
})();
