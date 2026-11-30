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
/* менюто – еднакво на началната страница на модула и в уроците */
const menuHTML=()=>'<a class="grp home" href="https://itzona.github.io/">🏠 Начало</a><a class="grp cls" href="../index.html">🎓 11. клас</a>'+G.map((g,gi)=>
    `<div class="dd"><button class="grp ${g.r.includes(cur)?'on':''}" onclick="tg(${gi},event)" aria-expanded="${og==gi}">${g.ic} ${g.n} ▾</button><div class="menu" style="display:${og==gi?'block':'none'}"><div class="mh">${g.full}</div>${items(g)}</div></div>`).join("");
function navIndex(){document.getElementById("nav").innerHTML=menuHTML()}

/* Уроците имат собствено оформление, затова лентата с менютата носи свой стил (с префикс itzb-),
   а цветовете взема от променливите на урока (--card, --line, --ink, --acc). */
/* Уроците: горната част (заглавие и менюта) я рисува lesson-hdr.js с оформлението на началната страница */
let lessonInit=false;
function navLesson(){
  if(!lessonInit){lessonInit=true;
    if(!window.ITZ_HDR){window.ITZ_HDR={render:()=>nav(),title:"Модул 1: Обработка и анализ на данни",sub:"Профилираната подготовка по информационни технологии (ИТ) за 11. клас",home:"index.html",type:"data",base:"../../"};const hs=document.createElement("script");hs.src="../../lesson-hdr.js?v=20261231";document.head.appendChild(hs)}
    {const LB={};if(!window.LESSON_BG&&LB[cur])window.LESSON_BG=LB[cur];window.MODULE_BG=window.MODULE_BG||["=SUM()","=IF()","VLOOKUP","Σ","A1:B9","$A$1","%","AVERAGE","TRUE","FALSE","<",">","≥","≤","="];const bs=document.createElement("script");bs.src="../../lesson-bg.js?v=20261230b";document.head.appendChild(bs)}
  }
  const el=document.getElementById("itznav");if(el)el.innerHTML=menuHTML();
}
function nav(){cur<0?navIndex():navLesson()}
nav();

/* Началната страница на модула: същите плаващи думи като в уроците – в хедъра (зад учителката и учениците)
   и отстрани, вместо неподвижните думи от style.css. В уроците хедърът е същият, само без рисунките. */
if(cur<0){window.MODULE_BG=window.MODULE_BG||["=SUM()","=IF()","VLOOKUP","Σ","A1:B9","$A$1","%","AVERAGE","TRUE","FALSE","<",">","≥","≤","=","COUNT","MIN","XLSX","chart"];const ns=document.createElement("style");ns.textContent="body.theme-12klas::before,body.theme-12klas::after{display:none}";document.head.appendChild(ns);const bs=document.createElement("script");bs.src="../../lesson-bg.js?v=20261230b";document.head.appendChild(bs)}
