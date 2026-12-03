/* Лентата със съдържанието на урока – еднаква във всички уроци (всички модули и 9. клас).
   Зарежда го lesson-bg.js (уроците от модулите) и директно страниците на 9. клас.
   – взима точките на урока от старата лента на урока (ако има; точките от групите като „Теория ▾“
     се показват поотделно) или от заглавията в текста;
   – рисува ги като текстови връзки в бяла лента през цялата ширина, която остава горе при превъртане
     (бутоните са само за главното меню с уроците);
   – всяка точка се вижда направо в лентата (група <details data-dd> в старата лента става падащо меню);
     оцветява точката, която се чете в момента.
   Видът ѝ е в menu.css (.urok-toc). */
(function(){
  if(window.__urokMenu)return;window.__urokMenu=1;
  const EMO=/[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\u{2B00}-\u{2BFF}\u{FE0F}\u{200D}]/gu;
  const clean=t=>{t=(t||"").replace(EMO,"").replace(/\s+/g," ").replace(/^[\s↑·–-]+/,"").replace(/[▾▼]\s*$/,"").trim();
    if(t.length>30){const c=t.split(/\s[–—]\s|:\s|\s\(/)[0].trim();if(c.length>=4)t=c}return t};
  const CHEV='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>';
  const okLink=a=>{const h=a.getAttribute("href")||"";return h.length>1&&h!=="#menu"&&h!=="#top"&&!a.classList.contains("up")&&!!document.getElementById(decodeURIComponent(h.slice(1)))};
  const item=a=>({id:decodeURIComponent(a.getAttribute("href").slice(1)),t:clean(a.textContent)});

  function oldToc(){
    // старата лента на урока: nav със „Съдържание“, nav.sub (9. клас), лентата на Мултимедия
    const c=[...document.querySelectorAll("body>nav, .wrap>nav, nav.sub")].filter(n=>
      !n.closest(".itz-lhdr")&&n.id!=="nav"&&n.id!=="itznav"&&!n.classList.contains("top")&&!n.closest("footer")&&
      n.querySelectorAll('a[href^="#"]').length>=2);
    return c[0]||null;
  }
  // точките от старата лента; връзките от групите (<details><summary>Теория</summary>…) се изваждат една по една
  function fromNav(n){
    const out=[];
    n.querySelectorAll("details, a[href^='#']").forEach(el=>{
      if(el.tagName==="DETAILS"){
        const s=el.querySelector("summary");const g=[...el.querySelectorAll("a[href^='#']")].filter(okLink).map(item).filter(x=>x.t);
        // обикновено всяка точка се вижда направо в лентата; <details data-dd> остава група с падащо меню
        if(el.hasAttribute("data-dd")&&s&&g.length)out.push({t:clean(s.textContent),g});else out.push(...g);
      }else if(!el.closest("details")&&okLink(el)){const x=item(el);if(x.t)out.push(x)}
    });
    return out;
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
    return hs.map((h,i)=>{if(h.id==="ut-uvod")return {id:h.id,t:"Увод"};if(!h.id)h.id="ut-"+(i+1);return {id:h.id,t:clean(h.textContent)}}).filter(x=>x.t);
  }

  function build(){
    if(document.querySelector(".urok-toc"))return;
    const old=oldToc();
    let items=old?fromNav(old):[];
    const count=l=>l.reduce((s,x)=>s+(x.g?x.g.length:1),0);
    if(count(items)<2)items=fromHeadings();
    if(count(items)<2)return;

    const bar=document.createElement("div");
    bar.className="urok-toc";bar.setAttribute("role","navigation");bar.setAttribute("aria-label","Съдържание на урока");
    const inn=document.createElement("div");inn.className="ut-in";
    const mk=x=>{const a=document.createElement("a");a.href="#"+x.id;a.textContent=x.t;return a};
    const groups=[];
    items.forEach(x=>{
      if(!x.g){inn.appendChild(mk(x));return}
      const b=document.createElement("button");b.type="button";b.className="ut-gb";b.setAttribute("aria-expanded","false");
      b.innerHTML="<span></span>"+CHEV;b.firstChild.textContent=x.t;
      const menu=document.createElement("div");menu.className="ut-menu";menu.hidden=true;
      x.g.forEach(y=>menu.appendChild(mk(y)));
      inn.appendChild(b);bar.appendChild(menu);groups.push({b,menu});
    });
    const pv=document.createElement("button"),nx=document.createElement("button");
    pv.className="ut-arr ut-prev";nx.className="ut-arr ut-next";pv.type=nx.type="button";
    pv.setAttribute("aria-label","Назад");nx.setAttribute("aria-label","Напред");
    pv.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m15 6-6 6 6 6"/></svg>';nx.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>';
    pv.onclick=()=>inn.scrollBy({left:-inn.clientWidth*.7,behavior:"smooth"});nx.onclick=()=>inn.scrollBy({left:inn.clientWidth*.7,behavior:"smooth"});
    bar.prepend(pv,inn,nx);
    const arr=()=>{const mx=inn.scrollWidth-inn.clientWidth;bar.classList.toggle("can-prev",inn.scrollLeft>4);bar.classList.toggle("can-next",inn.scrollLeft<mx-4)};
    inn.addEventListener("scroll",()=>{arr();closeAll()},{passive:true});addEventListener("resize",()=>{arr();closeAll()});
    inn.addEventListener("wheel",e=>{if(inn.scrollWidth>inn.clientWidth&&Math.abs(e.deltaY)>Math.abs(e.deltaX)){inn.scrollLeft+=e.deltaY;e.preventDefault()}},{passive:false});

    // падащите менюта на групите – позиционират се под бутона (и на телефон, където лентата се плъзга)
    function closeAll(except){groups.forEach(o=>{if(o!==except){o.menu.hidden=true;o.b.setAttribute("aria-expanded","false")}})}
    groups.forEach(o=>{
      o.b.addEventListener("click",e=>{
        e.stopPropagation();const open=o.menu.hidden;closeAll(o);
        if(!open){o.menu.hidden=true;o.b.setAttribute("aria-expanded","false");return}
        o.menu.hidden=false;o.b.setAttribute("aria-expanded","true");
        const r=o.b.getBoundingClientRect(),br=bar.getBoundingClientRect(),w=o.menu.offsetWidth;
        let l=r.left-br.left+r.width/2-w/2;const vw=document.documentElement.clientWidth;
        l=Math.min(l,br.width-w-8,vw-br.left-w-8);l=Math.max(l,8-br.left,8);
        o.menu.style.left=l+"px";
      });
      o.menu.addEventListener("click",e=>{if(e.target.closest("a"))closeAll()});
    });
    document.addEventListener("click",e=>{if(!e.target.closest(".ut-menu,.ut-gb"))closeAll()});
    document.addEventListener("keydown",e=>{if(e.key==="Escape")closeAll()});

    if(old){old.replaceWith(bar)}
    else{const m=document.querySelector("main");if(m)m.parentNode.insertBefore(bar,m);else document.body.insertBefore(bar,document.body.firstChild)}
    document.body.classList.add("has-urok-toc");

    const links=[...bar.querySelectorAll("a")];
    const targets=links.map(a=>document.getElementById(decodeURIComponent(a.getAttribute("href").slice(1))));
    const setPad=()=>{document.documentElement.style.scrollPaddingTop=(bar.getBoundingClientRect().height+20)+"px"};
    setPad();addEventListener("resize",setPad);addEventListener("load",setPad);setTimeout(setPad,1500);
    // стиловете (menu.css) може да се заредят след лентата – височината се пресмята отново при щракване по точка
    bar.addEventListener("click",setPad,true);

    let cur=-2;
    function mark(){
      const lim=bar.getBoundingClientRect().bottom+40;let k=-1,best=-1e9;
      targets.forEach((t,i)=>{if(!t)return;const y=t.getBoundingClientRect().top;if(y<=lim&&y>best){best=y;k=i}});
      if(innerHeight+scrollY>=document.documentElement.scrollHeight-4){let mx=-1e9;targets.forEach((t,i)=>{if(t){const y=t.getBoundingClientRect().top;if(y>mx){mx=y;k=i}}})}
      if(k===cur)return;cur=k;
      links.forEach((a,i)=>{a.classList.toggle("on",i===k);if(i===k)a.setAttribute("aria-current","true");else a.removeAttribute("aria-current")});
      groups.forEach(o=>o.b.classList.toggle("on",!!o.menu.querySelector("a.on")));
      const vis=k>=0?(links[k].closest(".ut-menu")?groups.find(o=>o.menu.contains(links[k])).b:links[k]):null;
      if(vis){const l=vis.offsetLeft-(inn.clientWidth-vis.offsetWidth)/2;inn.scrollTo({left:Math.max(0,l),behavior:"smooth"})}
    }
    const stuck=()=>bar.classList.toggle("stuck",bar.getBoundingClientRect().top<=1);
    let tk=0;addEventListener("scroll",()=>{if(!tk){tk=1;requestAnimationFrame(()=>{tk=0;mark();stuck()})}},{passive:true});
    mark();stuck();arr();setTimeout(arr,300);
  }
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",build);else build();
})();
