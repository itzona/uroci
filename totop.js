/* Бутони „Към началото“ и „Към края“ – малки полупрозрачни кръгли стрелки в долния десен ъгъл
   (стават плътни при посочване, за да не закриват текста).
   Стрелката нагоре се появява, след като страницата е превъртяна надолу; стрелката надолу е
   под нея и се вижда, докато не сме стигнали края на страницата. Добавя се във всяка страница с
   <script src="…/totop.js" defer></script>. Цветът е акцентът на страницата (--acc или --accent). */
(function(){
  if(document.getElementById("toTop"))return;
  const C="var(--acc,var(--accent,#2f4a73))";
  const st=document.createElement("style");
  st.textContent=`#toTop,#toBot{position:fixed;right:max(16px,env(safe-area-inset-right));z-index:60;width:38px;height:38px;border-radius:50%;border:0;padding:0;background:${C};color:#fff;cursor:pointer;box-shadow:0 4px 12px -6px rgba(0,0,0,.4);display:grid;place-items:center;opacity:0;transform:translateY(12px);pointer-events:none;transition:opacity .2s,transform .2s}
#toBot{bottom:max(18px,env(safe-area-inset-bottom))}#toTop{bottom:calc(max(18px,env(safe-area-inset-bottom)) + 46px)}
#toTop.show,#toBot.show{opacity:.45;transform:none;pointer-events:auto}#toTop.show:hover,#toBot.show:hover,#toTop.show:focus-visible,#toBot.show:focus-visible{opacity:1}#toTop:focus-visible,#toBot:focus-visible{outline:3px solid #9db3d3;outline-offset:3px}
@media print{#toTop,#toBot{display:none}}@media(prefers-reduced-motion:reduce){#toTop,#toBot{transition:none}}`;
  document.head.appendChild(st);
  const rm=()=>matchMedia("(prefers-reduced-motion: reduce)").matches;
  const mk=(id,title,label,d)=>{const b=document.createElement("button");b.id=id;b.type="button";b.title=title;b.setAttribute("aria-label",label);
    b.innerHTML=`<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="${d}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
    document.body.appendChild(b);return b};
  const up=mk("toTop","Към началото","Към началото на страницата","M12 19V5M5 12l7-7 7 7");
  const dn=mk("toBot","Към края","Към края на страницата","M12 5v14M5 12l7 7 7-7");
  up.onclick=()=>{window.scrollTo({top:0,behavior:rm()?"auto":"smooth"});const h=document.querySelector("h1");if(h){if(!h.hasAttribute("tabindex"))h.setAttribute("tabindex","-1");h.focus({preventScroll:true})}};
  dn.onclick=()=>window.scrollTo({top:document.documentElement.scrollHeight,behavior:rm()?"auto":"smooth"});
  const upd=()=>{const y=window.scrollY,left=document.documentElement.scrollHeight-y-window.innerHeight;
    up.classList.toggle("show",y>600);dn.classList.toggle("show",left>200)};
  addEventListener("scroll",upd,{passive:true});addEventListener("resize",upd);upd();setTimeout(upd,800);
})();
