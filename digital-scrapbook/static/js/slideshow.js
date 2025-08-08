(function(){
  const container = document.getElementById('slideshow');
  if(!container) return;
  const slides = Array.from(container.querySelectorAll('.slide'));
  const prevBtn = container.querySelector('#prev');
  const nextBtn = container.querySelector('#next');
  const playBtn = container.querySelector('#play');
  let idx = slides.findIndex(s => s.classList.contains('active'));
  if(idx === -1) idx = 0;
  let timer = null;

  function show(i){
    slides.forEach((s, k) => s.classList.toggle('active', k === i));
    idx = i;
  }
  function next(){ show((idx + 1) % slides.length); }
  function prev(){ show((idx - 1 + slides.length) % slides.length); }
  function play(){ if(timer) return; playBtn.textContent='Pause'; timer = setInterval(next, 3000); }
  function pause(){ if(!timer) return; playBtn.textContent='Play'; clearInterval(timer); timer = null; }

  prevBtn && prevBtn.addEventListener('click', ()=>{ pause(); prev(); });
  nextBtn && nextBtn.addEventListener('click', ()=>{ pause(); next(); });
  playBtn && playBtn.addEventListener('click', ()=>{ timer ? pause() : play(); });
})();