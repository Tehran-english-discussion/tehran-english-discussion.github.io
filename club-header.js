(() => {
  const nav = document.querySelector('#club-header nav');
  function updateEdges() {
    const left = Math.abs(nav.scrollLeft);
    nav.classList.toggle('scrolled', left > 4);
    nav.classList.toggle('at-end', left + nav.clientWidth >= nav.scrollWidth - 4);
  }
  nav.addEventListener('scroll', updateEdges, { passive: true });
  window.addEventListener('resize', updateEdges);
  document.fonts.ready.then(() => {
    const current = nav.querySelector('[aria-current]');
    if (current && nav.scrollWidth > nav.clientWidth) {
      nav.scrollLeft += current.getBoundingClientRect().left - nav.getBoundingClientRect().left
        - (nav.clientWidth - current.offsetWidth) / 2;
    }
    updateEdges();
  });
})();
