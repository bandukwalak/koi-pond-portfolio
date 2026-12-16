// Koi pond motion: swimming koi, water ripples, floating lily pads, scroll reveals.
gsap.registerPlugin(MotionPathPlugin, ScrollTrigger);

const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

/* ---------- Koi ---------- */
document.querySelectorAll(".koi").forEach((koi, i) => {
  const path = koi.dataset.path;
  const dur = Number(koi.dataset.dur) || 40;
  const motion = {
    path,
    align: path,
    alignOrigin: [0.5, 0.5],
    autoRotate: true,
  };

  if (reduceMotion) {
    gsap.set(koi, { motionPath: { ...motion, start: 0.25 + i * 0.12, end: 0.25 + i * 0.12 } });
    return;
  }

  gsap.to(koi, {
    duration: dur,
    ease: "none",
    repeat: -1,
    delay: -i * (dur / 5), // spread koi along their paths on load
    motionPath: motion,
  });

  // tail flick and a slight body sway, faster than the swim
  const tail = koi.querySelector(".koi-tail");
  gsap.fromTo(tail, { rotation: -14 }, {
    rotation: 14, transformOrigin: "100% 50%", duration: 0.55 + i * 0.05,
    ease: "sine.inOut", yoyo: true, repeat: -1,
  });
  gsap.fromTo(koi.querySelector(".koi-inner"), { skewY: -3 }, {
    skewY: 3, transformOrigin: "50% 50%", duration: 1.1 + i * 0.1,
    ease: "sine.inOut", yoyo: true, repeat: -1,
  });
});

/* ---------- Water ---------- */
if (!reduceMotion) {
  // drifting light on the water
  document.querySelectorAll("[data-drift]").forEach((el, i) => {
    gsap.to(el, { x: 80, y: 40, duration: 18 + i * 4, ease: "sine.inOut", yoyo: true, repeat: -1 });
  });

  // scenery pads and lotus bob gently
  gsap.utils.toArray("#pondSvg .float").forEach((el, i) => {
    gsap.to(el, { y: 6, rotation: 2, transformOrigin: "50% 50%", duration: 3 + i * 0.6, ease: "sine.inOut", yoyo: true, repeat: -1 });
  });
}

const rippleLayer = document.getElementById("ripples");
const pond = document.getElementById("pond");

function ripple(layer, x, y, size = 140, rings = 3) {
  for (let r = 0; r < rings; r++) {
    const ring = document.createElement("span");
    ring.className = "ripple-ring";
    Object.assign(ring.style, { left: `${x}px`, top: `${y}px`, width: "8px", height: "8px", marginLeft: "-4px", marginTop: "-4px" });
    layer.appendChild(ring);
    gsap.fromTo(ring,
      { scale: 0, opacity: 0.8 },
      {
        scale: size / 8, opacity: 0, duration: 2.2, delay: r * 0.28, ease: "power2.out",
        scaleY: (size / 8) * 0.45, // flattened ellipse, like water seen at an angle
        onComplete: () => ring.remove(),
      });
  }
}

if (!reduceMotion) {
  pond.addEventListener("pointerdown", (e) => {
    const b = pond.getBoundingClientRect();
    ripple(rippleLayer, e.clientX - b.left, e.clientY - b.top, 220, 3);
  });

  let last = 0;
  pond.addEventListener("pointermove", (e) => {
    const now = performance.now();
    if (now - last < 160) return;
    last = now;
    const b = pond.getBoundingClientRect();
    ripple(rippleLayer, e.clientX - b.left, e.clientY - b.top, 70, 1);
  });

  // a raindrop now and then so the pond is never still
  setInterval(() => {
    if (document.hidden) return;
    const b = pond.getBoundingClientRect();
    if (b.bottom < 0) return;
    ripple(rippleLayer, Math.random() * b.width, Math.random() * b.height, 110, 2);
  }, 2600);
}

/* ---------- Lily pad projects ---------- */
document.querySelectorAll(".pad").forEach((pad, i) => {
  if (!reduceMotion) {
    // idle bob, each pad on its own rhythm
    gsap.to(pad, { y: -8, rotation: i % 2 ? 2 : -2, duration: 2.6 + i * 0.35, ease: "sine.inOut", yoyo: true, repeat: -1 });

    const layer = pad.parentElement;
    layer.style.position = "relative";
    const disturb = () => {
      const w = pad.offsetWidth;
      ripple(layer, w / 2, pad.offsetHeight / 2, w * 1.25, 2);
      gsap.fromTo(pad.querySelector("svg"), { rotation: 0 }, { rotation: i % 2 ? 8 : -8, duration: 0.8, ease: "elastic.out(1, 0.4)", yoyo: true, repeat: 1 });
    };
    pad.addEventListener("pointerenter", disturb);
    pad.addEventListener("focus", disturb);
  }
});

/* ---------- Scroll reveals ---------- */
if (!reduceMotion) {
  gsap.from(".hero-line", { y: 40, opacity: 0, duration: 1.2, stagger: 0.12, ease: "power3.out", delay: 0.2 });

  gsap.utils.toArray(".reveal").forEach((el) => {
    gsap.from(el, { y: 40, opacity: 0, duration: 1, ease: "power3.out", scrollTrigger: { trigger: el, start: "top 85%" } });
  });

  gsap.from(".pad-wrap", {
    y: 80, scale: 0.8, opacity: 0, duration: 1.3, ease: "back.out(1.4)", stagger: 0.15,
    scrollTrigger: { trigger: "#projects ul", start: "top 80%" },
  });

  gsap.from(".lotus-icon", {
    scale: 0, rotation: -20, transformOrigin: "50% 90%", duration: 1, ease: "back.out(2)", stagger: 0.1,
    scrollTrigger: { trigger: "#skills", start: "top 70%" },
  });

  gsap.from(".stone", {
    y: 60, rotation: (i) => (i ? 4 : -4), duration: 1.2, ease: "power3.out", stagger: 0.2,
    scrollTrigger: { trigger: "#education ol", start: "top 80%" },
  });
}
