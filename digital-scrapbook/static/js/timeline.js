(function(){
  const container = document.getElementById('timeline');
  if(!container) return;
  const events = Array.isArray(window.TIMELINE_EVENTS) ? window.TIMELINE_EVENTS : [];

  if(events.length === 0){
    container.innerHTML = '<p>No timeline events yet. Add entries to <code>data/timeline.json</code>.</p>';
    return;
  }

  // Sort by date if ISO-like or YYYY-MM-DD; otherwise keep given order
  const parsed = events.map((e, idx) => ({...e, _idx: idx, _date: Date.parse(e.date)}));
  parsed.sort((a,b)=>{
    if(!isNaN(a._date) && !isNaN(b._date)) return a._date - b._date;
    return a._idx - b._idx;
  });

  const years = new Set(parsed.map(e => (e.date||'').slice(0,4)));

  const filterWrap = document.createElement('div');
  filterWrap.style.display = 'flex';
  filterWrap.style.gap = '8px';
  filterWrap.style.alignItems = 'center';
  filterWrap.style.marginBottom = '8px';
  const label = document.createElement('span');
  label.textContent = 'Jump to year:';
  filterWrap.appendChild(label);
  const select = document.createElement('select');
  const optAll = document.createElement('option'); optAll.value=''; optAll.textContent='All'; select.appendChild(optAll);
  [...years].filter(Boolean).sort().forEach(y=>{const o=document.createElement('option');o.value=y;o.textContent=y;select.appendChild(o)});
  filterWrap.appendChild(select);
  container.appendChild(filterWrap);

  const list = document.createElement('div');
  container.appendChild(list);

  function render(filterYear){
    list.innerHTML = '';
    parsed.forEach(e => {
      if(filterYear && (!e.date || !e.date.startsWith(filterYear))) return;
      const row = document.createElement('div');
      row.className = 'event';
      const date = document.createElement('div'); date.className='date'; date.textContent = e.date || '';
      const details = document.createElement('div'); details.className = 'details';
      const title = document.createElement('div'); title.className='title'; title.textContent = e.title || '';
      const desc = document.createElement('div'); desc.className='desc'; desc.textContent = e.description || '';
      details.appendChild(title); details.appendChild(desc);
      if(e.photo){
        const img = document.createElement('img'); img.src = `/static/media/photos/${e.photo}`; img.alt = e.title || 'photo'; img.style.maxWidth='220px'; img.style.borderRadius='10px';
        details.appendChild(img);
      }
      if(e.audio){
        const audio = document.createElement('audio'); audio.controls = true; audio.preload='none';
        const src = document.createElement('source'); src.src=`/static/media/audio/${e.audio}`; audio.appendChild(src);
        details.appendChild(audio);
      }
      row.appendChild(date); row.appendChild(details);
      list.appendChild(row);
    });
  }

  select.addEventListener('change', ()=>render(select.value));
  render('');
})();