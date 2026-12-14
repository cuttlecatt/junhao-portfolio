// game 1: the November 6 tear-off calendar (Blender → glTF). It opens facing you; press and drag to turn it left or right.
// Its blue lines bend and wander off the edges a little, like the hand-drawn outline (描边扭曲) in Blender.
(()=>{
  const box=document.querySelector('.cal3d'); if(!box) return;
  const pg=box.closest('.pg'), cv=box.querySelector('canvas'), msg=box.querySelector('.hl');
  const CDN='https://cdn.jsdelivr.net/npm/three@0.147.0/';
  const need=(src,ok)=>ok()?Promise.resolve():new Promise((res,rej)=>{const s=document.createElement('script'); s.src=src; s.onload=res; s.onerror=()=>rej(new Error(src.split('/').pop())); document.head.appendChild(s)});
  const T_=()=>window.THREE;
  let started=false, R=null;
  // smooth, fixed wobble: two layers of 3D sine noise, like the large bend + small shake in Blender
  const wob=(x,y,z,f,s)=>{x*=f;y*=f;z*=f;
    const n=(a,b,c,k)=>Math.sin(a*1.31+b*.71+k)*Math.cos(b*1.13-c*.89+k*1.7)+.5*Math.sin(c*1.57+a*.93+k*2.3);
    return [n(x,y,z,s),n(y,z,x,s+3.1),n(z,x,y,s+6.7)]};
  const A1=.016, F1=1.6, A2=.0045, F2=7;   // world units; the calendar is 2 wide
  function lines(T,root){
    root.updateMatrixWorld(true);
    const out=[], v=new T.Vector3(), a=new T.Vector3(), b=new T.Vector3();
    root.traverse(o=>{ if(!o.isMesh||o.userData.back) return;
      const e=new T.EdgesGeometry(o.geometry,30).attributes.position.array;
      for(let k=0;k<e.length;k+=6){
        a.set(e[k],e[k+1],e[k+2]).applyMatrix4(o.matrixWorld); b.set(e[k+3],e[k+4],e[k+5]).applyMatrix4(o.matrixWorld);
        const n=Math.max(1,Math.ceil(a.distanceTo(b)/.025)); let px,py,pz;
        for(let j=0;j<=n;j++){
          v.lerpVectors(a,b,j/n);
          const w1=wob(v.x,v.y,v.z,F1,1.3), w2=wob(v.x,v.y,v.z,F2,4.9);
          const x=v.x+w1[0]*A1+w2[0]*A2, y=v.y+w1[1]*A1+w2[1]*A2, z=v.z+w1[2]*A1+w2[2]*A2;
          if(j) out.push(px,py,pz,x,y,z); px=x; py=y; pz=z;
        }
      }});
    const g=new T.LineSegmentsGeometry(); g.setPositions(new Float32Array(out));
    const m=new T.LineMaterial({color:0x181eb8,linewidth:1.8}), l=new T.LineSegments2(g,m); l.raycast=()=>{};
    return [l,m];
  }
  function size(){ if(!R) return; const s=box.getBoundingClientRect(), dpr=Math.min(devicePixelRatio||1,1.5);
    R.r.setPixelRatio(dpr); R.r.setSize(Math.max(1,s.width),Math.max(1,s.height),false);
    R.cam.aspect=Math.max(1,s.width)/Math.max(1,s.height); R.cam.updateProjectionMatrix();
    if(R.lm) R.lm.resolution.set(Math.max(1,s.width),Math.max(1,s.height)) }
  function start(){
    if(started) return; started=true;
    need(CDN+'build/three.min.js',()=>T_())
      .then(()=>Promise.all([need(CDN+'examples/js/loaders/GLTFLoader.js',()=>T_().GLTFLoader),need(CDN+'examples/js/controls/OrbitControls.js',()=>T_().OrbitControls),
        need(CDN+'examples/js/lines/LineSegmentsGeometry.js',()=>T_().LineSegmentsGeometry),need(CDN+'examples/js/lines/LineMaterial.js',()=>T_().LineMaterial)]))
      .then(()=>need(CDN+'examples/js/lines/LineSegments2.js',()=>T_().LineSegments2)).then(()=>{
      const T=THREE, r=new T.WebGLRenderer({canvas:cv,antialias:true,alpha:true}); r.setClearColor(0,0); r.outputEncoding=T.sRGBEncoding;
      const sc=new T.Scene(), cam=new T.PerspectiveCamera(26,1,.05,200);
      sc.add(new T.HemisphereLight(0xffffff,0xc2ccd4,.55)); const sun=new T.DirectionalLight(0xfff0dc,.85); sun.position.set(-6,14,9); sc.add(sun); sc.add(new T.AmbientLight(0xffffff,.15));
      const gm=new T.DataTexture(new Uint8Array([150,150,150,255,255,255,255,255]),2,1); gm.minFilter=gm.magFilter=T.NearestFilter; gm.needsUpdate=true;
      const ctl=new T.OrbitControls(cam,cv); ctl.enableZoom=false; ctl.enablePan=false; ctl.enableDamping=true; ctl.dampingFactor=.08;
      ctl.autoRotate=false;
            R={r,sc,cam,ctl}; size();
      new T.GLTFLoader().load('game1/calendar.wasm',g=>{
        const m=g.scene;
        m.traverse(o=>{ if(!o.isMesh) return; const s=o.material, back=/page_back/.test(s.name);
          if(s.map){ s.map.anisotropy=r.capabilities.getMaxAnisotropy() }
          o.material=new T.MeshToonMaterial({color:s.color,map:s.map||null,gradientMap:gm,side:T.FrontSide,polygonOffset:true,polygonOffsetFactor:1,polygonOffsetUnits:1});
          o.userData.back=back });
        m.rotation.x=Math.PI/2; m.updateMatrixWorld(true);   // stand the pad up: page faces the camera, its top points up, so turning spins it about its own upright axis
        const bb=new T.Box3().setFromObject(m), c=bb.getCenter(new T.Vector3()), sz=bb.getSize(new T.Vector3());
        m.position.sub(c); sc.add(m);
        const [ln,lm]=lines(T,m); R.lm=lm; sc.add(ln); size();
        const dist=(sz.y/2)/Math.tan(cam.fov*Math.PI/360)/.9;   // the calendar fills about 90% of the height
        cam.position.set(0,0,dist); ctl.target.set(0,0,0);   // straight on, face to face
        cam.near=dist/100; cam.far=dist*10; cam.updateProjectionMatrix(); ctl.update();
        const pol=ctl.getPolarAngle(); ctl.minPolarAngle=ctl.maxPolarAngle=pol;   // keep this height: dragging only swings it left and right
        msg.textContent='';
      },ev=>{if(ev.total) msg.textContent=`tearing off the page… ${Math.round(ev.loaded/ev.total*100)}%`},()=>{msg.textContent='the 3D model could not load'});
      let lastR=0; (function loop(now){requestAnimationFrame(loop); if(!pg.classList.contains('on')||box.style.visibility==='hidden'||now-lastR<32) return; lastR=now; ctl.update(); r.render(sc,cam)})(0);   // only while game 1 is on screen, at about 30 fps
      addEventListener('resize',size); new ResizeObserver(size).observe(box);
    }).catch(e=>{msg.textContent='the 3D model could not load ('+e.message+')'});
  }
  const go=()=>{ if(pg.classList.contains('on')) start() };
  new MutationObserver(go).observe(pg,{attributes:true,attributeFilter:['class']}); go();
  ['touchstart','touchmove'].forEach(t=>box.addEventListener(t,e=>e.stopPropagation(),{passive:true}));
})();
