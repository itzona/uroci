/* Горна част на уроците: заглавие (предмет или модул) и подзаглавие (подготовка и клас) върху
   пастелния фон на началните страници. Учителката и учениците са само на началните страници.
   Зарежда се от скрипта на модула (it.js, mm.js, ip.js), който задава
   window.ITZ_HDR={title,sub,home,type,base}; base е пътят до папката uroci, home – накъде води заглавието. */
(function(){
  const C=window.ITZ_HDR;if(!C||document.querySelector(".itz-lhdr"))return;
  const st=document.createElement("style");
  st.textContent=`.itz-lhdr header{grid-template-columns:minmax(0,1fr);grid-template-areas:"t";padding-top:clamp(18px,2.4vw,30px)}
.itz-lhdr header .ht{padding-bottom:clamp(16px,2.4vw,30px)}
.itz-lhdr header .ht h1{font-family:Nunito,system-ui,sans-serif;font-weight:900;font-size:clamp(1.6rem,2.8vw,2.3rem)}
.itz-lhdr header .ht p{max-width:none;margin:6px auto 0;text-align:center;font:700 clamp(.9rem,1.1vw,1.05rem) "Nunito Sans",system-ui,sans-serif;color:#566083}`;
  document.head.appendChild(st);
  if(!document.querySelector('link[href*="family=Nunito:"]')){const fo=document.createElement("link");fo.rel="stylesheet";fo.href="https://fonts.googleapis.com/css2?family=Nunito:wght@900&family=Nunito+Sans:wght@700&display=swap";document.head.appendChild(fo)}
  /* Режим „както на началната страница“: модулът подава render() – заглавието и менюто са с оформлението
     от style.css (шрифт, бяла кутия с менютата в средата), без рисунките. */
  if(typeof C.render=="function")st.textContent=`.itz-lhdr.itz-same{--bg:#f7f8fa;--card:#fff;--ink:#1c2333;--text:#566073;--muted:#6b7487;--faint:#9aa3b5;--line:#eceef2;--line-strong:#dde1e8;--soft:#fbfbfd;--accent:#2f4a73;--accent-hover:#263f60;--accent-soft:#eff3f9;--shadow-sm:0 1px 2px rgba(16,24,40,.03),0 4px 14px rgba(16,24,40,.04);font:15px/1.75 Inter,system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:var(--text)}
.itz-lhdr.itz-same :is(button,a){font-family:inherit}\n.itz-lhdr.itz-same nav>*,.itz-lhdr.itz-same nav button{min-width:auto}
.itz-lhdr.itz-same header .ht{padding-bottom:0}\n.itz-lhdr.itz-same header .ht :is(h1,p){text-align:center;max-width:none}
.itz-lhdr.itz-same .wrap{margin-bottom:22px}
.itz-lhdr.itz-same nav{position:relative;top:auto;border-bottom:1px solid var(--line);box-shadow:var(--shadow-sm)}
.itz-lhdr.itz-same nav .menu{left:50%;right:auto;top:calc(100% + 10px);transform:translateX(-50%);min-width:360px;max-width:88vw;padding:6px;background:#fff;box-shadow:0 18px 44px rgba(16,24,40,.12)}
@media(max-width:800px){.itz-lhdr.itz-same nav .menu{left:8px;right:8px;top:calc(100% + 8px);transform:none;min-width:0;max-width:none}}`;
  if(typeof C.render=="function"&&!document.querySelector('link[href*="family=Inter"]')){const fi=document.createElement("link");fi.rel="stylesheet";fi.href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap";document.head.appendChild(fi)}
  const show=()=>{
    const w=document.createElement("div");w.className="theme-12klas page-"+C.type+" itz-lhdr";
    if(typeof C.render=="function"){
      w.classList.add("itz-same");
      w.innerHTML='<header><div class="ht"><h1 title="Към началната страница"></h1><p></p></div></header><div class="wrap"><nav id="itznav" aria-label="Менюта на модула"></nav></div>';
      const h=w.querySelector("h1");h.textContent=C.title;w.querySelector(".ht p").textContent=C.sub;
      h.onclick=()=>{location.href=C.home};
      document.body.prepend(w);C.render();return;
    }
    w.innerHTML='<header><div class="ht"><h1 title="Към началната страница"></h1><p></p></div></header>';
    const h=w.querySelector("h1");h.textContent=C.title;w.querySelector(".ht p").textContent=C.sub;
    h.onclick=()=>{location.href=C.home};
    const bar=document.getElementById("itzbar");
    if(bar)bar.parentNode.insertBefore(w,bar);else document.body.prepend(w);
  };
  if(document.querySelector('link[href*="style.css"]'))return show();
  const l=document.createElement("link");l.rel="stylesheet";l.href=C.base+"style.css?v=20261230t";
  l.onload=show;l.onerror=show;document.head.prepend(l);
})();
