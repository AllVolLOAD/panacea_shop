document.addEventListener('DOMContentLoaded', () => {
  const container = document.getElementById('bees-parallax');
  if (!container) return;

  const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  if (prefersReducedMotion.matches) return;

  const layers = Array.from(container.querySelectorAll('.bee-layer'));
  if (!layers.length) return;

  let ticking = false;

  const updatePositions = () => {
    const scrollY = window.scrollY || 0;
    layers.forEach((layer) => {
      const speed = parseFloat(layer.dataset.speed || '0.1');
      const offset = scrollY * speed;
      layer.style.transform = `translate3d(0, ${offset}px, 0)`;
    });
    ticking = false;
  };

  const onScroll = () => {
    if (!ticking) {
      window.requestAnimationFrame(updatePositions);
      ticking = true;
    }
  };

  updatePositions();
  window.addEventListener('scroll', onScroll, { passive: true });
});


