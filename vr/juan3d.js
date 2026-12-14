// VR 4: Juan (胡安新发.blend → glTF) standing inside the ball. He fades in once the plates have rolled away,
// and turns with the ball when it is dragged. Plain shading with his own textures (tunic recoloured red at export).
(()=>{
  const box=document.querySelector('.vrball'); if(!box) return;
  const pg=box.closest('.pg'), cv=box.querySelector('canvas.juan'); if(!cv) return;
  const CDN='https://cdn.jsdelivr.net/npm/three@0.147.0/';
  const need=(src,ok)=>ok()?Promise.resolve():new Promise((res,rej)=>{const s=document.createElement('script'); s.src=src; s.onload=res; s.onerror=()=>rej(new Error(src.split('/').pop())); document.head.appendChild(s)});
  const T_=()=>window.THREE;
  let started=false, R=null;
  function size(){ if(!R) return; const w=Math.max(1,box.clientWidth), dpr=Math.min(devicePixelRatio||1,2);
    R.r.setPixelRatio(dpr); R.r.setSize(w,w,false) }
  function start(){
    if(started) return; started=true;
    need(CDN+'build/three.min.js',()=>T_()).then(()=>need(CDN+'examples/js/loaders/GLTFLoader.js',()=>T_().GLTFLoader)).then(()=>{
      const T=THREE, r=new T.WebGLRenderer({canvas:cv,antialias:true,alpha:true}); r.setClearColor(0,0); r.outputEncoding=T.sRGBEncoding;
      const sc=new T.Scene(), cam=new T.PerspectiveCamera(24,1,.05,100);
      sc.add(new T.HemisphereLight(0xffffff,0xc2ccd4,.6)); const sun=new T.DirectionalLight(0xfff0dc,.9); sun.position.set(-3,5,6); sc.add(sun); sc.add(new T.AmbientLight(0xffffff,.2));
      const turn=new T.Group(); sc.add(turn);
      R={r,sc,cam,turn}; size();
      new T.GLTFLoader().load('vr/juan.wasm',g=>{
        const m=g.scene;
        m.traverse(o=>{ if(!o.isMesh) return; const s=o.material;   // his own textured materials, plain shading
          if(s.map) s.map.anisotropy=r.capabilities.getMaxAnisotropy(); s.metalness=0; s.roughness=Math.max(.6,s.roughness) });
        const bb=new T.Box3().setFromObject(m), c=bb.getCenter(new T.Vector3()), sz=bb.getSize(new T.Vector3());
        m.position.sub(c); turn.add(m);
        const dist=(sz.y/2)/Math.tan(cam.fov*Math.PI/360)/.86;   // he fills most of the ball's height
        cam.position.set(0,sz.y*.04,dist); cam.lookAt(0,0,0); cam.near=dist/50; cam.far=dist*5; cam.updateProjectionMatrix();
        R.h=sz.y; R.ok=true;
      });
      (function loop(){requestAnimationFrame(loop); const k=(window.__vr4||0)*(1-(window.__vr6||0));   // VR 6 leaves the ball blank
        cv.style.opacity=String(k); if(!R.ok||k<.01||!pg.classList.contains('on')) return;
        const rot=window.__vrRot?window.__vrRot():[0,0];
        turn.rotation.set(-rot[1]*.6,rot[0],0); turn.position.y=(1-k)*-.3*R.h;   // follows the ball; rises into place as it fades in
        r.render(sc,cam)})();
      addEventListener('resize',size); new ResizeObserver(size).observe(box);
    }).catch(()=>{});
  }
  const go=()=>{ if(pg.classList.contains('on')) start() };
  new MutationObserver(go).observe(pg,{attributes:true,attributeFilter:['class']}); go();
})();
