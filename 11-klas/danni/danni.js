/* Общ скрипт за Модул 1 „Обработка и анализ на данни“ (11. клас). Направен по ../multimedia/mm.js.
   Всеки урок е отделен файл в тази папка. Преди този скрипт страницата задава
   CUR – номер на урока, броен от 0 (-1 за началната страница на модула).
   Нов урок: добавете ред в P и номера му в r на съответния раздел в G. */
const G=[
 {n:"Основи и справки",ic:"🧮",full:"Основни възможности, справки, логика и форматиране",r:[0,1,2,3,4]},
 {n:"Търсене и обобщаване",ic:"🔎",full:"Търсене, защита, обобщаващи таблици",r:[5,6,7]},
 {n:"Финанси и статистика",ic:"💰",full:"Финансови и статистически функции",r:[8,9]},
 {n:"Анализ и външни данни",ic:"🔮",full:"Сценарии и данни от външни източници",r:[10,11]},
 {n:"Големи обеми данни",ic:"🗄️",full:"Работа с големи обеми от данни",r:[12,13,14]}
];
/* Файл и заглавие на всеки урок (по реда на номерата) */
const P=[
 ["urok-1-et-osnovni.html","Електронни таблици – основни функционални характеристики"],
 ["urok-2-spravki.html","Изготвяне на справки: сортиране, филтриране, междинни суми"],
 ["urok-3-logicheski-funkcii.html","Логически функции, вложен IF и CHOOSE в Excel"],
 ["urok-4-uslovno-formatirane.html","Условно форматиране"],
 ["urok-5-imena-na-oblasti.html","Имена на области и приложения"],
 ["urok-6-tarsene-i-prepratki.html","Функции за търсене и препратки. Връзки между листове"],
 ["urok-7-zashtita.html","Защита на данните в електронни таблици"],
 ["urok-8-obobshtavashti-tablici.html","Обобщаващи таблици и диаграми"],
 ["urok-9-finansovi-funkcii.html","Вградени функции за финансови данни"],
 ["urok-10-statisticheski-funkcii.html","Вградени функции за статистически данни"],
 ["urok-11-scenarii.html","Сценарии: какво ще стане, ако…"],
 ["urok-12-vanshni-iztochnici.html","Четене на данни от външни източници"],
 ["urok-13-golemi-obemi.html","Функции за работа с големи обеми от данни"],
 ["urok-14-slozhni-problemi.html","Големи обеми от данни за решаване на сложни проблеми"],
 ["urok-15-test.html","Обобщителен тест: електронни таблици за големи обеми от данни"]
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
function navIndex(){
  document.getElementById("nav").innerHTML='<a class="grp home" href="https://itzona.github.io/">🏠 Начало</a><a class="grp cls" href="../index.html">🎓 11. клас</a>'+G.map((g,gi)=>
    `<div class="dd"><button class="grp ${g.r.includes(cur)?'on':''}" onclick="tg(${gi},event)" aria-expanded="${og==gi}">${g.ic} ${g.n} ▾</button><div class="menu" style="display:${og==gi?'block':'none'}"><div class="mh">${g.full}</div>${items(g)}</div></div>`).join("");
}

/* Уроците имат собствено оформление, затова лентата с менютата носи свой стил (с префикс itzb-),
   а цветовете взема от променливите на урока (--card, --line, --ink, --acc). */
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
#itzbar .menu{position:absolute;top:calc(100% + 6px);left:0;width:min(420px,calc(100vw - 32px));background:var(--card);border:1px solid var(--line);border-radius:12px;padding:6px;box-shadow:0 14px 34px -14px rgba(0,0,0,.35)}
#itzbar .mh{padding:8px 12px 6px;font-size:12px;color:var(--mute);font-weight:700;border-bottom:1px solid var(--line);margin-bottom:4px}
#itzbar .menu a{display:flex;gap:8px;padding:9px 12px;border-radius:8px;color:var(--ink);text-decoration:none;font-size:14px;line-height:1.35}
#itzbar .menu a:hover{background:var(--line)}
#itzbar .menu a.on{color:var(--acc);font-weight:700}
#itzbar .menu .n{flex:0 0 1.5em;color:var(--mute)}`;
    document.head.appendChild(st);
    bar=document.createElement("div");bar.id="itzbar";bar.setAttribute("role","navigation");bar.setAttribute("aria-label","Менюта на модула");
    document.body.prepend(bar);
    /* горна част: модулът и класът (както на началните страници, но без рисунките) */
    if(!window.ITZ_HDR){window.ITZ_HDR={title:"Модул 1: Обработка и анализ на данни",sub:"Профилираната подготовка по информационни технологии (ИТ) за 11. клас",home:"index.html",type:"data",base:"../../"};const hs=document.createElement("script");hs.src="../../lesson-hdr.js?v=20261201";document.head.appendChild(hs)}
    /* плаващи думи във фона според темата на урока */
    {const LB={};if(!window.LESSON_BG&&LB[cur])window.LESSON_BG=LB[cur];window.MODULE_BG=window.MODULE_BG||["=SUM()","=IF()","VLOOKUP","Σ","A1:B9","$A$1","%","AVERAGE","TRUE","FALSE","<",">","≥","≤","="];const bs=document.createElement("script");bs.src="../../lesson-bg.js?v=20261211";document.head.appendChild(bs)}
  }
  bar.innerHTML='<div class="itzb-in"><a class="itzb-g" href="https://itzona.github.io/">🏠 Начало</a><a class="itzb-g" href="../index.html">🎓 11. клас</a><a class="itzb-g" href="index.html">📊 Обработка и анализ на данни</a>'+G.map((g,gi)=>
    `<div class="itzb-dd"><button class="itzb-g ${g.r.includes(cur)?'on':''}" onclick="tg(${gi},event)" aria-expanded="${og==gi}">${g.ic} ${g.n} ▾</button><div class="menu" style="display:${og==gi?'block':'none'}"><div class="mh">${g.full}</div>${items(g)}</div></div>`).join("")+'</div>';
}
function nav(){cur<0?navIndex():navLesson()}
nav();
