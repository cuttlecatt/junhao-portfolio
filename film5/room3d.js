// Film 4 and Film 5 share a viewer for the original Blender renders.
// A 5 × 7 grid of camera angles gives the house and the rooms their drag and keyboard tilt.
document.querySelectorAll('.f5room, .house3d[data-dir]').forEach(box=>{
  const im=box.querySelector('img'), msg=box.querySelector('.hl'), dir=box.dataset.dir||'film5/room';
  const loadingMessage=msg?.textContent||'setting the room…';
  const TX=[-12,-6,0,6,12], TY=[-18,-12,-6,0,6,12,18];          // camera lean in degrees: TX towards the bottom/top, TY right/left
  const name=(x,y)=>`${dir}/r_${(x<0?'-':'+')+String(Math.abs(x)).padStart(2,'0')}_${(y<0?'-':'+')+String(Math.abs(y)).padStart(2,'0')}.webp`;
  const cache={}; let started=false, shown=false, cur='';
  let fx=3, fy=2, drag=null;                                    // grid position (column in TY, row in TX), fractional while dragging
  function load(){
    if(started) return; started=true;
    const order=[]; for(let r=0;r<TX.length;r++) for(let c=0;c<TY.length;c++) order.push([r,c]);
    order.sort((a,b)=>Math.hypot(a[0]-2,a[1]-3)-Math.hypot(b[0]-2,b[1]-3));   // the straight-down view first, then outwards
    const next=()=>{ if(!order.length) return; const [r,c]=order.shift(), src=name(TX[r],TY[c]), i=new Image();
      i.decoding='async'; i.onload=i.onerror=()=>{ cache[src]=i.complete&&i.naturalWidth>0; if(shown) show_(); next() }; i.src=src };
    for(let k=0;k<4;k++) next();                                // four at a time
  }
  function show_(){
    const r=Math.round(fy), c=Math.round(fx);
    let src=name(TX[r],TY[c]);
    if(!cache[src]){ // not here yet: the nearest view that is
      let best=null, bd=1e9; for(let i=0;i<TX.length;i++) for(let j=0;j<TY.length;j++){ const s=name(TX[i],TY[j]); if(cache[s]){ const d=Math.hypot(i-r,j-c); if(d<bd){bd=d; best=s} } }
      if(!best){ if(msg) msg.textContent=loadingMessage; return } src=best }
    if(msg) msg.textContent='';
    if(src!==cur){ cur=src; im.src=src }
  }
  box.addEventListener('pointerdown',e=>{ if(!shown||e.button!==0) return; e.preventDefault(); e.stopPropagation();
    drag={x:e.clientX,y:e.clientY,fx,fy}; box.setPointerCapture(e.pointerId); box.style.cursor='grabbing' });
  box.addEventListener('pointermove',e=>{ if(!drag) return; const s=box.getBoundingClientRect();
    fx=Math.max(0,Math.min(TY.length-1,drag.fx-(e.clientX-drag.x)/s.width*9));      // drag right: the room turns right
    fy=Math.max(0,Math.min(TX.length-1,drag.fy-(e.clientY-drag.y)/s.height*6));
    show_() });
  const up=()=>{ if(!drag) return; drag=null; fx=Math.round(fx); fy=Math.round(fy); box.style.cursor=''; show_() };
  box.addEventListener('pointerup',up); box.addEventListener('pointercancel',up);
  box.addEventListener('keydown',e=>{ const k={ArrowLeft:[1,0],ArrowRight:[-1,0],ArrowUp:[0,1],ArrowDown:[0,-1]}[e.key]; if(!k||!shown) return;
    e.preventDefault(); e.stopPropagation(); fx=Math.max(0,Math.min(TY.length-1,Math.round(fx)+k[0])); fy=Math.max(0,Math.min(TX.length-1,Math.round(fy)+k[1])); show_() });
  ['touchstart','touchmove'].forEach(t=>box.addEventListener(t,e=>e.stopPropagation(),{passive:true}));
  box.__room={ load, show(on){ shown=on; box.tabIndex=on?0:-1; if(on){ load(); fx=3; fy=2; show_() } } };
  if(box.classList.contains('house3d')){
    const film=box.closest('.pg');
    const sync=()=>{
      const visible=film.classList.contains('on')&&box.style.visibility!=='hidden';
      if(visible!==shown) box.__room.show(visible);
    };
    const observer=new MutationObserver(sync);
    observer.observe(box,{attributes:true,attributeFilter:['style']});
    observer.observe(film,{attributes:true,attributeFilter:['class']});
    sync();
  }
});
