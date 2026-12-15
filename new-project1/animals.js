(() => {
  const page = document.getElementById('pg-new-project1');
  const canvas = page?.querySelector('.project-animals');
  const context = canvas?.getContext('2d');
  if (!context) return;

  const assetRoot = document.currentScript.src;
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  const art = [
    { file: 'jellyfish.png', solidWidth: .71, solidHeight: .67 },
    { file: 'octopus.png', solidWidth: .72, solidHeight: .73 },
    { file: 'horse.png', solidWidth: .78, solidHeight: .69 }
  ];
  let sprites = [], animals = [], loading, width = 0, height = 0;
  let frame = 0, lastTime = 0, elapsed = 0;

  const clamp = (value, min, max) => Math.max(min, Math.min(value, max));

  function layOut() {
    width = page.clientWidth;
    height = page.clientHeight;
    if (!width || !height || !sprites.length) return;
    const dpr = Math.min(devicePixelRatio || 1, 1.5);
    canvas.width = Math.round(width * dpr);
    canvas.height = Math.round(height * dpr);
    context.setTransform(dpr, 0, 0, dpr, 0, 0);

    const count = clamp(Math.round(width * height / 90000), 6, 12);
    const columns = Math.min(count, Math.ceil(Math.sqrt(count * width / height)));
    const rows = Math.ceil(count / columns);
    const cellWidth = width / columns, cellHeight = height / rows;

    animals = [];
    for (let index = 0; index < count; index++) {
      const sprite = sprites[index % sprites.length];
      const aspect = sprite.image.naturalWidth / sprite.image.naturalHeight;
      const w = Math.min(cellWidth * .82, cellHeight * .85 * aspect, width * .30, 170) * (.73 + Math.random() * .27);
      const h = w / aspect;
      const angle = Math.random() * Math.PI * 2;
      const speed = 24 + Math.random() * 28;
      const row = Math.floor(index / columns);
      const rowSize = Math.min(columns, count - row * columns);
      // The painted area is smaller than the transparent image and can turn freely.
      const rx = w * sprite.solidWidth / 2, ry = h * sprite.solidHeight / 2;
      const rim = Math.max(rx, ry);
      const mx = Math.min(width / 2, rim + 10);
      const my = Math.min(height / 2, rim + 14);
      const animal = {
        image: sprite.image, w, h, mx, my,
        x: (index % columns - (rowSize - 1) / 2) * cellWidth + width / 2,
        y: (row + .5) * cellHeight,
        vx: Math.cos(angle) * speed, vy: Math.sin(angle) * speed,
        rx, ry,
        angle: (Math.random() - .5) * .65,
        spin: (Math.random() - .5) * 1.2,
        nextHop: elapsed + 1.4 + index * .42 + Math.random()
      };
      // Scatter the stickers without starting them in a pile. A cell is a fallback in very tight layouts.
      for (let attempt = 0; attempt < 50; attempt++) {
        const x = mx + Math.random() * (width - 2 * mx);
        const y = my + Math.random() * (height - 2 * my);
        if (animals.some(b => Math.hypot((x - b.x) / (animal.rx + b.rx), (y - b.y) / (animal.ry + b.ry)) < 1.09)) continue;
        animal.x = x;
        animal.y = y;
        break;
      }
      animals.push(animal);
    }
    animals.forEach(keepOnScreen);
    draw();
  }

  function keepOnScreen(animal) {
    const { mx, my } = animal;
    const x = clamp(animal.x, mx, width - mx);
    const y = clamp(animal.y, my, height - my);
    if (x !== animal.x) animal.vx = (x > animal.x ? 1 : -1) * Math.abs(animal.vx);
    if (animal.y < my) animal.vy = Math.abs(animal.vy) * .55;
    if (animal.y > height - my) {
      if (animal.vy > 30) animal.spin += animal.vx * .012;
      animal.vy = animal.vy > 30 ? -animal.vy * .57 : 0;
      animal.vx *= .84;
      if (elapsed >= animal.nextHop && Math.abs(animal.vy) < 25) {
        lift(animal, .12 + Math.random() * .23);
      }
    }
    animal.x = x;
    animal.y = y;
  }

  function gravity() {
    return clamp(height * .49, 230, 520);
  }

  function lift(animal, rise, direction = Math.random() < .5 ? -1 : 1) {
    animal.vx = direction * (42 + Math.random() * 54);
    animal.vy = -Math.sqrt(2 * gravity() * height * rise);
    animal.spin = direction * (.9 + Math.random());
    animal.nextHop = elapsed + 2 + Math.random() * 2.5;
  }

  function bump(a, b) {
    const dx = b.x - a.x || .001, dy = b.y - a.y;
    const rx = a.rx + b.rx, ry = a.ry + b.ry;
    const distance = Math.hypot(dx / rx, dy / ry);
    if (distance >= 1) return;

    // Separate the bodies using their elliptical footprints, then exchange velocity along the contact normal.
    const push = (.5 / distance - .5);
    a.x -= dx * push; a.y -= dy * push;
    b.x += dx * push; b.y += dy * push;
    const gx = dx / (rx * rx), gy = dy / (ry * ry);
    const length = Math.hypot(gx, gy);
    const nx = gx / length, ny = gy / length;
    const impact = (b.vx - a.vx) * nx + (b.vy - a.vy) * ny;
    if (impact >= 0) return;
    const impulse = impact * .86;
    a.vx += impulse * nx; a.vy += impulse * ny;
    b.vx -= impulse * nx; b.vy -= impulse * ny;
    const roll = clamp(impulse * nx * .012, -2, 2);
    a.spin += roll;
    b.spin -= roll;
  }

  function draw() {
    context.clearRect(0, 0, width, height);
    for (const animal of animals) {
      context.save();
      context.translate(animal.x, animal.y);
      context.rotate(animal.angle);
      context.drawImage(animal.image, -animal.w / 2, -animal.h / 2, animal.w, animal.h);
      context.restore();
    }
  }

  function tick(now) {
    const dt = lastTime ? Math.min((now - lastTime) / 1000, .04) : 0;
    lastTime = now;
    elapsed += dt;
    const fall = gravity() * dt;
    for (const animal of animals) {
      animal.vy += fall;
      animal.x += animal.vx * dt;
      animal.y += animal.vy * dt;
      animal.angle += animal.spin * dt;
      animal.spin *= Math.exp(-1.55 * dt);
      keepOnScreen(animal);
    }
    for (let i = 0; i < animals.length; i++) {
      for (let j = i + 1; j < animals.length; j++) bump(animals[i], animals[j]);
    }
    animals.forEach(keepOnScreen);
    draw();
    frame = requestAnimationFrame(tick);
  }

  page.addEventListener('pointerdown', event => {
    if (event.button !== 0 || !frame || event.target.closest('a, button')) return;
    const rect = canvas.getBoundingClientRect();
    const x = event.clientX - rect.left, y = event.clientY - rect.top;
    for (let index = animals.length - 1; index >= 0; index--) {
      const animal = animals[index];
      const dx = x - animal.x, dy = y - animal.y;
      const cos = Math.cos(animal.angle), sin = Math.sin(animal.angle);
      if (Math.hypot((dx * cos + dy * sin) / animal.rx, (dy * cos - dx * sin) / animal.ry) > 1) continue;
      lift(animal, .32, dx < 0 ? 1 : -1);
      break;
    }
  });

  function sync() {
    const visible = page.classList.contains('on') && !document.hidden;
    if (visible && !loading) {
      loading = Promise.all(art.map(async sprite => {
        const image = new Image();
        image.src = new URL(sprite.file, assetRoot);
        try {
          await image.decode();
          return { ...sprite, image };
        } catch {
          return null;
        }
      })).then(results => {
        sprites = results.filter(Boolean);
        sync();
      });
    }
    if (visible && sprites.length && (!animals.length || width !== page.clientWidth || height !== page.clientHeight)) layOut();
    if (visible && animals.length && !reducedMotion.matches) {
      if (!frame) frame = requestAnimationFrame(tick);
    } else if (frame) {
      cancelAnimationFrame(frame);
      frame = 0;
      lastTime = 0;
    }
  }

  new MutationObserver(sync).observe(page, { attributes: true, attributeFilter: ['class'] });
  addEventListener('resize', sync);
  document.addEventListener('visibilitychange', sync);
  reducedMotion.addEventListener('change', sync);
  sync();
})();
