// Koi pond: a school of koi you can feed, plus calm scroll reveals.
gsap.registerPlugin(ScrollTrigger);

const NS = "http://www.w3.org/2000/svg";
const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

const pond = document.getElementById("pond");
const svg = document.getElementById("pondSvg");
const school = document.getElementById("school");
const pelletLayer = document.getElementById("pellets");
const rippleLayer = document.getElementById("ripples");
const rockLayer = document.getElementById("rocks");
const panel = document.getElementById("heroPanel");
const motionBtn = document.getElementById("motionToggle");

let W = 0, H = 0;
let paused = reduceMotion; // visitors who prefer reduced motion start paused
const koi = [];
const pellets = [];

const el = (tag, attrs = {}) => {
  const n = document.createElementNS(NS, tag);
  for (const k in attrs) n.setAttribute(k, attrs[k]);
  return n;
};
const rand = (a, b) => a + Math.random() * (b - a);
const angleDiff = (a, b) => Math.atan2(Math.sin(b - a), Math.cos(b - a));

/* ---------- Size, rocks along the edges ---------- */
function layout() {
  const r = pond.getBoundingClientRect();
  W = r.width; H = r.height;
  svg.setAttribute("viewBox", `0 0 ${W} ${H}`);

  rockLayer.replaceChildren();
  const s = W < 640 ? 0.55 : 1;
  const edge = (x, y, size, rot, kind) => {
    rockLayer.appendChild(el("use", { href: `#${kind}`, x: x - size / 2, y: y - size * 0.4, width: size, height: size * 0.8, transform: `rotate(${rot} ${x} ${y})` }));
  };
  // left and right banks, like the stone rim of the reference pond
  for (let y = -30, i = 0; y < H + 60; y += 95 * s, i++) {
    edge(rand(-20, 25) * s, y, rand(110, 150) * s, rand(-30, 30), i % 2 ? "rock-a" : "rock-b");
    edge(W - rand(-20, 25) * s, y + 40 * s, rand(110, 150) * s, rand(-30, 30), i % 2 ? "rock-b" : "rock-a");
  }
  // a few plants tucked between stones
  [[40, H * 0.18], [W - 50, H * 0.42], [55, H * 0.72], [W - 40, H * 0.9]].forEach(([x, y]) => {
    const size = 120 * s;
    rockLayer.appendChild(el("use", { href: "#leaves", x: x - size / 2, y: y - size / 2, width: size, height: size, opacity: 0.95 }));
  });
}

/* ---------- Koi ---------- */
const KINDS = [
  ["koi-kohaku", "tail-w"], ["koi-orange", "tail-o"], ["koi-gold", "tail-g"],
  ["koi-tancho", "tail-w"], ["koi-sanke", "tail-w"], ["koi-kujaku", "tail-o"],
  ["koi-orange", "tail-o"], ["koi-kohaku", "tail-w"], ["koi-gold", "tail-g"],
  ["koi-orange", "tail-o"], ["koi-kohaku", "tail-w"], ["koi-kujaku", "tail-o"],
];

function makeKoi(i) {
  const [body, tailKind] = KINDS[i % KINDS.length];
  const g = el("g");
  const tail = el("use", { href: `#${tailKind}`, x: -70, y: -28, width: 140, height: 56 });
  g.append(tail, el("use", { href: `#${body}`, x: -70, y: -28, width: 140, height: 56 }));
  school.appendChild(g);
  return {
    g, tail,
    x: rand(W * 0.15, W * 0.85), y: rand(H * 0.15, H * 0.85),
    a: rand(-Math.PI, Math.PI),
    speed: rand(28, 42), base: rand(28, 42),
    scale: rand(0.6, 1.0) * (W < 640 ? 0.7 : 1),
    phase: rand(0, 100), wag: rand(0, 6),
    target: null,
  };
}

function panelRect() {
  const p = panel.getBoundingClientRect(), o = pond.getBoundingClientRect();
  return { x1: p.left - o.left - 40, y1: p.top - o.top - 40, x2: p.right - o.left + 40, y2: p.bottom - o.top + 40 };
}

function step(dt, t) {
  const box = panelRect();
  const margin = 110;

  // each pellet draws its two nearest koi
  koi.forEach((k) => (k.target = null));
  pellets.forEach((p) => {
    koi.map((k) => [k, Math.hypot(k.x - p.x, k.y - p.y)])
      .sort((a, b) => a[1] - b[1]).slice(0, 2)
      .forEach(([k, d]) => { if (!k.target || d < Math.hypot(k.x - k.target.x, k.y - k.target.y)) k.target = p; });
  });

  for (const k of koi) {
    let desired = k.a + Math.sin(t * 0.35 + k.phase) * 0.8; // lazy wandering
    let turn = 0.9;
    let speed = k.base;

    if (k.target) {
      desired = Math.atan2(k.target.y - k.y, k.target.x - k.x);
      turn = 2.6; speed = k.base * 2.4;
    } else {
      // steer away from the banks
      if (k.x < margin || k.x > W - margin || k.y < margin || k.y > H - margin) {
        desired = Math.atan2(H / 2 - k.y, W / 2 - k.x); turn = 1.6;
      }
      // keep the text panel readable: swim around it
      if (k.x > box.x1 && k.x < box.x2 && k.y > box.y1 && k.y < box.y2) {
        desired = Math.atan2(k.y - (box.y1 + box.y2) / 2, k.x - (box.x1 + box.x2) / 2); turn = 1.8;
      }
      // a little personal space
      for (const o of koi) {
        if (o === k) continue;
        const d = Math.hypot(o.x - k.x, o.y - k.y);
        if (d < 55 * k.scale) desired = Math.atan2(k.y - o.y, k.x - o.x);
      }
    }

    k.a += Math.max(-turn * dt, Math.min(turn * dt, angleDiff(k.a, desired)));
    k.speed += (speed - k.speed) * Math.min(1, dt * 2);
    k.x += Math.cos(k.a) * k.speed * dt;
    k.y += Math.sin(k.a) * k.speed * dt;

    if (k.target && Math.hypot(k.target.x - k.x, k.target.y - k.y) < 40 * k.scale) eat(k.target, k);

    k.wag += dt * (4 + k.speed / 12);
    k.tail.setAttribute("transform", `rotate(${Math.sin(k.wag) * 16} -36 0)`);
    k.g.setAttribute("transform", `translate(${k.x.toFixed(1)} ${k.y.toFixed(1)}) rotate(${(k.a * 180 / Math.PI).toFixed(1)}) scale(${k.scale.toFixed(2)})`);
  }

  for (const p of pellets) {
    p.y += Math.sin(t * 1.5 + p.seed) * 0.05; // floating gently
    p.age += dt;
    p.node.setAttribute("transform", `translate(${p.x.toFixed(1)} ${p.y.toFixed(1)})`);
    if (p.age > 30) eat(p, null);
  }
}

/* ---------- Pellets and ripples ---------- */
function ripple(x, y, max = 60) {
  if (paused) return;
  const c = el("circle", { cx: x, cy: y, r: 2, fill: "none", stroke: "#d8eeea", "stroke-width": 1.5 });
  rippleLayer.appendChild(c);
  gsap.to(c, { attr: { r: max }, opacity: 0, duration: 1.6, ease: "power2.out", onComplete: () => c.remove() });
}

function dropPellet(x, y) {
  if (pellets.length >= 14) return;
  const node = el("g");
  node.append(el("circle", { r: 6.5, fill: "#b9773a", stroke: "#7a4a1f", "stroke-width": 1 }), el("circle", { r: 2.4, cx: -2, cy: -2, fill: "#f3d2a2" }));
  pelletLayer.appendChild(node);
  const p = { x, y, node, age: 0, seed: Math.random() * 10 };
  pellets.push(p);
  node.setAttribute("transform", `translate(${x} ${y})`);
  ripple(x, y, 45);
  if (paused) step(0, 0);
}

function eat(p, k) {
  const i = pellets.indexOf(p);
  if (i < 0) return;
  pellets.splice(i, 1);
  if (k) {
    ripple(p.x, p.y, 35);
    k.base = Math.min(46, k.base + 1); // a fed koi swims a little livelier
  }
  gsap.to(p.node, { opacity: 0, duration: 0.25, onComplete: () => p.node.remove() });
}

pond.addEventListener("pointerdown", (e) => {
  if (e.target.closest("#heroPanel")) return;
  const b = pond.getBoundingClientRect();
  dropPellet(e.clientX - b.left, e.clientY - b.top);
});

document.getElementById("feedBtn").addEventListener("click", () => {
  const box = panelRect();
  for (let n = 0; n < 4; n++) {
    let x, y, tries = 0;
    do { x = rand(W * 0.12, W * 0.88); y = rand(H * 0.18, H * 0.85); tries++; }
    while (tries < 20 && x > box.x1 && x < box.x2 && y > box.y1 && y < box.y2);
    setTimeout(() => dropPellet(x, y), n * 180);
  }
});

/* ---------- Pause / play all motion ---------- */
function setPaused(v) {
  paused = v;
  document.documentElement.classList.toggle("motion-paused", v);
  motionBtn.textContent = v ? "Play motion" : "Pause motion";
  motionBtn.setAttribute("aria-pressed", String(v));
}
motionBtn.addEventListener("click", () => setPaused(!paused));

/* ---------- Start ---------- */
layout();
const count = W < 640 ? 7 : 12;
for (let i = 0; i < count; i++) koi.push(makeKoi(i));
step(0, 0);
setPaused(paused);

let t = 0;
gsap.ticker.add((time, deltaMs) => {
  if (paused || document.hidden) return;
  const dt = Math.min(deltaMs / 1000, 0.05);
  t += dt;
  // only animate while the pond is on screen
  if (pond.getBoundingClientRect().bottom > 0) step(dt, t);
});

let rt;
window.addEventListener("resize", () => {
  clearTimeout(rt);
  rt = setTimeout(() => {
    const oldW = W, oldH = H;
    layout();
    koi.forEach((k) => { k.x *= W / oldW; k.y *= H / oldH; });
    step(0, t);
  }, 150);
});

/* ---------- Currents flowing down the page ---------- */
const currents = document.querySelectorAll(".current");
let flow = 0;
gsap.ticker.add((time, deltaMs) => {
  if (paused) return;
  flow += Math.min(deltaMs / 1000, 0.05);
  const offset = -(flow * 22 + window.scrollY * 0.4); // always drifting, faster while you scroll
  currents.forEach((c, i) => { c.style.strokeDashoffset = offset * (1 + i * 0.15); });
});

/* ---------- Calm scroll reveals: a short fade up, nothing bouncy ---------- */
if (!reduceMotion) {
  gsap.utils.toArray(".reveal").forEach((node) => {
    gsap.from(node, { y: 24, opacity: 0, duration: 0.8, ease: "power2.out", scrollTrigger: { trigger: node, start: "top 88%", once: true } });
  });
}
