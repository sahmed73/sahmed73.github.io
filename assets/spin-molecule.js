// Rotating ball-and-stick molecule on the homepage, drawn on a plain canvas from a MOL file.
(async () => {
  const figure = document.getElementById("spin");
  if (!figure) return;
  const canvas = document.getElementById("spin-canvas");
  const toggle = document.getElementById("spin-toggle");
  const context = canvas.getContext("2d");
  const colors = { C: [85, 90, 98], H: [225, 229, 232], N: [48, 96, 200], O: [205, 50, 45] };
  const radii = { C: 0.38, H: 0.24, N: 0.42, O: 0.4 };

  let atoms, bonds;
  try {
    const response = await fetch(figure.dataset.molecule);
    if (!response.ok) return;
    const lines = (await response.text()).split(/\r?\n/);
    const atomCount = Number(lines[3].slice(0, 3)), bondCount = Number(lines[3].slice(3, 6));
    atoms = lines.slice(4, 4 + atomCount).map((line) => ({
      p: [0, 10, 20].map((start) => Number(line.slice(start, start + 10))), element: line.slice(31, 34).trim(),
    }));
    bonds = lines.slice(4 + atomCount, 4 + atomCount + bondCount).map((line) => [Number(line.slice(0, 3)) - 1, Number(line.slice(3, 6)) - 1]);
  } catch (error) { return; }

  // Center the molecule and turn its longest direction along x, the axis it spins around.
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const unit = (a) => { const n = Math.hypot(...a); return a.map((v) => v / n); };
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const center = [0, 1, 2].map((k) => atoms.reduce((sum, atom) => sum + atom.p[k], 0) / atoms.length);
  atoms.forEach((atom) => { atom.p = atom.p.map((v, k) => v - center[k]); });
  let x = [1, 0.3, 0.2];
  for (let i = 0; i < 60; i++) {
    x = unit([0, 1, 2].map((k) => atoms.reduce((sum, atom) => sum + atom.p[k] * dot(atom.p, x), 0)));
  }
  const y = unit(cross(x, Math.abs(x[2]) < 0.9 ? [0, 0, 1] : [0, 1, 0])), z = cross(x, y);
  atoms.forEach((atom) => { atom.p = [dot(atom.p, x), dot(atom.p, y), dot(atom.p, z)]; });
  const halfWidth = Math.max(...atoms.map((atom) => Math.abs(atom.p[0]))) + 0.6;
  const halfHeight = Math.max(...atoms.map((atom) => Math.hypot(atom.p[1], atom.p[2]))) + 0.6;

  const shade = (rgb, factor) => `rgb(${rgb.map((v) => Math.min(255, Math.round(v * factor))).join(",")})`;
  let angle = 0.5;

  function draw() {
    const width = canvas.clientWidth, height = canvas.clientHeight, ratio = Math.min(window.devicePixelRatio || 1, 2);
    if (canvas.width !== Math.round(width * ratio) || canvas.height !== Math.round(height * ratio)) {
      canvas.width = Math.round(width * ratio);
      canvas.height = Math.round(height * ratio);
    }
    context.setTransform(ratio, 0, 0, ratio, 0, 0);
    context.clearRect(0, 0, width, height);
    const scale = Math.min(width / 2 / halfWidth, height / 2 / halfHeight);
    const c = Math.cos(angle), s = Math.sin(angle);
    const points = atoms.map(({ p, element }) => ({
      x: width / 2 + p[0] * scale, y: height / 2 + (p[1] * c - p[2] * s) * scale, z: p[1] * s + p[2] * c, element,
    }));
    const items = points.map((point) => ({ z: point.z, point }));
    for (const [i, j] of bonds) items.push({ z: (points[i].z + points[j].z) / 2 - 0.2, from: points[i], to: points[j] });
    items.sort((a, b) => a.z - b.z);
    for (const { point, from, to } of items) {
      if (point) {
        const radius = (radii[point.element] || 0.4) * scale, rgb = colors[point.element] || [130, 130, 130];
        const gradient = context.createRadialGradient(point.x - radius * 0.35, point.y - radius * 0.4, radius * 0.1, point.x, point.y, radius);
        gradient.addColorStop(0, shade(rgb, 1.9));
        gradient.addColorStop(0.5, shade(rgb, 1.05));
        gradient.addColorStop(1, shade(rgb, 0.68));
        context.fillStyle = gradient;
        context.beginPath();
        context.arc(point.x, point.y, radius, 0, Math.PI * 2);
        context.fill();
      } else {
        context.strokeStyle = "#a3a9ae";
        context.lineWidth = Math.max(1.5, 0.2 * scale);
        context.beginPath();
        context.moveTo(from.x, from.y);
        context.lineTo(to.x, to.y);
        context.stroke();
      }
    }
  }

  let playing = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let visible = false, frame = 0, last = 0;
  function tick(now) {
    angle += Math.min(now - last, 100) * 0.0005;
    last = now;
    draw();
    frame = requestAnimationFrame(tick);
  }
  function update() {
    cancelAnimationFrame(frame);
    toggle.textContent = playing ? "Pause" : "Rotate";
    if (playing && visible) { last = performance.now(); frame = requestAnimationFrame(tick); }
  }
  toggle.addEventListener("click", () => { playing = !playing; update(); });
  figure.hidden = false;
  draw();
  new ResizeObserver(draw).observe(canvas);
  // Only animate while the molecule is on screen.
  new IntersectionObserver((entries) => { visible = entries[entries.length - 1].isIntersecting; update(); }).observe(canvas);
})();
