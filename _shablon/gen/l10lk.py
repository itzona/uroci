# Интерактивните елементи на урок 10 (статистически функции): симулатори и упражнения с проверка.
# Стиловете са общи с уроци 6 и 13 (l13lk.CSS) + CSS3 по-долу. Всеки елемент е <div class="lk" id="…"></div>,
# настройките са в LKW (id → настройки), рисува ги JS.
# k: stat – една функция върху числата в областта r (AVERAGE, MEDIAN, MODE.SNGL, MIN, MAX, COUNT, STDEV.S, STDEV.P, VAR.S,
#    RANK.EQ, LARGE, SMALL, PERCENTILE.INC, QUARTILE.INC, COUNTIF); cor – CORREL / FORECAST.LINEAR / SLOPE с точкова диаграма.
# a – аргументите: fn, r (областта), x (клетка или число – за RANK.EQ и FORECAST), k (k / процент / квартил), o (ред 0/1),
#    c (условие за COUNTIF), ry/rx (за CORREL). edit – номерът на колоната, чиито клетки ученикът може да променя.
# Симулатор: ctl = [[аргумент, надпис, списък | "in"], …], show – кога се вижда полето.
# Упражнение: q, blank ("=" – пише се резултатът); вярно е, ако резултатът е същият като с a.
import json
from l13lk import CSS as CSS13

LKW = {}
def W(id, **cfg):
    LKW[id] = cfg
    return f'<div class="lk" id="{id}"></div>'

CSS3 = r"""
.lk-t td[contenteditable]{cursor:text;outline:1px dashed #a7f3d0;outline-offset:-3px}
.lk-t td[contenteditable]:focus{outline:2px solid #059669;background:#fff}
.lk-fr{display:flex;flex-wrap:wrap;gap:6px;padding:10px;background:#fff;border:1px solid #e5e7eb;border-radius:12px}
.lk-fr span{display:grid;justify-items:center;min-width:46px;border:1px solid #e5e7eb;border-radius:8px;padding:5px 6px;background:#f9fafb}
.lk-fr b{font:700 16px "JetBrains Mono",Consolas,monospace}.lk-fr small{font-size:11.5px;color:#6b7280}
.lk-fr span.res{background:#34d399;border-color:#059669}.lk-fr span.res small{color:#064e3b}
.lk-sv{display:block;width:100%;max-width:520px;height:auto;background:#fff;border:1px solid #e5e7eb;border-radius:12px;margin-top:10px}
.lk-t td.yy{background:#bfdbfe}
.lk-note{font-size:13px;color:#6b7280;margin:6px 2px 0}
"""
CSS = CSS13 + CSS3

JS = r"""
/* Урок 10: симулатори и упражнения с проверка – средни, разсейване, класиране, броене, корелация */
(function(){
const NUM=/^-?\d+([.,]\d+)?$/,E=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/"/g,"&quot;");
const COL=c=>String.fromCharCode(65+c),num=s=>+String(s).replace(",",".");
const fmt=x=>typeof x!=="number"?String(x):Number.isInteger(x)?String(x):String(+x.toFixed(2));
const RG=s=>{const t=String(s||"").toUpperCase().replace(/[\s$]/g,""),m=t.match(/^([A-Z])(\d+):([A-Z])(\d+)$/);if(!m)return null;
  let c1=m[1].charCodeAt(0)-65,r1=+m[2]-1,c2=m[3].charCodeAt(0)-65,r2=+m[4]-1;if(c1>c2)[c1,c2]=[c2,c1];if(r1>r2)[r1,r2]=[r2,r1];
  return{c1,r1,c2,r2,s:COL(c1)+(r1+1)+":"+COL(c2)+(r2+1)}};
const CELL=s=>{const m=String(s||"").toUpperCase().replace(/[\s$]/g,"").match(/^([A-Z])(\d+)$/);return m?{c:m[1].charCodeAt(0)-65,r:+m[2]-1,s:m[1]+m[2]}:null};
const unq=s=>{s=String(s==null?"":s).trim();return /^["„“].*["“”]$/.test(s)?s.slice(1,-1):s};
function crit(c){const s=unq(c),m=s.match(/^(>=|<=|<>|>|<|=)?(.*)$/),op=m[1]||"=",v=unq(m[2]);
  return x=>{if(NUM.test(v)){if(!NUM.test(x))return op==="<>";const a=num(x),b=num(v);return op==="="?a===b:op==="<>"?a!==b:op===">"?a>b:op==="<"?a<b:op===">="?a>=b:a<=b}
    const e=String(x).localeCompare(v,"bg",{sensitivity:"base"})===0;return op==="<>"?!e:e}}
const cellOf=(W,r,c)=>W.data[r]&&W.data[r][c]!=null?String(W.data[r][c]):"";
const ord=(n,f)=>n+"-"+(n===1?(f?"во":"ви"):n===2?(f?"ро":"ри"):n===7||n===8?(f?"мо":"ми"):(f?"то":"ти"));
const ORD={sum:"Σ"};
function cells(W,R){const L=[];for(let r=R.r1;r<=R.r2;r++)for(let c=R.c1;c<=R.c2;c++)L.push([r,c,cellOf(W,r,c)]);return L}

/* ---------- изчисляване ---------- */
function stat(W,a){const o={c:{},res:null,err:null,st:[],chips:null,extra:null},mk=(r,c,k)=>{const K=r+","+c;(o.c[K]=o.c[K]||[]).push(k)};
  const fn=a.fn,R=RG(a.r);if(!R){o.err="?";o.st.push(`Областта <b class="lk-r">${E(a.r||"")}</b> не е записана правилно – пример: B2:B11.`);return o}
  const rs=`<b class="lk-r">${R.s}</b>`,all=cells(W,R),N=all.filter(x=>NUM.test(x[2])),v=N.map(x=>num(x[2]));
  all.forEach(([r,c])=>mk(r,c,"sc"));
  if(fn==="COUNTIF"){const f=crit(a.c);let y=0;all.forEach(([r,c,x])=>{const g=f(x);if(g)y++;mk(r,c,g?"key":"no")});
    o.st.push(`Проверява всяка клетка в ${rs} дали отговаря на условието <b class="lk-v">${E(unq(a.c))}</b>.`);o.st.push(`Отговарят ${y} (жълто), не отговарят ${all.length-y} (червено).`);
    o.res=fmt(y);o.st.push(`Резултат: <b class="lk-res">${y}</b>`);return o}
  if(fn==="FREQUENCY"){const B=RG(a.b);if(!B){o.err="?";o.st.push("Областта с границите не е записана правилно.");return o}
    const bc=cells(W,B).filter(x=>NUM.test(x[2])),bn=bc.map(x=>num(x[2]));bc.forEach(([r,c])=>mk(r,c,"pt"));
    const cnt=bn.map(()=>0).concat([0]);v.forEach(x=>{let i=bn.findIndex(b=>x<=b);if(i<0)i=bn.length;cnt[i]++});
    o.frt="Колко числа има във всеки интервал";o.fr=cnt.map((k,i)=>[i<bn.length?(i?fmt(bn[i-1])+" < x ≤ "+fmt(bn[i]):"≤ "+fmt(bn[i])):"> "+fmt(bn[bn.length-1]),k,"res"]);
    o.st.push(`Числата са в ${rs} (жълто), горните граници на интервалите – в <b class="lk-i">${B.s}</b> (светлозелено).`);
    o.st.push(`За всяко число търси първата граница, която е ≥ от него, и го брои в нейния интервал. Числата над последната граница отиват в още един интервал.`);
    o.res=cnt.join("; ");o.st.push(`Резултатът е ${cnt.length} числа (с 1 повече от границите): <b class="lk-res">${o.res}</b>. В Excel 365 се „разливат“ надолу в съседните клетки.`);return o}
  if(!v.length){o.err="#DIV/0!";o.st.push('В областта няма числа → <b class="lk-err">#DIV/0!</b>');return o}
  const n=v.length,sum=v.reduce((p,q)=>p+q,0),m=sum/n,asc=v.slice().sort((p,q)=>p-q);
  const chipsAsc=(hi)=>asc.map((x,i)=>[fmt(x),i+1,hi(x,i)]);
  if(fn==="AVERAGE"){o.res=fmt(m);o.st.push(`Събира числата: ${v.map(fmt).join(" + ")} = <b>${fmt(sum)}</b>.`);o.st.push(`Дели на броя им (${n}): ${fmt(sum)} / ${n} = <b class="lk-res">${fmt(m)}</b>`);
    o.chips={t:"Числата, подредени по големина – средното е "+fmt(m),L:chipsAsc(()=>"")};return o}
  if(fn==="COUNT"){o.res=fmt(n);o.st.push(`Брои клетките с <b>числа</b> в ${rs}: <b class="lk-res">${n}</b>.`);return o}
  if(fn==="MIN"||fn==="MAX"){const t=fn==="MIN"?asc[0]:asc[n-1];N.forEach(([r,c,x])=>{if(num(x)===t)mk(r,c,"res")});o.res=fmt(t);
    o.st.push(`Търси ${fn==="MIN"?"най-малкото":"най-голямото"} число в ${rs}: <b class="lk-res">${fmt(t)}</b>.`);
    o.chips={t:"Подредени по големина",L:chipsAsc((x,i)=>(fn==="MIN"?i===0:i===n-1)?"res":"")};return o}
  if(fn==="MEDIAN"){const h=Math.floor(n/2),med=n%2?asc[h]:(asc[h-1]+asc[h])/2;o.res=fmt(med);
    o.chips={t:"Числата, подредени по големина",L:chipsAsc((x,i)=>(n%2?i===h:i===h||i===h-1)?"res":"")};
    o.st.push(`Подрежда числата по големина (вляво).`);
    o.st.push(n%2?`Броят им е нечетен (${n}) – медианата е числото точно по средата: ${ord(h+1,true)} → <b class="lk-res">${fmt(med)}</b>.`
      :`Броят им е четен (${n}) – по средата има две числа (${ord(h,true)} и ${ord(h+1,true)}): (${fmt(asc[h-1])} + ${fmt(asc[h])}) / 2 = <b class="lk-res">${fmt(med)}</b>.`);
    N.forEach(([r,c,x])=>{if(num(x)===med)mk(r,c,"res")});return o}
  if(fn==="MODE.SNGL"){const cnt=new Map();v.forEach(x=>cnt.set(x,(cnt.get(x)||0)+1));let best=null,bc=1;v.forEach(x=>{if(cnt.get(x)>bc){bc=cnt.get(x);best=x}});
    o.fr=[...cnt.entries()].sort((p,q)=>p[0]-q[0]).map(([x,k])=>[fmt(x),k,x===best?"res":""]);
    o.st.push("Брои колко пъти се среща всяко число (вляво).");
    if(best===null){o.err="#N/A";o.st.push('Нито едно число не се повтаря → <b class="lk-err">#N/A</b>');return o}
    N.forEach(([r,c,x])=>{if(num(x)===best)mk(r,c,"res")});o.res=fmt(best);o.st.push(`Най-често е <b class="lk-res">${fmt(best)}</b> – ${bc} пъти.`);
    if([...cnt.values()].filter(k=>k===bc).length>1)o.st.push("Има и друго число със същия брой – MODE.SNGL връща онова, което се среща първо в данните.");return o}
  if(/^(STDEV|VAR)/.test(fn)){const P=/\.P$/.test(fn),d=v.map(x=>x-m),q=d.map(x=>x*x),s2=q.reduce((p,x)=>p+x,0),den=P?n:n-1;
    if(den<1){o.err="#DIV/0!";o.st.push('Нужни са поне 2 числа → <b class="lk-err">#DIV/0!</b>');return o}
    const va=s2/den,sd=Math.sqrt(va);o.res=fmt(fn.startsWith("VAR")?va:sd);
    o.extra={head:["x − средно","(x − средно)²"],at:N.map(x=>x[0]),rows:d.map((x,i)=>[fmt(x),fmt(q[i])])};
    o.st.push(`Средното е ${fmt(sum)} / ${n} = <b>${fmt(m)}</b>.`);
    o.st.push("За всяко число: отклонението от средното и неговият квадрат (колоните вдясно).");
    o.st.push(`Събира квадратите: Σ = <b>${fmt(s2)}</b> и дели на ${P?"<b>n</b> = "+n+" (цялата съвкупност)":"<b>n − 1</b> = "+den+" (извадка)"}: ${fmt(s2)} / ${den} = <b>${fmt(va)}</b>`+(fn.startsWith("VAR")?" – това е дисперсията.":" – дисперсията."));
    if(!fn.startsWith("VAR"))o.st.push(`Стандартното отклонение е корен квадратен от нея: √${fmt(va)} ≈ <b class="lk-res">${fmt(sd)}</b> – толкова средно се отклоняват числата от ${fmt(m)}.`);
    else o.st.push(`Резултат: <b class="lk-res">${fmt(va)}</b> (≈ квадратът на стандартното отклонение).`);return o}
  if(fn==="RANK.EQ"){const C=CELL(a.x),x=C?cellOf(W,C.r,C.c):String(a.x),xs=C?`<b class="lk-v">${C.s}</b> (${E(x)})`:`<b class="lk-v">${E(x)}</b>`,ordr=String(a.o==null?"0":a.o).trim();
    if(!NUM.test(x)||!v.includes(num(x))){o.err="#N/A";o.st.push(`Числото ${xs} го няма в ${rs} → <b class="lk-err">#N/A</b>`);return o}
    const X=num(x),up=ordr==="1",better=N.filter(([,, y])=>up?num(y)<X:num(y)>X);
    if(C)mk(C.r,C.c,"key");N.forEach(([r,c,y])=>{if(up?num(y)<X:num(y)>X)mk(r,c,"pt")});
    const rk=better.length+1;o.res=fmt(rk);
    o.st.push(`Класира ${xs} сред числата в ${rs}, ${up?"<b class=\"lk-m\">1</b> – възходящо: по-малкото е по-напред (напр. време в бягане)":"<b class=\"lk-m\">0</b> или пропуснато – низходящо: по-голямото е по-напред"}.`);
    o.st.push(`${up?"По-малки":"По-големи"} от ${fmt(X)} са ${better.length} числа (светлозелено)`+(better.length?`: ${better.map(y=>y[2]).join(", ")}`:"")+".");
    o.st.push(`Мястото е ${better.length} + 1 = <b class="lk-res">${rk}</b>`+(v.filter(y=>y===X).length>1?" – равните числа получават едно и също място.":"."));
    o.chips={t:up?"Подредени възходящо (1-во място – най-малкото)":"Подредени низходящо (1-во място – най-голямото)",L:(up?asc:asc.slice().reverse()).map((y,i)=>[fmt(y),i+1,y===X?"res":""])};return o}
  if(fn==="LARGE"||fn==="SMALL"){const k=Number(String(a.k).trim());if(!Number.isInteger(k)||k<1||k>n){o.err="#NUM!";o.st.push(`k трябва да е от 1 до ${n} (броя на числата) → <b class="lk-err">#NUM!</b>`);return o}
    const L=fn==="LARGE"?asc.slice().reverse():asc,t=L[k-1];o.res=fmt(t);
    o.chips={t:fn==="LARGE"?"Подредени от най-голямото към най-малкото":"Подредени от най-малкото към най-голямото",L:L.map((y,i)=>[fmt(y),i+1,i===k-1?"res":""])};
    let done=false;N.forEach(([r,c,y])=>{if(!done&&num(y)===t){mk(r,c,"res");done=true}});
    o.st.push(`Подрежда числата ${fn==="LARGE"?"от най-голямото към най-малкото":"от най-малкото към най-голямото"}.`);
    o.st.push(`Взима ${ord(k,true)} число: <b class="lk-res">${fmt(t)}</b>`+(L.filter(y=>y===t).length>1?" (равните числа се броят поотделно).":"."));return o}
  if(fn==="PERCENTILE.INC"||fn==="QUARTILE.INC"){let p=num(String(a.k).replace("%",""));if(/%/.test(String(a.k)))p/=100;if(fn==="QUARTILE.INC")p=p/4;
    if(!(p>=0&&p<=1)){o.err="#NUM!";o.st.push(`${fn==="QUARTILE.INC"?"Квартилът е от 0 до 4":"Процентът е от 0 до 1 (0% до 100%)"} → <b class="lk-err">#NUM!</b>`);return o}
    const h=p*(n-1),lo=Math.floor(h),fr=h-lo,t=asc[lo]+(lo+1<n?fr*(asc[lo+1]-asc[lo]):0);o.res=fmt(t);
    o.chips={t:"Подредени по големина",L:chipsAsc((x,i)=>i===lo||(fr>0&&i===lo+1)?"res":"")};
    o.st.push(`Подрежда числата по големина и търси мястото, под което са ${fmt(p*100)}% от тях: p × (n − 1) + 1 = ${fmt(p)} × ${n-1} + 1 = <b>${fmt(h+1)}</b>.`);
    o.st.push(fr?`Мястото е между ${lo+1} и ${lo+2} – взима се стойност между ${fmt(asc[lo])} и ${fmt(asc[lo+1])}: <b class="lk-res">${fmt(t)}</b>.`:`Числото на ${ord(lo+1,true)} място: <b class="lk-res">${fmt(t)}</b>.`);
    o.st.push(`Значи около ${fmt(p*100)}% от стойностите са до ${fmt(t)}.`);return o}
  o.err="?";o.st.push("Непозната функция.");return o}

function cor(W,a){const o={c:{},res:null,err:null,st:[],sc:null},mk=(r,c,k)=>{const K=r+","+c;(o.c[K]=o.c[K]||[]).push(k)};
  const X=RG(a.rx),Y=RG(a.ry);if(!X||!Y){o.err="?";o.st.push("Областите не са записани правилно – пример: A2:A7.");return o}
  const xs=cells(W,X),ys=cells(W,Y);if(xs.length!==ys.length){o.err="#N/A";o.st.push('Областите трябва да са с еднакъв брой клетки → <b class="lk-err">#N/A</b>');return o}
  xs.forEach(([r,c])=>mk(r,c,"pt"));ys.forEach(([r,c])=>mk(r,c,"yy"));
  const P=xs.map((x,i)=>[x[2],ys[i][2]]).filter(([p,q])=>NUM.test(p)&&NUM.test(q)).map(([p,q])=>[num(p),num(q)]);
  const n=P.length;if(n<2){o.err="#DIV/0!";o.st.push('Нужни са поне 2 двойки числа → <b class="lk-err">#DIV/0!</b>');return o}
  const mx=P.reduce((s,p)=>s+p[0],0)/n,my=P.reduce((s,p)=>s+p[1],0)/n;let sxy=0,sxx=0,syy=0;P.forEach(([p,q])=>{sxy+=(p-mx)*(q-my);sxx+=(p-mx)**2;syy+=(q-my)**2});
  if(!sxx||!syy){o.err="#DIV/0!";o.st.push('Всички стойности в едната област са еднакви → <b class="lk-err">#DIV/0!</b>');return o}
  const r=sxy/Math.sqrt(sxx*syy),b=sxy/sxx,a0=my-b*mx;o.sc={P,b,a0,fx:null};
  const xl=`<b class="lk-i">${X.s}</b>`,yl=`<b class="lk-r">${Y.s}</b>`;
  if(a.fn==="CORREL"){o.res=String(+r.toFixed(3));const s=Math.abs(r)>=.7?"силна":Math.abs(r)>=.4?"умерена":Math.abs(r)>=.2?"слаба":"почти никаква";
    o.st.push(`Сравнява двойките от ${xl} и ${yl} – всяка двойка е точка на диаграмата.`);
    o.st.push(`r = <b class="lk-res">${o.res}</b> – ${s} ${Math.abs(r)<.2?"връзка":r>0?"права връзка: когато едното расте, расте и другото":"обратна връзка: когато едното расте, другото намалява"}.`);
    o.st.push("Колкото по-близо са точките до една права линия, толкова по-близо е r до 1 или −1.");return o}
  if(a.fn==="SLOPE"){o.res=fmt(b);o.st.push(`Наклонът на правата през точките: при +1 за x, y се променя средно с <b class="lk-res">${fmt(b)}</b>.`);return o}
  const x0=num(a.x);if(!NUM.test(String(a.x).trim())){o.err="#VALUE!";o.st.push('x трябва да е число → <b class="lk-err">#VALUE!</b>');return o}
  const yv=a0+b*x0;o.res=fmt(yv);o.sc.fx=[x0,yv];
  o.st.push(`Прекарва права линия, която минава най-близо до точките: y = ${fmt(a0)} + ${fmt(b)} × x.`);
  o.st.push(`За x = <b class="lk-v">${fmt(x0)}</b>: y = ${fmt(a0)} + ${fmt(b)} × ${fmt(x0)} = <b class="lk-res">${fmt(yv)}</b> (оранжевата точка).`);return o}

function svg(sc,W){if(!sc)return"";const w=480,h=260,p=36,P=sc.P.concat(sc.fx?[sc.fx]:[]);
  const xs=P.map(q=>q[0]),ys=P.map(q=>q[1]),x0=Math.min(0,...xs),x1=Math.max(...xs)*1.08||1,y0=Math.min(0,...ys),y1=Math.max(...ys)*1.12||1;
  const X=x=>p+(x-x0)/(x1-x0)*(w-p-12),Y=y=>h-p+-(y-y0)/(y1-y0)*(h-p-12);
  let s=`<svg class="lk-sv" viewBox="0 0 ${w} ${h}" role="img" aria-label="Точкова диаграма"><line x1="${p}" y1="${h-p}" x2="${w-8}" y2="${h-p}" stroke="#9ca3af"/><line x1="${p}" y1="${h-p}" x2="${p}" y2="8" stroke="#9ca3af"/>`;
  s+=`<text x="${w-10}" y="${h-p+22}" text-anchor="end" font-size="12" fill="#6b7280">${E(W.xl||"x")}</text><text x="${p-6}" y="16" text-anchor="end" font-size="12" fill="#6b7280" transform="rotate(-90 ${p-22} 16)">${E(W.yl||"y")}</text>`;
  const L=(x)=>sc.a0+sc.b*x;s+=`<line x1="${X(x0)}" y1="${Y(L(x0))}" x2="${X(x1)}" y2="${Y(L(x1))}" stroke="#059669" stroke-width="2" stroke-dasharray="6 4"/>`;
  sc.P.forEach(([a,b])=>s+=`<circle cx="${X(a)}" cy="${Y(b)}" r="6" fill="#2563eb" fill-opacity=".8"/>`);
  if(sc.fx)s+=`<circle cx="${X(sc.fx[0])}" cy="${Y(sc.fx[1])}" r="7" fill="#ea580c"/>`;
  return s+"</svg>"}

const K={stat:{run:stat,toks:a=>{const t=[];if(a.fn==="RANK.EQ")t.push(["v",a.x,"x"]);t.push(["r",a.r,"r"]);
    if(a.fn==="RANK.EQ"&&a.o!=null&&a.o!=="")t.push(["m",a.o,"o"]);if(a.fn==="FREQUENCY")t.push(["i",a.b,"b"]);if(/^(LARGE|SMALL|PERCENTILE.INC|QUARTILE.INC)$/.test(a.fn))t.push(["i",a.k,"k"]);
    if(a.fn==="COUNTIF")t.push(["v",/^["„“]/.test(String(a.c).trim())||NUM.test(String(a.c).trim())?a.c:'"'+a.c+'"',"c"]);return t}},
  cor:{run:cor,toks:a=>a.fn==="FORECAST.LINEAR"?[["v",a.x,"x"],["r",a.ry,"ry"],["i",a.rx,"rx"]]:a.fn==="SLOPE"?[["r",a.ry,"ry"],["i",a.rx,"rx"]]:[["i",a.rx,"rx"],["r",a.ry,"ry"]]}};

/* ---------- рисуване ---------- */
function tbl(W,o){const n=Math.max(...W.data.map(r=>r.length)),ex=o&&o.extra;
  let h='<div class="lk-tw"><table class="lk-t"><tr><th></th>';for(let c=0;c<n;c++)h+=`<th>${COL(c)}</th>`;if(ex)ex.head.forEach((_,j)=>h+=`<th>${COL(n+j)}</th>`);h+="</tr>";
  W.data.forEach((row,r)=>{h+=`<tr><th>${r+1}</th>`;for(let c=0;c<n;c++){const x=row[c]==null?"":String(row[c]),ed=W.edit===c&&r>0;
    h+=`<td data-k="${r},${c}" class="${r===0?"h":""}${NUM.test(x)?" n":""}"${ed?' contenteditable="true" spellcheck="false" inputmode="decimal"':""}>${E(x)}</td>`}
    if(ex){const i=ex.at.indexOf(r);ex.head.forEach((t,j)=>{h+=r===0?`<td class="h x">${E(t)}</td>`:`<td class="x n">${i>=0?E(ex.rows[i][j]):""}</td>`})}h+="</tr>"});
  return h+"</table></div>"}
function left(W,o){let h=tbl(W,o);
  if(W.edit!=null)h+='<p class="lk-note">Числата в таблицата може да се променят – щракнете върху клетка и напишете ново число.</p>';
  if(o&&o.chips)h+=`<div class="lk-sub">${E(o.chips.t)}</div><div class="lk-ch">`+o.chips.L.map(([x,i,k])=>`<span class="${k}"><b>${E(x)}</b><small>${i}</small></span>`).join("")+"</div>";
  if(o&&o.fr)h+='<div class="lk-sub">${E(o.frt||"Колко пъти се среща всяко число")}</div><div class="lk-fr">'+o.fr.map(([x,k,c])=>`<span class="${c}"><b>${E(x)}</b><small>${o.frt?k+" бр.":k+" "+(k===1?"път":"пъти")}</small></span>`).join("")+"</div>";
  if(W.k==="cor")h+=svg(o&&o.sc,W);
  h+=W.k==="cor"?'<div class="lk-lg"><span><i class="pt"></i>x</span><span><i style="background:#bfdbfe"></i>y</span><span><i style="background:#2563eb;border-radius:50%"></i>точка (x; y)</span><span><i style="background:#059669;height:3px"></i>линия на тренда</span></div>'
    :'<div class="lk-lg"><span><i class="sc"></i>областта</span><span><i class="key"></i>отговаря / клетката</span><span><i class="pt"></i>броят се</span><span><i class="res"></i>резултат</span></div>';
  return h}
function paint(el,o){const tk=(el._tk=(el._tk||0)+1);
  el.querySelectorAll(".lk-t td[data-k]").forEach(td=>td.classList.remove("sc","pt","key","res","bad","no","yy"));
  if(!o||!o.c)return;[["sc","no","yy"],["pt","key"],["res","bad"]].forEach((ks,i)=>setTimeout(()=>{if(el._tk!==tk)return;
    for(const K in o.c){const td=el.querySelector(`td[data-k="${K}"]`);if(!td)continue;o.c[K].forEach(k=>{if(ks.includes(k))td.classList.add(k)})}},i*300))}
function fx(W,a,blank){return `<div class="lk-fx">=${a.fn}(`+K[W.k].toks(a).map(t=>t[2]===blank?`<input class="lk-in ${t[0]}" aria-label="липсващата част" placeholder="?" autocomplete="off" spellcheck="false">`:`<span class="lk-${t[0]}">${E(t[1])}</span>`).join('<span class="s">;</span>')+")</div>"}
const steps=(o,msg)=>(msg||"")+`<ol class="lk-st">${o.st.map(s=>`<li>${s}</li>`).join("")}</ol>`;
function bindEdit(el,W,after){el.querySelectorAll("td[contenteditable]").forEach(td=>td.addEventListener("input",()=>{const [r,c]=td.dataset.k.split(",").map(Number);W.data[r][c]=td.textContent.trim();after()}))}

function sim(el,W){const a=Object.assign({},W.a);
  const ctl=W.ctl.map(([k,l,o])=>`<div class="lk-f ${W.cls&&W.cls[k]||""}" data-w="${k}"><label for="${el.id}-${k}">${l}</label>`+(o==="in"
      ?`<input id="${el.id}-${k}" data-a="${k}" value="${E(a[k]??"")}" autocomplete="off" spellcheck="false">`
      :`<select id="${el.id}-${k}" data-a="${k}">${o.map(x=>{const [v,t]=Array.isArray(x)?x:[x,x];return `<option value="${E(v)}"${String(v)===String(a[k])?" selected":""}>${E(t)}</option>`}).join("")}</select>`)+"</div>").join("");
  el.innerHTML=`<div class="lk-box"><div><div class="lk-hd">${E(W.title||"")}<small>Опитай</small></div><div class="lk-l"></div></div>
    <div class="lk-p"><h4>${E(W.h||"Симулатор")}</h4><div class="lk-grid2">${ctl}</div><div class="lk-fxw"></div><button class="lk-go" type="button">${E(W.btn||"Изчисли")}</button><div class="lk-out" aria-live="polite"></div></div></div>`;
  const fw=el.querySelector(".lk-fxw"),out=el.querySelector(".lk-out"),lf=el.querySelector(".lk-l");
  const vis=()=>el.querySelectorAll("[data-w]").forEach(d=>{const s=W.show&&W.show[d.dataset.w];d.hidden=!!s&&!s.some(([k,vals])=>vals.includes(String(a[k])))});
  const draw=o=>{lf.innerHTML=left(W,o);bindEdit(el,W,()=>{paint(el,null);out.innerHTML=""});paint(el,o)};
  const upd=()=>{vis();fw.innerHTML=fx(W,a);draw(null);out.innerHTML=""};
  el.querySelectorAll("[data-a]").forEach(x=>x.addEventListener(x.tagName==="SELECT"?"change":"input",()=>{a[x.dataset.a]=x.value;if(W.on&&W.on[x.dataset.a])Object.assign(a,W.on[x.dataset.a][x.value]||{}),el.querySelectorAll("[data-a]").forEach(y=>{if(y!==x)y.value=a[y.dataset.a]??""});upd()}));
  el.querySelector(".lk-go").addEventListener("click",()=>{const o=K[W.k].run(W,a);draw(o);
    out.innerHTML=steps(o,o.err?`<div class="lk-msg er">Резултат: ${o.err==="?"?"формулата не може да се изчисли":o.err}</div>`:`<div class="lk-msg ok">Резултат: ${E(o.res)}</div>`)});
  upd()}

const norm=s=>{s=String(s==null?"":s).toUpperCase().replace(/[\s$"„“”]/g,"").replace(",",".");return NUM.test(s)?String(+(+s).toFixed(2)):s};
function exer(el,W){const a=Object.assign({},W.a),bl=W.blank,want=K[W.k].run(W,a);
  const ask=bl==="="?`<div class="lk-f"><label for="${el.id}-res">Какво ще върне формулата?</label><input id="${el.id}-res" class="lk-in res" style="width:100%" autocomplete="off" spellcheck="false"></div>`
                    :`<p class="lk-hint" style="margin:0 0 4px;font-weight:700;text-transform:uppercase;font-size:12.5px;color:#4b5563">Попълнете липсващата част от формулата:</p>`;
  el.innerHTML=`<div class="lk-box ex"><div><div class="lk-hd">${E(W.title||"")}<small class="e">Упражнение</small></div><div class="lk-l"></div></div>
    <div class="lk-p"><p class="q">${W.q}</p>${ask}${fx(W,a,bl==="="?null:bl)}${W.hint?`<p class="lk-hint">Подсказка: ${W.hint}</p>`:""}
    <div class="lk-two"><div><label>Формулата връща</label><output>?</output></div></div>
    <button class="lk-go" type="button">Провери отговора</button><div class="lk-out" aria-live="polite"></div></div></div>`;
  const inp=el.querySelector("input.lk-in"),out=el.querySelector(".lk-out"),res=el.querySelector("output"),lf=el.querySelector(".lk-l");
  const draw=o=>{lf.innerHTML=left(W,o);paint(el,o)};const reset=()=>{draw(null);out.innerHTML="";res.textContent="?";res.className=""};reset();
  const go=()=>{const u=inp.value;if(!u.trim()){inp.focus();out.innerHTML='<div class="lk-msg er">Попълнете полето със знака „?“.</div>';return}
    const b=Object.assign({},a);if(bl!=="=")b[bl]=u;const o=K[W.k].run(W,b),got=o.err||o.res;
    const ok=bl==="="?norm(u)===norm(want.err||want.res):!o.err&&o.res===want.res;
    if(!ok&&o.c)for(const q in o.c)o.c[q]=o.c[q].map(k=>k==="res"?"bad":k);
    const show=ok||bl!=="=";draw(show?o:null);res.textContent=show?got:"?";res.className=show?(o.err?"er":ok?"ok":""):"";
    let msg;if(ok)msg=`<div class="lk-msg ok">✔ Вярно! ${W.okmsg||""}</div>`;
    else if(bl==="=")msg='<div class="lk-msg no">✘ Не е вярно. Опитайте пак или вижте как се изчислява.</div>';
    else msg='<div class="lk-msg no">✘ Не е вярно. '+(o.err?(o.err==="?"?"Формулата не може да се изчисли.":`С този отговор формулата дава грешка ${o.err}.`):`С този отговор формулата връща <b>${E(o.res)}</b> – а не това, което търсим.`)+"</div>";
    out.innerHTML=!ok&&bl==="="?msg+'<button class="btn ghost lk-sh" type="button">Покажи как се изчислява</button>':steps(o,msg);
    const sh=out.querySelector(".lk-sh");if(sh)sh.addEventListener("click",()=>{out.innerHTML=steps(want,msg);draw(want);res.textContent=want.err||want.res;res.className=want.err?"er":"ok"})};
  el.querySelector(".lk-go").addEventListener("click",go);inp.addEventListener("keydown",e=>{if(e.key==="Enter")go()});inp.addEventListener("input",reset)}

const C=window.LKW||{};
for(const id in C){const el=document.getElementById(id);if(!el)continue;const W=C[id];if(W.ctl)sim(el,W);else exer(el,W)}
})();
"""

def js():
    return "window.LKW=" + json.dumps(LKW, ensure_ascii=False) + ";\n" + JS
