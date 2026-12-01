/* 9. клас – уроци 4–7: общ скрипт (оцветяване на кода, „Копирай“, „Какво ще изведе?“, решения, тест, фон) */
(function(){
  function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
  /* оцветяване на Python код в pre.code */
  var RX=/(#[^\n]*)|("(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)*')|\b(import|from|as|for|in|if|elif|else|while|break|continue|def|return|True|False|None|and|or|not|with|try|except|pass)\b|\b(print|range|int|float|str|input|len|round|sum|max|min|list|sorted|open)\b|\b(\d+(?:\.\d+)?)\b/g;
  window.pyHL=function(src){
    var out='',last=0,m;RX.lastIndex=0;
    while((m=RX.exec(src))){
      out+=esc(src.slice(last,m.index));
      var cls=m[1]?'c':m[2]?'s':m[3]?'k':m[4]?'f':'n';
      out+='<span class="'+cls+'">'+esc(m[0])+'</span>';last=RX.lastIndex;
    }
    return out+esc(src.slice(last));
  };
  function addCopy(pre){
    if(pre.querySelector('.cpy'))return;
    var b=document.createElement('button');b.type='button';b.className='cpy';b.textContent='Копирай';
    b.setAttribute('aria-label','Копирай кода');
    b.onclick=function(){
      var t=pre.getAttribute('data-src')||pre.textContent.replace(/Копирай$|Копирано ✔$/,'');
      function ok(){b.textContent='Копирано ✔';setTimeout(function(){b.textContent='Копирай';},1500);}
      try{navigator.clipboard.writeText(t).then(ok,function(){});}catch(e){}
    };
    pre.appendChild(b);
  }
  window.pySet=function(pre,src){pre.setAttribute('data-src',src);pre.innerHTML=pyHL(src);addCopy(pre);};
  document.querySelectorAll('pre.code').forEach(function(pre){pySet(pre,pre.textContent.replace(/^\n/,''));});

  /* „Какво ще изведе?“ – <div class="guess" data-ans="3|3.0"> */
  document.querySelectorAll('.guess').forEach(function(g){
    var inp=document.createElement('input');inp.type='text';inp.setAttribute('aria-label','Твоят отговор');
    var b=document.createElement('button');b.type='button';b.className='btn';b.textContent='Провери';
    var fb=document.createElement('span');fb.className='gfb';fb.setAttribute('aria-live','polite');
    g.appendChild(inp);g.appendChild(b);g.appendChild(fb);
    var ok=g.getAttribute('data-ans').split('|');
    function chk(){
      var v=inp.value.trim().replace(/\s+/g,' ');
      if(!v){fb.className='gfb n';fb.textContent='Напиши отговор.';return;}
      if(ok.indexOf(v)>=0){fb.className='gfb y';fb.textContent='✔ Вярно! '+(g.getAttribute('data-why')||'');}
      else{fb.className='gfb n';fb.textContent='✘ Не е вярно. Верният отговор е '+ok[0]+'. '+(g.getAttribute('data-why')||'');}
    }
    b.onclick=chk;inp.addEventListener('keydown',function(e){if(e.key==='Enter')chk();});
  });

  /* „Покажи решението“ */
  document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.solbtn');if(!b)return;
    var a=b.closest('.task').querySelectorAll('.ans'),on=!a[0].classList.contains('open');
    a.forEach(function(x){x.classList.toggle('open',on);});b.textContent=on?'Скрий решението':'Покажи решението';b.setAttribute('aria-expanded',on);});

  /* тест: window.QUIZ=[{q,o,a,e}] в #quiz и #result */
  var Q=window.QUIZ,box=document.getElementById('quiz'),res=document.getElementById('result');
  if(Q&&box&&res){
    var score=0,answered=0;
    var render=function(){
      box.innerHTML='';res.style.display='none';score=0;answered=0;
      Q.forEach(function(it,qi){
        var d=document.createElement('div');d.className='q';
        var p=document.createElement('p');p.className='qt';p.textContent=(qi+1)+'. '+it.q;d.appendChild(p);
        if(it.c){var pc=document.createElement('pre');pc.className='code';d.appendChild(pc);pySet(pc,it.c);}
        var fb=document.createElement('p');fb.className='fb';fb.setAttribute('aria-live','polite');var btns=[];
        it.o.forEach(function(t,oi){
          var b=document.createElement('button');b.type='button';b.className='opt';b.textContent=t;
          b.onclick=function(){
            btns.forEach(function(x,xi){x.disabled=true;if(xi===it.a)x.className='opt right';});
            if(oi===it.a){score++;fb.innerHTML='<b style="color:var(--ok)">✔ Вярно!</b> '+it.e;}
            else{b.className='opt wrong';fb.innerHTML='<b style="color:var(--bad)">✘ Грешно.</b> Верният отговор е „'+esc(it.o[it.a])+'“. '+it.e;}
            if(++answered===Q.length)finish();
          };
          btns.push(b);d.appendChild(b);
        });
        d.appendChild(fb);box.appendChild(d);
      });
    };
    var finish=function(){
      var r=score/Q.length;
      var msg=r>=.9?'Отлично! Владееш темата.':r>=.7?'Много добре! Прегледай въпросите с грешка.':r>=.5?'Добре, но прочети темите отново.':'Прочети урока още веднъж и опитай пак.';
      res.innerHTML='Резултат: <b>'+score+' от '+Q.length+'</b><br>'+msg+'<br><button type="button" class="btn" id="retry" style="margin-top:10px;background:var(--amber);color:var(--ink)">Опитай отново</button>';
      res.style.display='block';
      document.getElementById('retry').onclick=function(){render();box.parentNode.scrollIntoView();};
      res.scrollIntoView({behavior:'smooth',block:'nearest'});
    };
    render();
  }

  /* плаващи теми във фона: компютри, код, облак, табло и др. */
  var icons=window.BG_ICONS||[
    '<rect x="8" y="10" width="48" height="32" rx="3"/><path d="M24 54h16M32 42v12"/>',
    '<path d="M24 18L10 32l14 14M40 18l14 14-14 14"/>',
    '<rect x="8" y="12" width="48" height="40" rx="3"/><path d="M16 26l8 6-8 6M30 40h14"/>',
    '<path d="M18 46a10 10 0 0 1-1-20 14 14 0 0 1 27-3 11 11 0 0 1 2 23z"/>',
    '<path d="M8 18h18l5 6h25v26H8z"/>',
    '<path d="M12 52V30M24 52V18M36 52V36M48 52V12M6 52h52"/>',
    '<circle cx="32" cy="32" r="22"/><ellipse cx="32" cy="32" rx="9" ry="22"/><path d="M10 32h44M14 20h36M14 44h36"/>',
    '<path d="M20 10h18l10 10v34H20z"/><path d="M38 10v10h10M26 32h16M26 40h16M26 48h10"/>',
    '<rect x="8" y="12" width="14" height="40" rx="2"/><rect x="25" y="12" width="14" height="40" rx="2"/><rect x="42" y="12" width="14" height="40" rx="2"/><path d="M11 20h8M28 20h8M45 20h8"/>',
    '<circle cx="32" cy="14" r="6"/><circle cx="12" cy="48" r="6"/><circle cx="52" cy="48" r="6"/><path d="M28 19L15 43M36 19l13 24M18 48h28"/>',
    '<circle cx="32" cy="26" r="14"/><path d="M26 44h12M27 50h10M32 12v-2"/>',
    '<path d="M12 16h40v28H30l-10 8v-8h-8z"/>'
  ];
  var host=document.getElementById('bg');
  if(host){
    var seed=window.BG_SEED||20261201;
    var rnd=function(){seed|=0;seed=seed+0x6D2B79F5|0;var t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};
    var N=window.innerWidth<700?14:38;
    for(var i=0;i<N;i++){
      var el=document.createElement('i'),s=Math.round(40+rnd()*50),r=rnd();
      el.style.cssText='left:'+(r<.32?rnd()*20:r<.64?80+rnd()*16:rnd()*96).toFixed(1)+'%;top:'+(rnd()*92).toFixed(1)+'%;width:'+s+'px;height:'+s+'px;'+
        '--t:'+(32+rnd()*38).toFixed(0)+'s;--d:-'+(rnd()*60).toFixed(0)+'s;'+
        '--dx:'+((rnd()-.5)*90).toFixed(0)+'px;--dy:'+((rnd()-.5)*110).toFixed(0)+'px;'+
        '--r0:'+((rnd()-.5)*24).toFixed(0)+'deg;--r1:'+((rnd()-.5)*24).toFixed(0)+'deg';
      el.innerHTML='<svg viewBox="0 0 64 64">'+icons[Math.floor(rnd()*icons.length)]+'</svg>';
      host.appendChild(el);
    }
  }
})();
