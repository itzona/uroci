/* Модул „Компютърно моделиране и информационни технологии – 7. клас“ (по съдържанието на учебника).
   Преди този файл страницата задава CUR – номер на урока (индекс в P), -1 за началната страница.
   Тук са: менюто (всички раздели; неразработените уроци са със знак „скоро“), оцветяване на Python код,
   упражнения (classify, order), проследяване на код (trace), Python в браузъра (Pyodide)
   и K7 – мини електронна таблица (сортиране, търсене и замяна, формули) и диаграми.
   Нов урок: добави го в P (файл, заглавие, етикет) – вместо "" сложи името на файла. */
const G=[
 {n:"Преговор",full:"Преговор и входно ниво",r:[0,1]},
 {n:"Компютърна система",full:"Компютърна система и защита на данните в нея",r:[2,3,4,5]},
 {n:"Текстообработка",full:"Компютърна текстообработка",r:[6,7,8,9,10]},
 {n:"Таблични данни",full:"Обработка на таблични данни",r:[11,12,13,14,15,16,17,18]},
 {n:"Python",full:"Компютърно моделиране с Python",r:[19,20,21,22,23,24,25,26,27]},
 {n:"JavaScript",full:"Компютърно моделиране с JavaScript",r:[28,29,30,31,32,33,34,35,36]},
 {n:"Проект",full:"Работа по проект",r:[37,38,39]},
 {n:"Звук и видео",full:"Звукова и видеоинформация",r:[40,41]},
 {n:"Презентация",full:"Компютърна презентация",r:[42,43,44,45]},
 {n:"Интернет",full:"Интернет",r:[46]},
 {n:"Обобщение",full:"Какво научихте в 7. клас",r:[47,48]}];
/* [файл ("" – урокът още не е готов), заглавие, етикет в менюто] */
const P=[
 ["","Преговор","П"],
 ["","Какво знаете от 6. клас (входно ниво)","В"],
 ["","Компютърна система. Компоненти и техническите им параметри","1"],
 ["","Средства и методи за защита на информация","2"],
 ["","Използване на антивирусни програми (упражнение)","3"],
 ["","Тест: Компютърна система и защита на данните","Т"],
 ["","Създаване на таблици с текстообработваща програма. Работа с няколко текстови документа едновременно","4"],
 ["","Редактиране на таблици със средствата на текстообработваща програма","5"],
 ["","Оформяне на таблици със средствата на текстообработваща програма","6"],
 ["","Създаване, оформяне и редактиране на таблици (упражнение)","7"],
 ["","Тест: Компютърна текстообработка","Т"],
 ["urok-08-elektronna-tablica.html","Проектиране, създаване и форматиране на електронна таблица","8"],
 ["urok-09-kletki-i-oblasti.html","Основни операции с клетки и области в електронна таблица","9"],
 ["urok-10-sortirane-tarsene-zamyana.html","Сортиране на данни по зададени критерии. Търсене и замяна на данни","10"],
 ["urok-11-sortirane-uprazhnenie.html","Сортиране, търсене и замяна на данни (упражнение)","11"],
 ["urok-12-diagrami.html","Основни типове диаграми. Графична интерпретация на данни","12"],
 ["urok-13-klimatogrma.html","Създаване на климатограма (упражнение)","13"],
 ["urok-14-tablichni-danni-uprazhnenie.html","Обработка на таблични данни (упражнение)","14"],
 ["test-tablichni-danni.html","Тест: Обработка на таблични данни","Т"],
 ["urok-15-python-pregovor.html","Преговор: алгоритми и Python","15"],
 ["urok-16-tekstove.html","Основни типове данни в Python. Текстове","16"],
 ["urok-17-chisla.html","Основни типове данни. Числа","17"],
 ["urok-18-bulevi.html","Основни типове данни. Булеви","18"],
 ["urok-19-spisak.html","Основни типове данни. Списък","19"],
 ["urok-20-cikal-while.html","Приложение на циклични конструкции. Цикъл while","20"],
 ["urok-21-cikal-for.html","Приложение на циклични конструкции. Цикъл for","21"],
 ["urok-22-cikli-uprazhnenie.html","Приложение на циклични конструкции (упражнение)","22"],
 ["test-python.html","Тест: Компютърно моделиране с Python","Т"],
 ["","Преговор","23"],
 ["","Основни типове данни в JavaScript. Текстове","24"],
 ["","Основни типове данни. Числа","25"],
 ["","Основни типове данни. Булеви","26"],
 ["","Основни типове данни. Списък (масив)","27"],
 ["","Приложение на циклични конструкции. Цикъл while()","28"],
 ["","Приложение на циклични конструкции. Цикъл for()","29"],
 ["","Приложение на циклични конструкции (упражнение)","30"],
 ["","Тест: Компютърно моделиране с JavaScript","Т"],
 ["","Основни правила, фази и дейности при разработване на проект","31"],
 ["","Използване на скриптов текстов език за програмиране за реализиране на конкретен проект","32"],
 ["","Защита на проект","33"],
 ["","Създаване на видеоклип, съдържащ графична и звукова информация","34"],
 ["","Създаване на видеоклип, съдържащ графична и звукова информация (упражнение)","35"],
 ["","Създаване на компютърна презентация с вграждане на звукови и видеообекти","36"],
 ["","Използване на диаграми, графики, графични схеми и таблици в презентация","37"],
 ["","Използване на графични схеми в презентация (упражнение)","38"],
 ["","Тест: Компютърна презентация","Т"],
 ["","Социални мрежи и защита на личната неприкосновеност","39"],
 ["","Какво научихте в 7. клас (обобщение)","О"],
 ["","Какво научихте в 7. клас (тест)","Т"]];
const cur=typeof CUR=="number"?CUR:-1;
/* KBASE – път до папката kmit/ от началната страница на класа (7-klas/index.html задава "kmit/"). */
const B=typeof KBASE=="string"?KBASE:"";
/* go(-1) – към началната страница на 7. клас, go(i) – към урок i */
function go(i){location.href=i<0||!P[i]||!P[i][0]?(B?"index.html":"../index.html"):B+P[i][0]}
/* ---------- меню ---------- */
let og=-1;
function tg(g,e){e.stopPropagation();og=og==g?-1:g;nav()}
document.addEventListener("click",e=>{if(e.target.closest&&e.target.closest(".menu a"))return;if(og!=-1){og=-1;nav()}});
document.addEventListener("keydown",e=>{if(e.key=="Escape"&&og!=-1){og=-1;nav()}});
const items=g=>g.r.map(i=>P[i][0]?`<a class="${i==cur?'on':''}" href="${B+P[i][0]}"${i==cur?' aria-current="page"':''}><span class="n">${P[i][2]}</span><span class="t">${P[i][1]}</span></a>`:`<a class="soon" aria-disabled="true" tabindex="-1"><span class="n">${P[i][2]}</span><span class="t">${P[i][1]}</span><span class="sn">скоро</span></a>`).join("");
(()=>{const s=document.createElement("style");s.textContent=`.menu a.soon{opacity:.55;cursor:default;pointer-events:none}.menu a .sn{margin-left:auto;flex:none;font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;padding:2px 8px;border-radius:99px;background:#eef0f4;color:#6b7280;align-self:center}`;document.head.appendChild(s)})();
function navIndex(){
  document.getElementById("nav").innerHTML='<a class="grp home" href="https://itzona.github.io/"><svg class="ln" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-3px;margin-right:6px"><path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/></svg>Начало</a>'+G.map((g,gi)=>
    `<div class="dd"><button class="grp ${g.r.includes(cur)?'on':''}" onclick="tg(${gi},event)" aria-expanded="${og==gi}">${g.n} ▾</button><div class="menu" style="display:${og==gi?'block':'none'}"><div class="mh">${g.full}</div>${items(g)}</div></div>`).join("");
}
function navLesson(){
  let bar=document.getElementById("itzbar");
  if(!bar){
    const st=document.createElement("style");
    st.textContent=`#itzbar{background:var(--card);border-bottom:1px solid var(--line);font-family:Inter,Manrope,system-ui,sans-serif;position:relative;z-index:20}
#itzbar .itzb-in{max-width:1140px;margin:0 auto;padding:8px max(5vw,16px);display:flex;flex-wrap:wrap;gap:6px;align-items:center}
#itzbar .itzb-g{font-family:inherit;font-weight:700;font-size:14px;line-height:1;color:var(--ink);background:none;border:1px solid var(--line);border-radius:9px;padding:10px 14px;min-height:40px;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;gap:6px}
#itzbar .itzb-g:hover{background:var(--line)}
#itzbar .itzb-g.on{background:var(--acc);border-color:var(--acc);color:#fff}
#itzbar .itzb-dd{position:relative}
#itzbar .menu{position:absolute;top:calc(100% + 6px);left:0;width:min(440px,calc(100vw - 32px));background:var(--card);border:1px solid var(--line);border-radius:12px;padding:6px;box-shadow:0 14px 34px -14px rgba(0,0,0,.35);max-height:70vh;overflow:auto}
#itzbar .mh{padding:8px 12px 6px;font-size:12px;color:var(--mute);font-weight:700;border-bottom:1px solid var(--line);margin-bottom:4px}
#itzbar .menu a{display:flex;gap:8px;padding:9px 12px;border-radius:8px;color:var(--ink);text-decoration:none;font-size:14px;line-height:1.35}
#itzbar .menu a:hover{background:var(--line)}
#itzbar .menu a.on{color:var(--acc);font-weight:700}
#itzbar .menu .n{flex:0 0 1.8em;color:var(--mute)}
#itzbar .menu a.soon{color:var(--mute);cursor:default}#itzbar .menu a.soon:hover{background:none}
@media(max-width:600px){#itzbar .itzb-dd{position:static}#itzbar .menu{left:16px;right:16px;width:auto}}`;
    document.head.appendChild(st);
    bar=document.createElement("div");bar.id="itzbar";bar.setAttribute("role","navigation");bar.setAttribute("aria-label","Менюта на модула");
    document.body.prepend(bar);
    /* горна част: предметът и класът (както на началната страница, но без рисунките) */
    if(!window.ITZ_HDR){window.ITZ_HDR={title:"Компютърно моделиране и информационни технологии",sub:"7. клас",home:"../index.html",type:"data",base:"../../"};const hs=document.createElement("script");hs.src="../../lesson-hdr.js?v=20261201";document.head.appendChild(hs)}
    /* общият вид на уроците (urok-clean.css) и лентата със съдържанието */
    {const bs=document.createElement("script");bs.src="../../lesson-bg.js?v=20261207c";document.head.appendChild(bs)}
  }
  bar.innerHTML='<div class="itzb-in"><a class="itzb-g" href="https://itzona.github.io/"><svg class="ln" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-3px;margin-right:6px"><path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/></svg></a><a class="itzb-g" href="../index.html">7. клас</a>'+G.map((g,gi)=>
    `<div class="itzb-dd"><button class="itzb-g ${g.r.includes(cur)?'on':''}" onclick="tg(${gi},event)" aria-expanded="${og==gi}">${g.n} ▾</button><div class="menu" style="display:${og==gi?'block':'none'}"><div class="mh">${g.full}</div>${items(g)}</div></div>`).join("")+'</div>';
}
function nav(){cur<0?navIndex():navLesson()}
nav();

const IT=(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=t=>String(t).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};

/* ---------- оцветяване на Python ---------- */
const KW=new Set("False None True and as assert break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield".split(" "));
const BI=new Set("print input int float str bool len range sum max min sorted round list dict set abs type enumerate zip open".split(" "));
function hl(s){let o='',i=0;
  while(i<s.length){const ch=s[i];
    if(ch=='#'){o+=`<span class="c">${esc(s.slice(i))}</span>`;break}
    if(ch=='"'||ch=="'"){let j=i+1;while(j<s.length&&s[j]!=ch){if(s[j]=='\\')j++;j++}let pre='';if(/[fFrR]$/.test(o.replace(/<[^>]*>/g,'').slice(-1))){}o+=`<span class="s">${esc(s.slice(i,j+1))}</span>`;i=j+1;continue}
    if(/[0-9]/.test(ch)&&!/[A-Za-z_0-9]/.test(s[i-1]||'')){let j=i;while(j<s.length&&/[0-9.]/.test(s[j]))j++;o+=`<span class="nm">${s.slice(i,j)}</span>`;i=j;continue}
    if(/[A-Za-z_Ѐ-ӿ]/.test(ch)){let j=i;while(j<s.length&&/[A-Za-z0-9_Ѐ-ӿ]/.test(s[j]))j++;const w=s.slice(i,j);
      o+=KW.has(w)?`<span class="k">${w}</span>`:BI.has(w)&&s[j]=='('?`<span class="bi">${w}</span>`:esc(w);i=j;continue}
    o+=esc(ch);i++}
  return o}
/* псевдокод: главните думи са ключови */
const PKW=/\b(НАЧАЛО|КРАЙ|ВЪВЕДИ|ИЗВЕДИ|АКО|ТО|ИНАЧЕ|КРАЙ_АКО|ДОКАТО|ПОВТАРЯЙ|КРАЙ_ДОКАТО|ЗА|ОТ|ДО|КРАЙ_ЗА|И|ИЛИ|НЕ)\b/g;
const hlp=s=>{const c=s.indexOf('//');const a=c<0?s:s.slice(0,c),b=c<0?'':s.slice(c);return esc(a).replace(/(„[^“]*“|"[^"]*")/g,'<span class="s">$1</span>').replace(/(^|[^\wА-я])(НАЧАЛО|КРАЙ_АКО|КРАЙ_ДОКАТО|КРАЙ_ЗА|КРАЙ|ВЪВЕДИ|ИЗВЕДИ|АКО|ТО|ИНАЧЕ|ДОКАТО|ЗА|ОТ|ДО|ИЛИ|НЕ|И)(?=$|[^\wА-я])/g,'$1<span class="k">$2</span>')+(b?`<span class="c">${esc(b)}</span>`:'')};

/* ---------- блокове с код: <pre class="pyc|psc" data-title> + по желание <ol class="lx"> ---------- */
function codes(){
  $$('pre.pyc,pre.psc').forEach(pre=>{
    const ps=pre.classList.contains('psc'),src=pre.textContent.replace(/^\n+/,'').replace(/\s+$/,''),lines=src.split('\n');
    const box=document.createElement('div');box.className='vba-box'+(ps?' pseudo':'');
    box.innerHTML=`<div class="hd"><span>${ps?'📝':'🐍'} ${esc(pre.dataset.title||(ps?'Псевдокод':'Python'))}</span><button type="button">📋 Копирай</button></div><div class="lines">${lines.map((l,i)=>`<div class="ln" data-n="${i+1}"><b>${i+1}</b><span>${(ps?hlp:hl)(l)||' '}</span></div>`).join('')}</div>`;
    const notes=pre.dataset.notes&&document.getElementById(pre.dataset.notes);
    pre.replaceWith(box);
    const cb=$('.hd button',box);cb.onclick=()=>{const ok=()=>{cb.textContent='✔ Копирано';setTimeout(()=>cb.textContent='📋 Копирай',1500)};if(navigator.clipboard)navigator.clipboard.writeText(src).then(ok,()=>{})};
    const ol=notes||box.nextElementSibling;
    if(ol&&ol.matches('ol.lx')){box.classList.add('has-notes');
      const lis=$$('li',ol),rng=li=>{const r=[];String(li.dataset.l).split(',').forEach(p=>{const[a,b]=p.split('-').map(Number);for(let n=a;n<=(b||a);n++)r.push(n)});return r};
      const mark=li=>{lis.forEach(x=>x.classList.toggle('on',x==li));const r=li?rng(li):[];$$('.ln',box).forEach(l=>l.classList.toggle('on',r.includes(+l.dataset.n)))};
      lis.forEach(li=>{li.tabIndex=0;li.onclick=()=>mark(li);li.onkeydown=e=>{if(e.key=='Enter'||e.key==' '){e.preventDefault();mark(li)}}});
      $$('.ln',box).forEach(l=>l.onclick=()=>{const li=lis.find(x=>rng(x).includes(+l.dataset.n));mark(li||null)})}
  });
}

/* ---------- разпредели в групи ---------- */
function classify(id,o){const el=document.getElementById(id);if(!el)return;
  let sel=null,done=0,right=0;const items=shuffle(o.items.map((x,i)=>({t:x[0],c:x[1],w:x[2]||'',i})));
  el.classList.add('cls');
  el.innerHTML=`<p class="note">${o.hint||'Щракни върху карта, после върху групата, в която мислиш, че принадлежи.'}</p><div class="pool">${items.map(x=>`<button type="button" class="chip" data-i="${x.i}">${esc(x.t)}</button>`).join('')}</div>
  <div class="cats" style="--n:${o.cats.length}">${o.cats.map((c,k)=>`<div class="cat" data-k="${k}" tabindex="0" role="button" aria-label="Група ${esc(c)}"><h4>${c}</h4><div class="in"></div></div>`).join('')}</div>
  <div class="fbk" aria-live="polite"></div><div class="row"><span class="score"></span><button type="button" class="btn ghost again">↺ Отначало</button></div>`;
  const fb=$('.fbk',el),sc=$('.score',el);
  const upd=()=>sc.textContent=`Верни: ${right} от ${done}${done==items.length?(right==items.length?' 🎉 Отлично!':' – виж обясненията'):''}`;
  $$('.chip',el).forEach(b=>b.onclick=()=>{if(b.disabled)return;$$('.chip',el).forEach(x=>x.classList.remove('sel'));b.classList.add('sel');sel=b});
  const put=cat=>{if(!sel)return;const it=o.items[+sel.dataset.i],k=+cat.dataset.k,ok=it[1]==k;
    const c=document.createElement('span');c.className='chip '+(ok?'ok':'bad');c.textContent=it[0]+(ok?' ✔':' ✘');$('.in',cat).append(c);
    sel.remove();sel=null;done++;if(ok)right++;
    fb.innerHTML=(ok?'<b>✔ Вярно.</b> ':`<b>✘ Не.</b> Правилната група е „${o.cats[it[1]]}“. `)+esc(it[2]||'');fb.className='fbk '+(ok?'ok':'bad');upd()};
  $$('.cat',el).forEach(c=>{c.onclick=()=>put(c);c.onkeydown=e=>{if(e.key=='Enter'||e.key==' '){e.preventDefault();put(c)}}});
  $('.again',el).onclick=()=>classify(id,o);upd()}

/* ---------- подреди ---------- */
function order(id,o){const el=document.getElementById(id);if(!el)return;
  let arr=shuffle(o.items.map((t,i)=>({t,i})));if(arr.every((x,i)=>x.i==i))arr.reverse();
  el.classList.add('ord');
  const draw=(chk)=>{el.innerHTML=`<p class="note">${o.hint||'Подреди с бутоните ▲ ▼ и натисни „Провери“.'}</p><ol>${arr.map((x,k)=>`<li class="${chk?(x.i==k?'ok':'bad'):''}"><span>${esc(x.t)}</span><span class="mv"><button type="button" data-k="${k}" data-d="-1" aria-label="Нагоре"${k==0?' disabled':''}>▲</button><button type="button" data-k="${k}" data-d="1" aria-label="Надолу"${k==arr.length-1?' disabled':''}>▼</button></span></li>`).join('')}</ol>
    <div class="row"><button type="button" class="btn chk">✔ Провери</button><button type="button" class="btn ghost again">↺ Разбъркай</button><span class="score" aria-live="polite">${chk?(arr.every((x,k)=>x.i==k)?'🎉 Правилно! '+(o.ok||''):`Верни места: ${arr.filter((x,k)=>x.i==k).length} от ${arr.length}`):''}</span></div>`;
    $$('.mv button',el).forEach(b=>b.onclick=()=>{const k=+b.dataset.k,d=+b.dataset.d;[arr[k],arr[k+d]]=[arr[k+d],arr[k]];draw()});
    $('.chk',el).onclick=()=>draw(true);$('.again',el).onclick=()=>order(id,o)};
  draw()}

/* ---------- проследяване на код ---------- */
function trace(id,o){const el=document.getElementById(id);if(!el)return;let k=-1,tm=null;
  el.classList.add('trc');
  el.innerHTML=`<div class="vba-box"><div class="hd"><span>${o.pseudo?'📝':'🐍'} ${esc(o.title||'Проследяване')}</span></div><div class="lines"></div></div>
  <div><div class="watch"></div><div class="cons"><div class="ch">Изход (конзола)</div><pre></pre></div>${o.note?`<p class="note">${o.note}</p>`:''}
  <div class="row"><button type="button" class="btn ghost" data-a="p">◀ Назад</button><button type="button" class="btn" data-a="n">Стъпка ▶</button><button type="button" class="btn ghost" data-a="r">⏩ Докрай</button><button type="button" class="btn ghost" data-a="z">↺</button></div><p class="note sinfo" aria-live="polite"></p></div>`;
  const L=$('.lines',el),W=$('.watch',el),C=$('.cons pre',el),I=$('.sinfo',el);
  const draw=()=>{const s=o.steps[k]||{};L.innerHTML=o.code.map((l,i)=>`<div class="ln${s.l==i+1?' on':''}"><b>${i+1}</b><span>${(o.pseudo?hlp:hl)(l)||' '}</span></div>`).join('');
    const vars=s.v||{};W.innerHTML=Object.keys(vars).length?Object.entries(vars).map(([a,b])=>`<div>${esc(a)} = <b>${esc(b)}</b></div>`).join(''):'<div class="muted">Още няма променливи</div>';
    C.textContent=o.steps.slice(0,k+1).map(x=>x.o).filter(x=>x!=null).join('\n');
    I.innerHTML=k<0?'Натисни „Стъпка ▶“.':`Стъпка ${k+1} от ${o.steps.length}${s.t?' – '+s.t:''}`;
    $('[data-a=p]',el).disabled=k<0;$('[data-a=n]',el).disabled=k>=o.steps.length-1};
  $('[data-a=n]',el).onclick=()=>{k=Math.min(o.steps.length-1,k+1);draw()};
  $('[data-a=p]',el).onclick=()=>{k=Math.max(-1,k-1);draw()};
  $('[data-a=z]',el).onclick=()=>{clearInterval(tm);k=-1;draw()};
  $('[data-a=r]',el).onclick=()=>{clearInterval(tm);tm=setInterval(()=>{if(k>=o.steps.length-1)return clearInterval(tm);k++;draw()},350)};
  draw()}

/* ---------- Python в браузъра ---------- */
let pyP=null;
function loadPy(status){if(pyP)return pyP;
  pyP=new Promise((res,rej)=>{status('⏳ Зареждам Python в браузъра (само първия път, до ~20 секунди)…');
    const s=document.createElement('script');s.src='https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js';
    s.onload=async()=>{try{const py=await loadPyodide();await py.runPythonAsync("import builtins, js\ndef _inp(p=''):\n    r = js.prompt(str(p))\n    return '' if r is None else str(r)\nbuiltins.input = _inp");res(py)}catch(e){rej(e)}};
    s.onerror=()=>rej(new Error('няма връзка с cdn.jsdelivr.net'));document.head.append(s)});
  pyP.catch(()=>{pyP=null});return pyP}
function pyRunners(){
  $$('div.py').forEach(d=>{
    const src=d.textContent.replace(/^\n+/,'').replace(/\s+$/,''),exp=d.dataset.out,files=(d.dataset.files||'').split(',').filter(Boolean);
    d.innerHTML=`<div class="pyhd"><span>🐍 ${esc(d.dataset.title||'Опитай сам – можеш да променяш кода')}</span><span class="row" style="gap:6px"><button type="button" class="btn run">▶ Изпълни</button><button type="button" class="btn ghost rst" title="Върни оригиналния код">↺</button></span></div>
    <div class="ed"><pre class="hl" aria-hidden="true"></pre><textarea spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="Код на Python"></textarea></div>
    <div class="out"><div class="oh">Изход</div><pre class="o">${exp?'':d.dataset.img?'<span class="muted">Очакван резултат – диаграмата отдолу. Натисни „▶ Изпълни“, за да я начертаеш сам.</span>':'Натисни „▶ Изпълни“.'}</pre><div class="imgs"></div></div>`;
    const ta=$('textarea',d),hp=$('.hl',d),o=$('.o',d),imgs=$('.imgs',d);
    const paint=()=>{hp.innerHTML=ta.value.split('\n').map(l=>hl(l)||' ').join('\n')+'\n';ta.style.height='auto';ta.style.height=(ta.scrollHeight+4)+'px';hp.style.height=ta.style.height};
    ta.value=src;paint();ta.oninput=paint;
    ta.onkeydown=e=>{if(e.key=='Tab'){e.preventDefault();const s=ta.selectionStart;ta.setRangeText('    ',s,ta.selectionEnd,'end');paint()}if(e.key=='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();run()}};
    if(exp)o.innerHTML=`<span class="muted">Очакван резултат:</span>\n${esc(exp)}`;
    const expImg=d.dataset.img;if(expImg)imgs.innerHTML=`<img alt="Очаквана диаграма" src="${expImg}">`;
    $('.rst',d).onclick=()=>{ta.value=src;paint()};
    const status=t=>{o.textContent=t};
    async function run(){const b=$('.run',d);b.disabled=true;imgs.innerHTML='';
      try{const py=await loadPy(status);status('⏳ Изпълнявам…');
        for(const f of files){try{const r=await fetch(f);if(!r.ok)throw 0;py.FS.writeFile(f.split('/').pop(),new Uint8Array(await r.arrayBuffer()))}catch(e){throw new Error('не мога да заредя файла '+f+' (отвори страницата от сайта, не от диска)')}}
        let out='';py.setStdout({batched:s=>out+=s+'\n'});py.setStderr({batched:s=>out+=s+'\n'});
        await py.loadPackagesFromImports(ta.value);
        const mpl=/matplotlib/.test(ta.value);if(mpl)await py.runPythonAsync("import matplotlib\nmatplotlib.use('agg')");
        try{await py.runPythonAsync(ta.value)}catch(e){out+=String(e.message||e).split('\n').filter(l=>!/^  File "<exec>"|^  File "\/lib/.test(l)||/line \d+/.test(l)).slice(-4).join('\n').replace(/File "<exec>", /g,'')}
        if(mpl){const pics=py.runPython("import base64, io\nimport matplotlib.pyplot as plt\n_r=[]\nfor _n in plt.get_fignums():\n    _b=io.BytesIO(); plt.figure(_n).savefig(_b, format='png', dpi=110, bbox_inches='tight'); _r.append(base64.b64encode(_b.getvalue()).decode())\nplt.close('all')\n_r").toJs();
          imgs.innerHTML=pics.map(p=>`<img alt="Диаграма от кода" src="data:image/png;base64,${p}">`).join('')}
        o.textContent=out.trim()||'(програмата не изведе нищо)'}
      catch(e){o.innerHTML=`<span style="color:#b42318">Python не можа да се зареди: ${esc(e.message||e)}.</span>\nМожеш да копираш кода в Thonny или на https://www.online-python.com.${exp?'\n\n<span class="muted">Очакван резултат:</span>\n'+esc(exp):''}`;if(d.dataset.img)imgs.innerHTML=`<img alt="Очаквана диаграма" src="${d.dataset.img}">`}
      finally{b.disabled=false}}
    $('.run',d).onclick=run;
  });
}

/* ---------- чатбот (сценарии с избор на промпт) ---------- */
function chat(id,o){const el=document.getElementById(id);if(!el)return;el.classList.add('chatsim');
  el.innerHTML=`<div class="chat-scr"><div class="chat-top">🤖 ${esc(o.bot||'Чатбот с ИИ')}</div><div class="msgs"></div></div><div class="opts"></div><div class="fbk" aria-live="polite"></div>`;
  const M=$('.msgs',el),O=$('.opts',el),F=$('.fbk',el);let st=0;
  const add=(who,t)=>{const b=document.createElement('div');b.className='bub '+who;b.innerHTML=t;M.append(b);M.scrollTop=M.scrollHeight};
  const step=()=>{const s=o.steps[st];if(!s){O.innerHTML=`<button type="button" class="btn ghost">↺ Отначало</button>`;$('button',O).onclick=()=>{M.innerHTML='';F.textContent='';st=0;step()};return}
    if(s.q)F.innerHTML=`<b>${s.q}</b>`;
    O.innerHTML=s.opts.map((x,i)=>`<button type="button" class="opt" data-i="${i}">${esc(x.p)}</button>`).join('');
    $$('.opt',O).forEach(b=>b.onclick=()=>{const x=s.opts[+b.dataset.i];add('me',esc(x.p));O.innerHTML='';
      const typing=document.createElement('div');typing.className='bub bot';typing.textContent='…';M.append(typing);
      setTimeout(()=>{typing.remove();add('bot',x.a);F.innerHTML=`<span class="grade g${x.g}">${['','⚠️ Слаб промпт','👍 По-добре','🌟 Отличен промпт'][x.g]}</span> ${x.w}`;
        O.innerHTML=x.g<3&&!s.next?`<button type="button" class="btn ghost">↩ Опитай с друг промпт</button>`:`<button type="button" class="btn">Напред →</button>`;
        $('button',O).onclick=()=>{if(x.g<3&&!s.next){step()}else{st++;step()}}},650)})};
  step()}

const init=()=>{codes();pyRunners()};
return{hl,hlp,codes,classify,order,trace,pyRunners,chat,init,esc,shuffle};
})();


/* ================= K7 – електронна таблица и диаграми =================
   K7.sheet(id,{head:[…],rows:[[…]],sort:true,find:true,title})  – таблица със сортиране и търсене/замяна
   K7.formula(id,{head,rows,tasks:[{q,ans:"=SUM(B2:B6)",hint}]}) – ученикът пише формула; приема се всяка
        формула, която дава същия резултат като ans (поддържа + - * / ( ), клетки, области и SUM, AVERAGE, MIN, MAX, COUNT)
   K7.chart(id,{labels,series:[{name,data}],types:["col","bar","line","pie"],title,unit})
   K7.climate(id,{months,t,p,title}) – климатограма: валежи (стълбове, дясна ос) и температура (линия, лява ос) */
const K7=(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=IT.esc,L=i=>String.fromCharCode(65+i);
const isNum=v=>v!==""&&v!==null&&!isNaN(+v);
const fmt=v=>typeof v=="number"?(Math.round(v*100)/100).toString():v;
const grid=(head,rows,o={})=>`<div class="scroll"><table class="k7s"><thead><tr><th class="rn"></th>${head.map((h,i)=>`<th class="cl">${L(i)}</th>`).join("")}</tr></thead><tbody>
 <tr class="hdr"><th class="rn">1</th>${head.map((h,i)=>`<td>${esc(h)}${o.sort?`<span class="srt"><button type="button" data-c="${i}" data-d="1" title="Сортирай по възходящ ред (А→Я, 0→9)" aria-label="Сортирай ${esc(h)} възходящо">▲</button><button type="button" data-c="${i}" data-d="-1" title="Сортирай по низходящ ред (Я→А, 9→0)" aria-label="Сортирай ${esc(h)} низходящо">▼</button></span>`:""}</td>`).join("")}</tr>
 ${rows.map((r,k)=>`<tr><th class="rn">${k+2}</th>${r.map((c,i)=>`<td class="${isNum(c)?"n":""}${o.mark&&o.mark(k,i)?" hit":""}" data-r="${k}" data-c="${i}">${esc(fmt(c))}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;

function sheet(id,o){const el=document.getElementById(id);if(!el)return;el.classList.add("k7box");
  let rows=o.rows.map(r=>r.slice()),hits=[];const orig=o.rows.map(r=>r.slice());
  const draw=msg=>{el.innerHTML=(o.title?`<div class="k7t">${esc(o.title)}</div>`:"")+
    (o.find?`<div class="k7f"><label>Търси <input class="fq" value="${esc(o.q||"")}"></label><label>Замени с <input class="fr" value="${esc(o.r||"")}"></label><label class="ck"><input type="checkbox" class="fw"> цялото съдържание на клетката</label><button type="button" class="btn ghost fn">Намери всички</button><button type="button" class="btn fz">Замени всички</button></div>`:"")+
    grid(o.head,rows,{sort:o.sort,mark:(k,i)=>hits.some(h=>h[0]==k&&h[1]==i)})+
    `<div class="row"><span class="score k7m" aria-live="polite">${msg||""}</span><button type="button" class="btn ghost rs">↺ Върни таблицата</button></div>`;
    $$(".srt button",el).forEach(b=>b.onclick=()=>{const c=+b.dataset.c,d=+b.dataset.d;
      rows.sort((a,b)=>{const x=a[c],y=b[c];return d*(isNum(x)&&isNum(y)?x-y:String(x).localeCompare(String(y),"bg"))});hits=[];
      draw(`Сортирано по „${o.head[c]}“ – ${d>0?"възходящ ред (A→Я, 0→9)":"низходящ ред (Я→А, 9→0)"}. Редовете се местят цели – данните на всеки ред остават заедно.`)});
    $(".rs",el).onclick=()=>{rows=orig.map(r=>r.slice());hits=[];draw("")};
    if(o.find){const q=$(".fq",el),r=$(".fr",el),w=$(".fw",el);
      const find=()=>{const t=q.value.trim().toLowerCase();hits=[];if(!t)return 0;
        rows.forEach((row,k)=>row.forEach((c,i)=>{const s=String(c).toLowerCase();if(w.checked?s==t:s.includes(t))hits.push([k,i])}));return hits.length};
      $(".fn",el).onclick=()=>{const qv=q.value,rv=r.value,wc=w.checked,n=find();draw(q.value.trim()?`Намерени клетки: ${n}`:"Напиши какво търсиш.");$(".fq",el).value=qv;$(".fr",el).value=rv;$(".fw",el).checked=wc};
      $(".fz",el).onclick=()=>{const qv=q.value,rv=r.value,wc=w.checked,t=qv.trim();if(!t){draw("Напиши какво търсиш.");return}
        const n=find(),re=new RegExp(t.replace(/[.*+?^${}()|[\]\\]/g,"\\$&"),"gi");
        hits.forEach(([k,i])=>{const v=wc?rv:String(rows[k][i]).replace(re,rv);rows[k][i]=isNum(v)?+v:v});
        draw(n?`Заменени клетки: ${n}`:"Няма такива клетки.");$(".fq",el).value=qv;$(".fr",el).value=rv;$(".fw",el).checked=wc}}};
  draw("")}

/* ---------- изчисляване на проста формула ---------- */
function evalF(f,head,rows){
  let s=String(f).trim().toUpperCase().replace(/\s+/g,"").replace(/;/g,",");
  if(!s.startsWith("="))throw new Error("Формулата започва със знака =");
  s=s.slice(1);
  const val=ref=>{const m=ref.match(/^\$?([A-Z])\$?(\d+)$/),c=m[1].charCodeAt(0)-65,r=+m[2];
    if(r==1)return head[c];const v=(rows[r-2]||[])[c];if(v===undefined)throw new Error("Клетката "+ref+" е извън таблицата");return isNum(v)?+v:v};
  const rng=(a,b)=>{const pa=a.replace(/\$/g,"").match(/([A-Z])(\d+)/),pb=b.replace(/\$/g,"").match(/([A-Z])(\d+)/),out=[];
    for(let c=Math.min(pa[1].charCodeAt(0),pb[1].charCodeAt(0));c<=Math.max(pa[1].charCodeAt(0),pb[1].charCodeAt(0));c++)
      for(let r=Math.min(+pa[2],+pb[2]);r<=Math.max(+pa[2],+pb[2]);r++)out.push(val(String.fromCharCode(c)+r));return out};
  const nums=a=>a.flat(9).filter(v=>typeof v=="number");
  const F={SUM:(...a)=>nums(a).reduce((x,y)=>x+y,0),AVERAGE:(...a)=>{const n=nums(a);if(!n.length)throw new Error("#DIV/0!");return n.reduce((x,y)=>x+y,0)/n.length},
    MIN:(...a)=>Math.min(...nums(a)),MAX:(...a)=>Math.max(...nums(a)),COUNT:(...a)=>nums(a).length,ROUND:(x,n)=>Math.round(x*10**(n||0))/10**(n||0)};
  const AL={СУМА:"SUM",SUMA:"SUM",СРЕДНО:"AVERAGE",AVG:"AVERAGE",БРОЙ:"COUNT"};
  if(!/^[A-Z0-9$:.,+\-*/()А-Я]*$/.test(s))throw new Error("Непознат знак във формулата");
  let js=s.replace(/([A-ZА-Я]+)\(/g,(m,n)=>{n=AL[n]||n;if(!F[n])throw new Error("Непозната функция "+n);return "F."+n+"("})
    .replace(/(\$?[A-Z]\$?\d+):(\$?[A-Z]\$?\d+)/g,'R("$1","$2")')
    .replace(/(^|[^A-Z"$.])(\$?[A-Z]\$?\d+)(?![\d"])/g,'$1V("$2")');
  if(/[A-ZА-Я]{2,}(?!\()/.test(js.replace(/F\.[A-Z]+|R\("[^"]*","[^"]*"\)|V\("[^"]*"\)/g,"")))throw new Error("Провери адресите на клетките");
  let fn;try{fn=Function("F","R","V",'"use strict";return ('+js+")")}catch(e){throw new Error("Провери скобите и знаците във формулата")}
  const r=fn(F,rng,val);
  if(typeof r!="number"||!isFinite(r))throw new Error("#DIV/0! или текст в сметката");return r}

function formula(id,o){const el=document.getElementById(id);if(!el)return;el.classList.add("k7box");
  el.innerHTML=(o.title?`<div class="k7t">${esc(o.title)}</div>`:"")+grid(o.head,o.rows)+o.tasks.map((t,i)=>{const exp=evalF(t.ans,o.head,o.rows);
    return `<div class="k7q" data-i="${i}"><p><b>${i+1}.</b> ${t.q}</p><div class="k7in"><span class="fxl">fx</span><input spellcheck="false" autocomplete="off" placeholder="=…" aria-label="Формула за задача ${i+1}"><button type="button" class="btn">Провери</button><button type="button" class="btn ghost sh">Отговор</button></div><p class="fbk"></p></div>`}).join("");
  $$(".k7q",el).forEach(q=>{const t=o.tasks[+q.dataset.i],exp=evalF(t.ans,o.head,o.rows),inp=$("input",q),fb=$(".fbk",q);
    const chk=()=>{const v=inp.value.trim();if(!v){fb.className="fbk bad";fb.textContent="Напиши формулата.";return}
      try{const r=evalF(v,o.head,o.rows),ok=Math.abs(r-exp)<1e-9;fb.className="fbk "+(ok?"ok":"bad");
        fb.innerHTML=ok?`✔ Вярно! Резултатът е <b>${fmt(r)}</b>.`+(t.why?" "+t.why:""):`✘ Резултатът е ${fmt(r)}, а трябва да е ${fmt(exp)}.`+(t.hint?" Подсказка: "+t.hint:"")}
      catch(e){fb.className="fbk bad";fb.textContent="✘ "+e.message+(t.hint?". Подсказка: "+t.hint:"")}};
    $(".btn:not(.sh)",q).onclick=chk;inp.onkeydown=e=>{if(e.key=="Enter")chk()};
    $(".sh",q).onclick=()=>{fb.className="fbk ok";fb.innerHTML=`Една възможна формула: <code>${esc(t.ans)}</code> → ${fmt(exp)}`}})}

/* ---------- диаграми (SVG) ---------- */
const PAL=["#4F46E5","#16A34A","#EA580C","#0891B2","#DB2777","#CA8A04","#7C3AED","#64748B"];
const nice25=m=>{if(m<=0)return 1;const p=10**Math.floor(Math.log10(m)),f=m/p;return (f<=1?1:f<=2?2:f<=2.5?2.5:f<=5?5:10)*p};
const nice=m=>{if(m<=0)return 1;const p=10**Math.floor(Math.log10(m)),f=m/p;return (f<=1?1:f<=2?2:f<=5?5:10)*p};
function svgChart(type,o){const W=560,H=320,pl=46,pr=o.right?46:16,pt=16,pb=58,iw=W-pl-pr,ih=H-pt-pb,lab=o.labels,ser=o.series;
  let s=`<svg viewBox="0 0 ${W} ${H}" class="k7c" role="img" aria-label="${esc(o.title||"Диаграма")}">`;
  if(type=="pie"){const d=ser[0].data,tot=d.reduce((a,b)=>a+b,0);let a0=-Math.PI/2;const cx=170,cy=150,r=120;
    d.forEach((v,i)=>{const a1=a0+v/tot*2*Math.PI,big=a1-a0>Math.PI?1:0,x0=cx+r*Math.cos(a0),y0=cy+r*Math.sin(a0),x1=cx+r*Math.cos(a1),y1=cy+r*Math.sin(a1),am=(a0+a1)/2;
      s+=`<path d="M${cx},${cy} L${x0},${y0} A${r},${r} 0 ${big} 1 ${x1},${y1} Z" fill="${PAL[i%8]}" stroke="#fff" stroke-width="2"><title>${esc(lab[i])}: ${v}</title></path>`;
      if(v/tot>.05)s+=`<text x="${cx+r*.65*Math.cos(am)}" y="${cy+r*.65*Math.sin(am)+4}" text-anchor="middle" class="pl">${Math.round(v/tot*100)}%</text>`;a0=a1});
    lab.forEach((l,i)=>{s+=`<rect x="330" y="${30+i*24}" width="14" height="14" rx="3" fill="${PAL[i%8]}"/><text x="352" y="${42+i*24}" class="lg">${esc(l)} – ${d[i]}</text>`});
    return s+"</svg>"}
  const all=ser.filter(x=>!x.right).flatMap(x=>x.data),dmn=Math.min(0,...all),dmx=Math.max(...all,1);
  const st=nice25((dmx-dmn)/5),mnn=Math.floor(dmn/st)*st,mx=Math.ceil(dmx/st)*st,Y=v=>pt+ih-(v-mnn)/(mx-mnn)*ih;
  const n=lab.length,bw=iw/n,nt=Math.round((mx-mnn)/st);
  for(let k=0;k<=nt;k++){const v=mnn+st*k,y=Y(v);s+=`<line x1="${pl}" x2="${W-pr}" y1="${y}" y2="${y}" class="gl"/><text x="${pl-6}" y="${y+4}" text-anchor="end" class="ax">${fmt(v)}</text>`}
  if(o.right){/* дясна ос: нулата съвпада с нулата на лявата, деленията са на същите линии */
    const up=Math.round(mx/st),rst=nice25(Math.max(...ser.filter(x=>x.right).flatMap(x=>x.data),1)/up),rmx=rst*up;
    for(let k=0;k<=up;k++)s+=`<text x="${W-pr+6}" y="${Y(st*k)+4}" class="ax">${fmt(rst*k)}</text>`;
    s+=`<text x="${W-8}" y="${pt-4}" text-anchor="end" class="ax">${esc(o.right)}</text>`;o._rY=v=>Y(0)-v/rmx*(Y(0)-Y(mx))}
  if(o.left)s+=`<text x="4" y="${pt-4}" class="ax">${esc(o.left)}</text>`;
  if(type=="bar"){/* хоризонтални ленти */s=`<svg viewBox="0 0 ${W} ${H}" class="k7c" role="img" aria-label="${esc(o.title||"Диаграма")}">`;const lw=Math.min(250,Math.max(110,Math.max(...lab.map(x=>String(x).length))*7+14)),ix=W-lw-24,bh=(H-pt-40)/n,X=v=>lw+v/mx*ix;
    for(let k=0;k<=nt;k++){const v=st*k;s+=`<line y1="${pt}" y2="${H-40}" x1="${X(v)}" x2="${X(v)}" class="gl"/><text y="${H-24}" x="${X(v)}" text-anchor="middle" class="ax">${fmt(v)}</text>`}
    lab.forEach((l,i)=>{s+=`<text x="${lw-8}" y="${pt+i*bh+bh/2+4}" text-anchor="end" class="ax">${esc(l)}</text>`;
      ser.forEach((se,j)=>{const h=bh*.7/ser.length,y=pt+i*bh+bh*.15+j*h;s+=`<rect x="${lw}" y="${y}" width="${Math.max(0,X(se.data[i])-lw)}" height="${h-1}" rx="2" fill="${se.color||PAL[j]}"><title>${esc(l)}: ${se.data[i]}</title></rect>`})});
    return s+legend(ser,H-8)+"</svg>"}
  lab.forEach((l,i)=>{const x=pl+bw*i+bw/2;s+=`<text x="${x}" y="${H-pb+16}" text-anchor="middle" class="ax">${esc(l)}</text>`});
  ser.forEach((se,j)=>{const col=se.color||PAL[j],YY=se.right?o._rY:Y;
    if(type=="col"||se.type=="col"){const nb=ser.filter(x=>type=="col"||x.type=="col").length,jj=ser.filter((x,q)=>q<j&&(type=="col"||x.type=="col")).length,w=bw*.7/nb;
      se.data.forEach((v,i)=>{const x=pl+bw*i+bw*.15+jj*w,y0=YY(Math.max(0,v)),y1=YY(Math.min(0,v));s+=`<rect x="${x}" y="${y0}" width="${w-2}" height="${Math.max(0,y1-y0)}" rx="2" fill="${col}"><title>${esc(lab[i])}: ${v}</title></rect>`})}
    else{const pts=se.data.map((v,i)=>`${pl+bw*i+bw/2},${YY(v)}`).join(" ");s+=`<polyline points="${pts}" fill="none" stroke="${col}" stroke-width="3" stroke-linejoin="round"/>`+
      se.data.map((v,i)=>`<circle cx="${pl+bw*i+bw/2}" cy="${YY(v)}" r="4" fill="#fff" stroke="${col}" stroke-width="2.5"><title>${esc(lab[i])}: ${v}</title></circle>`).join("")}});
  if(mnn<0)s+=`<line x1="${pl}" x2="${W-pr}" y1="${Y(0)}" y2="${Y(0)}" stroke="#334155" stroke-width="1.5"/>`;
  return s+legend(ser,H-10)+"</svg>"}
const legend=(ser,y)=>{let x=60,s="";ser.forEach((se,j)=>{s+=`<rect x="${x}" y="${y-11}" width="14" height="14" rx="3" fill="${se.color||PAL[j]}"/><text x="${x+20}" y="${y+1}" class="lg">${esc(se.name)}</text>`;x+=40+se.name.length*8});return s};
const TN={col:"Колонна (хистограма)",bar:"Лентова",line:"Линейна (графика)",pie:"Кръгова"};
function chart(id,o){const el=document.getElementById(id);if(!el)return;el.classList.add("k7box");const types=o.types||["col"];let t=types[0];
  const draw=()=>{el.innerHTML=(o.title?`<div class="k7t">${esc(o.title)}</div>`:"")+(types.length>1?`<div class="k7tabs" role="tablist">${types.map(x=>`<button type="button" role="tab" aria-selected="${x==t}" class="${x==t?"on":""}" data-t="${x}">${TN[x]}</button>`).join("")}</div>`:"")+
    svgChart(t,o)+(o.notes&&o.notes[t]?`<p class="note">${o.notes[t]}</p>`:"");$$(".k7tabs button",el).forEach(b=>b.onclick=()=>{t=b.dataset.t;draw()})};draw()}
function climate(id,o){chart(id,{title:o.title,labels:o.months,left:"°C",right:"мм",series:[{name:"Валежи (мм)",data:o.p,type:"col",right:true,color:"#3B82F6"},{name:"Температура (°C)",data:o.t,color:"#DC2626"}],types:["combo"]})}
return{sheet,formula,chart,climate,evalF};
})();
