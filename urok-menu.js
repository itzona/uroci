/* Лентата със съдържанието на урока – еднаква във всички уроци (всички модули и 9. клас).
   Зарежда го lesson-bg.js (уроците от модулите) и директно страниците на 9. клас.
   – взима точките на урока от старата лента на урока (ако има) или от заглавията в текста;
   – рисува ги като заоблени бутони в една лента, която остава горе при превъртане;
   – оцветява точката, която се чете в момента. Видът ѝ е в menu.css (.urok-toc). */
(function(){
  if(window.__urokMenu)return;window.__urokMenu=1;
  const EMO=/[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\u{2B00}-\u{2BFF}\u{FE0F}\u{200D}]/gu;
  const clean=t=>{t=(t||"").replace(EMO,"").replace(/\s+/g," ").replace(/^[\s↑·–-]+/,"").trim();
    if(t.length>30){const c=t.split(/\s[–—]\s|:\s|\s\(/)[0].trim();if(c.length>=4)t=c}return t};
  const slug=(t,i)=>"ut-"+(i+1);

  function oldToc(){
    // старата лента на урока: nav със „Съдържание“, nav.sub (9. клас), лентата на Мултимедия
    const c=[...document.querySelectorAll("body>nav, .wrap>nav, nav.sub")].filter(n=>
      !n.closest(".itz-lhdr")&&n.id!=="nav"&&n.id!=="itznav"&&!n.classList.contains("top")&&!n.closest("footer")&&
      n.querySelectorAll('a[href^="#"]').length>=2);
    return c[0]||null;
  }
  function fromNav(n){
    return [...n.querySelectorAll('a[href^="#"]')].filter(a=>{
      const h=a.getAttribute("href");return h.length>1&&h!=="#menu"&&h!=="#top"&&!a.classList.contains("up")&&document.getElementById(decodeURIComponent(h.slice(1)));
    }).map(a=>({id:decodeURIComponent(a.getAttribute("href").slice(1)),t:clean(a.textContent)})).filter(x=>x.t);
  }
  function fromHeadings(){
    const m=document.querySelector("main")||document.body;
    let hs=[...m.querySelectorAll("h2")];
    if(hs.length<3){
      // само основните точки: заглавия направо в текста, не подзаглавия в карти, колони и задачи
      hs=[...m.querySelectorAll("h3")].filter(h=>!h.closest(".task,.card,details,.q,.quiz,table")&&(h.parentElement===m||h.parentElement.parentElement===m&&h.parentElement.tagName==="SECTION"));
      if(hs.length<2)hs=[...m.querySelectorAll("h3")].filter(h=>!h.closest(".task,.card,details,.q,.quiz,table"));
    }
    // в уроците с h3 точки първата точка е уводът (заглавието на урока)
    const h2=m.querySelector("h2");
    if(h2&&hs[0]&&hs[0].tagName==="H3"&&(h2.compareDocumentPosition(hs[0])&4)){if(!h2.id)h2.id="ut-uvod";hs=[h2,...hs]}
    return hs.map((h,i)=>{if(h.id==="ut-uvod")return {id:h.id,t:"Увод"};if(!h.id)h.id=slug(h.textContent,i);return {id:h.id,t:clean(h.textContent)}}).filter(x=>x.t);
  }

  function build(){
    if(document.querySelector(".urok-toc"))return;
    const old=oldToc();
    let items=old?fromNav(old):[];
    if(items.length<2)items=fromHeadings();
    // без повторения
    const seen=new Set();items=items.filter(x=>!seen.has(x.id)&&seen.add(x.id));
    if(items.length<2)return;

    const bar=document.createElement("div");
    bar.className="urok-toc";bar.setAttribute("role","navigation");bar.setAttribute("aria-label","Съдържание на урока");
    const inn=document.createElement("div");inn.className="ut-in";
    items.forEach(x=>{const a=document.createElement("a");a.href="#"+x.id;a.textContent=x.t;a.title=x.t;inn.appendChild(a)});
    const pv=document.createElement("button"),nx=document.createElement("button");
    pv.className="ut-arr ut-prev";nx.className="ut-arr ut-next";pv.type=nx.type="button";
    pv.setAttribute("aria-label","Назад");nx.setAttribute("aria-label","Напред");
    pv.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m15 6-6 6 6 6"/></svg>';nx.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>';
    pv.onclick=()=>inn.scrollBy({left:-inn.clientWidth*.7,behavior:"smooth"});nx.onclick=()=>inn.scrollBy({left:inn.clientWidth*.7,behavior:"smooth"});
    bar.append(pv,inn,nx);
    const arr=()=>{const mx=inn.scrollWidth-inn.clientWidth;bar.classList.toggle("can-prev",inn.scrollLeft>4);bar.classList.toggle("can-next",inn.scrollLeft<mx-4)};
    inn.addEventListener("scroll",arr,{passive:true});addEventListener("resize",arr);
    // колелцето на мишката плъзга лентата настрани
    inn.addEventListener("wheel",e=>{if(inn.scrollWidth>inn.clientWidth&&Math.abs(e.deltaY)>Math.abs(e.deltaX)){inn.scrollLeft+=e.deltaY;e.preventDefault()}},{passive:false});

    if(old){old.replaceWith(bar)}
    else{
      const m=document.querySelector("main");
      if(m)m.parentNode.insertBefore(bar,m);else document.body.insertBefore(bar,document.body.firstChild);
    }
    document.body.classList.add("has-urok-toc");

    const links=[...inn.querySelectorAll("a")];
    const targets=links.map(a=>document.getElementById(decodeURIComponent(a.getAttribute("href").slice(1))));
    const setPad=()=>{document.documentElement.style.scrollPaddingTop=(bar.getBoundingClientRect().height+24)+"px"};
    setPad();addEventListener("resize",setPad);

    let cur=-1;
    function mark(){
      const lim=bar.getBoundingClientRect().bottom+40;let k=-1;
      targets.forEach((t,i)=>{if(t&&t.getBoundingClientRect().top<=lim)k=i});
      if(innerHeight+scrollY>=document.documentElement.scrollHeight-4)k=targets.length-1;
      if(k===cur)return;cur=k;
      links.forEach((a,i)=>{a.classList.toggle("on",i===k);if(i===k)a.setAttribute("aria-current","true");else a.removeAttribute("aria-current")});
      if(k>=0){const a=links[k];const l=a.offsetLeft-(inn.clientWidth-a.offsetWidth)/2;inn.scrollTo({left:Math.max(0,l),behavior:"smooth"})}
    }
    let tk=0;addEventListener("scroll",()=>{if(!tk){tk=1;requestAnimationFrame(()=>{tk=0;mark()})}},{passive:true});
    mark();arr();setTimeout(arr,300);
  }
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",build);else build();
})();
