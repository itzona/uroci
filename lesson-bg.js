/* Плаващи елементи във фона на уроците – думи и знаци според темата, които бавно се издигат.
   Думите се вземат (по ред): window.LESSON_BG (масив, зададен в урока) → етикетите в заглавната
   лента на урока (.hart .w) → window.MODULE_BG (общи думи за модула, задава ги скриптът на модула).
   Зарежда се от скрипта на модула (it.js, ip.js, danni.js) само в уроците. */
(function(){
  if(document.getElementById("lbg"))return;
  const own=Array.isArray(window.LESSON_BG)?window.LESSON_BG:[...document.querySelectorAll(".hart .w")].map(e=>e.textContent.trim()).filter(Boolean);
  const mod=Array.isArray(window.MODULE_BG)?window.MODULE_BG:[];
  const W=[...new Set(own.concat(mod))];
  if(!W.length)return;
  const st=document.createElement("style");
  st.textContent=`#lbg{position:fixed;inset:0;overflow:hidden;pointer-events:none;z-index:-1}
#lbg span{position:absolute;bottom:-70px;font:800 var(--s) "JetBrains Mono",Consolas,monospace;font-variant-ligatures:none;color:var(--k);opacity:.13;white-space:nowrap;animation:lbgfl var(--d) linear infinite;will-change:transform}
@keyframes lbgfl{to{transform:translate3d(var(--x),-125vh,0) rotate(var(--r))}}
@media(prefers-reduced-motion:reduce){#lbg span{animation:none;bottom:auto;top:var(--t)}}
@media print{#lbg{display:none}}
/* светлите ленти стават леко прозрачни, за да се виждат думите и през тях */
.band.alt{background:color-mix(in srgb,var(--card) 80%,transparent)}`;
  document.head.appendChild(st);
  const box=document.createElement("div");box.id="lbg";box.setAttribute("aria-hidden","true");
  const C=["var(--acc,#2347d6)","#3b6fd4","#e8860a","#2a8f6f","#8a5bd0"];
  const n=Math.min(30,Math.max(20,W.length*3));
  for(let i=0;i<n;i++){
    const e=document.createElement("span"),d=45+Math.random()*50;
    e.textContent=W[i%W.length];
    e.style.cssText=`left:${Math.random()*92}%;--t:${Math.random()*90}%;--s:${15+Math.random()*24}px;--d:${d}s;--x:${(Math.random()-.5)*120}px;--r:${(Math.random()-.5)*40}deg;--k:${C[i%C.length]};animation-delay:-${Math.random()*d}s`;
    box.appendChild(e);
  }
  document.body.prepend(box);
})();
