/* Менюто на 9. клас – като в другите класове: „Начало“, „9. клас“ и раздели с падащо меню с уроците.
   Зарежда се веднага след <nav class="top" id="menu"> във всяка страница на 9. клас.
   Нов урок: добави го в G (файл, номер, заглавие) в съответния раздел. Видът е в menu.css. */
(function(){
  const G=[
    ["Компютърни мрежи",[
      ["kompyutarni-mreji.html","1","Локални и глобални компютърни мрежи"],
      ["ustroystva-i-sredi.html","2","Комуникационни устройства и съобщителни среди"],
      ["konfigurirane-na-mreja.html","3","Свързване и конфигуриране на малка мрежа"],
      ["krastoslovica.html","У","Упражнения и задачи, кръстословица"],
      ["prezentaciya-zadanie.html","П","Презентация по темите – задание и изисквания"],
      ["zashtita-na-informaciya.html","Т1","Защита на информация в мрежова среда"],
      ["zashtita-na-lichni-danni.html","Т2","Защита на лични данни"],
      ["e-uslugi.html","Т3","Информация и услуги на гражданите в интернет"],
      ["e-targoviya.html","Т4","Електронна търговия"],
      ["e-razplashtaniya.html","Т5","Електронни разплащания"]]],
    ["Python",[
      ["python-moduli.html","4","Модули, пакети и библиотеки в Python"],
      ["python-uprajnenie.html","5","Модули и библиотеки в Python – упражнение"]]],
    ["Проект в екип",[
      ["proekt-v-ekip.html","6","Работа по проект в екип"],
      ["proekt-uprajnenie.html","7","Работа по проект в екип – упражнение"]]]
  ];
  const nav=document.getElementById("menu");if(!nav)return;
  const inn=nav.querySelector(".nav-in");if(!inn)return;
  const here=(location.pathname.split("/").pop()||"index.html");
  const esc=s=>s.replace(/&/g,"&amp;").replace(/</g,"&lt;");
  const HOME='<svg class="ln" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/></svg>';
  let h='<a class="grp home" href="https://itzona.github.io/">'+HOME+'Начало</a>'+
        '<a class="grp cls'+(here==="index.html"?' on" aria-current="page':'')+'" href="index.html">9. клас</a>';
  G.forEach((g,gi)=>{
    const on=g[1].some(l=>l[0]===here);
    h+='<div class="dd"><button type="button" class="grp'+(on?' on':'')+'" aria-expanded="false" data-g="'+gi+'">'+esc(g[0])+' ▾</button>'+
       '<div class="menu" hidden><div class="mh">'+esc(g[0])+'</div>'+
       g[1].map(l=>'<a href="'+l[0]+'"'+(l[0]===here?' class="on" aria-current="page"':'')+'><span class="n">'+l[1]+'</span><span class="t">'+esc(l[2])+'</span></a>').join("")+
       '</div></div>';
  });
  inn.innerHTML=h;
  // отваряне/затваряне; менюто е под бутона и не излиза извън екрана
  const dds=[...inn.querySelectorAll(".dd")];
  function close(ex){dds.forEach(d=>{if(d!==ex){d.querySelector(".menu").hidden=true;d.querySelector("button").setAttribute("aria-expanded","false")}})}
  dds.forEach(d=>{
    const b=d.querySelector("button"),m=d.querySelector(".menu");
    b.addEventListener("click",e=>{
      e.stopPropagation();const open=m.hidden;close(d);m.hidden=!open;b.setAttribute("aria-expanded",open?"true":"false");
      if(open){m.style.marginLeft="0px";const r=m.getBoundingClientRect(),vw=document.documentElement.clientWidth;let dx=0;
        if(r.left<8)dx=8-r.left;else if(r.right>vw-8)dx=vw-8-r.right;
        const z=parseFloat(getComputedStyle(nav).zoom)||1;m.style.marginLeft=(dx/z)+"px"}
    });
  });
  document.addEventListener("click",e=>{if(!e.target.closest("#menu .dd"))close()});
  document.addEventListener("keydown",e=>{if(e.key==="Escape")close()});
  addEventListener("resize",()=>close());
})();
