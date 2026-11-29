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
  const show=()=>{
    const w=document.createElement("div");w.className="theme-12klas page-"+C.type+" itz-lhdr";
    w.innerHTML='<header><div class="ht"><h1 title="Към началната страница"></h1><p></p></div></header>';
    const h=w.querySelector("h1");h.textContent=C.title;w.querySelector(".ht p").textContent=C.sub;
    h.onclick=()=>{location.href=C.home};
    const bar=document.getElementById("itzbar");
    if(bar)bar.parentNode.insertBefore(w,bar);else document.body.prepend(w);
  };
  if(document.querySelector('link[href*="style.css"]'))return show();
  const l=document.createElement("link");l.rel="stylesheet";l.href=C.base+"style.css?v=20261130";
  l.onload=show;l.onerror=show;document.head.prepend(l);
})();
