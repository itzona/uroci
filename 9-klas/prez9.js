/* 9. клас – готовите презентации: показва слайдовете (.deck .sl) един по един.
   Бутони напред/назад, номера на слайдовете, стрелки от клавиатурата, плъзгане на телефон, „На цял екран“.
   Бележките към слайда (<aside class="nt">) се показват под презентацията в #<data-notes>. */
(function(){
  document.querySelectorAll('.deck').forEach(function(d){
    var stage=d.querySelector('.stage'),S=[].slice.call(stage.querySelectorAll('.sl')),i=0,n=S.length,topic=d.getAttribute('data-topic')||'';
    var note=document.getElementById(d.getAttribute('data-notes')||'');
    S.forEach(function(s,k){
      s.setAttribute('role','group');s.setAttribute('aria-roledescription','слайд');s.setAttribute('aria-label','Слайд '+(k+1)+' от '+n);
      if(!s.classList.contains('title')){var f=document.createElement('div');f.className='sf';f.setAttribute('aria-hidden','true');
        f.innerHTML='<span></span><span>'+(k+1)+'</span>';f.firstChild.textContent=topic;s.appendChild(f);}
    });
    var bar=document.createElement('div');bar.className='dctl';
    bar.innerHTML='<button type="button" class="btn alt" data-a="p" aria-label="Предишен слайд">◀ Назад</button><span class="cnt" aria-live="polite"></span>'+
      '<button type="button" class="btn" data-a="n" aria-label="Следващ слайд">Напред ▶</button><button type="button" class="btn alt" data-a="f">На цял екран</button>';
    d.appendChild(bar);
    var dots=document.createElement('div');dots.className='dots';dots.setAttribute('aria-label','Слайдове');
    S.forEach(function(s,k){var b=document.createElement('button');b.type='button';b.textContent=k+1;
      var h=s.querySelector('h3');b.title=(k+1)+'. '+(h?h.textContent:'');b.setAttribute('aria-label','Слайд '+b.title);b.onclick=function(){go(k)};dots.appendChild(b);});
    d.appendChild(dots);
    var prev=bar.querySelector('[data-a=p]'),next=bar.querySelector('[data-a=n]'),fs=bar.querySelector('[data-a=f]'),cnt=bar.querySelector('.cnt'),db=[].slice.call(dots.children);
    function go(k){i=Math.max(0,Math.min(n-1,k));
      S.forEach(function(s,j){s.classList.toggle('on',j===i)});db.forEach(function(b,j){b.classList.toggle('on',j===i);if(j===i)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')});
      cnt.textContent='Слайд '+(i+1)+' / '+n;prev.disabled=i===0;next.disabled=i===n-1;
      if(note){var a=S[i].querySelector('.nt');note.innerHTML='<b class="t">Какво да кажа на слайд '+(i+1)+'</b>'+(a?a.innerHTML:'<p>–</p>');}
    }
    prev.onclick=function(){go(i-1)};next.onclick=function(){go(i+1)};
    function isFs(){return (document.fullscreenElement||document.webkitFullscreenElement)===d}
    fs.onclick=function(){
      if(isFs()){(document.exitFullscreen||document.webkitExitFullscreen).call(document);return}
      var r=d.requestFullscreen||d.webkitRequestFullscreen;if(r)r.call(d);stage.focus();
    };
    document.addEventListener('fullscreenchange',function(){fs.textContent=isFs()?'Изход от цял екран':'На цял екран'});
    stage.tabIndex=0;stage.setAttribute('aria-label','Презентация: '+topic+'. Стрелките сменят слайдовете.');
    document.addEventListener('keydown',function(e){
      if(!isFs()&&!d.contains(document.activeElement))return;
      var k=e.key;
      if(k==='ArrowRight'||k==='PageDown'||(k===' '&&isFs())){e.preventDefault();go(i+1)}
      else if(k==='ArrowLeft'||k==='PageUp'){e.preventDefault();go(i-1)}
      else if(k==='Home'){e.preventDefault();go(0)}else if(k==='End'){e.preventDefault();go(n-1)}
    });
    stage.addEventListener('click',function(e){if(!isFs())return;var r=stage.getBoundingClientRect();go(e.clientX-r.left<r.width/3?i-1:i+1)});
    var x0=null;
    stage.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
    stage.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(dx)>40)go(dx<0?i+1:i-1)});
    go(0);
  });
})();
