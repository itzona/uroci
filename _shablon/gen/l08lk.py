# Интерактивните елементи на урок 8 (обобщаващи таблици): симулатор на PivotTable (четирите зони, Value Field Settings,
# Show Values As, Group по месеци, Slicer, двойно щракване – детайли, Refresh, PivotChart) и „Коя зона/настройка?“.
# Данните (продажбите) са общи – window.PVD, задават се с set_data(); стиловете – l07lk.CSS + CSS8.
# k: pv – a = {r, c, v, fn, sh, f, sel, grp, ch} (Rows, Columns, Values, функция, Show Values As, поле за Slicer, избрани бутони,
#        групиране на датите по месеци, вид диаграма); tools – кои части се виждат (drill, refresh, chart); ex + goal (настройки,
#        чийто резултат трябва да се получи); pick – qs, tools.
import json
from l07lk import CSS as CSS7

LKW = {}
DATA = {}
def W(id, **cfg):
    LKW[id] = cfg
    return f'<div class="lk" id="{id}"></div>'
def set_data(head, rows):
    DATA["h"] = head
    DATA["r"] = rows

CSS8 = r"""
.lk-zn{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:0 0 10px}
.lk-zn>div{border:1px solid #d1d5db;border-radius:9px;background:#f9fafb;padding:6px 8px}
.lk-zn>div>b{display:block;font-size:12.5px;color:#6b7280;margin:0 0 4px;letter-spacing:.02em}
.lk-zn select{width:100%;font:inherit;font-size:15px;padding:6px 8px;border:1px solid #d1d5db;border-radius:7px;background:#fff;border-left:4px solid var(--k,#d1d5db)}
.lk-zn .zr{--k:#2563eb}.lk-zn .zc{--k:#7c3aed}.lk-zn .zv{--k:#059669}.lk-zn .zf{--k:#ea580c}
.lk-pv{border-collapse:collapse;font-size:14px;background:#fff;min-width:100%}
.lk-pv th,.lk-pv td{border:1px solid #e5e7eb;padding:5px 9px;white-space:nowrap}
.lk-pv thead th{background:#dbeafe;color:#1e3a8a;text-align:left}
.lk-pv tbody th{background:#f8fafc;text-align:left;font-weight:600}
.lk-pv td{text-align:right;cursor:pointer}.lk-pv td:hover{background:#ecfdf5}
.lk-pv tr.gt th,.lk-pv tr.gt td,.lk-pv td.gt,.lk-pv th.gt{font-weight:800;background:#e0f2fe}
.lk-pv td.on{box-shadow:inset 0 0 0 2px #059669;background:#d1fae5}
.lk-pv.stale td{color:#9ca3af}
.lk-pv.goal td{cursor:default}
.lk-slc{border:1px solid #d1d5db;border-radius:10px;background:#fff;padding:6px 8px;margin:0 0 10px}
.lk-slc b{display:block;font-size:13px;margin:0 0 5px}
.lk-slc button{font:inherit;font-size:13.5px;border:1px solid #d1d5db;border-radius:6px;background:#f9fafb;padding:4px 10px;margin:0 4px 4px 0;cursor:pointer}
.lk-slc button.on{background:#1d6f42;border-color:#1d6f42;color:#fff}
.lk-src{font-size:13px}.lk-src td.chg{background:#fde68a;font-weight:800}.lk-src td.dd{background:#d1fae5}
.lk-ch2{margin:8px 0 0;border:1px solid #e5e7eb;border-radius:10px;background:#fff;padding:8px}
.lk-ch2 svg{width:100%;height:auto;display:block}
.lk-ch2 .lg{display:flex;flex-wrap:wrap;gap:4px 12px;font-size:12.5px;color:#374151;margin-top:4px}.lk-ch2 .lg i{display:inline-block;width:11px;height:11px;border-radius:2px;margin-right:4px;vertical-align:-1px}
.lk .lk-pv td,.lk .lk-pv tbody th{color:#1f2937!important}.lk .lk-pv thead th{color:#1e3a8a!important}.lk .lk-pv.stale td{color:#9ca3af!important}
.lk-pvw{overflow-x:auto;max-height:520px;overflow-y:auto;border-radius:8px}
"""
CSS = CSS7 + CSS8

JS = r"""
/* Урок 8: обобщаващи таблици */
(function(){
const E=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/"/g,"&quot;"),COL=c=>String.fromCharCode(65+c);
const steps=L=>`<ol class="lk-st">${L.map(s=>`<li>${s}</li>`).join("")}</ol>`;
const P=window.PVD,H=P.h,NUMF=["Брой","Цена","Сума"];
const MN=["","Януари","Февруари","Март","Април","Май","Юни","Юли","Август","Септември","Октомври","Ноември","Декември"];
const FN={sum:"Sum",count:"Count",average:"Average",max:"Max",min:"Min"};
const SH={no:"No Calculation",pct:"% of Grand Total",pcol:"% of Column Total",prow:"% of Row Total"};
const dshow=d=>d.slice(8,10)+"."+d.slice(5,7)+"."+d.slice(0,4);
const grp3=x=>String(Math.round(x)).replace(/\B(?=(\d{3})+(?!\d))/g," ");
const fmt=(x,fn,sh)=>x==null?"":sh&&sh!=="no"?(x*100).toFixed(1)+"%":fn==="average"?x.toFixed(2).replace(".",","):grp3(x);
const agg=(L,fn)=>!L.length?null:fn==="count"?L.length:fn==="sum"?L.reduce((s,x)=>s+x,0):fn==="average"?L.reduce((s,x)=>s+x,0)/L.length:fn==="max"?Math.max(...L):Math.min(...L);
const key=(row,f,a)=>{if(!f)return"";const i=H.indexOf(f),v=row[i];return f==="Дата"&&a.grp?MN[+v.slice(5,7)]:v};
const ord=(f,a)=>(x,y)=>f==="Дата"?(a.grp?MN.indexOf(x)-MN.indexOf(y):x<y?-1:x>y?1:0):NUMF.includes(f)?+x-+y:String(x).localeCompare(String(y),"bg");
const lab=(f,a)=>f==="Дата"&&!a.grp?dshow:x=>x;
/* изчисляване: матрица */
function calc(D,a){const R=D.filter(r=>!a.f||!a.sel||!a.sel.length||a.sel.includes(String(r[H.indexOf(a.f)])));
  const vi=H.indexOf(a.v),rk=[...new Set(R.map(r=>key(r,a.r,a)))].sort(ord(a.r,a)),ck=[...new Set(R.map(r=>key(r,a.c,a)))].sort(ord(a.c,a));
  const val=r=>a.fn==="count"?1:+r[vi];
  const cell=(x,y)=>agg(R.filter(r=>(x==null||key(r,a.r,a)===x)&&(y==null||key(r,a.c,a)===y)).map(val),a.fn);
  const M=rk.map(x=>ck.map(y=>cell(x,y))),RT=rk.map(x=>cell(x,null)),CT=ck.map(y=>cell(null,y)),G=cell(null,null);
  const sh=(v,x,y)=>v==null?null:a.sh==="pct"?v/G:a.sh==="pcol"?v/CT[y]:a.sh==="prow"?v/RT[x]:v;
  return{R,rk,ck,M:M.map((r,i)=>r.map((v,j)=>sh(v,i,j))),RT:RT.map((v,i)=>a.sh==="pcol"?v/G:a.sh==="prow"?1:sh(v,i,null)),CT:CT.map((v,j)=>a.sh==="prow"?v/G:a.sh==="pcol"?1:sh(v,null,j)),G:a.sh&&a.sh!=="no"?1:G,raw:{M,RT,CT,G}}}
function table(a,o,cls){if(!a.v)return'<p class="lk-hint">Сложете поле в <b>Values</b> – иначе няма какво да се пресмята.</p>';
  const L1=lab(a.r,a),L2=lab(a.c,a),nm=`${FN[a.fn]} of ${a.v}`+(a.sh&&a.sh!=="no"?` (${SH[a.sh]})`:""),MAX=a.r==="Дата"&&!a.grp?14:99;
  let h=`<div class="lk-pvw"><table class="lk-pv ${cls||""}"><thead>`;
  if(a.c)h+=`<tr><th>${E(nm)}</th><th colspan="${o.ck.length+1}">Column Labels ▾ <small>(${E(a.c)})</small></th></tr><tr><th>Row Labels ▾${a.r?` <small>(${E(a.r)})</small>`:""}</th>${o.ck.map(y=>`<th>${E(L2(y))}</th>`).join("")}<th class="gt">Grand Total</th></tr>`;
  else h+=`<tr><th>Row Labels ▾${a.r?` <small>(${E(a.r)})</small>`:""}</th><th>${E(nm)}</th></tr>`;
  h+="</thead><tbody>";
  if(a.r)o.rk.slice(0,MAX).forEach((x,i)=>{h+=`<tr><th>${E(L1(x))}</th>`+(a.c?o.M[i].map((v,j)=>`<td data-x="${i}" data-y="${j}">${fmt(v,a.fn,a.sh)}</td>`).join(""):"")+`<td class="${a.c?"gt":""}" data-x="${i}">${fmt(o.RT[i],a.fn,a.sh)}</td></tr>`});
  if(a.r&&o.rk.length>MAX)h+=`<tr><th colspan="${(a.c?o.ck.length+1:1)+1}" style="color:#b45309">… още ${o.rk.length-MAX} реда – по един за всеки ден. Групирайте датите по месеци.</th></tr>`;
  h+=`<tr class="gt"><th>Grand Total</th>`+(a.c?o.CT.map((v,j)=>`<td data-y="${j}">${fmt(v,a.fn,a.sh)}</td>`).join(""):"")+`<td data-g="1">${fmt(o.G,a.fn,a.sh)}</td></tr></tbody></table></div>`;
  return h}
/* диаграма */
const PAL=["#2563eb","#059669","#ea580c","#7c3aed","#db2777","#0891b2","#ca8a04"];
function chart(a,o,t){if(!a.v||!a.r)return"";const L1=lab(a.r,a),L2=lab(a.c,a);const ser=a.c?o.ck.map((y,j)=>({n:L2(y),v:o.M.map(r=>r[j]||0)})):[{n:`${FN[a.fn]} of ${a.v}`,v:o.RT}];
  const cats=o.rk.slice(0,14).map(L1),W=560,Hh=230,pl=58,pb=40,pt=12,w=W-pl-10,h=Hh-pb-pt;let s="";
  if(t==="pie"){const v=o.RT.slice(0,14),tot=v.reduce((x,y)=>x+(y||0),0)||1;let an=-Math.PI/2;const cx=150,cy=115,r=95;
    v.forEach((x,i)=>{const b=an+2*Math.PI*(x||0)/tot,lg=b-an>Math.PI?1:0;s+=`<path d="M${cx},${cy} L${cx+r*Math.cos(an)},${cy+r*Math.sin(an)} A${r},${r} 0 ${lg} 1 ${cx+r*Math.cos(b)},${cy+r*Math.sin(b)} Z" fill="${PAL[i%7]}" stroke="#fff"/>`;an=b});
    return `<div class="lk-ch2"><svg viewBox="0 0 ${W} ${Hh}" role="img" aria-label="Кръгова диаграма">${s}${cats.map((c,i)=>`<rect x="290" y="${16+i*20}" width="12" height="12" fill="${PAL[i%7]}"/><text x="308" y="${26+i*20}" font-size="13">${E(c)} – ${((v[i]||0)/tot*100).toFixed(1)}%</text>`).join("")}</svg>${a.c?'<p class="lk-hint">Кръговата диаграма показва само Grand Total за редовете – колоните не се виждат.</p>':""}</div>`}
  const mx=Math.max(1,...ser.flatMap(x=>x.v.slice(0,14)))*1.08,y=v=>pt+h-h*v/mx,bw=w/cats.length;
  for(let k=0;k<=4;k++){const v=mx*k/4;s+=`<line x1="${pl}" x2="${W-10}" y1="${y(v)}" y2="${y(v)}" stroke="#e5e7eb"/><text x="${pl-6}" y="${y(v)+4}" font-size="11" text-anchor="end" fill="#6b7280">${a.sh&&a.sh!=="no"?(v*100).toFixed(0)+"%":grp3(v)}</text>`}
  cats.forEach((c,i)=>s+=`<text x="${pl+bw*i+bw/2}" y="${Hh-pb+16}" font-size="11.5" text-anchor="middle" fill="#374151">${E(String(c).slice(0,10))}</text>`);
  if(t==="line")ser.forEach((q,j)=>{s+=`<polyline fill="none" stroke="${PAL[j%7]}" stroke-width="2.5" points="${q.v.slice(0,14).map((v,i)=>`${pl+bw*i+bw/2},${y(v||0)}`).join(" ")}"/>`+q.v.slice(0,14).map((v,i)=>`<circle cx="${pl+bw*i+bw/2}" cy="${y(v||0)}" r="3.5" fill="${PAL[j%7]}"/>`).join("")});
  else{const g=bw*0.75/ser.length;ser.forEach((q,j)=>q.v.slice(0,14).forEach((v,i)=>{s+=`<rect x="${pl+bw*i+bw*0.125+g*j}" y="${y(v||0)}" width="${g-1}" height="${pt+h-y(v||0)}" fill="${PAL[j%7]}" rx="2"/>`}))}
  return `<div class="lk-ch2"><svg viewBox="0 0 ${W} ${Hh}" role="img" aria-label="Обобщаваща диаграма">${s}</svg><div class="lg">${ser.map((q,j)=>`<span><i style="background:${PAL[j%7]}"></i>${E(q.n)}</span>`).join("")}</div></div>`}
const src=(D,rows,mark)=>{const L=rows.slice(0,8);return '<div class="lk-tw"><table class="lk-t lk-src"><tr><th></th>'+H.map((_,c)=>`<th>${COL(c)}</th>`).join("")+"</tr><tr><th>1</th>"+H.map(h=>`<td class="h">${E(h)}</td>`).join("")+"</tr>"+
  L.map(i=>`<tr><th>${i+2}</th>`+D[i].map((v,c)=>`<td class="${mark&&mark(i,c)||""}${NUMF.includes(H[c])?" n":""}">${E(H[c]==="Дата"?dshow(v):v)}</td>`).join("")+"</tr>").join("")+
  `</table></div><p class="lk-hint" style="margin:4px 0 0">${rows.length>8?`… и още ${rows.length-8} реда`:""}</p>`};

function pv(el,W){const id=el.id,a=Object.assign({r:"",c:"",v:"",fn:"sum",sh:"no",f:"",sel:[],grp:false,ch:""},W.a);a.sel=a.sel.slice();
  let D=P.r.map(r=>r.slice()),snap=D,stale=false,chg=null,on=null;const T=W.tools||[];
  const opt=(k,cls,L)=>`<select id="${id}-${k}" data-a="${k}" class="${cls}" aria-label="${k}">${L.map(([v,t])=>`<option value="${E(v)}"${String(v)===String(a[k])?" selected":""}>${E(t)}</option>`).join("")}</select>`;
  const F=[["","—"]].concat(H.map(h=>[h,h]));
  const right=`<div class="lk-dlgt">PivotTable Fields – четирите зони</div><div class="lk-dlgb"><div class="lk-zn">
      <div><b>▼ FILTERS (Slicer)</b>${opt("f","zf",F.filter(x=>!NUMF.includes(x[0])))}</div><div><b>▥ COLUMNS</b>${opt("c","zc",F.filter(x=>!NUMF.includes(x[0])))}</div>
      <div><b>≡ ROWS</b>${opt("r","zr",F.filter(x=>!NUMF.includes(x[0])))}</div><div><b>Σ VALUES</b>${opt("v","zv",F.filter(x=>x[0]===""||NUMF.includes(x[0])))}</div></div>
      <div class="lk-grid2"><div class="lk-f"><label for="${id}-fn">Summarize Values By</label>${opt("fn","",Object.entries(FN).map(([k,v])=>[k,v+" ("+{sum:"сума",count:"брой",average:"средно",max:"най-голямо",min:"най-малко"}[k]+")"]))}</div>
      <div class="lk-f"><label for="${id}-sh">Show Values As</label>${opt("sh","",Object.entries(SH).map(([k,v])=>[k,v]))}</div></div>
      <label class="lk-ck" style="font-size:14.5px"><input type="checkbox" data-a="grp"${a.grp?" checked":""}> Group (групирай) датите по Months (месеци)</label>
      ${T.includes("chart")?`<div class="lk-f"><label for="${id}-ch">PivotChart (диаграма)</label>${opt("ch","",[["","без диаграма"],["col","Clustered Column (стълбове)"],["line","Line (линия)"],["pie","Pie (кръгова)"]])}</div>`:""}</div>
      ${T.includes("refresh")?'<div class="lk-row" style="margin:0 0 8px"><button class="lk-go gh" type="button" data-b="chg">Промени изходните данни</button><button class="lk-go" type="button" data-b="ref">Refresh (Alt+F5)</button></div>':""}
      ${W.ex?'<button class="lk-go" type="button" data-b="chk">Провери отговора</button>':""}`;
  el.innerHTML=`<div class="lk-box${W.ex?" ex":""}"><div><div class="lk-hd">${E(W.title||"Обобщаваща таблица")}<small${W.ex?' class="e"':""}>${W.ex?"Упражнение":"Опитай"}</small></div>${W.q?`<p class="q" style="font-weight:700;color:#1e3a8a;margin:0 0 10px">${W.q}</p>`:""}<div class="lk-l"></div></div><div class="lk-p">${W.h?`<h4>${E(W.h)}</h4>`:""}${right}<div class="lk-out" aria-live="polite"></div></div></div>`;
  const lf=el.querySelector(".lk-l"),out=el.querySelector(".lk-out");
  const draw=()=>{const o=calc(snap,a);let h="";
    if(a.f){const vals=[...new Set(D.map(r=>String(r[H.indexOf(a.f)])))].sort(ord(a.f,a));h+=`<div class="lk-slc"><b>Slicer: ${E(a.f)}</b>${vals.map(v=>`<button type="button" class="${a.sel.includes(v)?"on":""}" data-s="${E(v)}">${E(a.f==="Дата"?dshow(v):v)}</button>`).join("")}${vals.length>12?'<p class="lk-hint" style="margin:4px 0 0">Дата като Slicer дава бутон за всеки ден – за период има Timeline.</p>':""}</div>`}
    if(W.ex&&W.goal){const g=Object.assign({r:"",c:"",v:"",fn:"sum",sh:"no",f:"",sel:[],grp:false},W.goal);h+=`<div class="lk-sub">Трябва да се получи</div>`+table(g,calc(P.r,g),"goal")}
    h+=`<div class="lk-sub">${W.ex?"Вашата обобщаваща таблица":"Обобщаващата таблица"}${stale?' <b style="color:#b45309">– показва старите числа (данните са променени)</b>':""}</div>`+table(a,o,stale?"stale":"");
    if(a.ch&&T.includes("chart"))h+=chart(a,o,a.ch);
    if(!W.ex)h+=`<div class="lk-sub">Изходните данни – лист „Данни“ (${D.length} реда)</div>`+src(D,on?on.rows:D.map((_,i)=>i),(i,c)=>chg&&chg[0]===i&&chg[1]===c?"chg":on&&H[c]===a.v?"dd":"");
    lf.innerHTML=h;
    lf.querySelectorAll(".lk-slc button").forEach(b=>b.addEventListener("click",()=>{const v=b.dataset.s,i=a.sel.indexOf(v);if(i<0)a.sel.push(v);else a.sel.splice(i,1);on=null;draw();out.innerHTML=a.sel.length?`<div class="lk-msg ok">Филтър: ${E(a.sel.join(", "))} – таблицата${a.ch?" и диаграмата":""} показват само тези редове.</div>`:""}));
    if(T.includes("drill"))lf.querySelectorAll(".lk-pv:not(.goal) td").forEach(td=>td.addEventListener("click",()=>{const x=td.dataset.x,y=td.dataset.y,R=o.R.map(r=>D.indexOf(r)).filter(i=>{const r=snap[i];return(x==null||key(r,a.r,a)===o.rk[+x])&&(y==null||key(r,a.c,a)===o.ck[+y])});
      on={rows:R};draw();const s=R.reduce((t,i)=>t+(+snap[i][H.indexOf(a.v)]||0),0);
      out.innerHTML=`<div class="lk-msg ok">Двойно щракване → нов лист с <b>${R.length}</b> реда, от които е получено числото${a.fn==="sum"?` (сумата им е ${fmt(s,"sum")})`:""}. Долу са първите от тях – оцветена е колоната ${E(a.v)}.</div>`}))};
  el.querySelectorAll("select[data-a]").forEach(x=>x.addEventListener("change",()=>{const k=x.dataset.a;a[k]=x.value;if(k==="f")a.sel=[];if(k==="v"&&a.v&&a.fn==="count"&&a.v!=="")0;on=null;draw();
    const M=[];if((k==="r"||k==="c")&&a.r&&a.r===a.c)M.push("Едно и също поле не може да е и в Rows, и в Columns.");
    if(k==="r"&&a.r==="Дата"&&!a.grp)M.push("Датите са много – по един ред за всеки ден. Отметнете Group по месеци.");
    out.innerHTML=M.length?`<div class="lk-msg er">${M.join(" ")}</div>`:""}));
  el.querySelectorAll('input[data-a="grp"]').forEach(x=>x.addEventListener("change",()=>{a.grp=x.checked;on=null;draw();out.innerHTML=""}));
  const cb=el.querySelector('[data-b="chg"]'),rb=el.querySelector('[data-b="ref"]');
  if(cb)cb.addEventListener("click",()=>{const i=D.length-1-Math.floor(Math.random()*20),si=H.indexOf("Сума");D=D.map(r=>r.slice());D[i][si]=+D[i][si]+5000;D[i][H.indexOf("Брой")]=+D[i][H.indexOf("Брой")];chg=[i,si];stale=true;on={rows:[i]};draw();
    out.innerHTML=`<div class="lk-msg er">Сумата на ред ${i+2} е увеличена с 5 000 (жълто). Обобщаващата таблица <b>не</b> се променя сама – натиснете Refresh.</div>`});
  if(rb)rb.addEventListener("click",()=>{snap=D;const was=stale;stale=false;on=null;draw();out.innerHTML=was?'<div class="lk-msg ok">Refresh: Excel пресметна таблицата отново от данните – новите числа са вътре.</div>':'<div class="lk-msg ok">Refresh: няма промени в данните.</div>'});
  const ck=el.querySelector('[data-b="chk"]');
  if(ck)ck.addEventListener("click",()=>{const g=Object.assign({r:"",c:"",v:"",fn:"sum",sh:"no",f:"",sel:[],grp:false},W.goal),A=calc(P.r,a),B=calc(P.r,g),J=JSON.stringify;
    const same=a.v&&J(A.rk)===J(B.rk)&&J(A.ck)===J(B.ck)&&J(A.M)===J(B.M)&&J(A.RT)===J(B.RT)&&A.G===B.G&&a.fn===g.fn&&(a.sh||"no")===(g.sh||"no")&&a.v===g.v;
    const Q=[];if(a.r!==g.r)Q.push(`В Rows трябва да е полето, чиито стойности са редовете на таблицата${a.r?` – сега е „${E(a.r)}“`:""}.`);
    if(a.c!==g.c)Q.push(g.c?"В Columns трябва да има поле – вижте заглавията на колоните.":"Таблицата няма колони по поле – Columns трябва да е празна.");
    if(a.v!==g.v)Q.push("Във Values трябва да е полето, което се пресмята.");if(a.fn!==g.fn)Q.push("Функцията (Summarize Values By) е друга – сума, брой или средно?");
    if((a.sh||"no")!==(g.sh||"no"))Q.push("Числата трябва да са показани по друг начин (Show Values As).");if(!!a.grp!==!!g.grp)Q.push("Вижте дали датите трябва да са групирани по месеци.");
    if(J(a.sel.slice().sort())!==J((g.sel||[]).slice().sort())||(g.f&&a.f!==g.f))Q.push("Филтърът (Slicer) не е същият.");
    out.innerHTML=same?`<div class="lk-msg ok">✔ Вярно! ${W.okmsg||""}</div>`:`<div class="lk-msg no">✘ Още не е вярно.</div>`+steps(Q.length?Q:["Числата се различават – сравнете с таблицата горе."])});
  draw()}

function pick(el,W){const T=W.tools;
  el.innerHTML=`<div class="lk-box ex one"><div><div class="lk-hd">${E(W.title||"Коя зона?")}<small class="e">Упражнение</small></div><p class="q" style="font-weight:700;color:#1e3a8a">${W.q||""}</p><div class="lk-pk">`+
    W.qs.map(([q],i)=>`<div data-i="${i}"><p>${i+1}. ${q}</p><div class="lk-row">${T.map((t,j)=>`<button type="button" data-j="${j}">${E(t)}</button>`).join("")}</div><div class="o"></div></div>`).join("")+"</div></div></div>";
  el.querySelectorAll(".lk-pk>div").forEach(d=>{const [,k,why]=W.qs[+d.dataset.i];d.querySelectorAll("button").forEach(b=>b.addEventListener("click",()=>{const j=+b.dataset.j;
    d.querySelectorAll("button").forEach(x=>x.className="");b.className=j===k?"ok":"no";
    d.querySelector(".o").innerHTML=j===k?`<div class="lk-msg ok">✔ Вярно! ${why}</div>`:`<div class="lk-msg no">✘ Не е вярно. Опитайте пак.</div>`}))})}

const K={pv,pick},C=window.LKW||{};
for(const id in C){const el=document.getElementById(id);if(el&&K[C[id].k])K[C[id].k](el,C[id])}
})();
"""

def js():
    return "window.PVD=" + json.dumps(DATA, ensure_ascii=False) + ";\nwindow.LKW=" + json.dumps(LKW, ensure_ascii=False) + ";\n" + JS
