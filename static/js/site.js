// Progressive enhancement only: every link and section works without this file.

// Mobile navigation. Without JavaScript the menu stays visible and the toggle stays hidden.
(() => {
  const toggle = document.querySelector("[data-nav-toggle]");
  const menu = toggle && document.getElementById(toggle.getAttribute("aria-controls"));
  if (!toggle || !menu) return;
  const header = toggle.closest("[data-site-header]");

  const isOpen = () => toggle.getAttribute("aria-expanded") === "true";
  const setOpen = (open) => {
    toggle.setAttribute("aria-expanded", String(open));
    menu.dataset.open = String(open);
  };

  menu.dataset.enhanced = "true";
  setOpen(false);
  toggle.hidden = false;

  toggle.addEventListener("click", () => setOpen(!isOpen()));

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && isOpen()) {
      setOpen(false);
      toggle.focus();
    }
  });

  // A click outside the header closes the menu without moving focus.
  document.addEventListener("click", (event) => {
    if (isOpen() && header && event.target instanceof Node && !header.contains(event.target)) {
      setOpen(false);
    }
  });

  menu.addEventListener("click", (event) => {
    if (event.target instanceof Element && event.target.closest("a")) setOpen(false);
  });

  window.matchMedia("(min-width: 48rem)").addEventListener("change", () => setOpen(false));
})();

// Marks the navigation link of the section currently in view with aria-current.
(() => {
  if (!("IntersectionObserver" in window)) return;
  const links = new Map();
  for (const link of document.querySelectorAll("[data-section-link]")) {
    const url = new URL(link.href);
    if (url.pathname !== window.location.pathname || !url.hash) continue;
    const section = document.getElementById(decodeURIComponent(url.hash.slice(1)));
    if (section) links.set(section, link);
  }
  if (links.size === 0) return;

  const visible = new Set();
  const update = () => {
    // The first section, in document order, that crosses the reading line wins.
    const current = [...links.keys()].find((section) => visible.has(section));
    for (const [section, link] of links) {
      if (section === current) link.setAttribute("aria-current", "location");
      else link.removeAttribute("aria-current");
    }
  };

  const observer = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) visible.add(entry.target);
        else visible.delete(entry.target);
      }
      update();
    },
    // A thin band a third of the way down the viewport acts as the reading line.
    { rootMargin: "-33% 0px -66% 0px" },
  );
  for (const section of links.keys()) observer.observe(section);
})();
