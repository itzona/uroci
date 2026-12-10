/* Общ скрипт за раздела „Интерактивни презентации“: 11. клас (ip11-*.html, начална страница 11-klas.html)
   и 12. клас (urok-*.html, начална страница index.html). Менюто показва само разделите на класа (поле k в G).
   Всеки урок е отделен файл в тази папка. Преди този скрипт страницата задава
   CUR – номер на урока, броен от 0 (-1 за началната страница на модула).
   Нов урок: добавете ред в P и номера му в r на съответния раздел в G.
   Уроците за 11. клас (ip11-*.html) се генерират от _shablon/genip/; третото поле в P е номерът им в програмата. */
const G=[{k:11,n:"Основи",full:"11. клас · Презентации, среди и графика",r:[7,8,9,10,11]},
 {k:11,n:"Анимации",full:"11. клас · Анимации, бутони и тригери",r:[12,13,14,15,16,17,18,19,20]},
 {k:11,n:"Мултимедия",full:"11. клас · Мултимедия и облачни платформи",r:[21,22,23,24,25,26,27,28,29,30]},
 {k:11,n:"Годишен проект",full:"11. клас · Годишен проект и представяне",r:[31,32,33,34,35,36,37,38,39,40,41,42]},
 {k:12,n:"Онлайн анкети",full:"12. клас · Mentimeter, Slido, Kahoot!, AhaSlides",r:[0,1,2,3]},
 {k:12,n:"Макроси",full:"12. клас · Макроси в PowerPoint (VBA)",r:[4,5,6]}];
/* Файл и заглавие на всеки урок (по реда на номерата) */
const P=[
 ["urok-1-mentimeter.html","Mentimeter: анкета в реално време"],
 ["urok-2-slido.html","Slido: анкети и въпроси в Google Slides"],
 ["urok-3-kahoot.html","Kahoot!: тест-състезание"],
 ["urok-4-ahaslides.html","AhaSlides: направи готова презентация интерактивна"],
 ["urok-5-makrosi-parvi-stapki.html","Макроси в PowerPoint: първи стъпки с VBA"],
 ["urok-6-makrosi-interaktiven-test.html","Интерактивен тест с макроси"],
 ["urok-7-makrosi-avtomatizacia.html","Макроси за автоматизация на презентацията"],
 ["ip11-01-vavedenie.html","Въведение. Основни принципи при изграждане на презентации","1"],
 ["ip11-02-sredi-za-prezentirane.html","Сравнение на средите за презентиране: PowerPoint, Canva, Prezi, Google Slides","2"],
 ["ip11-03-podbor-na-instrumenti.html","Подбор на инструменти спрямо целта и аудиторията","3"],
 ["ip11-04-vektorna-grafika.html","Графични обекти и векторна графика в презентации","4"],
 ["ip11-05-konceptualen-slaid.html","Графично оформяне на концептуален слайд","5"],
 ["ip11-06-animacionni-efekti.html","Анимационни ефекти – видове и предназначение","6"],
 ["ip11-07-vreme-i-posledovatelnost.html","Времетраене, последователност и задействане на анимации","7"],
 ["ip11-08-butoni-i-hipervrazki.html","Интерактивни бутони (Action Buttons) и хипервръзки","8"],
 ["ip11-09-nelineyna-navigacia.html","Нелинейна навигация с хипервръзки и бутони","9"],
 ["ip11-10-trigeri.html","Тригери (Triggers) – същност и приложения","10"],
 ["ip11-11-kuiz-s-trigeri-1.html","Интерактивен куиз с тригери (част 1)","11"],
 ["ip11-12-kuiz-s-trigeri-2.html","Интерактивен куиз с тригери (част 2)","12"],
 ["ip11-13-predstavyane-1.html","Представяне на интерактивния куиз (1)","13"],
 ["ip11-14-predstavyane-2.html","Представяне на интерактивния куиз (2)","14"],
 ["ip11-15-audio.html","Вграждане и работа с аудио файлове","15"],
 ["ip11-16-video.html","Вграждане и обработка на видео","16"],
 ["ip11-17-sinhronizacia.html","Синхронизация на мултимедия с анимации","17"],
 ["ip11-18-nelineyni-platformi-1.html","Нелинейни презентации: Zoom в PowerPoint","18"],
 ["ip11-19-nelineyni-platformi-2.html","Нелинейни презентации: идеята на Prezi","19"],
 ["ip11-20-prezi.html","Динамична презентация в Prezi","20"],
 ["ip11-21-canva.html","Canva – интерактивни възможности и шаблони","21"],
 ["ip11-22-dizain-v-canva.html","Дизайн на мултимедийно съдържание в Canva","22"],
 ["ip11-23-google-slides.html","Google Slides – съвместна работа в реално време","23"],
 ["ip11-24-ekipen-proekt.html","Екипен проект в облачна среда","24"],
 ["ip11-25-tema-i-plan.html","Годишен проект: тема и план на етапите","25"],
 ["ip11-26-platforma-i-resursi.html","Годишен проект: платформа и мултимедийни ресурси","26"],
 ["ip11-27-struktura-i-dizain.html","Годишен проект: структура и дизайн","27"],
 ["ip11-28-interaktivnost.html","Годишен проект: интерактивност","28"],
 ["ip11-29-multimedia-i-testvane.html","Годишен проект: мултимедия и тестване","29"],
 ["ip11-30-optimizacia-i-eksport.html","Оптимизация, експортиране и защита на презентацията","30"],
 ["ip11-31-publichno-predstavyane.html","Публично представяне: визуализация и говорене","31"],
 ["ip11-32-repeticia.html","Публично представяне: репетиция","32"],
 ["ip11-33-predstavyane-na-proekt-1.html","Представяне на годишния проект (1)","33"],
 ["ip11-34-predstavyane-na-proekt-2.html","Представяне на годишния проект (2)","34"],
 ["ip11-35-predstavyane-na-proekt-3.html","Представяне на годишния проект (3)","35"],
 ["ip11-36-obobshtenie.html","Годишно обобщение: придобитите дигитални умения","36"]
];
const cur=typeof CUR=="number"?CUR:-1;
/* клас: уроците от P[7] нататък и страницата 11-klas.html (IP_KLAS=11) са за 11. клас, останалите – за 12. клас */
const KL=cur>=7||window.IP_KLAS==11?11:12,HOME=KL==11?"11-klas.html":"index.html";
/* go(-1) – към началната страница на модула, go(i) – към урок i */
function go(i){location.href=i<0||!P[i]?HOME:P[i][0]}

/* ---------- Падащи менюта ---------- */
let og=-1;
function tg(g,e){e.stopPropagation();og=og==g?-1:g;nav()}
document.addEventListener("click",e=>{if(e.target.closest&&e.target.closest(".menu a"))return;if(og!=-1){og=-1;nav()}});
document.addEventListener("keydown",e=>{if(e.key=="Escape"&&og!=-1){og=-1;nav()}});
const items=g=>g.r.map(i=>`<a class="${i==cur?'on':''}" href="${P[i][0]}"${i==cur?' aria-current="page"':''}><span class="n">${P[i][2]||i+1}.</span><span class="t">${P[i][1]}</span></a>`).join("");

/* Началната страница на модула ползва общия стил (style.css). */
/* менюто – еднакво на началната страница на модула и в уроците */
const menuHTML=()=>'<a class="grp home" href="https://itzona.github.io/"><svg class="ln" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-3px;margin-right:6px"><path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/></svg>Начало</a><a class="grp cls" href="../'+KL+'-klas/index.html">'+KL+'. клас</a>'+G.map((g,gi)=>g.k!=KL?"":
    `<div class="dd"><button class="grp ${g.r.includes(cur)?'on':''}" onclick="tg(${gi},event)" aria-expanded="${og==gi}">${g.n} ▾</button><div class="menu" style="display:${og==gi?'block':'none'}"><div class="mh">${g.full}</div>${items(g)}</div></div>`).join("");
function navIndex(){document.getElementById("nav").innerHTML=menuHTML()}

/* Уроците имат собствено оформление, затова лентата с менютата носи свой стил (с префикс itzb-),
   а цветовете взема от променливите на урока (--card, --line, --ink, --acc). */
/* Уроците: горната част (заглавие и менюта) я рисува lesson-hdr.js с оформлението на началната страница */
let lessonInit=false;
function navLesson(){
  if(!lessonInit){lessonInit=true;
    if(!window.ITZ_HDR){window.ITZ_HDR={render:()=>nav(),title:"ИУЧ: Интерактивни презентации",sub:"Избираеми учебни часове (ИУЧ) по информационни технологии за "+KL+". клас",home:HOME,type:"ip",base:"../"};const hs=document.createElement("script");hs.src="../lesson-hdr.js?v=20261231";document.head.appendChild(hs)}
    {const LB={"0": ["Mentimeter", "Poll", "Word cloud", "Q&A", "Анкета", "Scale", "Live"], "1": ["Slido", "Q&A", "Poll", "Google Slides", "Quiz", "#"], "2": ["Kahoot!", "PIN", "Quiz", "⏱", "🏆", "Точки", "Podium"], "3": ["AhaSlides", "Spinner", "Quiz", "PDF", "PPTX", "Rank"], "4": ["Sub", "End Sub", "MsgBox", "InputBox", ".pptm", "VBA", "Developer"], "5": ["If", "Then", "Else", "Dim", "score", "MsgBox", "VBA"], "6": ["For Each", "Next", "Slide", "Shape", "Font", "F8", "VBA"]};if(!window.LESSON_BG&&LB[cur])window.LESSON_BG=LB[cur];window.MODULE_BG=window.MODULE_BG||["Poll", "Quiz", "Q&A", "Vote", "%", "QR", "Live", "🏆"];const bs=document.createElement("script");bs.src="../lesson-bg.js?v=20261207c";document.head.appendChild(bs)}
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

