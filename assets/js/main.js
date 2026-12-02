// Britnie Chin — portfolio interactions. No dependencies.
(() => {
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Nav border once the page scrolls
  const nav = document.querySelector(".nav");
  if (nav) {
    const onScroll = () => nav.classList.toggle("scrolled", window.scrollY > 8);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  // Rotating phrase in the hero
  const rot = document.querySelector("[data-rotate]");
  if (rot && !reduceMotion) {
    const words = JSON.parse(rot.dataset.rotate);
    const span = rot.querySelector("span");
    let i = 0;
    setInterval(() => {
      span.classList.add("out");
      setTimeout(() => {
        i = (i + 1) % words.length;
        span.textContent = words[i];
        span.classList.remove("out");
      }, 350);
    }, 2600);
  }

  // Draggable scrapbook board (mouse / pen, wide screens only)
  const board = document.querySelector(".board");
  const canDrag = () => window.matchMedia("(min-width: 901px)").matches;
  if (board) {
    if (canDrag()) board.classList.add("draggable");
    let z = 20;
    board.querySelectorAll(".item").forEach((item) => {
      let startX, startY, baseX = 0, baseY = 0, dx = 0, dy = 0, active = false;
      const baseTransform = getComputedStyle(item).transform === "none" ? "" : getComputedStyle(item).transform;
      item.addEventListener("pointerdown", (e) => {
        if (e.pointerType === "touch" || !canDrag() || e.button !== 0) return;
        if (e.target.closest("a, button")) return;
        active = true;
        startX = e.clientX; startY = e.clientY;
        item.setPointerCapture(e.pointerId);
        item.classList.add("dragging");
        item.style.zIndex = ++z;
      });
      item.addEventListener("pointermove", (e) => {
        if (!active) return;
        dx = baseX + e.clientX - startX;
        dy = baseY + e.clientY - startY;
        item.style.transform = `translate(${dx}px, ${dy}px) ${baseTransform}`;
      });
      const end = () => {
        if (!active) return;
        active = false; baseX = dx; baseY = dy;
        item.classList.remove("dragging");
      };
      item.addEventListener("pointerup", end);
      item.addEventListener("pointercancel", end);
    });
  }

  // Flip cards (case studies)
  document.querySelectorAll(".flip").forEach((btn) => {
    btn.addEventListener("click", () => {
      const on = btn.getAttribute("aria-pressed") === "true";
      btn.setAttribute("aria-pressed", String(!on));
    });
  });

  // Click-to-reveal fun facts (About)
  document.querySelectorAll(".reveal").forEach((btn) => {
    btn.addEventListener("click", () => {
      const on = btn.getAttribute("aria-expanded") === "true";
      btn.setAttribute("aria-expanded", String(!on));
    });
  });

  // Photo lightbox (About)
  const wall = document.querySelector(".photo-wall");
  const lb = document.querySelector(".lightbox");
  if (wall && lb) {
    const buttons = [...wall.querySelectorAll("button")];
    const img = lb.querySelector("img");
    const cap = lb.querySelector("figcaption");
    let idx = 0, lastFocus = null;
    const show = (i) => {
      idx = (i + buttons.length) % buttons.length;
      const b = buttons[idx];
      img.src = b.dataset.full;
      img.alt = b.querySelector("img").alt;
      cap.textContent = b.dataset.caption || "";
    };
    const open = (i) => { lastFocus = document.activeElement; show(i); lb.classList.add("open"); document.body.style.overflow = "hidden"; lb.querySelector(".lb-close").focus(); };
    const close = () => { lb.classList.remove("open"); document.body.style.overflow = ""; lastFocus && lastFocus.focus(); };
    buttons.forEach((b, i) => {
      b.style.setProperty("--r", `${[-3, 2, -1.5, 3, -2.5, 1.5, -1, 2.5][i % 8]}deg`);
      b.addEventListener("click", () => open(i));
    });
    lb.querySelector(".lb-close").addEventListener("click", close);
    lb.querySelector(".lb-prev").addEventListener("click", () => show(idx - 1));
    lb.querySelector(".lb-next").addEventListener("click", () => show(idx + 1));
    lb.addEventListener("click", (e) => { if (e.target === lb) close(); });
    document.addEventListener("keydown", (e) => {
      if (!lb.classList.contains("open")) return;
      if (e.key === "Escape") close();
      if (e.key === "ArrowLeft") show(idx - 1);
      if (e.key === "ArrowRight") show(idx + 1);
    });
  }

  // Footer year
  document.querySelectorAll("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));
})();
