/* Плаващи елементи във фона на уроците – думи и знаци според темата, които бавно се издигат.
   Думите се вземат (по ред): window.LESSON_BG (масив, зададен в урока) → етикетите в заглавната
   лента на урока (.hart .w) → window.MODULE_BG (общи думи за модула, задава ги скриптът на модула).
   Зарежда се от скрипта на модула (it.js, ip.js, danni.js, mm.js, web.js, ikt.js) само в уроците.
   Текстът е върху бял фон в кутии, а думите плуват само в празните полета отляво и отдясно на
   основната част – никога под текста. Ако отстрани няма място (телефон), думи не се показват. */
(function(){
  if(document.getElementById("lbg"))return;
  const own=Array.isArray(window.LESSON_BG)?window.LESSON_BG:[...document.querySelectorAll(".hart .w")].map(e=>e.textContent.trim()).filter(Boolean);
  const mod=Array.isArray(window.MODULE_BG)?window.MODULE_BG:[];
  const W=[...new Set(own.concat(mod))];
  if(!W.length)return;
  const st=document.createElement("style");
  st.textContent=`#lbg{position:fixed;inset:0;pointer-events:none;z-index:-1}
#lbg .sd{position:absolute;top:0;bottom:0;overflow:hidden}
#lbg span{position:absolute;bottom:-70px;font:800 var(--s) "JetBrains Mono",Consolas,monospace;font-variant-ligatures:none;color:var(--k);opacity:.32;white-space:nowrap;animation:lbgfl var(--d) linear infinite;will-change:transform}
@keyframes lbgfl{to{transform:translate3d(var(--x),-125vh,0) rotate(var(--r))}}
@media(prefers-reduced-motion:reduce){#lbg span{animation:none;bottom:auto;top:var(--t)}}
@media print{#lbg{display:none}}
/* уроци с лентите от ip-urok.css: всеки раздел е в бяла кутия с обичайната ширина */
body.lbg-box{background:#eef1f8}
.lbg-box main>.band,.lbg-box>.band{background:transparent;padding-top:clamp(10px,1.6vw,18px);padding-bottom:clamp(10px,1.6vw,18px)}
.lbg-box main>.band:first-child{padding-top:clamp(20px,3vw,34px)}
.lbg-box main>.band>.wrap,.lbg-box>.band>.wrap{background:#fff;border:1px solid var(--line);border-radius:22px;padding:clamp(18px,3vw,40px);box-shadow:0 12px 30px -22px rgba(20,30,80,.35)}
.lbg-box>.band:has(.pager){padding-bottom:clamp(24px,3vw,40px)}`;
  document.head.appendChild(st);
  if(document.querySelector('link[href*="ip-urok.css"]'))document.body.classList.add("lbg-box");
  const box=document.createElement("div");box.id="lbg";box.setAttribute("aria-hidden","true");
  const L=document.createElement("div"),R=document.createElement("div");L.className=R.className="sd";L.style.left="0";R.style.right="0";box.append(L,R);
  const C=["var(--acc,#2347d6)","#3b6fd4","#e8860a","#2a8f6f","#8a5bd0"];
  /* основната част с текста: кутиите на урока или голямата бяла карта */
  const main=()=>document.querySelector(".lbg-box main>.band>.wrap")||document.querySelector("main>.band>.wrap")||document.querySelector("main");
  let last=-1;
  function draw(){
    const m=main();if(!m)return;
    const r=m.getBoundingClientRect(),gl=Math.floor(r.left)-8,gr=Math.floor(document.documentElement.clientWidth-r.right)-8,g=Math.min(gl,gr);
    if(g===last)return;last=g;
    L.innerHTML=R.innerHTML="";box.style.display=g<30?"none":"";if(g<30)return;
    L.style.width=gl+"px";R.style.width=gr+"px";
    const per=14,maxS=Math.min(30,Math.max(13,g/4));
    [L,R].forEach((side,si)=>{for(let i=0;i<per;i++){
      const e=document.createElement("span"),d=40+Math.random()*45,k=si*per+i;
      e.textContent=W[k%W.length];
      e.style.cssText=`${si?"right":"left"}:${Math.random()*Math.max(0,g*.35)}px;--t:${Math.random()*90}%;--s:${12+Math.random()*(maxS-12)}px;--d:${d}s;--x:${(Math.random()-.5)*20}px;--r:${(Math.random()-.5)*30}deg;--k:${C[k%C.length]};animation-delay:-${Math.random()*d}s`;
      side.appendChild(e)}});
  }
  document.body.prepend(box);draw();
  let t;addEventListener("resize",()=>{clearTimeout(t);t=setTimeout(draw,200)});setTimeout(draw,1200);
})();
