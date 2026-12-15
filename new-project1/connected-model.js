(() => {
  const page = document.getElementById('pg-new-project1');
  const model = page.querySelector('.project-model');
  const poster = model.querySelector('.project-model-render');
  const motion = model.querySelector('.project-model-motion');
  const screenDevice = model.querySelector('.project-screen-device');
  const cubeDevice = model.querySelector('.project-cube-device');
  const screenImage = screenDevice.querySelector('.project-screen-render');
  const image = cubeDevice.querySelector('.project-cube-render');
  const cable = model.querySelector('.project-cable-render');
  const cablePaint = cable.getContext('2d');
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  const cube = model.querySelector('.project-cube');
  const display = model.querySelector('.project-screen-copy');
  const credits = display.querySelector('.project-screen-credits');
  const frameCount = 24;
  const scriptUrl = new URL(document.currentScript.src);
  const assetRoot = new URL('connected-model/', scriptUrl);
  const content = [
    {
      image: '../isometric-puzzle-reference.png',
      position: '50% 39%',
      title: 'An Isometric Puzzle Game',
      credits: 'Maxine, Eunia & Leo',
      text: 'Players explore a space, interpret the clues they find, and piece together what happened.'
    },
    {
      image: '../how-it-plays-reference.jpg',
      title: 'How It Plays',
      text: 'Notice details, connect clues, and rethink what happened. We want to test how flat images can change the way players read a 3D space.'
    },
    {
      image: '../visual-direction-reference.jpg',
      title: 'Visual Direction',
      text: 'We’re drawn to retro-futurist design and occult imagery. Disco Elysium is a key reference for painterly spaces that hint at a wider history.'
    },
    {
      image: '../memory-and-truth-reference.jpg',
      title: 'Memory & Truth',
      text: 'What do people remember, forget, or pass on? We’re considering a real historical event to explore how memory shapes belief.'
    }
  ];
  const frames = new Map();
  let angle = 0, shownFrame = 0, activeFace, drag, projection, projectionPending;
  let imagePanels;
  let layout, stagePending, motionFrame = 0, motionStart, width, height, cableBounds;

  function renderAsset(name) {
    const url = new URL(name, assetRoot);
    url.search = scriptUrl.search;
    return url;
  }

  function devicePose(device, pivot, time, period, phase, amplitude) {
    const rhythm = time === null ? 0 : time * 2 * Math.PI / period + phase;
    const x = time === null ? 0 : amplitude * .22 * Math.sin(rhythm + .8);
    const y = -amplitude * Math.sin(rhythm);
    const tilt = time === null ? 0 : amplitude * .0018 * Math.sin(rhythm + .6);
    device.style.transform = `translate(${x}px,${y}px) rotate(${tilt}rad)`;
    return { x, y, tilt, cx: pivot[0] * width, cy: pivot[1] * height };
  }

  function anchorShift(anchor, pose) {
    const x = anchor[0] * width - pose.cx;
    const y = anchor[1] * height - pose.cy;
    const cos = Math.cos(pose.tilt), sin = Math.sin(pose.tilt);
    return [pose.x + x * (cos - 1) - y * sin, pose.y + x * sin + y * (cos - 1)];
  }

  function paintMotion(time) {
    const screen = devicePose(screenDevice, layout.screenPivot, time, 7600, 0, Math.min(4, height * .007));
    const block = devicePose(cubeDevice, layout.cubePivot, time, 5200, .9, Math.min(6, height * .01));
    const knots = layout.cable;
    const from = anchorShift(knots[0][0], screen);
    const to = anchorShift(knots.at(-1)[0], block);
    const bow = time === null ? 0 : Math.sin(time * 2 * Math.PI / 9100) * Math.min(2.5, height * .004);
    // Blend the two moving anchors along the original Bézier cable. The extra sway falls to zero at both plugs.
    const points = knots.map((knot, index) => {
      const t = index / (knots.length - 1);
      const x = from[0] * (1 - t) + to[0] * t;
      const y = from[1] * (1 - t) + to[1] * t + bow * Math.sin(Math.PI * t);
      return knot.map(([px, py]) => [px * width + x, py * height + y]);
    });
    cablePaint.clearRect(...cableBounds);
    cablePaint.beginPath();
    cablePaint.moveTo(...points[0][0]);
    for (let i = 1; i < points.length; i++) {
      cablePaint.bezierCurveTo(...points[i - 1][2], ...points[i][1], ...points[i][0]);
    }
    cablePaint.lineCap = 'round';
    cablePaint.strokeStyle = '#191720';
    cablePaint.lineWidth = Math.max(2, width * .0096);
    cablePaint.stroke();
    cablePaint.strokeStyle = '#332f39';
    cablePaint.lineWidth *= .64;
    cablePaint.stroke();
  }

  function tickMotion(now) {
    paintMotion(now - motionStart);
    motionFrame = requestAnimationFrame(tickMotion);
  }

  function syncMotion() {
    cancelAnimationFrame(motionFrame);
    motionFrame = 0;
    if (!layout || document.hidden || !page.classList.contains('on')) return;
    motionStart = performance.now();
    paintMotion(reducedMotion.matches ? null : 0);
    if (!reducedMotion.matches) motionFrame = requestAnimationFrame(tickMotion);
  }

  function fitModel() {
    placeContent();
    if (!layout) return;
    width = model.clientWidth;
    height = model.clientHeight;
    const cablePoints = layout.cable.flat();
    const xs = cablePoints.map(point => point[0] * width);
    const ys = cablePoints.map(point => point[1] * height);
    const left = Math.floor(Math.min(...xs)) - 18;
    const top = Math.floor(Math.min(...ys)) - 18;
    const cableWidth = Math.ceil(Math.max(...xs)) + 18 - left;
    const cableHeight = Math.ceil(Math.max(...ys)) + 18 - top;
    cableBounds = [left, top, cableWidth, cableHeight];
    Object.assign(cable.style, {
      left: `${left}px`, top: `${top}px`, width: `${cableWidth}px`, height: `${cableHeight}px`
    });
    const density = Math.min(devicePixelRatio || 1, 1.5);
    cable.width = Math.round(cableWidth * density);
    cable.height = Math.round(cableHeight * density);
    cablePaint.setTransform(density, 0, 0, density, -left * density, -top * density);
    paintMotion(motionFrame ? performance.now() - motionStart : null);
  }

  function prepareStage() {
    if (layout || stagePending || !cablePaint) return;
    stagePending = true;
    screenImage.src = renderAsset('screen.webp');
    const motionData = fetch(renderAsset('motion.json')).then(response => response.ok ? response.json() : null);
    Promise.all([loadFrame(0), screenImage.decode(), motionData]).then(([src, , data]) => {
      if (!src || !data?.cable?.length) return;
      layout = data;
      screenDevice.style.transformOrigin = data.screenPivot.map(p => `${p * 100}%`).join(' ');
      cubeDevice.style.transformOrigin = data.cubePivot.map(p => `${p * 100}%`).join(' ');
      image.src = src;
      fitModel();
      motion.hidden = false;
      poster.hidden = true;
      syncMotion();
    }).catch(() => {}).finally(() => { stagePending = false; });
  }

  function paintInkGrid() {
    const canvas = document.createElement('canvas');
    canvas.width = canvas.height = 720;
    const ink = canvas.getContext('2d');
    ink.scale(2, 2);
    ink.strokeStyle = '#2521ad';
    ink.lineWidth = 2;
    ink.lineCap = 'round';
    for (const division of [120, 240]) {
      for (const vertical of [true, false]) {
        ink.beginPath();
        for (let point = 0; point <= 36; point++) {
          const along = 5 + point * 350 / 36;
          const phase = along + division + (vertical ? 19 : 0);
          const across = division + 1.7 * Math.sin(phase * .053) + .6 * Math.sin(phase * .123);
          const x = vertical ? across : along;
          const y = vertical ? along : across;
          if (point === 0) ink.moveTo(x, y);
          else ink.lineTo(x, y);
        }
        ink.stroke();
      }
    }
    model.style.setProperty('--project-ink-grid', `url(${canvas.toDataURL()})`);
  }

  function prepareContent() {
    if (projection || projectionPending) return;
    projectionPending = true;
    fetch(renderAsset('projection.json'), { cache: 'no-cache' })
      .then(response => response.ok ? response.json() : null)
      .then(data => {
        if (data?.frames?.length !== frameCount || data.frames[0]?.faces?.length !== content.length) return;
        paintInkGrid();
        imagePanels = content.map(face => {
          const panel = document.createElement('div');
          panel.className = 'project-cube-face';
          const sticker = new Image();
          sticker.className = 'project-cube-art';
          if (face.position) sticker.style.objectPosition = face.position;
          sticker.src = new URL(face.image, assetRoot);
          sticker.alt = '';
          sticker.draggable = false;
          panel.append(sticker);
          cubeDevice.insertBefore(panel, cube);
          return panel;
        });
        projection = data;
        placeContent();
      })
      .catch(() => {})
      .finally(() => { projectionPending = false; });
  }

  function placeOnPlane(element, plane, width, height) {
    const [[x0, y0], [x1, y1], [x2, y2]] = plane;
    const w = model.clientWidth, h = model.clientHeight;
    element.style.transform = `matrix(${(x1 - x0) * w / width},${(y1 - y0) * h / width},${(x2 - x0) * w / height},${(y2 - y0) * h / height},${x0 * w},${y0 * h})`;
  }

  function placeContent() {
    if (!projection) return;
    placeOnPlane(display, projection.screen, 360, 300);
    const { active, faces } = projection.frames[shownFrame];
    for (const [index, panel] of imagePanels.entries()) {
      panel.hidden = !faces[index];
      if (faces[index]) placeOnPlane(panel, faces[index], 360, 360);
    }
    if (active !== activeFace) {
      activeFace = active;
      const face = content[active];
      display.querySelector('h2').textContent = face.title;
      credits.textContent = face.credits ?? '';
      credits.hidden = !face.credits;
      display.querySelector('.project-screen-description').textContent = face.text;
    }
  }

  function loadFrame(index) {
    if (!frames.has(index)) {
      const frame = new Image();
      frame.src = renderAsset(String(index).padStart(2, '0') + '.webp');
      frames.set(index, frame.decode().then(() => frame.src).catch(() => {
        frames.delete(index);
        return null;
      }));
    }
    return frames.get(index);
  }

  function showFrame(index) {
    angle = ((index % frameCount) + frameCount) % frameCount;
    const requested = angle;
    prepareContent();
    if (requested === shownFrame) return;
    loadFrame(requested).then(src => {
      if (!src || angle !== requested || requested === shownFrame) return;
      shownFrame = requested;
      image.src = src;
      cube.setAttribute('aria-valuenow', requested * 15);
      placeContent();
    });
  }

  function showWhenVisible() {
    if (page.classList.contains('on')) {
      prepareContent();
      prepareStage();
    }
    syncMotion();
  }

  function preloadFrames() {
    for (let offset = 1; offset <= frameCount / 2; offset++) {
      loadFrame((angle + offset) % frameCount);
      loadFrame((angle - offset + frameCount) % frameCount);
    }
  }

  cube.addEventListener('pointerenter', preloadFrames, { once: true });
  cube.addEventListener('focus', preloadFrames, { once: true });
  cube.addEventListener('pointerdown', event => {
    if (!event.isPrimary || event.button !== 0) return;
    event.stopPropagation();
    cube.setPointerCapture(event.pointerId);
    drag = { id: event.pointerId, y: event.clientY, start: angle };
    preloadFrames();
  });
  cube.addEventListener('pointermove', event => {
    if (event.pointerId !== drag?.id) return;
    const pixelsPerFrame = Math.max(7, cube.clientHeight / 20);
    const steps = Math.round((drag.y - event.clientY) / pixelsPerFrame);
    showFrame(drag.start + steps);
  });
  cube.addEventListener('lostpointercapture', () => { drag = null; });
  cube.addEventListener('keydown', event => {
    const turns = { ArrowUp: 1, ArrowDown: -1, ArrowRight: 1, ArrowLeft: -1 };
    if (event.key === 'Home') showFrame(0);
    else if (event.key === 'End') showFrame(frameCount - 1);
    else if (Object.hasOwn(turns, event.key)) showFrame(angle + turns[event.key]);
    else return;
    event.preventDefault();
  });

  new MutationObserver(showWhenVisible).observe(page, { attributes: true, attributeFilter: ['class'] });
  new ResizeObserver(fitModel).observe(model);
  reducedMotion.addEventListener('change', syncMotion);
  document.addEventListener('visibilitychange', syncMotion);
  showWhenVisible();
})();
