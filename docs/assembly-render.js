/* Original procedural syringe and pen meshes. Distances are for illustration only.
   Each vertex carries xyz, surface normal, pigment, opacity, gloss and travel.
   Both renderers use the same triangles and perspective camera. */
(() => {
  'use strict';
  const TAU = 2*Math.PI, RAD = Math.PI/180;
  const clamp = (x,a,b)=>Math.max(a,Math.min(x,b));
  const grey=(value,gloss,alpha=1)=>[value,value,value,alpha,gloss];
  const dark=grey(.117,.34), ink=grey(.064,.08), ivory=grey(.97,.42), edge=grey(.68,.68);
  const glass=grey(.71,.96,.23), rim=grey(.78,.88,.72), steel=grey(.64,1);
  const cover=grey(.77,.96,.19), shadow=grey(.035,.14);
  function geometry({device,size,connector,capacity,tipOnly=false}) {
    const fixed=device==='fixed', pen=device==='pen', bare=device==='barrel';
    const fullPen=pen&&!tipOnly;
    // Only the replaceable pen hub has a blue accent.
    const accent=pen?[.12,.29,.57,1,.52]:grey(.36,.45);
    const baseColour=pen?[.06,.16,.35,1,.42]:grey(.16,.48);
    const paired=device==='separate' && !!connector && !!capacity, body=bare||fixed||paired;
    const found=/^(\d+)G × (\d+(?:\.\d+|\/2)?)(mm|in)$/.exec(size);
    const gauge=found ? +found[1] : pen?31:fixed?29:25;
    const len=found ? found[2]==='1/2'?.5:+found[2] : pen?5:fixed?8:1;
    const shaft=pen ? len*15 : fixed ? len*6.5 : len*114;
    const radius=pen ? (gauge===32?1.65:2.55) : fixed ? 1.48+(31-gauge)*.62 : 1.72+(27-gauge)*.58;
    // The fixed product has two proposed capacities. Their different
    // silhouettes are comparative, never volume or graduation scales.
    const barrelRadius=fixed?(capacity==='0.5mL'?12.5:capacity==='1mL'?17.5:15):({1:17,3:23,5:28,10:34}[parseInt(capacity,10)]||24);
    const start=fullPen?-942:body?-194:pen?-70:0;
    const hub=paired?94:0, tip=fixed?112:pen?0:hub+76;
    const end=bare?115:tip+shaft+13;
    const span=end-start, unit=2/span, mid=(start+end)/2;
    const rearShift=fullPen?-215:body?-181:0, hubShift=paired?77:0, capShift=bare?0:shaft+26+hubShift;
    const solid=[],clear=[];
    let travel=0;
    const point=(x,y,z,nx,ny,nz)=>[x,y,z,nx,ny,nz];
    function face(a,b,c,d,m) {
      const dest=m[3]===1?solid:clear;
      function emit(v){
        dest.push((v[0]-mid)*unit,v[1]*unit,v[2]*unit,v[3],v[4],v[5],
          m[0],m[1],m[2],m[3],m[4],(travel-(rearShift+capShift)*.5)*unit);
      }
      emit(a); emit(b); emit(c); emit(a); emit(c); emit(d);
    }
    // Surface of revolution with optional elliptical flange or bevelled end.
    function band(a,b,r,t,m,sy=1,sz=1,n=48,tilt=0) {
      const len=Math.hypot(t-r,b-a)||1;
      function at(x,rad,j){
        const ang=TAU*j/n, y=Math.cos(ang),z=Math.sin(ang);
        return point(x+(x===b?tilt*y:0),rad*y*sy,rad*z*sz,(r-t)/len,(b-a)*y/len/sy,(b-a)*z/len/sz);
      }
      let p=at(a,r,0),q=at(b,t,0);
      for(let i=1;i<=n;i++){
        const u=at(a,r,i),v=at(b,t,i);
        face(p,u,v,q,m);
        p=u;q=v;
      }
    }
    function tube(a,b,r,m,sy=1,sz=1) {
      const k=Math.min((b-a)*.24,r*.16,1.4);
      band(a,a,0,r-k,m,sy,sz);
      band(a,a+k,r-k,r,m,sy,sz);
      band(a+k,b-k,r,r,m,sy,sz);
      band(b-k,b,r,r-k,m,sy,sz);
      band(b,b,r-k,0,m,sy,sz);
    }
    // Curved raised strips, used for moulding ribs, graduations and threads.
    function strip(x,w,r,angle,sweep,m,h=0,advance=0){
      const N=Math.max(1,Math.ceil(Math.abs(sweep)*8));
      const sample=(k,delta,rr)=>{
        const a=angle+sweep*k, y=Math.cos(a),z=Math.sin(a);
        return point(x+advance*k+delta,rr*y,rr*z,0,y,z);
      };
      for(let j=0;j<N;j++){
        const k=j/N,l=(j+1)/N;
        face(sample(k,0,r+h),sample(l,0,r+h),sample(l,w,r+h),sample(k,w,r+h),m);
        if(h){
          for (const side of [0,w]){
            face(sample(k,side,r),sample(l,side,r),sample(l,side,r+h),sample(k,side,r+h),m);
          }
        }
      }
      if(h) for(const k of [0,1]){
        face(sample(k,0,r),sample(k,w,r),sample(k,w,r+h),sample(k,0,r+h),m);
      }
    }
    const ribs=(a,b,r,n,m)=>{
      for(let i=0;i<n;i++)strip(a,b-a,r,i*TAU/n,TAU/(n*2.5),m,1.05);
    };
    if(fullPen){
      // One unbranded pen for context. It slides away as a single piece.
      travel=rearShift;
      const graphite=grey(.20,.38), aluminium=grey(.72,.72);
      // Rear button, knurled selector and silver collar.
      tube(-942,-906,41,dark);
      tube(-938,-930,42,aluminium);
      tube(-915,-825,53,grey(.34,.47));
      ribs(-905,-835,53,40,ink);
      tube(-830,-820,54,aluminium);
      tube(-822,-805,53,dark);
      band(-808,-793,53,62,graphite);
      tube(-795,-472,62,graphite);
      tube(-790,-781,62.4,edge);
      tube(-487,-473,62.4,aluminium);
      tube(-475,-459,60,ink);
      // A blank counter with a single index beside the bezel.
      strip(-748,92,62,1.08,1.08,aluminium,1.7);
      strip(-743,82,63.8,1.17,.90,ivory,.6);
      strip(-639,20,62,1.57,.10,ivory,.5);
      for(let k=0;k<3;k++)strip(-550+8*k,3.5,62,.91,1.30,aluminium,.7);
      // Two opposed viewing slots around the clear cartridge and piston.
      tube(-463,-421,59,graphite);
      tube(-430,-148,43,glass);
      tube(-427,-343,29,ivory);
      tube(-354,-333,41,dark);
      for(const x of [-352,-337])tube(x,x+4,42,ink);
      for(const side of [0,Math.PI]){
        strip(-425,280,55,side-1,2,graphite,3);
        for(const a of [-1,1])strip(-425,280,58,side+a-.024,.048,edge,.4);
      }
      // The narrow neck nests inside the hub, leaving its ribs visible.
      tube(-160,-127,58,graphite);
      band(-130,-107,58,48,graphite);
      tube(-111,-99,49,aluminium);
      band(-101,-86,48,35,dark);
      tube(-88,-36,31,edge);
      strip(-79,4,31,0,4*Math.PI,aluminium,2,30);
      tube(-41,-34,23,shadow);
    }
    if(body){
      const r=barrelRadius;
      travel=rearShift;
      // Thumb rest, cruciform shaft and dark elastomer piston.
      tube(-194,-188,r*1.19,ivory);
      tube(-193,-191,r*1.22,accent);
      tube(-188,-181,r*.65,edge);
      tube(-182,8,4,ivory);
      for(let j=0;j<4;j++){
        const ca=Math.cos(j*TAU/4),sa=Math.sin(j*TAU/4);
        const pt=(x,y,z,u,v)=>point(x,y*ca-z*sa,z*ca+y*sa,0,u*ca-v*sa,v*ca+u*sa);
        const h=r*.72;
        for (const z of [-1.7,1.7]) {
          face(pt(-184,1,z,0,z),pt(-184,h,z,0,z),pt(10,h,z,0,z),pt(10,1,z,0,z),ivory);
        }
        face(pt(-184,h,-1.7,1,0),pt(-184,h,1.7,1,0),pt(10,h,1.7,1,0),pt(10,h,-1.7,1,0),edge);
      }
      tube(3,9,r*.82,ivory);
      tube(8,29,r*.87,dark);
      for(const x of [9,15,25])tube(x,x+3,r*.955,shadow);
      band(29,34,r*.855,r*.29,dark);
      travel=0;
      // Finger grips are annuli with a real central opening.
      band(-94,-94,r*.96,r*1.08,rim);
      band(-93,-93,r*1.1,r*1.68,rim,1,.82);
      band(-93,-87,r*1.68,r*1.68,edge,1,.82);
      band(-87,-87,r*1.68,r*1.1,rim,1,.82);
      band(-94,-86,r*1.1,r*1.1,edge);
      band(-93,82,r,r,glass);
      band(82,92,r,r*.44,rim);
      band(92,92,r*.44,0,edge);
      for(const x of [-89,80])band(x,x+2,r+.15,r+.15,rim);
      for(let k=0;k<2;k++){
        const offset=Math.PI*k+1.03;
        for(let j=0;j<=30;j++){
          const large=j%5===0;
          strip(-78+j*5,large?1.55:.82,r+.25,offset,large?1.02:j%2?.45:.62,ink);
        }
        strip(-78,151,r+.21,offset-.05,.035,ink);
        strip(-77,29,r+.22,offset+1.34,.19,baseColour);
        strip(-77,18,r+.23,offset+1.65,.08,ink);
      }
      if(fixed){
        tube(90,107,8.7,edge);
        tube(101,109,9.2,baseColour);
        band(108,113,8.8,3.2,accent);
      } else {
        band(91,115,7,4.5,ivory);
        band(115,115,4.5,2.5,edge);
        tube(111,114,2.6,shadow);
        if(connector==='lock'){
          band(92,110,15.2,15.2,rim);
          band(110,110,15.2,12.9,edge);
          strip(92,2.6,15.2,0,4.8*Math.PI,edge,1.6,15);
        }
      }
    }
    if(!bare){
      travel=hubShift;
      if(pen){
        band(-70,-70,36,43,edge);
        band(-70,-27,43,43,baseColour);
        band(-70,-26,36,36,ivory);
        band(-26,-26,36,0,edge);
        tube(-34,-18,2.3,steel);
        strip(-68,2.9,35.7,0,6*Math.PI,edge,1.5,29);
        ribs(-68,-29,43,36,accent);
        tube(-32,-26,44,ivory);
        band(-26,-11,43,18,ivory);
        band(-11,-3,18,11,edge);
        tube(-6,2,11,baseColour);
      }else if(!fixed){
        // Common illustrative hub, without a claim about two products fitting.
        band(hub,hub,8,13,accent);
        band(hub,hub+21,12,12,baseColour);
        band(hub,hub+21,8,7,edge);
        if(!paired)band(hub+20,hub+20,7.8,0,shadow);
        tube(hub+18,hub+41,17,baseColour);
        ribs(hub+20,hub+40,17,16,accent);
        tube(hub+39,hub+43,17.75,edge);
        band(hub+43,hub+60,17,9,accent);
        tube(hub+59,hub+74,9,edge);
        band(hub+74,hub+77,9,4,baseColour);
      }
      // Sloping open tube with a visibly hollow bevel.
      const p=tip+shaft-radius*1.8;
      band(tip-1,p,radius,radius,steel,1,1,24,radius*1.8);
      band(p-4*radius,p-.08,radius*.68,radius*.68,shadow,1,1,24,radius*1.8*.68);
      const ring=(k,rad)=>{const a=TAU*k/24, y=Math.cos(a)*rad;
        return point(p+1.8*y,y,Math.sin(a)*rad,1,-1.8,0)};
      for(let k=0;k<24;k++) face(ring(k,radius),ring(k+1,radius),ring(k+1,radius*.68),ring(k,radius*.68),ivory);
      travel=capShift;
      const base=tip-7, cr=pen?14:fixed?9.7:11;
      band(base,base+5,cr+.7,cr+.7,fixed?baseColour:rim);
      band(base,base,cr+.7,cr-1,edge);
      const capEnd=fixed?grey(.23,.38,.92):rim;
      band(base+5,end-4,cr,cr*.74,fixed?grey(.36,.44,.72):cover);
      band(end-4,end,cr*.74,cr*.54,capEnd);
      band(end,end,cr*.54,0,capEnd);
      for(let k=0;k<4;k++)strip(base+6,Math.min(9,shaft/4),cr-.4,TAU*k/4,.14,rim,.42);
    }
    const buffer=new Float32Array(solid.length+clear.length);
    buffer.set(solid);buffer.set(clear,solid.length);
    return {buffer,count:solid.length/12,left:rearShift*unit,right:capShift*unit,
      // Reserve enough room to rotate the whole device, including the flanges.
      radius:(fullPen?66:body?barrelRadius*1.7:pen?45:18)*unit};
  }
  // GPU path. Render pigment and moulded parts into the depth buffer first.
  // Use a depth prepass for the visible surface of the clear sleeves.
  function gpu(el) {
    const gl=el.getContext('webgl',{alpha:true,antialias:true,premultipliedAlpha:true,powerPreference:'low-power'});
    if(!gl)return null;
    const program=gl.createProgram();
    function shader(kind,source){
      const obj=gl.createShader(kind);
      gl.shaderSource(obj,source);gl.compileShader(obj);
      if(!gl.getShaderParameter(obj,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(obj));
      gl.attachShader(program,obj);gl.deleteShader(obj);
    }
    shader(gl.VERTEX_SHADER,`
      attribute vec3 pos, normal;
      attribute vec4 pigment;
      attribute vec2 finish;
      uniform mat3 view;
      uniform vec2 scale;
      uniform float spread;
      varying mediump vec3 n, p;
      varying mediump vec4 col;
      varying mediump float gloss;
      void main(){
        p = view * (pos + vec3(finish.y*spread,0.,0.));
        n = view * normal;
        col = pigment;
        gloss = finish.x;
        gl_Position = vec4(p.xy*scale, -p.z*.125, 1. - p.z*.2);
      }`);
    shader(gl.FRAGMENT_SHADER,`
      precision mediump float;
      varying mediump vec3 n, p;
      varying mediump vec4 col;
      varying mediump float gloss;
      void main(){
        vec3 N = normalize(n);
        vec3 V = normalize(vec3(0.,0.,5.) - p);
        if(dot(N,V)<0.)N=-N;
        vec3 light = normalize(vec3(-.42,.85,.52));
        vec3 R = reflect(-V,N);
        float grazing=pow(1.-clamp(dot(N,V),0.,1.),3.);
        float key=max(0.,dot(N,light));
        float fill=max(0.,dot(N,vec3(.65,.21,.54)));
        vec3 c=col.rgb*(.50+.47*key+.20*fill+.125*N.y);
        float sparkle=pow(max(0.,dot(R,light)),26.);
        float softbox=1.-smoothstep(.025,.14,abs(R.y-.61+.14*R.x));
        float bounce=1.-smoothstep(.018,.09,abs(R.y+.63-.1*R.x));
        float shine=gloss*(.61*sparkle+.54*softbox+.29*bounce+.14*grazing);
        c+=shine*vec3(1.);
        c+=gloss*.06*max(0.,R.y);
        float alpha=col.a;
        if(col.a<.98){
          c=mix(c,vec3(.19),grazing*.78);
          alpha=min(1.,alpha+grazing*.58+shine*.61);
        }
        gl_FragColor=vec4(c,alpha);
      }`);
    gl.linkProgram(program);
    if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program));
    gl.useProgram(program);
    const buf=gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER,buf);
    for(const [key,components,offset] of [['pos',3,0],['normal',3,3],['pigment',4,6],['finish',2,10]]){
      const a=gl.getAttribLocation(program,key);
      gl.enableVertexAttribArray(a);
      gl.vertexAttribPointer(a,components,gl.FLOAT,false,48,offset*4);
    }
    const view=gl.getUniformLocation(program,'view'), scale=gl.getUniformLocation(program,'scale'),spread=gl.getUniformLocation(program,'spread');
    let solid=0,total=0;
    gl.enable(gl.DEPTH_TEST);
    gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
    return {
      upload(data,count){
        total=data.length/12;solid=count;
        gl.bufferData(gl.ARRAY_BUFFER,data,gl.STATIC_DRAW);
      },
      draw(matrix,open,zoom){
        gl.viewport(0,0,el.width,el.height);
        gl.uniform2f(scale,zoom*2/el.width,zoom*2/el.height);
        gl.uniformMatrix3fv(view,false,matrix);
        gl.uniform1f(spread,open);
        gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
        gl.disable(gl.BLEND);gl.depthFunc(gl.LESS);
        gl.drawArrays(gl.TRIANGLES,0,solid);
        gl.colorMask(false,false,false,false);
        gl.drawArrays(gl.TRIANGLES,solid,total-solid);
        gl.colorMask(true,true,true,true);
        gl.enable(gl.BLEND);gl.depthFunc(gl.EQUAL);
        gl.drawArrays(gl.TRIANGLES,solid,total-solid);
      },
      dispose(){gl.deleteBuffer(buf);gl.deleteProgram(program)}
    };
  }
  function camera(yaw,pitch,bank){
    const a=Math.cos(yaw), b=Math.sin(yaw), c=Math.cos(pitch), d=Math.sin(pitch), u=Math.cos(bank),v=Math.sin(bank);
    // Rz(bank) * Rx(pitch) * Ry(-yaw), stored in column order.
    return new Float32Array([a*u+b*d*v,a*v-b*d*u,b*c,-v*c,u*c,d,-b*u+a*d*v,-b*v-a*d*u,a*c]);
  }
  // The same triangle mesh, perspective camera and moving parts on devices
  // without WebGL. Reuse the colour, depth and triangle buffers between frames.
  function software(canvas) {
    const ctx = canvas.getContext('2d', {alpha:true});
    if (!ctx) return null;
    let mesh, solid, image, depth, background;
    const p = new Float32Array(21);

    function upload(data, count) {
      mesh = data;
      solid = count * 12;
    }

    function draw(m, open, zoom) {
      const w = canvas.width, h = canvas.height;
      if (!mesh || !w || !h) return;
      if (!image || image.width !== w || image.height !== h) {
        image = ctx.createImageData(w,h);
        depth = new Float32Array(w*h);
        background = new Uint8ClampedArray(w*h*4);
      }
      const rgba = image.data;
      rgba.fill(0);
      depth.fill(0);
      for (let i=0; i+35<mesh.length; i+=36) {
        // Save the opaque image once. Each nearer transparent surface replaces
        // the previous one instead of blending several layers in mesh order.
        if (i === solid) background.set(rgba);
        for (let j=i,k=0; j<i+36; j+=12,k+=7) {
          const x=mesh[j]+open*mesh[j+11], y=mesh[j+1], z=mesh[j+2];
          const rx=m[0]*x+m[3]*y+m[6]*z, ry=m[1]*x+m[4]*y+m[7]*z;
          const q=1/(5-(m[2]*x+m[5]*y+m[8]*z));
          p[k]=w*.5+rx*zoom*5*q;
          p[k+1]=h*.5-ry*zoom*5*q;
          p[k+2]=q;

          // Two-sided vertex lighting with a broad key, edge light and gloss.
          const u=mesh[j+3], v=mesh[j+4], t=mesh[j+5];
          let nx=m[0]*u+m[3]*v+m[6]*t, ny=m[1]*u+m[4]*v+m[7]*t, nz=m[2]*u+m[5]*v+m[8]*t;
          const eye=nz-q*(rx*nx+ry*ny);
          const inv=(eye<0?-1:1)/Math.sqrt(nx*nx+ny*ny+nz*nz || 1);
          nx*=inv; ny*=inv; nz*=inv;
          const rim=1-Math.min(1,eye*inv);
          const diffuse=.49+.48*Math.max(0,-.45*nx+.70*ny+.55*nz);
          const half=Math.max(0,-.26*nx+.40*ny+.878*nz);
          let gloss=half*half;
          gloss*=gloss; gloss*=gloss; gloss*=gloss; gloss*=gloss;
          const shine=.19*rim*rim+mesh[j+10]*gloss;
          for (let c=0;c<3;c++) p[k+3+c]=255*Math.min(1,mesh[j+6+c]*diffuse+shine);
          const opacity=mesh[j+9];
          p[k+6]=opacity+(1-opacity)*(.36*rim*rim+.32*gloss);
        }

        const x0=p[0],y0=p[1], bx=p[7]-x0,by=p[8]-y0, cx=p[14]-x0,cy=p[15]-y0;
        const area=bx*cy-by*cx;
        if (Math.abs(area)<1e-8) continue;
        const left=Math.max(0,Math.ceil(Math.min(x0,p[7],p[14])-.5));
        const right=Math.min(w-1,Math.floor(Math.max(x0,p[7],p[14])-.5));
        const top=Math.max(0,Math.ceil(Math.min(y0,p[8],p[15])-.5));
        const bottom=Math.min(h-1,Math.floor(Math.max(y0,p[8],p[15])-.5));
        if (left>right || top>bottom) continue;
        const db=cy/area, dc=-by/area;
        for (let y=top; y<=bottom; y++) {
          let b=(left+.5-x0)*db-(y+.5-y0)*cx/area;
          let c=(left+.5-x0)*dc+(y+.5-y0)*bx/area;
          for (let x=left; x<=right; x++, b+=db, c+=dc) {
            if (b< -1e-7 || c< -1e-7 || b+c>1.0000001) continue;
            const n=y*w+x, k=4*n;
            const q=(1-b-c)*p[2]+b*p[9]+c*p[16];
            if (q<=depth[n]) continue;
            depth[n]=q;
            // Perspective-correct weights for the visible surface.
            const B=b*p[9]/q, C=c*p[16]/q, A=1-B-C;
            const a=i<solid?1:A*p[6]+B*p[13]+C*p[20];
            const behind=a===1?0:(1-a)*background[k+3]/255;
            const weight=a/(a+behind || 1);
            for (let d=0;d<3;d++) {
              const colour=A*p[3+d]+B*p[10+d]+C*p[17+d];
              rgba[k+d]=behind?colour*weight+background[k+d]*(1-weight):colour;
            }
            rgba[k+3]=(a+behind)*255;
          }
        }
      }
      ctx.putImageData(image,0,0);
    }
    return {upload,draw};
  }
  const reduce=window.matchMedia('(prefers-reduced-motion: reduce)');
  function mount(el){
    let backend,soft=false,mesh,previous='',replay='',angle=0,zoom=1;
    let yaw=0,pitch=0,spread=0,frame=0,last=0,drag=null,spinning=false;
    let begin=0,from=0,to=0,duration=0,yawStart=0,yawEnd=0;
    function init(){
      // If a GPU fails after the context is reserved, use another surface
      // for the CPU mesh. Preserve the original focus and control bindings.
      try {backend=gpu(el)} catch {backend=null}
      soft=!backend;
      if(soft){
        backend=software(el);
        if(!backend){
          const spare=document.createElement('canvas');
          spare.setAttribute('aria-hidden','true');
          spare.style.cssText='position:absolute;inset:0;width:100%;height:100%;pointer-events:none';
          el.after(spare);
          const fallback=software(spare);
          if(!fallback){spare.remove();return}
          backend={upload:fallback.upload,draw(matrix,open,zoom){
            if(spare.width!==el.width)spare.width=el.width;
            if(spare.height!==el.height)spare.height=el.height;
            fallback.draw(matrix,open,zoom);
          },dispose(){spare.remove()}};
        }
      }
      if(mesh&&backend)backend.upload(mesh.buffer,mesh.count);
    }
    init();
    if(!backend)return ()=>{};
    function draw(){
      if(!mesh||!el.width||!el.height)return;
      const m=camera((yaw+30)*RAD,(pitch-12)*RAD,10*RAD);
      const half=1+spread*(mesh.right-mesh.left)*.5;
      // Frame both ends and the grips, even through an end-on rotation.
      const radius=mesh.radius;
      const near=Math.min(4,half*Math.abs(m[2])+radius*Math.sqrt(Math.max(0,1-m[2]*m[2])));
      const fx=half*Math.abs(m[0])+radius*Math.sqrt(Math.max(0,1-m[0]*m[0]));
      const fy=half*Math.abs(m[1])+radius*Math.sqrt(Math.max(0,1-m[1]*m[1]));
      const fit=Math.min(el.width/(2*fx),el.height/(2*fy))*(1-near/5)*.95;
      backend.draw(m,spread,fit*zoom);
    }
    function resize(){
      const w=el.clientWidth,h=el.clientHeight;
      if(!w||!h)return;
      const scale=Math.min(window.devicePixelRatio||1,(soft?800:1600)/w,(soft?520:1040)/h);
      const width=Math.round(w*scale),height=Math.round(h*scale);
      if(el.width!==width)el.width=width;
      if(el.height!==height)el.height=height;
      draw();
    }
    function tick(now){
      frame=0;
      const progress=!duration||reduce.matches?1:clamp((now-begin)/duration,0,1);
      const k=1-Math.pow(1-progress,3);
      spread=from+(to-from)*k;
      if(yawStart!==yawEnd){
        yaw=yawStart+(yawEnd-yawStart)*k;
        if(progress===1)yawStart=yawEnd;
      }
      if(spinning&&!drag&&last&&progress===1)yaw+=Math.min(50,now-last)*.041;
      last=now;
      draw();
      if(progress<1||spinning)frame=requestAnimationFrame(tick);
    }
    function sync(){
      const d=el.dataset;
      const key=[d.device,d.size,d.connector,d.capacity,d.tipOnly].join('/');
      const fresh=key!==previous;
      const nextAngle=Number(d.angle)||0, nextOpen=d.open==='true'?1:0;
      const reset=d.replay!==replay;
      const nextZoom=clamp(Number(d.zoom)||1,.67,2.1);
      spinning=d.spin==='true';
      if(fresh){
        mesh=geometry({device:d.device||'fixed',size:d.size||'',connector:d.connector||'',
          capacity:d.capacity||'',tipOnly:d.tipOnly==='true'});
        previous=key;
        backend.upload(mesh.buffer,mesh.count);
      }
      if(fresh||reset||to!==nextOpen||nextAngle!==angle){
        begin=performance.now();
        from=reset||fresh?1-nextOpen:spread;
        to=nextOpen;
        if(reset||fresh){
          yaw=nextAngle;pitch=0;
          yawStart=yaw-32;yawEnd=yaw;
        } else {
          yawStart=yaw; yawEnd=yaw+nextAngle-angle;
        }
        duration=reset||fresh?920:540;
        angle=nextAngle; replay=d.replay;
      }
      zoom=nextZoom;
      cancelAnimationFrame(frame);
      last=0;tick(performance.now());
    }
    function turn(x,y){
      yawStart=yawEnd=yaw+=x;
      pitch=(pitch+y)%360;
      draw();
    }
    function down(e){
      if(e.button!==0||drag)return;
      drag={id:e.pointerId,x:e.clientX,y:e.clientY};
      el.setPointerCapture(e.pointerId);
      el.style.cursor='grabbing';
    }
    function move(e){
      if(!drag||e.pointerId!==drag.id)return;
      const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
      drag.x=e.clientX;drag.y=e.clientY;
      turn(320*dx/Math.max(1,el.clientWidth),200*dy/Math.max(1,el.clientHeight));
    }
    function release(e){
      if(drag&&drag.id===e.pointerId){drag=null;el.style.cursor='grab'}
    }
    function keys(e){
      const delta={ArrowLeft:[-15,0],ArrowRight:[15,0],ArrowUp:[0,-15],ArrowDown:[0,15],Home:[-yaw,-pitch]}[e.key];
      if(!delta)return;
      e.preventDefault();turn(...delta);
    }
    const handlers={pointerdown:down,pointermove:move,pointerup:release,pointercancel:release,lostpointercapture:release,keydown:keys,
      webglcontextlost:e=>{e.preventDefault();cancelAnimationFrame(frame)},
      webglcontextrestored:()=>{if(backend.dispose)backend.dispose();init();resize();sync()}};
    for(const [event,fn] of Object.entries(handlers))el.addEventListener(event,fn);
    const attrs=new MutationObserver(sync),box=new ResizeObserver(resize);
    attrs.observe(el,{attributes:true,attributeFilter:['data-device','data-size','data-connector','data-capacity','data-tip-only','data-replay','data-open','data-angle','data-spin','data-zoom']});
    box.observe(el);
    resize();sync();
    return ()=>{
      cancelAnimationFrame(frame);box.disconnect();attrs.disconnect();
      for(const [event,fn] of Object.entries(handlers))el.removeEventListener(event,fn);
      if(backend.dispose)backend.dispose();
    };
  }
  let current,dispose;
  function attach(){
    const next=document.getElementById('gp-assembly');
    if(current===next)return;
    if(dispose)dispose();
    current=next;
    dispose=next?mount(next):null;
  }
  new MutationObserver(attach).observe(document.documentElement,{childList:true,subtree:true});
  attach();
})();
