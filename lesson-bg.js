/* Плаващи елементи във фона на уроците – думи и знаци според темата, които бавно се издигат.
   Думите се вземат (по ред): window.LESSON_BG (масив, зададен в урока) → етикетите в заглавната
   лента на урока (.hart .w) → window.MODULE_BG (общи думи за модула, задава ги скриптът на модула).
   Зарежда се от скрипта на модула (it.js, ip.js, danni.js, mm.js, web.js, ikt.js) само в уроците.
   Текстът е върху бял фон в кутии, а думите плуват около тях. */
(function(){
  if(document.getElementById("lbg"))return;
  const own=Array.isArray(window.LESSON_BG)?window.LESSON_BG:[...document.querySelectorAll(".hart .w")].map(e=>e.textContent.trim()).filter(Boolean);
  const mod=Array.isArray(window.MODULE_BG)?window.MODULE_BG:[];
  const W=[...new Set(own.concat(mod))];
  if(!W.length)return;
  const st=document.createElement("style");
  st.textContent=`#lbg{position:fixed;inset:0;overflow:hidden;pointer-events:none;z-index:-1}
#lbg span{position:absolute;bottom:-70px;font:800 var(--s) "JetBrains Mono",Consolas,monospace;font-variant-ligatures:none;color:var(--k);opacity:.34;white-space:nowrap;animation:lbgfl var(--d) linear infinite;will-change:transform}
@keyframes lbgfl{to{transform:translate3d(var(--x),-125vh,0) rotate(var(--r))}}
@media(prefers-reduced-motion:reduce){#lbg span{animation:none;bottom:auto;top:var(--t)}}
@media print{#lbg{display:none}}
/* уроци с лентите от ip-urok.css: всеки раздел е в бяла кутия, а думите плуват отстрани и между кутиите */
body.lbg-box{background:#eef1f8}
.lbg-box main>.band,.lbg-box>.band{background:transparent;padding-top:clamp(10px,1.6vw,18px);padding-bottom:clamp(10px,1.6vw,18px)}
.lbg-box main>.band:first-child{padding-top:clamp(20px,3vw,34px)}
.lbg-box main>.band>.wrap,.lbg-box>.band>.wrap{max-width:1060px;background:#fff;border:1px solid var(--line);border-radius:22px;padding:clamp(18px,3vw,40px);box-shadow:0 12px 30px -22px rgba(20,30,80,.35)}
.lbg-box>.band:has(.pager){padding-bottom:clamp(24px,3vw,40px)}`;
  document.head.appendChild(st);
  if(document.querySelector('link[href*="ip-urok.css"]'))document.body.classList.add("lbg-box");
  const box=document.createElement("div");box.id="lbg";box.setAttribute("aria-hidden","true");
  const C=["var(--acc,#2347d6)","#3b6fd4","#e8860a","#2a8f6f","#8a5bd0"];
  /* повечето думи са в страничните полета (там се виждат), останалите – навсякъде (виждат се между кутиите) */
  const n=44,side=()=>Math.random()<.5?Math.random()*7:88+Math.random()*7;
  for(let i=0;i<n;i++){
    const e=document.createElement("span"),d=40+Math.random()*45;
    e.textContent=W[i%W.length];
    e.style.cssText=`left:${i%10<7?side():Math.random()*90}%;--t:${Math.random()*90}%;--s:${15+Math.random()*24}px;--d:${d}s;--x:${(Math.random()-.5)*60}px;--r:${(Math.random()-.5)*40}deg;--k:${C[i%C.length]};animation-delay:-${Math.random()*d}s`;
    box.appendChild(e);
  }
  document.body.prepend(box);
})();
