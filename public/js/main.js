(function clock(){
  const el = document.getElementById('clock');
  if(!el) return;
  function tick(){
    const now = new Date();
    const utc = now.getTime() + now.getTimezoneOffset()*60000;
    const wita = new Date(utc + 8*3600000);
    const hh = String(wita.getHours()).padStart(2,'0');
    const mm = String(wita.getMinutes()).padStart(2,'0');
    el.textContent = `${hh}:${mm} WITA`;
  }
  tick();
  setInterval(tick, 30*1000);
})();

(function(){
  const el = document.getElementById('deploy-date');
  if(!el) return;
  el.textContent = new Date().toISOString().slice(0,10);
})();

(function reveal(){
  const els = document.querySelectorAll('.reveal');
  if(!('IntersectionObserver' in window)){
    els.forEach(e=>e.classList.add('in'));
    return;
  }
  const io = new IntersectionObserver((entries)=>{
    for(const e of entries){
      if(e.isIntersecting){
        e.target.classList.add('in');
        io.unobserve(e.target);
      }
    }
  }, {threshold:0.1, rootMargin:'0px 0px -6% 0px'});
  els.forEach(el=>io.observe(el));
})();

// App tour galleries: a <dialog class="gal"> opened by any [data-gallery-open="<id>"] button.
// Media load only when the tour opens; only the visible recording plays (none with reduced motion).
(function galleries(){
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  document.querySelectorAll('dialog.gal').forEach(dlg => {
    const slides = [...dlg.querySelectorAll('.gal-slide')];
    const thumbs = [...dlg.querySelectorAll('.gal-thumb')];
    const prev = dlg.querySelector('[data-gallery-prev]');
    const next = dlg.querySelector('[data-gallery-next]');
    let at = 0, opener = null;

    const load = el => { if (el.dataset.src) { el.src = el.dataset.src; delete el.dataset.src; } };
    function show(i){
      at = Math.max(0, Math.min(slides.length - 1, i));
      slides.forEach((s, n) => {
        const on = n === at;
        s.classList.toggle('is-on', on);
        s.setAttribute('aria-hidden', on ? 'false' : 'true');
        const media = s.querySelector('img, video');
        if (on || Math.abs(n - at) === 1) load(media);          // this one and its neighbours
        if (media.tagName === 'VIDEO') {
          if (on && !reduce.matches) { media.currentTime = 0; media.play().catch(() => {}); }
          else media.pause();
          media.controls = on && reduce.matches;
        }
      });
      thumbs.forEach((t, n) => t.setAttribute('aria-current', n === at ? 'true' : 'false'));
      thumbs[at] && thumbs[at].scrollIntoView({ block: 'nearest', inline: 'center' });
      prev.disabled = at === 0;
      next.disabled = at === slides.length - 1;
    }
    function open(btn){
      opener = btn;
      thumbs.forEach(t => load(t.querySelector('img')));
      dlg.showModal();
      show(0);
    }
    function stop(){ dlg.querySelectorAll('video').forEach(v => v.pause()); }

    document.querySelectorAll(`[data-gallery-open="${dlg.id}"]`).forEach(b => b.addEventListener('click', () => open(b)));
    dlg.querySelector('[data-gallery-close]').addEventListener('click', () => dlg.close());
    dlg.addEventListener('close', () => { stop(); opener && opener.focus(); });
    dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });   // click on the backdrop
    prev.addEventListener('click', () => show(at - 1));
    next.addEventListener('click', () => show(at + 1));
    thumbs.forEach(t => t.addEventListener('click', () => show(Number(t.dataset.goto))));
    dlg.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight') { e.preventDefault(); show(at + 1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); show(at - 1); }
    });
    // Swipe on touch screens.
    let x0 = null;
    const track = dlg.querySelector('.gal-track');
    track.addEventListener('pointerdown', e => { x0 = e.clientX; });
    track.addEventListener('pointerup', e => {
      if (x0 === null) return;
      const dx = e.clientX - x0; x0 = null;
      if (Math.abs(dx) > 40) show(at + (dx < 0 ? 1 : -1));
    });
  });
})();
