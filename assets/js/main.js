// Britnie Chin — portfolio interactions. No dependencies.
document.documentElement.classList.add("js");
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

  // Fade sections in as they scroll into view
  document.documentElement.classList.add("js");
  const ups = document.querySelectorAll(".reveal-up");
  if ("IntersectionObserver" in window && !reduceMotion) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    ups.forEach((el) => io.observe(el));
  } else {
    ups.forEach((el) => el.classList.add("in"));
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
    buttons.forEach((b, i) => b.addEventListener("click", () => open(i)));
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

// Click the written email to copy it; label confirms briefly, then returns.
document.querySelectorAll("[data-copy]").forEach((btn) => {
  btn.addEventListener("click", async () => {
    const text = btn.dataset.copy;
    try { await navigator.clipboard.writeText(text); } catch (e) { return; }
    btn.textContent = "Copied to clipboard";
    clearTimeout(btn._t);
    btn._t = setTimeout(() => (btn.textContent = text), 1600);
  });
});
