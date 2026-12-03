/* Горната лента на сайта „IT Зона“ – същата като на началната страница (itzona.github.io), на всички страници.
   Зарежда се с <script src="…/site-top.js?v=…"></script> веднага след <body> (в уроците от модулите – и от lesson-bg.js,
   ако го няма в страницата). Видът ѝ е тук (CSS по-долу), за да е еднаква и на страници без общите стилове (игрите). */
(function(){
  const CSS=".itz-top{position:relative;z-index:50;background:rgba(250,249,246,.92);-webkit-backdrop-filter:saturate(1.4) blur(10px);backdrop-filter:saturate(1.4) blur(10px);border-bottom:1px solid #E5E7EB;font-family:Inter,system-ui,-apple-system,'Segoe UI',sans-serif}"+
    ".itz-top-in{box-sizing:border-box;width:min(1180px,100% - 48px);margin:0 auto;height:64px;display:flex;align-items:center;justify-content:space-between;gap:16px}"+
    ".itz-top a{text-decoration:none!important}"+
    ".itz-logo{display:inline-flex;align-items:center;gap:10px;color:#1A1A1A!important;font:700 17px/1 Inter,system-ui,sans-serif;letter-spacing:-.01em}"+
    ".itz-mark{display:inline-grid;place-items:center;width:34px;height:34px;border-radius:10px;background:var(--ua,#EA580C);color:#fff;box-shadow:0 4px 12px -4px color-mix(in srgb,var(--ua,#EA580C) 60%,transparent)}"+
    ".itz-mark svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}"+
    ".itz-top-nav{display:flex;gap:4px}"+
    ".itz-top-nav a{color:#5F6368!important;font:500 15px/1 Inter,system-ui,sans-serif;padding:8px 12px;border-radius:8px;background:none;border:0}"+
    ".itz-top-nav a:hover{color:#1A1A1A!important;background:rgba(0,0,0,.05)}"+
    "body.theme-9klas .itz-top{zoom:.8}"+
    "@media(max-width:640px){.itz-top-in{width:calc(100% - 32px);height:56px}.itz-top-nav a{padding:8px;font-size:14px}}"+
    "@media print{.itz-top{display:none}}";
  function put(){
    if(!document.getElementById("itz-top-css")){const st=document.createElement("style");st.id="itz-top-css";st.textContent=CSS;document.head.appendChild(st)}
    if(document.querySelector(".itz-top"))return;
    const h=document.createElement("div");
    h.className="itz-top";h.setAttribute("role","banner");
    h.innerHTML='<div class="itz-top-in">'+
      '<a class="itz-logo" href="https://itzona.github.io/" aria-label="IT Зона – начало">'+
        '<span class="itz-mark" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="m8 7-5 5 5 5M16 7l5 5-5 5M13.5 4l-3 16"/></svg></span>'+
        '<span class="itz-name">IT Зона</span></a>'+
      '<div class="itz-top-nav" role="navigation" aria-label="Основна навигация">'+
        '<a href="https://itzona.github.io/#uroci">Курсове</a><a href="https://itzona.github.io/#za-portala">За портала</a></div>'+
      '</div>';
    document.body.insertBefore(h,document.body.firstChild);
    // страници, в които body е flex/grid (някои игри) – лентата е отгоре, без да размества съдържанието
    const bd=getComputedStyle(document.body).display;
    if(/flex|grid/.test(bd)){h.style.cssText="position:absolute;top:0;left:0;right:0;width:100%";document.body.style.position=document.body.style.position||"relative"}
    // заглавието на урока (lesson-hdr.js) и други скриптове се добавят по-късно в началото на страницата –
    // лентата на сайта остава винаги най-горе
    const keep=()=>{if(document.body.firstElementChild!==h)document.body.insertBefore(h,document.body.firstChild)};
    const mo=new MutationObserver(keep);mo.observe(document.body,{childList:true});
    setTimeout(()=>mo.disconnect(),8000);addEventListener("load",keep);
  }
  // менюто на 9. клас на телефон е един ред, който се плъзга – текущата страница да се вижда
  function showOn(){const a=document.querySelector("nav.top .nav-in a.on, nav.top .nav-in a[aria-current]");if(!a)return;const r=a.parentElement;if(r.scrollWidth>r.clientWidth)r.scrollLeft=a.offsetLeft-(r.clientWidth-a.offsetWidth)/2}
  if(document.readyState==="complete")showOn();else addEventListener("load",showOn);
  if(document.body)put();else document.addEventListener("DOMContentLoaded",put);
})();
