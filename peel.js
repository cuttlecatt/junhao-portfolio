// Home ⇄ Film transition: the cheering sticker is peeled off the calendar (WebGL curl, satin back,
// soft shadow — after the idea in CatsJuice/sticker-forge), lifts, and zooms up to cover the screen.
(() => {
  const art = document.getElementById('art');
  const AX = (() => { const l = Math.hypot(0.75, 1); return [0.75 / l, 1 / l]; })(); // peel from the bottom-right corner
  const R = 26;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // one sticker per page: which home-page sticker peels off, its size, its most solid point and clear radius, its texture
  const STICKERS = {
    film: { g: 'L30', W: 309, H: 295, PIV: [21.5, 69.5], DEEP: 28, src: 'layers/sticker-hi.png' },
    game: { g: 'L32', W: 275, H: 308, PIV: [-26.5, -39], DEEP: 24, src: 'layers/sticker-game-hi.png' },
    vr:   { g: 'L34', W: 289, H: 281, PIV: [6.5, -44.5], DEEP: 26, src: 'layers/sticker-vr-hi.png' },
  };
  let group, el, W, H, PIV, DEEP, FMAX, tex, texReady;
  function use(name) {
    const c = STICKERS[name]; group = [...document.querySelectorAll(`[data-g="${c.g}"]`)];
    el = group.find(e => !e.classList.contains('sh')); ({ W, H, PIV, DEEP } = c);
    FMAX = W / 2 * AX[0] + H / 2 * AX[1]; tex = c.tex; texReady = c.ready;
  }
  const page = () => { const h = location.hash.slice(1); return document.getElementById('pg-'+h)?.classList.contains('pg') ? h : ''; };
  let shown = page();
  showPage(shown, true);

  // ---------- WebGL ----------
  const cv = document.createElement('canvas');
  cv.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:100;display:none';
  document.body.appendChild(cv);
  let gl = null;
  try { gl = cv.getContext('webgl2', { premultipliedAlpha: true, alpha: true, antialias: true }); } catch (e) {}
  let prog, U = {}, count = 0;
  if (gl) {
    const vs = `#version 300 es
      in vec2 aPos;
      uniform vec2 uAxis, uCenter, uView, uPiv, uSize;
      uniform float uFold, uR, uScale, uRot, uLift, uShadow, uSX;
      out vec2 vUv; out vec3 vN; out float vZ;
      void main(){
        vec2 p = aPos * uSize * (uShadow > .5 ? 1.12 : 1.);
        vUv = p / uSize + .5;
        float u = dot(p, uAxis) - uFold; vec2 base = p - uAxis * u;
        float along = u, z = 0.; vec3 n = vec3(0., 0., 1.);
        if (u > 0.) {
          const float TM = 1.95;                       // max bend (~112°): the flap stands up, it does not fold flat
          float m = TM * uR;
          if (u < m) { float th = u / uR; along = uR * sin(th); z = uR * (1. - cos(th)); n = vec3(-sin(th) * uAxis, cos(th)); }
          else { float r = u - m; along = uR * sin(TM) + r * cos(TM); z = uR * (1. - cos(TM)) + r * sin(TM); n = vec3(-sin(TM) * uAxis, cos(TM)); }
        }
        vec2 q = base + uAxis * along - uPiv;
        q.x *= uSX;                                  // card flip: x squashes through 0 and mirrors, showing the back
        float c = cos(uRot), s = sin(uRot); mat2 Rm = mat2(c, s, -s, c);
        q = Rm * q * uScale; n.xy = Rm * n.xy;
        z = z * uScale + uLift;
        vec2 scr = uCenter + q;
        if (uShadow > .5) scr += vec2(.14, .32) * z;
        vec2 ndc = vec2(scr.x / uView.x * 2. - 1., 1. - scr.y / uView.y * 2.);
        float w = uShadow > .5 ? 1. : 1. - z / 3000.;
        float d = uShadow > .5 ? .99 : -z / 4000.;
        gl_Position = vec4(ndc, d * w, w);
        vN = n; vZ = z;
      }`;
    const fs = `#version 300 es
      precision highp float;
      in vec2 vUv; in vec3 vN; in float vZ;
      uniform sampler2D uTex; uniform float uShadow, uShadowA, uAlpha; uniform bool uFlip;
      out vec4 o;
      void main(){
        if (uShadow > .5) {
          vec2 e = step(vec2(0.), vUv) * step(vUv, vec2(1.));
          float a = texture(uTex, vUv, min(1.4 + vZ / 40., 3.5)).a;
          a = clamp((a - .08) / .92, 0., 1.) * e.x * e.y * exp(-vZ / 55.);
          o = vec4(0., .07, .78, 1.) * a * uShadowA * uAlpha; return;
        }
        vec4 t = texture(uTex, vUv);
        if (t.a < .02) discard;
        bool front = gl_FrontFacing != uFlip;
        vec3 N = normalize(vN); if (!front) N = -N;
        vec3 L = normalize(vec3(-.4, -.6, .7));
        float diff = dot(N, L) * .5 + .5;          // soft wrap lighting
        float spec = pow(max(dot(N, normalize(L + vec3(0., 0., 1.))), 0.), 24.);
        vec3 col = front ? t.rgb * (.49 + .6 * diff) + spec * .25 * (1. - N.z) * t.a
                         : vec3(0., .184, .655) * t.a * mix(1., .8 + .25 * diff, 1. - abs(N.z)) + spec * .18 * (1. - abs(N.z)) * t.a;
        o = vec4(col, t.a) * uAlpha;
      }`;
    const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
    try {
      prog = gl.createProgram();
      gl.attachShader(prog, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, fs));
      gl.linkProgram(prog);
      if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(prog));
      ['uSX','uAxis','uCenter','uView','uPiv','uSize','uFold','uR','uScale','uRot','uLift','uShadow','uShadowA','uAlpha','uFlip','uTex']
        .forEach(n => U[n] = gl.getUniformLocation(prog, n));
      // dense grid so the curl stays smooth
      const N = 90, pos = [], idx = [];
      for (let j = 0; j <= N; j++) for (let i = 0; i <= N; i++) pos.push(i / N - .5, j / N - .5);
      for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
        const a = j * (N + 1) + i, b = a + 1, c = a + N + 1, d = c + 1; idx.push(a, b, c, b, d, c);
      }
      count = idx.length;
      const vao = gl.createVertexArray(); gl.bindVertexArray(vao);
      const vb = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, vb); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(pos), gl.STATIC_DRAW);
      const loc = gl.getAttribLocation(prog, 'aPos'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
      const ib = gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint32Array(idx), gl.STATIC_DRAW);
      Object.values(STICKERS).forEach(c => {
        c.tex = gl.createTexture();
        c.ready = new Promise((res, rej) => {
          const im = new Image();
          im.onload = () => { try {
            gl.bindTexture(gl.TEXTURE_2D, c.tex);
            gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
            gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im);
            gl.generateMipmap(gl.TEXTURE_2D);
            gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
            gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
            gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
            gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
            res(); } catch (e) { rej(e); }
          };
          im.onerror = rej; im.src = c.src;
        });
        c.ready.catch(() => {});
      });
    } catch (e) { console.warn('sticker peel disabled:', e); gl = null; }
  }

  let vw = 0, vh = 0;
  function sizeCanvas() {
    const dpr = Math.min(devicePixelRatio || 1, 2);
    vw = innerWidth; vh = innerHeight;
    cv.width = Math.round(vw * dpr); cv.height = Math.round(vh * dpr);
    gl.viewport(0, 0, cv.width, cv.height);
  }
  function draw(s) {
    const f = (s.fill || 0) * s.alpha;                    // solid Klein blue behind the zooming back, so no gaps show between the arms
    gl.clearColor(0, .184 * f, .655 * f, f); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.useProgram(prog);
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    gl.disable(gl.CULL_FACE);
    gl.uniform2f(U.uAxis, AX[0], AX[1]); gl.uniform2f(U.uView, vw, vh); gl.uniform2f(U.uPiv, PIV[0], PIV[1]);
    gl.uniform2f(U.uSize, W, H); gl.uniform2f(U.uCenter, s.cx, s.cy);
    gl.uniform1f(U.uFold, s.fold); gl.uniform1f(U.uR, R); gl.uniform1f(U.uScale, s.scale);
    gl.uniform1f(U.uRot, s.rot); gl.uniform1f(U.uSX, Math.cos(s.flip || 0)); gl.uniform1f(U.uLift, s.lift);
    gl.uniform1f(U.uShadowA, s.shadowA); gl.uniform1f(U.uAlpha, s.alpha); gl.uniform1i(U.uFlip, 1);
    gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tex); gl.uniform1i(U.uTex, 0);
    if (s.shadowA > 0.001) { gl.disable(gl.DEPTH_TEST); gl.uniform1f(U.uShadow, 1); gl.drawElements(gl.TRIANGLES, count, gl.UNSIGNED_INT, 0); }
    gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL); gl.uniform1f(U.uShadow, 0);
    gl.drawElements(gl.TRIANGLES, count, gl.UNSIGNED_INT, 0);
  }

  // ---------- timing helpers ----------
  const tween = (ms, f) => new Promise(res => { const t0 = performance.now();
    const k = now => { const t = Math.min(1, (now - t0) / ms); f(t); t < 1 ? requestAnimationFrame(k) : res(); }; requestAnimationFrame(k); });
  const io = t => t < .5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2;
  const out = t => 1 - (1 - t) ** 3;
  const back = t => { const c = 1.6; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2; };
  const lerp = (a, b, t) => a + (b - a) * t;
  const zoom = (a, b, t) => a * Math.pow(b / a, t);       // even-feeling scale change

  function home() {                                       // sticker's resting place on screen
    const r = art.getBoundingClientRect(), s = r.width / 1920;
    const cx = r.left + (el.offsetLeft + W / 2) * s, cy = r.top + (el.offsetTop + H / 2) * s;
    return { s, cx: cx + PIV[0] * s, cy: cy + PIV[1] * s };
  }
  const hideSticker = on => group.forEach(e => { e.classList.remove('up'); e.style.visibility = on ? 'hidden' : ''; });

  async function peelOut(name) {
    use(name); await texReady; sizeCanvas();
    const h = home(), cover = Math.hypot(vw, vh) / 2 / DEEP * 1.1, flat = FMAX + R * 4;
    let st = { cx: h.cx, cy: h.cy, scale: h.s, rot: 0, lift: 0, fold: flat, shadowA: .45, alpha: 1 };
    draw(st); cv.style.display = 'block'; hideSticker(true);
    const fA = FMAX - 1.1 * FMAX;                          // peel a little past the middle
    await tween(700, t => { const k = io(t); st.fold = lerp(FMAX, fA, k); st.lift = 4 * k; draw(st); });
    await tween(560, t => { const k = io(t); st.lift = lerp(4, 70, out(t));   // pulled off, springs flat and turns over
      st.fold = lerp(fA, flat, out(Math.min(1, t * 1.6))); st.flip = Math.PI * k;
      st.scale = h.s * (1 + .18 * out(t)); st.rot = -.12 * out(t); draw(st); });
    const s1 = st.scale;
    await tween(620, t => { const k = t * t; st.scale = zoom(s1, cover, k);   // the plain back grows to fill the screen
      st.cx = lerp(h.cx, vw / 2, io(t)); st.cy = lerp(h.cy, vh / 2, io(t));
      st.rot = lerp(-.12, -.03, t); st.shadowA = .45 * (1 - t); st.fill = io(Math.max(0, (t - .55) / .45)); draw(st); });
    st.fill = 1; showPage(name, true); hideSticker(false);
    await tween(320, t => { st.scale = cover * (1 + .3 * t); st.alpha = 1 - out(t); draw(st); });
    cv.style.display = 'none';
  }

  async function stickBack(name) {
    use(name); await texReady; sizeCanvas();
    const h = home(), cover = Math.hypot(vw, vh) / 2 / DEEP * 1.1, flat = FMAX + R * 4, s1 = h.s * 1.18;
    let st = { cx: vw / 2, cy: vh / 2, scale: cover * 1.3, rot: -.03, lift: 70, fold: flat, shadowA: 0, alpha: 0, flip: Math.PI, fill: 1 };
    draw(st); cv.style.display = 'block';
    await tween(300, t => { st.scale = cover * (1.3 - .3 * out(t)); st.alpha = out(t); draw(st); });
    showPage('', true); hideSticker(true);
    const fC = FMAX - .45 * FMAX;                          // the corner curls up a little as it comes down
    await tween(620, t => { const k = out(t); st.scale = zoom(cover, s1, k);
      st.cx = lerp(vw / 2, h.cx, io(t)); st.cy = lerp(vh / 2, h.cy, io(t));
      st.fill = 1 - io(Math.min(1, t / .45)); st.rot = lerp(-.03, -.12, t); st.shadowA = .45 * t; st.flip = Math.PI * (1 - io(Math.max(0, (t - .35) / .65)));
      st.fold = lerp(flat, fC, Math.max(0, (t - .6) / .4)); draw(st); });
    await tween(420, t => { const k = back(t); st.scale = lerp(s1, h.s, k); st.lift = lerp(70, 0, out(t));
      st.rot = lerp(-.12, 0, k); st.fold = lerp(fC, flat, io(t)); draw(st); });
    hideSticker(false); cv.style.display = 'none';
  }

  let busy = false;
  async function sync() {
    if (busy) return;
    const want = page(); if (want === shown) return;
    busy = true;
    try {
      if (!gl || reduce || (want && shown) || !STICKERS[want || shown]) showPage(want);
      else if (want) await peelOut(want);
      else await stickBack(shown);
    } catch (e) { console.warn(e); showPage(want, true); if (group) hideSticker(false); cv.style.display = 'none'; }
    shown = want; busy = false; sync();
  }
  addEventListener('hashchange', sync);
})();
