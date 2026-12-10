/* Интерактивни демонстрации за уроците „Интерактивни презентации“, 11. клас (ip11-*.html).
   Всяка функция рисува в <div id="…">:
   IP.anim(id)               – видове анимации (вход, акцент, изход, път на движение);
   IP.timing(id,{items})     – начало, продължителност и закъснение на анимациите + времева линия;
   IP.trigger(id,{q,o,a})    – слайд с тригери: щракване върху отговор показва „Вярно“/„Грешно“;
   IP.nav(id,{slides})       – нелинейна презентация с меню, хипервръзки и бутон „Начало“;
   IP.pick(id)               – избор на среда за презентиране по критерии;
   IP.check(id,{items,levels}) – критерии за оценяване / контролен списък (помни се на устройството);
                               items=[[текст, точки], …]; с levels:4 всеки критерий се оценява с ниво 0–4, превърнато в точки;
   IP.timer(id,{min})        – хронометър за репетиция с време по слайдове;
   IP.merge(id)              – обединяване на фигури (Merge Shapes);
   IP.sync(id)               – аудио с отметки, при които се появяват обекти;
   IP.rule(id)               – проверка на текста на слайд (правило 6×6);
   IP.contrast(id)           – контраст между цвета на текста и фона. */
const IP=(()=>{
const $=id=>document.getElementById(id);
const esc=t=>String(t).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const W=(id,html)=>{const el=$(id);if(!el)return null;el.classList.add("ipw");el.innerHTML=html;return el};
const store={get:k=>{try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}},set:(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};

/* ---------- видове анимации ---------- */
const AN={
 "Вход":{c:"g",d:"Обектът се появява на слайда. В PowerPoint иконата е зелена звезда.",l:[["Appear","Поява","a-fade",.05],["Fade","Избледняване","a-fade",.8],["Fly In","Влитане","a-fly",.7],["Zoom","Мащабиране","a-zoom",.6],["Wipe","Изтриване","a-wipe",.8],["Bounce","Отскок","a-bounce",1.1]]},
 "Акцент":{c:"y",d:"Обектът вече е на слайда и привлича вниманието. Иконата е жълта звезда.",l:[["Pulse","Пулс","a-pulse",.6],["Spin","Завъртане","a-spin",1],["Grow/Shrink","Увеличаване/намаляване","a-grow",.6,1],["Fill Color","Цвят на запълване","a-color",1],["Teeter","Разклащане","a-teeter",.7]]},
 "Изход":{c:"r",d:"Обектът напуска слайда. Иконата е червена звезда.",l:[["Fade","Избледняване","a-fadeout",.8,1],["Fly Out","Отлитане","a-flyout",.7,1],["Shrink & Turn","Свиване","a-shrink",.7,1]]},
 "Път на движение":{c:"p",d:"Обектът се движи по линия или крива (Motion Paths). На слайда пътят се вижда като пунктир.",l:[["Lines","Линия","a-line",1.2,1],["Arcs","Дъга","a-arc",1.4],["Circle","Кръг","a-circle",1.6]]}};
function anim(id){
  const el=W(id,`<div class="an-legend">${Object.entries(AN).map(([k,v])=>`<span><i style="background:${{g:"#22c55e",y:"#eab308",r:"#ef4444",p:"#8b5cf6"}[v.c]}"></i>${k}</span>`).join("")}</div>
  ${Object.entries(AN).map(([k,v],gi)=>`<div class="bar"><b>${k}:</b>${v.l.map((a,i)=>`<button type="button" class="o ${v.c}" data-g="${k}" data-i="${i}">${a[1]} <small>(${a[0]})</small></button>`).join("")}</div>`).join("")}
  <div class="stage"><div class="an-obj">Обект</div></div><div class="out" aria-live="polite">Избери ефект, за да го видиш.</div>`);
  if(!el)return;const o=el.querySelector(".an-obj"),out=el.querySelector(".out");
  el.querySelectorAll("button.o").forEach(b=>b.onclick=()=>{const g=AN[b.dataset.g],a=g.l[+b.dataset.i];
    el.querySelectorAll("button.o").forEach(x=>x.classList.toggle("on",x===b));
    o.style.animation="none";void o.offsetWidth;
    o.style.animation=`${a[2]} ${a[3]}s ease-out${a[4]?" forwards":""}`;
    if(a[4])setTimeout(()=>{o.style.animation="none"},a[3]*1000+900);
    out.innerHTML=`<b>${b.dataset.g} – ${a[1]} (${a[0]}).</b> ${g.d}`})}

/* ---------- начало, продължителност, закъснение ---------- */
const ST=[["click","При щракване (On Click)"],["with","С предишния (With Previous)"],["after","След предишния (After Previous)"]];
function timing(id,cfg){
  const items=(cfg&&cfg.items)||[{t:"Заглавие",s:"after",d:1,l:0},{t:"Снимка",s:"with",d:1,l:.5},{t:"Точка 1",s:"click",d:.5,l:0},{t:"Точка 2",s:"after",d:.5,l:.5}];
  const el=W(id,`<div class="tm-rows">${items.map((it,i)=>`<div class="tm-row" data-i="${i}"><b>${esc(it.t)}</b>
    <select aria-label="Начало за ${esc(it.t)}">${ST.map(s=>`<option value="${s[0]}"${s[0]==it.s?" selected":""}>${s[1]}</option>`).join("")}</select>
    <label>Продълж., s<input type="number" min="0.1" max="5" step="0.1" value="${it.d}"></label>
    <label>Закъсн., s<input type="number" min="0" max="5" step="0.1" value="${it.l}"></label></div>`).join("")}</div>
    <div class="tm-gantt"></div>
    <div class="bar"><button type="button" class="o on play">Пусни слайдшоуто</button><span class="note">При „При щракване“ слайдът чака – щракни върху него.</span></div>
    <div class="stage"><div class="tm-items"><div class="tm-it" data-i="0"></div><div style="display:grid;grid-template-columns:1fr 1fr;gap:4%"><div class="tm-it" data-i="1"></div><div style="display:grid;gap:8%;align-content:start" class="pts"></div></div></div></div>`);
  if(!el)return;
  // разполагаме обектите: първият – заглавие, вторият – голямо поле, останалите – точки
  const its=el.querySelectorAll(".tm-it"),pts=el.querySelector(".pts");
  for(let i=2;i<items.length;i++){const d=document.createElement("div");d.className="tm-it";d.dataset.i=i;pts.appendChild(d)}
  el.querySelectorAll(".tm-it").forEach(d=>{const i=+d.dataset.i;if(!items[i]){d.remove();return}d.innerHTML=`<span class="no"></span>${esc(items[i].t)}`;if(i==1)d.style.cssText+="display:grid;place-items:center;min-height:100%"});
  const read=()=>[...el.querySelectorAll(".tm-row")].map(r=>{const q=r.querySelectorAll("input");return{s:r.querySelector("select").value,d:Math.max(.1,+q[0].value||.1),l:Math.max(0,+q[1].value||0)}});
  function plan(){const v=read();let g=0,prevS=0,prevE=0,res=[];
    v.forEach((x,i)=>{let st;
      if(x.s=="click"){g++;st=x.l}else if(x.s=="with"){st=(i?prevS:0)+x.l}else{st=(i?prevE:0)+x.l}
      if(x.s=="click"){prevS=st;prevE=st+x.d}else{prevS=st;prevE=Math.max(prevE,st+x.d)}
      if(x.s!="click"&&i&&res[i-1].g!=g){/* нова група започва със щракване – времената са в нея */}
      res.push({g,st,en:st+x.d,s:x.s})});
    return res}
  function draw(){const p=plan(),T=Math.max(...p.map(x=>x.en),1),gs=[...new Set(p.map(x=>x.g))];
    el.querySelectorAll(".tm-it .no").forEach(n=>{const i=+n.parentNode.dataset.i;n.textContent=p[i].g});
    el.querySelector(".tm-gantt").innerHTML=gs.map(g=>{const its=p.map((x,i)=>[x,i]).filter(([x])=>x.g==g),T2=Math.max(...its.map(([x])=>x.en),1);
      return `<div class="tm-g click"><span>${g==0?"Веднага при показване на слайда":"Щракване "+g}</span><span></span></div>`+its.map(([x,i])=>`<div class="tm-g"><span>${esc(items[i].t)}</span><div class="tr"><i style="left:${x.st/T2*100}%;width:${Math.max(2,(x.en-x.st)/T2*100)}%" title="${x.st.toFixed(1)}–${x.en.toFixed(1)} s"></i></div></div>`).join("")}).join("")+
      `<p class="note">Числото в ъгъла на всеки обект е номерът на щракването, при което се появява (0 – без щракване), както в PowerPoint.</p>`}
  el.addEventListener("input",draw);el.addEventListener("change",draw);draw();
  let timers=[];
  el.querySelector(".play").onclick=()=>{timers.forEach(clearTimeout);timers=[];el.querySelector(".tm-wait")?.remove();
    const p=plan(),objs=[...el.querySelectorAll(".tm-it")];objs.forEach(o=>o.classList.remove("on"));
    const gs=[...new Set(p.map(x=>x.g))].sort((a,b)=>a-b);let k=0;
    const run=g=>{p.forEach((x,i)=>{if(x.g==g){const o=objs.find(z=>+z.dataset.i==i);o.style.transitionDuration=items[i]&&read()[i].d+"s";timers.push(setTimeout(()=>o.classList.add("on"),x.st*1000))}});
      const T=Math.max(...p.filter(x=>x.g==g).map(x=>x.en));k++;
      if(k<gs.length)timers.push(setTimeout(wait,T*1000+100))};
    const wait=()=>{const b=document.createElement("button");b.type="button";b.className="tm-wait";b.textContent="Щракни, за да продължиш";
      el.querySelector(".stage").appendChild(b);b.onclick=()=>{b.remove();run(gs[k])}};
    if(gs[0]==0)run(0);else wait()}}

/* ---------- тригер ---------- */
function trigger(id,cfg){
  const c=cfg||{q:"Коя е столицата на Австралия?",o:["Сидни","Канбера","Мелбърн","Пърт"],a:1};
  const el=W(id,`<div class="stage"><div class="tr-q">${esc(c.q)}</div><div class="tr-opts">${c.o.map((o,i)=>`<button type="button" data-i="${i}">${esc(o)}</button>`).join("")}</div></div>
    <div class="tr-pane" aria-label="Екран за анимация"><div>Екран за анимация (Animation Pane)</div>${c.o.map((o,i)=>`<div data-i="${i}">Тригер: щракване върху „${esc(o)}“ → ${i==c.a?"Вход: Мащабиране – надпис „Вярно!“":"Акцент: Разклащане – надпис „Опитай пак“"}</div>`).join("")}</div>
    <div class="bar"><button type="button" class="o rs">Отначало</button><span class="note">Опитай различни отговори – всеки има свой тригер.</span></div>`);
  if(!el)return;const st=el.querySelector(".stage");
  const fb=t=>{st.querySelector(".tr-fb")?.remove();const d=document.createElement("div");d.className="tr-fb "+(t?"ok":"no");d.textContent=t?"Вярно!":"Опитай пак";st.appendChild(d)};
  el.querySelectorAll(".tr-opts button").forEach(b=>b.onclick=()=>{const i=+b.dataset.i;fb(i==c.a);
    el.querySelectorAll(".tr-pane div[data-i]").forEach(d=>d.classList.toggle("hl",+d.dataset.i==i))});
  el.querySelector(".rs").onclick=()=>{st.querySelector(".tr-fb")?.remove();el.querySelectorAll(".tr-pane div").forEach(d=>d.classList.remove("hl"))}}

/* ---------- нелинейна навигация ---------- */
function nav(id,cfg){
  const S=(cfg&&cfg.slides)||[
    {t:"Меню",p:"Избери тема. Всеки бутон е хипервръзка към раздел.",l:[["Планети",1],["Звезди",2],["Куиз",3]]},
    {t:"Планети",p:"В Слънчевата система има 8 планети.",l:[["Към звездите",2]],home:1},
    {t:"Звезди",p:"Слънцето е звезда – най-близката до Земята.",l:[["Към куиза",3]],home:1},
    {t:"Куиз",p:"Колко са планетите? Щракни отговора.",l:[["7",4],["8",5]],home:1},
    {t:"Грешно",p:"Опитай пак!",l:[["Назад към въпроса",3]],home:1},
    {t:"Вярно!",p:"Браво! Планетите са 8.",l:[["Край",6]],home:1},
    {t:"Край",p:"Благодарим за вниманието!",l:[],home:1}];
  let cur=0,hist=[0];
  const el=W(id,`<div class="stage"></div><div class="nav-info"></div>`);if(!el)return;
  function go(i){cur=i;hist.push(i);draw()}
  function draw(){const s=S[cur];
    el.querySelector(".stage").innerHTML=`<div class="nv-sl"><h4>${esc(s.t)}</h4><p>${esc(s.p)}</p><div class="lk">${s.l.map(([t,j])=>`<button type="button" data-j="${j}">${esc(t)}</button>`).join("")}${s.home?`<button type="button" class="ab" data-j="0" title="Бутон за действие: Начало (Home)" aria-label="Начало">⌂</button>`:""}</div></div>`;
    el.querySelectorAll(".lk button").forEach(b=>b.onclick=()=>go(+b.dataset.j));
    const vis=new Set(hist);
    el.querySelector(".nav-info").innerHTML=`<div class="nv-map">${S.map((x,i)=>`<span class="${i==cur?"on":vis.has(i)?"v":""}">${i+1}. ${esc(x.t)}</span>`).join("")}</div>
      <p class="nv-path">Твоят път: ${hist.slice(-12).map(i=>i+1).join(" → ")} · <a href="#" class="rs">отначало</a></p>`;
    el.querySelector(".rs").onclick=e=>{e.preventDefault();cur=0;hist=[0];draw()}}
  draw()}

/* ---------- избор на среда ---------- */
const TOOLS=["PowerPoint","Google Slides","Canva","Prezi"];
const CR=[["Ще презентирам без интернет",[3,1,0,1]],["Екипът работи едновременно по презентацията",[2,3,3,2]],["Нужни са тригери, игри и сложни анимации",[3,1,1,0]],["Искам нелинеен разказ с приближаване (zoom)",[2,1,1,3]],["Важни са готовите шаблони и красивият дизайн",[2,1,3,2]],["Трябва да е безплатно",[1,3,2,1]],["Ще има видео, аудио и анимации, свързани с тях",[3,1,2,1]],["Работя за пръв път – искам нещо лесно",[2,3,3,1]],["Файлът трябва да се отваря на всеки училищен компютър",[3,2,1,1]]];
function pick(id){
  const el=W(id,`<div class="pk-c">${CR.map((c,i)=>`<label><input type="checkbox" data-i="${i}">${c[0]}</label>`).join("")}</div><div class="pk-r"></div><p class="note">Оценките (0–3) са ориентировъчни и се отнасят за безплатните версии – изборът винаги зависи и от конкретната задача.</p>`);
  if(!el)return;
  const draw=()=>{const ch=[...el.querySelectorAll("input:checked")].map(x=>CR[+x.dataset.i]);
    const sc=TOOLS.map((t,j)=>ch.reduce((s,c)=>s+c[1][j],0)),mx=Math.max(1,ch.length*3),best=Math.max(...sc);
    el.querySelector(".pk-r").innerHTML=ch.length?TOOLS.map((t,j)=>`<div class="${sc[j]==best?"best":""}"><span>${t}</span><span class="tr"><i style="width:${sc[j]/mx*100}%"></i></span><span>${sc[j]}</span></div>`).join(""):'<p class="muted" style="margin:0">Отбележи какво е важно за твоята презентация.</p>'};
  el.addEventListener("change",draw);draw()}

/* ---------- критерии и контролен списък ---------- */
function check(id,cfg){
  const it=cfg.items,key="ip11_ck_"+(cfg.key||id),mx=it.reduce((s,x)=>s+(x[1]||1),0),L=cfg.levels;
  const nb=x=>L?L:(x[1]||1),val=(x,k)=>L?Math.round(k/L*(x[1]||1)*10)/10:k;
  let v=store.get(key)||{};
  const el=W(id,(cfg.title?`<h3>${cfg.title}</h3>`:"")+it.map((x,i)=>`<div class="ck-i" data-i="${i}"><span>${x[0]}${L?` <small class="note">(до ${x[1]} т.)</small>`:""}</span>${nb(x)>1?`<span class="pts">${Array.from({length:nb(x)+1},(_,k)=>`<button type="button" data-k="${k}" aria-label="${L?"ниво "+k:k+" т."}">${k}</button>`).join("")}</span>`:`<input type="checkbox" aria-label="Изпълнено">`}</div>`).join("")+
    `<div class="ck-sum"><span class="t"></span><span class="meter"><i></i></span><button type="button" class="o rs">Изчисти</button></div>`);
  if(!el)return;
  const draw=()=>{let s=0;el.querySelectorAll(".ck-i").forEach(r=>{const i=+r.dataset.i,k=+(v[i]||0);s+=val(it[i],k);
      const c=r.querySelector("input");if(c)c.checked=!!k;r.querySelectorAll(".pts button").forEach(b=>b.classList.toggle("on",+b.dataset.k==k))});
    const p=s/mx*100,g=cfg.grade===false?"":` · ориентировъчна оценка: <b>${p>=89?"Отличен 6":p>=76?"Много добър 5":p>=63?"Добър 4":p>=50?"Среден 3":"Слаб 2"}</b>`;
    s=Math.round(s*10)/10;el.querySelector(".t").innerHTML=`${cfg.label||"Точки"}: ${String(s).replace(".",",")} от ${mx}${g}`;el.querySelector(".meter i").style.width=p+"%";store.set(key,v)};
  el.addEventListener("click",e=>{const b=e.target.closest(".pts button");if(b){v[+b.closest(".ck-i").dataset.i]=+b.dataset.k;draw()}
    if(e.target.closest(".rs")){v={};draw()}});
  el.addEventListener("change",e=>{if(e.target.type=="checkbox"){v[+e.target.closest(".ck-i").dataset.i]=e.target.checked?1:0;draw()}});
  draw()}

/* ---------- хронометър ---------- */
function timer(id,cfg){
  let lim=((cfg&&cfg.min)||5)*60,t=0,run=null,last=0,laps=[];
  const el=W(id,`<div class="bar"><b>Време за представяне:</b><input type="number" min="1" max="30" value="${lim/60}" aria-label="Минути"> мин</div>
    <div class="tmr" aria-live="off">0:00</div><div class="bar" style="justify-content:center"><button type="button" class="o on st">Старт</button><button type="button" class="o lp">Следващ слайд</button><button type="button" class="o rs">Нулиране</button></div>
    <div class="out"></div><ol class="tmr-laps"></ol>`);
  if(!el)return;const d=el.querySelector(".tmr"),f=s=>`${s<0?"-":""}${Math.floor(Math.abs(s)/60)}:${String(Math.floor(Math.abs(s)%60)).padStart(2,"0")}`;
  const draw=()=>{const r=lim-t;d.textContent=f(r);d.className="tmr"+(r<0?" r":r<=60?" y":"");
    el.querySelector(".out").innerHTML=r<0?`<b class="warn">Времето изтече с ${f(-r)} – обобщи и завърши.</b>`:r<=60?"<b>Остава по-малко от минута – време е за заключението.</b>":`Изминали: ${f(t)}`;
    el.querySelector(".tmr-laps").innerHTML=laps.map((x,i)=>`<li>Слайд ${i+1}: ${f(x)}</li>`).join("")};
  el.querySelector("input").onchange=e=>{lim=Math.max(1,+e.target.value||5)*60;draw()};
  el.querySelector(".st").onclick=e=>{if(run){clearInterval(run);run=null;e.target.textContent="Продължи"}else{const s0=Date.now()-t*1000;run=setInterval(()=>{t=(Date.now()-s0)/1000;draw()},250);e.target.textContent="Пауза"}};
  el.querySelector(".lp").onclick=()=>{if(!run)return;laps.push(t-last);last=t;draw()};
  el.querySelector(".rs").onclick=()=>{clearInterval(run);run=null;t=0;last=0;laps=[];el.querySelector(".st").textContent="Старт";draw()};
  draw()}

/* ---------- обединяване на фигури ---------- */
const MG=[["Union","Обединение","Двете фигури стават една обща фигура."],["Combine","Комбиниране","Общата част се изрязва – остава „дупка“."],["Fragment","Фрагментиране","Фигурите се разрязват по всички линии на отделни парчета."],["Intersect","Пресичане","Остава само общата част."],["Subtract","Изваждане","От първата маркирана фигура се изрязва втората."]];
function merge(id){
  const p=id.replace(/\W/g,""),C="M50,105a62,62 0 1,0 124,0a62,62 0 1,0 -124,0",R="M126,60h104v95h-104z";
  const el=W(id,`<div class="bar">${MG.map((m,i)=>`<button type="button" class="o" data-i="${i}">${m[1]} <small>(${m[0]})</small></button>`).join("")}<button type="button" class="o" data-i="-1">Начало</button></div>
    <div class="mg"><svg viewBox="0 0 280 210" role="img" aria-label="Две фигури – кръг и правоъгълник"><defs>
      <clipPath id="${p}c"><path d="${C}"/></clipPath><clipPath id="${p}r"><path d="${R}"/></clipPath>
      <mask id="${p}mc"><rect width="280" height="210" fill="#fff"/><path d="${C}" fill="#000"/></mask>
      <mask id="${p}mr"><rect width="280" height="210" fill="#fff"/><path d="${R}" fill="#000"/></mask></defs><g class="g"></g></svg></div><div class="out">Маркирай две фигури и избери вид обединяване: <b>Формат на фигура</b> (Shape Format) → <b>Обединяване на фигури</b> (Merge Shapes).</div>`);
  if(!el)return;const g=el.querySelector(".g"),out=el.querySelector(".out");
  const V={"-1":`<path d="${C}" fill="#0ea5e9" fill-opacity=".85"/><path d="${R}" fill="#f97316" fill-opacity=".85"/>`,
   0:`<path d="${C} ${R}" fill="#0369a1"/>`,
   1:`<path d="${C} ${R}" fill="#0369a1" fill-rule="evenodd"/>`,
   2:`<path d="${C}" fill="#0ea5e9" mask="url(#${p}mr)" stroke="#fff" stroke-width="3"/><path d="${R}" fill="#f97316" mask="url(#${p}mc)" stroke="#fff" stroke-width="3"/><path d="${R}" fill="#8b5cf6" clip-path="url(#${p}c)" stroke="#fff" stroke-width="3"/>`,
   3:`<path d="${R}" fill="#0369a1" clip-path="url(#${p}c)"/><path d="${C} ${R}" fill="none" stroke="#94a3b8" stroke-dasharray="4 4"/>`,
   4:`<path d="${C}" fill="#0369a1" mask="url(#${p}mr)"/><path d="${R}" fill="none" stroke="#94a3b8" stroke-dasharray="4 4"/>`};
  const show=i=>{g.innerHTML=V[i];el.querySelectorAll("button.o").forEach(b=>b.classList.toggle("on",+b.dataset.i==i));
    if(i>=0)out.innerHTML=`<b>${MG[i][1]} (${MG[i][0]}):</b> ${MG[i][2]}`};
  el.querySelectorAll("button.o").forEach(b=>b.onclick=()=>show(+b.dataset.i));show(-1)}

/* ---------- синхронизация с отметки ---------- */
function sync(id,cfg){
  const L=(cfg&&cfg.len)||20,B=(cfg&&cfg.marks)||[[3,"Начало на разказа","Заглавие",[8,10]],[8,"Първи факт","Карта",[60,12]],[13,"Втори факт","Графика",[60,55]],[17,"Финал","Край!",[10,62]]];
  const el=W(id,`<div class="bar"><button type="button" class="o on pl">Пусни аудиото</button><span class="tc">0:00 / 0:${String(L).padStart(2,"0")}</span></div>
    <div class="sy-track"><div class="ph"></div>${B.map(b=>`<span class="bm" style="left:${b[0]/L*100}%"><span>${b[1]}</span></span>`).join("")}</div>
    <div class="stage">${B.map((b,i)=>`<div class="sy-obj" data-i="${i}" style="left:${b[3][0]}%;top:${b[3][1]}%">${esc(b[2])}</div>`).join("")}</div>
    <div class="out">Оранжевите точки са <b>отметки</b> (Bookmarks) в аудиото. Всеки обект има тригер „при отметка“ (On Bookmark).</div>`);
  if(!el)return;let t=0,run=null;
  const draw=()=>{el.querySelector(".ph").style.left=t/L*100+"%";el.querySelector(".tc").textContent=`0:${String(Math.floor(t)).padStart(2,"0")} / 0:${String(L).padStart(2,"0")}`;
    el.querySelectorAll(".sy-obj").forEach(o=>o.classList.toggle("on",t>=B[+o.dataset.i][0]))};
  el.querySelector(".pl").onclick=e=>{if(run){clearInterval(run);run=null;e.target.textContent="Продължи";return}
    if(t>=L)t=0;const s0=Date.now()-t*1000;e.target.textContent="Пауза";
    run=setInterval(()=>{t=Math.min(L,(Date.now()-s0)/1000);draw();if(t>=L){clearInterval(run);run=null;e.target.textContent="Пусни отначало"}},100)};
  draw()}

/* ---------- текст на слайд (6×6) ---------- */
function rule(id,cfg){
  const txt=(cfg&&cfg.text)||"Презентацията е важно средство за комуникация, което ни помага да предадем информацията ясно.\nВ нея трябва да има много текст, за да не пропуснем нищо от това, което искаме да кажем на публиката.\nИЗПОЛЗВАЙТЕ ГОЛЕМИ БУКВИ, ЗА ДА СЕ ВИЖДА.\nТочка 4\nТочка 5\nТочка 6\nТочка 7";
  const el=W(id,`<label class="note" for="${id}-t">Текст на слайда – всеки ред е една точка:</label><textarea id="${id}-t">${esc(txt)}</textarea><div class="out" aria-live="polite"></div>`);
  if(!el)return;const ta=el.querySelector("textarea");
  const draw=()=>{const L=ta.value.split("\n").map(s=>s.trim()).filter(Boolean),w=L.map(s=>s.split(/\s+/).length),r=[];
    r.push(L.length>6?`<li class="warn">Редовете са ${L.length} – по-добре до 6.</li>`:`<li class="okc">Редовете са ${L.length} – добре.</li>`);
    const long=L.filter((s,i)=>w[i]>6);r.push(long.length?`<li class="warn">${long.length} ред(а) имат повече от 6 думи – съкрати до ключовите думи.</li>`:`<li class="okc">Всеки ред е до 6 думи.</li>`);
    const caps=L.filter(s=>s.length>8&&s===s.toUpperCase()&&/[A-ZА-Я]/.test(s));if(caps.length)r.push(`<li class="warn">Има ред само с главни букви – чете се трудно и „крещи“.</li>`);
    const sent=L.filter(s=>/[.!?]$/.test(s)&&s.split(/\s+/).length>6);if(sent.length)r.push(`<li class="warn">${sent.length} ред(а) са цели изречения – на слайда пиши тезиси, а изречението кажи с думи.</li>`);
    const total=w.reduce((a,b)=>a+b,0);r.push(`<li>Общо думи: ${total}${total>36?' <span class="warn">(над 36)</span>':""}</li>`);
    el.querySelector(".out").innerHTML=`<ul style="margin:0">${r.join("")}</ul>`};
  ta.addEventListener("input",draw);draw()}

/* ---------- контраст ---------- */
function contrast(id){
  const el=W(id,`<div class="bar"><label>Текст <input type="color" value="#facc15" class="c1"></label><label>Фон <input type="color" value="#ffffff" class="c2"></label>
    <button type="button" class="o sw">Размени</button></div><div class="cn-prev">Заглавие на слайда<small>Обикновен текст на слайда – дали се чете отдалеч?</small></div><div class="out" aria-live="polite"></div>`);
  if(!el)return;const c1=el.querySelector(".c1"),c2=el.querySelector(".c2");
  const lum=h=>{const v=[1,3,5].map(i=>parseInt(h.substr(i,2),16)/255).map(c=>c<=.03928?c/12.92:((c+.055)/1.055)**2.4);return .2126*v[0]+.7152*v[1]+.0722*v[2]};
  const draw=()=>{const a=lum(c1.value),b=lum(c2.value),r=(Math.max(a,b)+.05)/(Math.min(a,b)+.05),p=el.querySelector(".cn-prev");
    p.style.color=c1.value;p.style.background=c2.value;
    el.querySelector(".out").innerHTML=`Контраст: <b>${r.toFixed(2)} : 1</b> – `+(r>=7?'<span class="okc">отличен</span>':r>=4.5?'<span class="okc">добър за всеки текст</span>':r>=3?'<span class="warn">само за големи заглавия</span>':'<span class="warn">недостатъчен – текстът няма да се чете на проектора</span>')+'. Препоръка: поне 4,5 : 1 за текст.'};
  el.addEventListener("input",draw);el.querySelector(".sw").onclick=()=>{[c1.value,c2.value]=[c2.value,c1.value];draw()};draw()}

return{anim,timing,trigger,nav,pick,check,timer,merge,sync,rule,contrast};
})();
