/* Общ скрипт за раздела „Интерактивни презентации“ (11. и 12. клас).
   Всеки урок е отделен файл в тази папка. Преди този скрипт страницата задава
   CUR – номер на урока, броен от 0 (-1 за началната страница на модула).
   Нов урок: добавете ред в P и номера му в r на съответния раздел в G. */
const G=[{n:"Уроци",ic:"📊",full:"Интерактивни презентации – 11. и 12. клас",r:[0,1,2,3]},
 {n:"Макроси",ic:"⚙️",full:"Макроси в PowerPoint (VBA)",r:[4,5,6]}];
/* Файл и заглавие на всеки урок (по реда на номерата) */
const P=[
 ["urok-1-mentimeter.html","Mentimeter: анкета в реално време"],
 ["urok-2-slido.html","Slido: анкети и въпроси в Google Slides"],
 ["urok-3-kahoot.html","Kahoot!: тест-състезание"],
 ["urok-4-ahaslides.html","AhaSlides: направи готова презентация интерактивна"],
 ["urok-5-makrosi-parvi-stapki.html","Макроси в PowerPoint: първи стъпки с VBA"],
 ["urok-6-makrosi-interaktiven-test.html","Интерактивен тест с макроси"],
 ["urok-7-makrosi-avtomatizacia.html","Макроси за автоматизация на презентацията"]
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
const menuHTML=()=>'<a class="grp home" href="https://itzona.github.io/">🏠 Начало</a><a class="grp cls" href="../11-klas/index.html">🎓 11. клас</a><a class="grp cls" href="../12-klas/index.html">🎓 12. клас</a>'+G.map((g,gi)=>
    `<div class="dd"><button class="grp ${g.r.includes(cur)?'on':''}" onclick="tg(${gi},event)" aria-expanded="${og==gi}">${g.ic} ${g.n} ▾</button><div class="menu" style="display:${og==gi?'block':'none'}"><div class="mh">${g.full}</div>${items(g)}</div></div>`).join("");
function navIndex(){document.getElementById("nav").innerHTML=menuHTML()}

/* Уроците имат собствено оформление, затова лентата с менютата носи свой стил (с префикс itzb-),
   а цветовете взема от променливите на урока (--card, --line, --ink, --acc). */
/* Уроците: горната част (заглавие и менюта) я рисува lesson-hdr.js с оформлението на началната страница */
let lessonInit=false;
function navLesson(){
  if(!lessonInit){lessonInit=true;
    if(!window.ITZ_HDR){window.ITZ_HDR={render:()=>nav(),title:"ИУЧ: Интерактивни презентации",sub:"Избираеми учебни часове (ИУЧ) по информационни технологии за 11. и 12. клас",home:"index.html",type:"ip",base:"../"};const hs=document.createElement("script");hs.src="../lesson-hdr.js?v=20261231";document.head.appendChild(hs)}
    {const LB={"0": ["Mentimeter", "Poll", "Word cloud", "Q&A", "Анкета", "Scale", "Live"], "1": ["Slido", "Q&A", "Poll", "Google Slides", "Quiz", "#"], "2": ["Kahoot!", "PIN", "Quiz", "⏱", "🏆", "Точки", "Podium"], "3": ["AhaSlides", "Spinner", "Quiz", "PDF", "PPTX", "Rank"], "4": ["Sub", "End Sub", "MsgBox", "InputBox", ".pptm", "VBA", "Developer"], "5": ["If", "Then", "Else", "Dim", "score", "MsgBox", "VBA"], "6": ["For Each", "Next", "Slide", "Shape", "Font", "F8", "VBA"]};if(!window.LESSON_BG&&LB[cur])window.LESSON_BG=LB[cur];window.MODULE_BG=window.MODULE_BG||["Poll", "Quiz", "Q&A", "Vote", "%", "QR", "Live", "🏆"];const bs=document.createElement("script");bs.src="../lesson-bg.js?v=20261230b";document.head.appendChild(bs)}
  }
  const el=document.getElementById("itznav");if(el)el.innerHTML=menuHTML();
}
function nav(){cur<0?navIndex():navLesson()}
nav();

/* ---------- Тест с избор: QUIZ=[{q,o:[...],a:верен индекс,w:обяснение}] ---------- */
function quizInit(){
  const box=document.getElementById("quizBox"),sc=document.getElementById("quizScore");
  if(!box||typeof QUIZ=="undefined")return;
  const key="ip_quiz_"+cur;let right=0,ans=0;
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

/* Началната страница на модула: същите плаващи думи като в уроците – в хедъра (зад учителката и учениците)
   и отстрани, вместо неподвижните думи от style.css. В уроците хедърът е същият, само без рисунките. */
if(cur<0){window.MODULE_BG=window.MODULE_BG||["Poll", "Quiz", "Q&A", "Vote", "%", "QR", "Live", "🏆"];const ns=document.createElement("style");ns.textContent="body.theme-12klas::before,body.theme-12klas::after{display:none}";document.head.appendChild(ns);const bs=document.createElement("script");bs.src="../lesson-bg.js?v=20261230b";document.head.appendChild(bs)}
