// Homepage reaction movie: plays silently while on screen, with a Play/Pause button.
// Visitors who prefer reduced motion see the first frame until they press Play.
(() => {
  const video = document.getElementById("reaction-video");
  const toggle = document.getElementById("reaction-toggle");
  if (!video || !toggle) return;
  let wanted = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let visible = false;
  function update() {
    if (wanted && visible) video.play().catch(() => { wanted = false; toggle.textContent = "Play"; });
    else video.pause();
    toggle.textContent = wanted ? "Pause" : "Play";
  }
  toggle.addEventListener("click", () => { wanted = !wanted; visible = true; update(); });
  new IntersectionObserver((entries) => { visible = entries[entries.length - 1].isIntersecting; update(); }).observe(video);
})();
