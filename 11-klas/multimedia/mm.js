/* Общ скрипт за модула „Мултимедия“ (11. клас).
   Всеки урок е отделен файл в тази папка. Преди този скрипт страницата задава
   CUR – номер на урока, броен от 0 (-1 за началната страница на модула).
   Нов урок: добавете ред в P и номера му в r на съответния раздел в G. */
const G=[{n:"Компютърна графика",ic:"🎨",full:"Растерна графика и обработка на изображения",r:[0,1,2]},{n:"Графичен дизайн",ic:"🖌",full:"Графична визия: композиция и цвят",r:[3,4,5]}];
/* Файл и заглавие на всеки урок (по реда на номерата) */
const P=[
 ["urok-1-rasterna-grafika.html","Растерна графика, цветове и формати"],
 ["urok-2-gimp-stapka-po-stapka.html","GIMP стъпка по стъпка: от тъмна снимка до фотомонтаж"],
 ["urok-3-gimp-uprazhnenie.html","Упражнение в GIMP: почистване, размер, текст и цвят"],
 ["urok-4-grafichna-viziya.html","Графична визия: композиция, правила и цветен кръг"],
 ["urok-5-uprazhnenie-dizain.html","Упражнение в GIMP: флаер по правилата"],
 ["urok-6-uprazhnenie-canva.html","Упражнение в Canva: флаер, уеб банери и плакат"]
];
const cur=typeof CUR=="number"?CUR:-1;
/* go(-1) – към началната страница на модула, go(i) – към урок i */
function go(i){location.href=i<0||!P[i]?"index.html":P[i][0]}

/* ---------- Падащи менюта ---------- */
let og=-1;
function tg(g,e){e.stopPropagation();og=og==g?-1:g;nav()}
document.addEventListener("click",e=>{if(e.target.closest&&e.target.closest(".menu a"))return;if(og!=-1){og=-1;nav()}});
document.addEventListener("keydown",e=>{if(e.key=="Escape"&&og!=-1){og=-1;nav()}});
const items=g=>g.r.map(i=>`<a class="${i==cur?'on':''}" href="${P[i][0]}"${i==cur?' aria-current="page"':''}><span class="n">${i+1}.</span><span class="t">${P[i][1]}</span></a>`).join("");

/* Началната страница на модула ползва общия стил (style.css). */
/* менюто – еднакво на началната страница на модула и в уроците */
const menuHTML=()=>'<a class="grp home" href="https://itzona.github.io/"><svg class="ln" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-3px;margin-right:6px"><path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/></svg>Начало</a><a class="grp cls" href="../index.html">11. клас</a>'+G.map((g,gi)=>
    `<div class="dd"><button class="grp ${g.r.includes(cur)?'on':''}" onclick="tg(${gi},event)" aria-expanded="${og==gi}">${g.n} ▾</button><div class="menu" style="display:${og==gi?'block':'none'}"><div class="mh">${g.full}</div>${items(g)}</div></div>`).join("");
function navIndex(){document.getElementById("nav").innerHTML=menuHTML()}

/* Уроците имат собствено оформление, затова лентата с менютата носи свой стил (с префикс itzb-),
   а цветовете взема от променливите на урока (--card, --line, --ink, --acc). */
/* Уроците: горната част (заглавие и менюта) я рисува lesson-hdr.js с оформлението на началната страница */
let lessonInit=false;
function navLesson(){
  if(!lessonInit){lessonInit=true;
    if(!window.ITZ_HDR){window.ITZ_HDR={render:()=>nav(),title:"Модул 2: Мултимедия",sub:"Профилираната подготовка по информационни технологии (ИТ) за 11. клас",home:"index.html",type:"mm",base:"../../"};const hs=document.createElement("script");hs.src="../../lesson-hdr.js?v=20261231";document.head.appendChild(hs)}
    {const LB={"0": ["px", "Пиксел", "Растер", "Вектор", "RGB", "CMYK", "dpi", "ppi", "24 bit", "#FF8000", "PNG", "JPG", "GIF", "SVG"], "1": ["GIMP", "Слоеве", "Маска", "Levels", "Crop", "Blur", "Opacity", "XCF", "PNG", "Shift+M", "Ctrl+Z", "Fuzzy Select"], "2": ["Clone", "Heal", "Scale Image", "Canvas Size", "1:1", "Text", "Hue", "Drop Shadow", "1200 px", "400 × 400", "XCF", "Ctrl+клик"]};if(!window.LESSON_BG&&LB[cur])window.LESSON_BG=LB[cur];window.MODULE_BG=window.MODULE_BG||["px", "RGB", "PNG", "JPG", "GIMP"];const ns=document.createElement("style");ns.textContent="body::before,body::after{display:none}";document.head.appendChild(ns);const bs=document.createElement("script");bs.src="../../lesson-bg.js?v=20261207c";document.head.appendChild(bs)}
  }
  const el=document.getElementById("itznav");if(el)el.innerHTML=menuHTML();
}
function nav(){cur<0?navIndex():navLesson()}
nav();

/* ---------- Тест с избор: QUIZ=[{q,o:[...],a:верен индекс,w:обяснение}] ---------- */
function quizInit(){
  const box=document.getElementById("quizBox"),sc=document.getElementById("quizScore");
  if(!box||typeof QUIZ=="undefined")return;
  const key="mm11_quiz_"+cur;let right=0,ans=0;
  const esc=t=>String(t).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  let best=null;try{best=localStorage.getItem(key)}catch(e){}
  const score=()=>{sc.innerHTML=ans<QUIZ.length?`<span>Отговорени: ${ans} от ${QUIZ.length}${best!=null?` · Най-добър резултат досега: ${best} от ${QUIZ.length}`:""}</span>`:
    `<span>Резултат: ${right} от ${QUIZ.length} ${right==QUIZ.length?"🎉 Отлично!":right>=QUIZ.length*.7?"👍 Много добре!":"– препрочетете урока и опитайте пак"}</span><button type="button" id="quizAgain">Започни отначало</button>`;
    const b=document.getElementById("quizAgain");if(b)b.onclick=()=>{render();box.scrollIntoView({behavior:"smooth",block:"start"})}};
  function render(){right=0;ans=0;
    box.innerHTML=QUIZ.map((q,i)=>`<div class="qz" data-i="${i}"><h3><span>${i+1}.</span>${esc(q.q)}</h3>${q.o.map((o,j)=>`<button type="button" data-j="${j}">${esc(o)}</button>`).join("")}<div class="fb" hidden></div></div>`).join("");
    box.querySelectorAll(".qz").forEach(card=>{const q=QUIZ[+card.dataset.i];
      card.querySelectorAll("button").forEach(btn=>btn.onclick=()=>{const j=+btn.dataset.j,ok=j==q.a;
        card.querySelectorAll("button").forEach(b=>{b.disabled=true;if(+b.dataset.j==q.a)b.classList.add("ok")});
        if(!ok)btn.classList.add("bad");
        const fb=card.querySelector(".fb");fb.hidden=false;fb.className="fb "+(ok?"ok":"bad");
        fb.innerHTML=(ok?"<b>✔ Вярно!</b> ":`<b>✘ Грешно.</b> Верният отговор е: <b>${esc(q.o[q.a])}</b>. `)+esc(q.w);
        ans++;if(ok)right++;
        if(ans==QUIZ.length){if(best==null||right>+best){best=right;try{localStorage.setItem(key,right)}catch(e){}}}
        score()})});
    score()}
  render();
}
quizInit();

