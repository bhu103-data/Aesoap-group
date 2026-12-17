(() => {
  "use strict";

  const byId = id => document.getElementById(id);
  const stage = byId("stage");
  const journey = byId("journey");
  const guide = byId("guide");
  const still = byId("still");
  const follow = byId("follow");
  const plate = byId("plate");
  const reduce = matchMedia("(prefers-reduced-motion: reduce)");
  const clamp = n => Math.max(0, Math.min(1, n));
  const ease = n => n * n * (3 - 2 * n);

  // The photograph never moves. The insect alone passes behind the opaque collar.
  // Cubic paths use the source's 1672 x 941 coordinates, including the portrait crop.
  function pose(p, left) {
    const narrow = left > 200;
    const start = narrow ? [Math.max(left + 115, 657), 355] : [Math.max(left + 130, 250), 735];
    const path = [
      [0, ...start],
      [.24, ...(narrow ? [710, 266, 780, 320] : [370, 436, 545, 218]), 830, 364],
      [.43, 961, 439, 846, 573, 925, 589],
      [.63, 1030, 607, 987, 375, 1090, 351],
      [.82, 1172, 332, 1266, 390, 1363, 354],
      [1, 1430, 329, 1419, 235, 1496, 270]
    ];
    const i = path.findIndex((k, n) => n > 0 && p <= k[0]);
    const a = path[i - 1], b = path[i];
    const t = (p - a[0]) / (b[0] - a[0]);
    const s = 1 - t;
    const point = axis => s*s*s*a[a.length - 2 + axis] + 3*s*s*t*b[axis+1] +
      3*s*t*t*b[axis+3] + t*t*t*b[axis+5];
    const scale = (narrow ? .78 : 1) - (narrow ? .34 : .59) * ease(clamp(p / .42))
      + .21 * ease(clamp((p - .57) / .43));
    return {x: point(0), y: point(1), scale, landing: ease(clamp((p - .93) / .07))};
  }

  let frame = 0, userStill = false, active = false, last = -1, left = 0;
  const distance = () => Math.max(1, journey.offsetHeight - stage.offsetHeight);
  const position = () => clamp(-journey.getBoundingClientRect().top / distance());

  function draw() {
    frame = 0;
    if (!active || document.hidden) return;
    const p = position();
    if (p === last) return;
    last = p;
    const {x, y, scale, landing} = pose(p, left);
    const bank = -10 + 17 * Math.sin(p * Math.PI * 5);
    const beat = Math.sin(Math.PI * (11 * p + .16)) ** 2;
    byId("butterfly").setAttribute("transform", "translate(" + x + " " + y +
      ") rotate(" + bank + ") scale(" + scale + ")");
    byId("far").setAttribute("transform", "scale(" + (.34 + .66 * beat) + " 1)");
    byId("near").setAttribute("transform", "scale(" + (.30 + .70 * beat) + " 1)");
    byId("flying").setAttribute("opacity", 1 - landing);
    byId("rest").setAttribute("opacity", landing);
    byId("progress").style.transform = "scaleX(" + p + ")";
    stage.style.setProperty("--title", 1 - ease(clamp((p - .02) / .17)));
    stage.dataset.progress = p.toFixed(4);
    const cue = p >= .985 ? "Return to start" : p >= .42 ? "To the flowers" : "Follow the butterfly";
    if (byId("cue").textContent !== cue) {
      byId("cue").textContent = cue;
      byId("arrow").textContent = p >= .985 ? "↑" : "↓";
    }
  }

  function requestDraw() {
    if (active && !document.hidden && !frame) frame = requestAnimationFrame(draw);
  }

  function layout() {
    if (!active) return;
    const box = plate.getBoundingClientRect();
    left = Math.max(0, 1672 - 941 * box.width / Math.max(1, box.height));
    last = -1;
    requestDraw();
  }

  function mode() {
    const allowed = !reduce.matches;
    if (!allowed && [still, follow].includes(document.activeElement)) {
      byId("library").focus({preventScroll: true});
    }
    active = allowed && !userStill;
    still.hidden = !allowed;
    still.setAttribute("aria-pressed", String(userStill));
    follow.hidden = !active;
    guide.toggleAttribute("hidden", !active);
    document.body.classList.toggle("live", active);
    if (frame) cancelAnimationFrame(frame);
    frame = 0;
    if (active) {
      layout();
    } else {
      stage.style.setProperty("--title", 0);
      byId("progress").style.transform = "scaleX(0)";
      delete stage.dataset.progress;
    }
  }

  // No wheel or touch interception. The buttons provide keyboard-accessible stops.
  function init() {
    if (!CSS.supports("width", "1cqw") || !window.ResizeObserver) return;
    still.addEventListener("click", () => { userStill = !userStill; mode(); });
    follow.addEventListener("click", () => {
      const p = position();
      const stop = p < .42 ? .43 : p < .985 ? 1 : 0;
      window.scrollTo({top: journey.offsetTop + stop * distance(), behavior: "smooth"});
    });
    window.addEventListener("scroll", requestDraw, {passive: true});
    window.addEventListener("pageshow", layout);
    document.addEventListener("visibilitychange", requestDraw);
    reduce.addEventListener("change", mode);
    new ResizeObserver(layout).observe(plate);
    mode();
  }

  // Missing or undecodable sprites must leave an ordinary photograph and link.
  const images = [...guide.querySelectorAll("image")].map(node => {
    const image = new Image();
    image.src = node.getAttribute("href");
    return image;
  });
  Promise.all([plate, ...images].map(image => image.decode())).then(init, () => {});
})();
