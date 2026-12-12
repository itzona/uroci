# Щракване върху част от формула (.fx) → в таблицата до нея (table.sh) се оцветява кои клетки означава тази част,
# а под формулата се пише обяснение. Ползва се в уроци 6 и 13 (L["js"] += JS, L["css"] += CSS).
# Таблицата е най-близката преди формулата в същата карта/пример, иначе в раздела или по-горе; формула, чиито
# препратки не са в таблицата (напр. A:C или друг лист), остава обикновен текст.

CSS = r"""
.fx code .fa{cursor:pointer;border-radius:4px;padding:0 1px;border-bottom:2px dotted currentColor;transition:background .2s}
.fx code .fa:hover{background:#fef3c7}
.fx code .fa.on{background:#fde68a;border-bottom-style:solid}
.fx .fxn{display:block;margin-top:6px;padding:7px 10px;background:#fff;border:1px solid #e5e7eb;border-radius:8px;font:14px/1.5 Inter,"Nunito Sans",sans-serif;color:#374151}
.fx .fxn b.c{padding:0 5px;border-radius:4px}
.fx .fxn[hidden]{display:none}
.fx-tip{font-size:13px;color:#6b7280;margin:2px 0 0}
table.sh td{transition:background .2s,box-shadow .2s}
table.sh td.hl-r{background:#dbeafe}
table.sh td.hl-v{background:#fcd34d;font-weight:800}
table.sh td.hl-i{background:#d1fae5}
table.sh td.hl-res{background:#34d399;font-weight:800;box-shadow:inset 0 0 0 2px #059669}
table.sh td.hl-no{background:#fee2e2;color:#991b1b}
"""

JS = r"""
/* Щракване върху част от формулата: оцветява в таблицата какво означава тази част */
(function(){
const NUM=/^-?\d+([.,]\d+)?$/,E=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;");
const C2N=s=>[...s].reduce((n,ch)=>n*26+ch.charCodeAt(0)-64,0),N2C=n=>{let s="";while(n>0){const m=(n-1)%26;s=String.fromCharCode(65+m)+s;n=(n-m-1)/26}return s};
const REF=/(?:'[^']*'!|[A-Za-zА-Яа-я_0-9.]+!)?\$?([A-Z]{1,2})\$?(\d+)(?::\$?([A-Z]{1,2})\$?(\d+))?/g;
/* ---------- разбор на формулата ---------- */
function parse(s){let i=0;
  function args(){const out=[];let cur=[],buf="",p=0;const fl=()=>{if(buf){cur.push(buf);buf=""}};
    while(i<s.length){const c=s[i];
      if(c==='"'){let j=s.indexOf('"',i+1);if(j<0)j=s.length-1;buf+=s.slice(i,j+1);i=j+1;continue}
      if(c==="'"){let j=s.indexOf("'",i+1);if(j<0)j=s.length-1;buf+=s.slice(i,j+1);i=j+1;continue}
      const m=/[A-Za-z]/.test(c)&&!/[A-Za-z0-9.$!:]/.test(s[i-1]||"")?s.slice(i).match(/^([A-Za-z][A-Za-z0-9.]*)\(/):null;
      if(m){fl();i+=m[0].length;cur.push({fn:m[1].toUpperCase(),a:args()});continue}
      if(c==="("){p++;buf+=c;i++;continue}
      if(c===")"){if(p>0){p--;buf+=c;i++;continue}fl();out.push(cur);i++;return out}
      if(c===";"&&p===0){fl();out.push(cur);cur=[];i++;continue}
      buf+=c;i++}
    fl();out.push(cur);return out}
  return args()[0]||[]}
const txt=a=>a.map(x=>typeof x==="string"?x:x.fn+"("+x.a.map(txt).join(";")+")").join("");
const KNOWN=/^(VLOOKUP|HLOOKUP|LOOKUP|XLOOKUP|MATCH|INDEX|SUMIFS|COUNTIFS|AVERAGEIFS|MAXIFS|MINIFS|SUMIF|COUNTIF|SORT|FILTER|UNIQUE|SUMPRODUCT|AVERAGE|MEDIAN|MODE\.SNGL|MIN|MAX|COUNT|STDEV\.S|STDEV\.P|VAR\.S|RANK\.EQ|LARGE|SMALL|QUARTILE\.INC|PERCENTILE\.INC|TRIMMEAN|FREQUENCY|CORREL|FORECAST\.LINEAR|SLOPE)$/;
function html(nodes){return nodes.map(x=>typeof x==="string"?E(x):call(x)).join("")}
function call(x){const A=x.a.map(a=>txt(a).trim());
  return `<span class="fc" data-f="${x.fn}" data-a="${E(JSON.stringify(A)).replace(/"/g,"&quot;")}">${x.fn}(`+x.a.map((a,k)=>{
    if(a.every(y=>typeof y==="string")){const t=txt(a),l=t.match(/^\s*/)[0],r=t.match(/\s*$/)[0],m=t.trim();
      if(!KNOWN.test(x.fn)&&!/[A-Z]{1,2}\$?\d/.test(m.replace(/"[^"]*"/g,"")))return E(t);
      return E(l)+(m?`<span class="fa" data-i="${k}" title="Щракнете – вижте в таблицата">${E(m)}</span>`:"")+E(r)}
    return html(a)}).join(";")+")</span>"}

/* ---------- таблицата ---------- */
function sheetMap(tb){const rows=[...tb.rows],let_=[...rows[0].cells].slice(1).map(c=>c.textContent.trim());
  const M={},R=[];rows.slice(1).forEach(tr=>{const cs=[...tr.cells],rn=+cs[0].textContent.trim();R.push(rn);cs.slice(1).forEach((td,j)=>{if(let_[j])M[let_[j]+rn]=td})});
  return{tb,M,cols:let_.map(C2N),rows:R}}
function cellsOf(S,t){const L=[];String(t).replace(/"[^"]*"/g,"").replace(REF,(m,a,b,c,d)=>{if(/!/.test(m))return m;const c1=C2N(a),r1=+b,c2=c?C2N(c):c1,r2=d?+d:r1;
  for(let r=Math.min(r1,r2);r<=Math.max(r1,r2);r++)for(let k=Math.min(c1,c2);k<=Math.max(c1,c2);k++){const td=S.M[N2C(k)+r];if(td)L.push({td,r,c:k})}return m});return L}
function area(t){REF.lastIndex=0;const m=REF.exec(String(t).replace(/"[^"]*"/g,""));REF.lastIndex=0;if(!m||/!/.test(m[0]))return null;
  const c1=C2N(m[1]),r1=+m[2],c2=m[3]?C2N(m[3]):c1,r2=m[4]?+m[4]:r1;return{c1:Math.min(c1,c2),c2:Math.max(c1,c2),r1:Math.min(r1,r2),r2:Math.max(r1,r2),s:m[0].replace(/\$/g,"")}}
const val=(S,t)=>{t=String(t).trim();if(/^".*"$/.test(t))return t.slice(1,-1);const a=/^\$?[A-Z]{1,2}\$?\d+$/.test(t)?area(t):null;
  if(a){const td=S.M[N2C(a.c1)+a.r1];return td?td.textContent.trim():null}return t};
const eq=(x,v)=>NUM.test(x)&&NUM.test(v)?+x.replace(",",".")===+v.replace(",","."):x.localeCompare(v,"bg",{sensitivity:"base"})===0;
const cell=(S,c,r)=>S.M[N2C(c)+r];
const ord=(n,f)=>n+"-"+(n===1?(f?"ва":"ви"):n===2?(f?"ра":"ри"):n===7||n===8?(f?"ма":"ми"):(f?"та":"ти"));
function crit(c){let s=String(c).trim();if(/^".*"$/.test(s))s=s.slice(1,-1);const m=s.match(/^(>=|<=|<>|>|<|=)?(.*)$/),op=m[1]||"=",v=m[2].replace(/^"|"$/g,"");
  return x=>{if(NUM.test(v)){if(!NUM.test(x))return op==="<>";const a=+x,b=+v;return op==="="?a===b:op==="<>"?a!==b:op===">"?a>b:op==="<"?a<b:op===">="?a>=b:a<=b}
    const e=x.localeCompare(v,"bg",{sensitivity:"base"})===0;return op==="<>"?!e:e}}
/* търсене в първата колона/ред: точно или последното <= (приблизително) */
function seek(S,ar,v,byRow,approx){if(!ar||v==null)return null;const L=[];
  if(byRow)for(let c=ar.c1;c<=ar.c2;c++)L.push([cell(S,c,ar.r1),c]);else for(let r=ar.r1;r<=ar.r2;r++)L.push([cell(S,ar.c1,r),r]);
  let hit=null;L.forEach(([td,k])=>{if(!td)return;const x=td.textContent.trim();
    if(approx){if(NUM.test(x)&&NUM.test(v)&&+x<=+v)hit=[td,k]}else if(!hit&&eq(x,v))hit=[td,k]});return hit}
const NAMES={VLOOKUP:["търсена стойност","табличен масив – къде търсим","номер на колона – откъде връщаме","начин на търсене"],
  HLOOKUP:["търсена стойност","табличен масив – къде търсим","номер на ред – откъде връщаме","начин на търсене"],
  LOOKUP:["търсена стойност","вектор за търсене","вектор на резултатите"],XLOOKUP:["търсена стойност","къде търсим","откъде връщаме","ако няма"],
  MATCH:["търсена стойност","къде търсим","вид на съвпадението"],INDEX:["област","номер на ред","номер на колона"]};
const STW={AVERAGE:"средното",MEDIAN:"медианата",MIN:"най-малкото",MAX:"най-голямото",COUNT:"броят на числата",STDEV:"",TRIMMEAN:"средното без крайните стойности","STDEV.S":"стандартното отклонение (извадка)","STDEV.P":"стандартното отклонение (цялата съвкупност)","VAR.S":"дисперсията","MODE.SNGL":"модата – най-честото число",LARGE:"k-тото по големина",SMALL:"k-тото най-малко","QUARTILE.INC":"квартилът","PERCENTILE.INC":"перцентилът","RANK.EQ":"мястото",FREQUENCY:"честотата",CORREL:"корелацията","FORECAST.LINEAR":"прогнозата",SLOPE:"наклонът"};
function explain(S,fn,A,k){const on=[],no=(cl,L)=>L.forEach(x=>on.push([x.td,cl]));const t=A[k];let n="";
  const nm=(NAMES[fn]||[])[k],lab=nm?`<b>${E(t)}</b> – ${nm}`:`<b>${E(t)}</b>`;
  if(fn==="VLOOKUP"||fn==="HLOOKUP"){const H=fn==="HLOOKUP",ar=area(A[1]),v=val(S,A[0]),approx=A[3]==null||/^(TRUE|1)$/i.test(A[3]);
    const hit=seek(S,ar,v,H,approx),idx=+A[2];
    const line=(L,cl)=>{if(!ar)return;if(H)for(let c=ar.c1;c<=ar.c2;c++){const td=cell(S,c,L);td&&on.push([td,cl])}else for(let r=ar.r1;r<=ar.r2;r++){const td=cell(S,L,r);td&&on.push([td,cl])}};
    if(k===0){if(ar)line(H?ar.r1:ar.c1,"hl-r");if(hit)on.push([hit[0],"hl-v"]);no("hl-v",cellsOf(S,t));
      n=`${lab}. Търси се в ${H?"първия ред":"първата колона"} на ${E(A[1])}`+(v!=null&&!/^"/.test(t)&&t!==v?` (в ${E(t)} е „${E(v)}“)`:"")+(hit?` – ${approx&&!eq(hit[0].textContent.trim(),v)?"най-близката по-малка стойност е":"намерена"} ${H?"в колона "+N2C(hit[1]):"на ред "+hit[1]}.`:v==null?".":" – няма я в таблицата.")}
    else if(k===1){no("hl-r",cellsOf(S,t));if(ar)line(H?ar.r1:ar.c1,"hl-v");n=`${lab}. В ${H?"първия му ред (ред "+(ar&&ar.r1)+")":"първата му колона ("+(ar&&N2C(ar.c1))+")"} се търси, от другите се връща.`}
    else if(k===2&&ar&&idx>=1){const L=H?ar.r1+idx-1:ar.c1+idx-1;line(L,"hl-i");let res="";
      if(hit){const td=H?cell(S,hit[1],L):cell(S,L,hit[1]);if(td){on.push([td,"hl-res"]);res=` На реда на намерената стойност това е <b>${E(td.textContent.trim())}</b>.`}}
      const hd=H?cell(S,ar.c1,L):cell(S,L,ar.r1-1)||cell(S,L,ar.r1);
      n=`${lab}: ${ord(idx,!H)} ${H?"ред":"колона"} на ${E(A[1])}, броено от началото на областта → ${H?"ред "+L:"колона "+N2C(L)}`+(hd&&!H?` („${E(hd.textContent.trim())}“)`:"")+"."+res}
    else if(k===3){if(hit)on.push([hit[0],"hl-v"]);n=/^(FALSE|0)$/i.test(t)?`<b>${E(t)}</b> – точно съвпадение: ако стойността я няма, резултатът е #N/A.`:`<b>${E(t)}</b> – приблизително: взима най-близката по-малка стойност; ${H?"първият ред":"първата колона"} трябва да е сортиран(а) възходящо.`}}
  else if(fn==="LOOKUP"||fn==="XLOOKUP"||fn==="MATCH"){const ar=area(A[1]),v=val(S,A[0]),byRow=ar&&ar.r1===ar.r2&&ar.c1!==ar.c2;
    const hit=seek(S,ar,v,byRow,fn==="LOOKUP"||(fn==="MATCH"&&A[2]!=null&&A[2]!=="0"));
    if(k===0){no("hl-r",cellsOf(S,A[1]));if(hit)on.push([hit[0],"hl-v"]);no("hl-v",cellsOf(S,t));n=`${lab}`+(hit?` – намерена ${byRow?"в колона "+N2C(hit[1]):"на ред "+hit[1]}.`:".")}
    else if(k===1){no("hl-r",cellsOf(S,t));if(hit)on.push([hit[0],"hl-v"]);n=lab+".";
      if(fn==="MATCH"&&hit&&ar)n+=` Стойността е на <b>${(byRow?hit[1]-ar.c1:hit[1]-ar.r1)+1}</b>-о място в областта – това връща MATCH.`}
    else if(k===2&&fn!=="MATCH"){const b=area(t);no("hl-i",cellsOf(S,t));if(hit&&ar&&b){const pos=byRow?hit[1]-ar.c1:hit[1]-ar.r1,bR=b.r1===b.r2&&b.c1!==b.c2,td=bR?cell(S,b.c1+pos,b.r1):cell(S,b.c1,b.r1+pos);
        if(td){on.push([td,"hl-res"]);n=`${lab}. На същото място е <b>${E(td.textContent.trim())}</b> – това е резултатът.`}}if(!n)n=lab+"."}
    else n=fn==="MATCH"?`<b>${E(t)}</b> – ${t==="0"?"точно съвпадение":"приблизително съвпадение (сортирани данни)"}.`:lab+"."}
  else if(fn==="INDEX"){const ar=area(A[0]),r=+A[1],c=A[2]==null?1:+A[2];
    if(k===0)no("hl-r",cellsOf(S,t));
    if(ar&&r>=1){const one=ar.c1===ar.c2,R=ar.r1+r-1,C=ar.c1+c-1;
      if(k===1){for(let q=ar.c1;q<=ar.c2;q++){const td=cell(S,q,R);td&&on.push([td,"hl-i"])}}
      if(k===2){for(let q=ar.r1;q<=ar.r2;q++){const td=cell(S,C,q);td&&on.push([td,"hl-i"])}}
      const td=cell(S,C,R);if(td)on.push([td,"hl-res"]);
      n=`${lab}`+(k===0?".":k===1?`: ${ord(r,false)} ред на областта → ред ${R}.`:`: ${ord(c,true)} колона на областта → колона ${N2C(C)}.`)+(td?` В пресечната клетка е <b>${E(td.textContent.trim())}</b>.`:"")}
    else n=lab+"."}
  else if(/^(SUM|COUNT|AVERAGE|MAX|MIN)IFS$/.test(fn)||fn==="SUMIF"||fn==="COUNTIF"){
    const cnt=fn.startsWith("COUNT"),sumif=fn==="SUMIF"||fn==="COUNTIF",pairs=[];
    if(sumif)pairs.push([A[0],A[1]]);else for(let j=cnt?0:1;j+1<A.length;j+=2)pairs.push([A[j],A[j+1]]);
    const sr=fn==="SUMIF"?area(A[2]||A[0]):cnt?null:area(A[0]);
    const isCritR=sumif?k===0:cnt?k%2===0:k%2===1&&k>0,isCrit=sumif?k===1:cnt?k%2===1:k%2===0&&k>0;
    const ok=r=>pairs.every(([ra,cv])=>{const a=area(ra);if(!a)return true;const td=cell(S,a.c1,a.r1+r);return td&&crit(cv)(td.textContent.trim())});
    const base=area(pairs[0]&&pairs[0][0]),nR=base?base.r2-base.r1+1:0,good=[];for(let r=0;r<nR;r++)if(ok(r))good.push(r);
    if(isCritR){no("hl-r",cellsOf(S,t));n=`<b>${E(t)}</b> – колоната, в която се проверява условието ${E(A[sumif?1:k+1])}.`}
    else if(isCrit){const ra=area(A[sumif?0:k-1]);let y=0;if(ra)for(let r=ra.r1;r<=ra.r2;r++){const td=cell(S,ra.c1,r);if(!td)continue;const g=crit(t)(td.textContent.trim());if(g)y++;on.push([td,g?"hl-v":"hl-no"])}
      n=`<b>${E(t)}</b> – условието: отговарят ${y} ${y===1?"клетка":"клетки"} (жълто), останалите не (червено).`}
    else if(sr&&(k===0||fn==="SUMIF"&&k===2)){const v=[];for(let r=sr.r1;r<=sr.r2;r++){const td=cell(S,sr.c1,r);if(!td)continue;const g=good.includes(r-sr.r1);on.push([td,g?"hl-res":"hl-i"]);if(g)v.push(td.textContent.trim())}
      n=`<b>${E(t)}</b> – колоната, от която се ${fn.startsWith("SUM")?"сумира":fn.startsWith("AVERAGE")?"пресмята средното":"търси най-"+(fn.startsWith("MAX")?"голямото":"малкото")}. Взимат се само редовете, които отговарят на всички условия: ${v.join(", ")||"няма"}.`}}
  else if(fn==="UNIQUE"){const seen=[];cellsOf(S,t).forEach(x=>{const v=x.td.textContent.trim(),d=seen.some(y=>eq(y,v));if(!d)seen.push(v);on.push([x.td,d?"hl-no":"hl-v"])});
    n=`<b>${E(t)}</b> – взима всяка стойност при първата ѝ поява (жълто), повторенията се пропускат (червено): ${seen.map(E).join(", ")}.`}
  else if(fn==="SORT"){const ar=area(A[0]);if(k===0){no("hl-r",cellsOf(S,t));n=`<b>${E(t)}</b> – таблицата, която се подрежда (изходните данни не се променят).`}
    else if(k===1&&ar){const C=ar.c1+(+t)-1;for(let r=ar.r1;r<=ar.r2;r++){const td=cell(S,C,r);td&&on.push([td,"hl-i"])}const hd=cell(S,C,ar.r1-1);
      n=`<b>${E(t)}</b> – подрежда се по ${ord(+t,true)} колона на областта → колона ${N2C(C)}`+(hd?` („${E(hd.textContent.trim())}“)`:"")+"."}
    else n=`<b>${E(t)}</b> – ${t==="-1"?"низходящо (от голямо към малко)":"възходящо (от малко към голямо, А→Я)"}.`}
  else if(STW[fn]){const nums=L=>L.filter(x=>NUM.test(x.td.textContent.trim()));
    if(/^(CORREL|FORECAST\.LINEAR|SLOPE)$/.test(fn)){const fc=fn==="FORECAST.LINEAR",j=fc?k-1:k,isY=fc||fn==="SLOPE"?j===0:j===1;
      if(fc&&k===0)n=`<b>${E(t)}</b> – стойността на x, за която се прави прогноза.`;
      else{no(isY?"hl-r":"hl-i",cellsOf(S,t));n=`<b>${E(t)}</b> – ${isY?"стойностите y (това, което се прогнозира / зависи)":"стойностите x (това, от което зависи)"}; ${fn==="CORREL"?"CORREL сравнява двойките x и y":"по двойките (x; y) се прекарва права линия"}.`}}
    else if(fn==="FREQUENCY"){no(k===0?"hl-r":"hl-i",cellsOf(S,t));n=k===0?`<b>${E(t)}</b> – числата, които се разпределят по интервали.`:`<b>${E(t)}</b> – горните граници на интервалите (≤ граница); резултатът има с 1 число повече – за всичко над последната граница.`}
    else if(fn==="RANK.EQ"){if(k===0){no("hl-v",cellsOf(S,t));n=`<b>${E(t)}</b> – числото, чието място търсим.`}
      else if(k===1){no("hl-r",cellsOf(S,t));n=`<b>${E(t)}</b> – всички числа, сред които се класира${/\$/.test(t)?"; с $ областта не се мести при копиране надолу":""}.`}
      else n=`<b>${E(t)}</b> – ${t==="1"?"възходящо: най-малкото число е 1-во (напр. време в бягане)":"низходящо: най-голямото число е 1-во"}.`}
    else if(/^(LARGE|SMALL|PERCENTILE\.INC|QUARTILE\.INC|TRIMMEAN)$/.test(fn)&&k===1){const L=nums(cellsOf(S,A[0])),v=L.map(x=>+x.td.textContent.trim()),kk=+t;
      if(/^(LARGE|SMALL)$/.test(fn)){const srt=v.slice().sort((a,b)=>fn==="LARGE"?b-a:a-b),w=srt[kk-1];L.forEach(x=>on.push([x.td,"hl-r"]));const h=L.find(x=>+x.td.textContent.trim()===w);if(h)on.push([h.td,"hl-res"]);
        n=`<b>${E(t)}</b> – ${kk}-${kk===1?"вото":kk===2?"рото":kk===7||kk===8?"мото":"тото"} ${fn==="LARGE"?"по големина":"най-малко"} число`+(w!=null?` → <b>${w}</b> (зелено).`:".")}
      else n=fn==="TRIMMEAN"?`<b>${E(t)}</b> – каква част от стойностите се махат (поравно отгоре и отдолу), преди да се сметне средното.`:fn==="QUARTILE.INC"?`<b>${E(t)}</b> – кой квартил: 0 = най-малкото, 1 = 25%, 2 = медианата, 3 = 75%, 4 = най-голямото.`:`<b>${E(t)}</b> – процентът стойности под търсената граница (0.9 = 90%).`}
    else{no("hl-r",nums(cellsOf(S,t)));n=`<b>${E(t)}</b> – числата, от които се смята ${STW[fn]}.`}}
  else{const cs=conds(S,A.join(";"));
    if(fn==="FILTER"&&k===2){n=`<b>${E(t)}</b> – какво да се покаже, ако нито един ред не отговаря (иначе #CALC!).`}
    else if(fn==="FILTER"&&k===0){const ar=area(t);let y=0;if(ar)for(let r=ar.r1;r<=ar.r2;r++){const g=cs.every(c=>c.ok(r));if(g)y++;for(let q=ar.c1;q<=ar.c2;q++){const td=cell(S,q,r);td&&on.push([td,g?"hl-res":"hl-r"])}}
      n=`<b>${E(t)}</b> – таблицата; FILTER връща само редовете, които отговарят на условието (зелено) – ${y} ${y===1?"ред":"реда"}.`}
    else{const c2=conds(S,t);
      if(c2.length){c2.forEach(c=>c.cells.forEach(([td,g])=>on.push([td,g?"hl-v":"hl-no"])));cellsOf(S,t.replace(/(\$?[A-Z]{1,2}\$?\d+:\$?[A-Z]{1,2}\$?\d+)\s*(>=|<=|<>|>|<|=)\s*("[^"]*"|-?\d+(\.\d+)?)/g,"")).forEach(x=>on.push([x.td,"hl-i"]));
        n=`<b>${E(t)}</b> – `+c2.map(c=>`условието <b>${E(c.s)}</b> е вярно (1) за жълтите клетки и невярно (0) за червените`).join("; ")+(/\*/.test(t)?". Знакът * означава „и“ – редът се брои само ако всички условия са 1.":".")}
      else{no(fn==="SUMPRODUCT"?"hl-i":"hl-r",cellsOf(S,t));n=`<b>${E(t)}</b>`+(cellsOf(S,t).length?(fn==="SUMPRODUCT"?" – тези стойности се умножават по двойки с другите области и се събират.":" – оцветено в таблицата."):".")}}}
  return{on,n}}

/* ---------- свързване ---------- */
/* условия в израз: B2:B7="Север", F2:F7>=2000 */
function conds(S,t){const L=[];String(t).replace(/(\$?[A-Z]{1,2}\$?\d+:\$?[A-Z]{1,2}\$?\d+)\s*(>=|<=|<>|>|<|=)\s*("[^"]*"|-?\d+(\.\d+)?)/g,(m,ref,op,v)=>{
  const ar=area(ref),f=crit(op+v.replace(/^"|"$/g,"")),cells=[];if(ar)for(let r=ar.r1;r<=ar.r2;r++){const td=cell(S,ar.c1,r);if(td)cells.push([td,f(td.textContent.trim())])}
  L.push({s:m,cells,ok:r=>{const td=ar&&cell(S,ar.c1,r);return !!td&&f(td.textContent.trim())}});return m});return L}
function findSheet(fx){let a=fx.parentElement;
  while(a&&a!==document.body){if(a.tagName==="MAIN")return null;const c=[...a.querySelectorAll("table.sh")].filter(s=>(s.compareDocumentPosition(fx)&Node.DOCUMENT_POSITION_FOLLOWING)&&(()=>{const k=s.closest(".card,.lk-2>div,.ex"),n=k&&k.matches(".lk-2>div")&&k.nextElementSibling;return !k||k.contains(fx)||!!n&&n.contains(fx)&&!n.querySelector("table.sh")})());
    if(c.length)return c[c.length-1];if(a.tagName==="SECTION")return null;a=a.parentElement}return null}
const tipDone=new Set();
document.querySelectorAll("main .fx").forEach(fx=>{const code=fx.querySelector("code");if(!code)return;const f=code.textContent.trim();
  if(!/^=/.test(f)||!/[A-Z]{1,2}\d/.test(f))return;const tb=findSheet(fx);if(!tb)return;const S=sheetMap(tb);
  if(!cellsOf(S,f).length||/!/.test(f.replace(/"[^"]*"/g,"")))return;const nodes=parse(f.slice(1));if(!nodes.some(x=>typeof x!=="string"))return;
  /* само ако всички области са в таблицата и няма имена на области */
  let fits=true;const walk=ns=>ns.forEach(x=>{if(typeof x==="string")return;x.a.forEach(a=>{if(a.every(y=>typeof y==="string")){const t=txt(a).trim();
      if(/^[A-Za-zА-Яа-я_][A-Za-zА-Яа-я_0-9.]*$/.test(t)&&!/^(TRUE|FALSE|\$?[A-Z]{1,2}\$?\d+)$/i.test(t))fits=false}walk(a)})});walk(nodes);
  String(f).replace(/"[^"]*"/g,"").replace(/\$?([A-Z]{1,2})\$?(\d+):\$?([A-Z]{1,2})\$?(\d+)/g,(m,a,b,c,d)=>{if(!S.M[a+b]||!S.M[c+d])fits=false;return m});
  if(!fits)return;
  code.innerHTML="="+html(nodes);const sec=fx.closest("section");
  if(!tipDone.has(sec)){tipDone.add(sec);const p=document.createElement("p");p.className="fx-tip";p.textContent="Щракнете върху част от формулата – в таблицата се оцветява какво означава.";fx.appendChild(p)}
  const note=document.createElement("span");note.className="fxn";note.hidden=true;fx.appendChild(note);
  code.addEventListener("click",e=>{const sp=e.target.closest(".fa");if(!sp)return;const fc=sp.closest(".fc"),A=JSON.parse(fc.dataset.a),k=+sp.dataset.i;
    document.querySelectorAll("table.sh td").forEach(td=>td.classList.remove("hl-r","hl-v","hl-i","hl-res","hl-no"));document.querySelectorAll(".fx .fa.on").forEach(x=>x.classList.remove("on"));
    document.querySelectorAll(".fx .fxn").forEach(x=>{if(x!==note)x.hidden=true});
    if(note.dataset.k===fc.dataset.f+k+sp.textContent&&!note.hidden){note.hidden=true;note.dataset.k="";return}
    const r=explain(S,fc.dataset.f,A,k);r.on.forEach(([td,cl])=>td.classList.add(cl));sp.classList.add("on");note.innerHTML=r.n;note.hidden=false;note.dataset.k=fc.dataset.f+k+sp.textContent})});
})();
"""
