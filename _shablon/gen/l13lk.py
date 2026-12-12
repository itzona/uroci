# Интерактивните елементи на урок 13 (големи обеми от данни): симулатори и упражнения с проверка.
# Стиловете на кутиите, таблиците и цветовете на аргументите са общи с урок 6 (l06lk.CSS) + CSS2 по-долу.
# Всеки елемент е <div class="lk" id="…"></div>; настройките са в LKW (id → настройки), рисува ги JS.
# k: ifs (SUMIFS, COUNTIFS, AVERAGEIFS, MAXIFS, MINIFS), dyn (UNIQUE, SORT, FILTER, SORT(UNIQUE)), txt (текстови функции),
#    sp (SUMPRODUCT). a – аргументите (плосък речник). Симулатор: ctl = [[аргумент, надпис, списък | "in"], …].
# Упражнение: q – задачата, blank – кой аргумент се попълва ("=" – пише се резултатът); вярно е, ако резултатът
# с отговора на ученика е същият като с a.
import json
from l06lk import CSS as CSS1, LEG, chip

LKW = {}
def W(id, **cfg):
    LKW[id] = cfg
    return f'<div class="lk" id="{id}"></div>'

def dg(cls_rows, arrow=""):
    """схема 5×4: cls_rows – 4 низа по 5 знака (. сиво, y жълто, o оранжево, g светлозелено, G зелено, b синьо)"""
    m = {".": "", "y": "sc", "o": "key", "g": "pt", "G": "res", "b": "rg"}
    cells = ''.join(f'<i class="{m[ch]}"></i>' for row in cls_rows for ch in row)
    return f'<div class="lk-dg" aria-hidden="true">{cells}' + (f'<b>{arrow}</b>' if arrow else '') + '</div>'

def ovcard(c, name, full, what, fns, d):
    return (f'<div class="lk-ov {c}">{d}<h3>{name}</h3><p class="lk-ovf">{full}</p><p>{what}</p>'
            f'<dl><dt>Функции</dt><dd><code class="fnl">{fns}</code></dd></dl></div>')

CSS2 = r"""
.lk-t td.no{background:#fee2e2;color:#991b1b}
.lk-t td.dim{color:#c0c4cc}
.lk-t td.sp{background:#f0fdf4;border:1px dashed #059669}
.lk-t td.sp0{background:#d1fae5;font-weight:800;box-shadow:inset 0 0 0 2px #059669}
.lk-t td.x{background:#f5f3ff;color:#5b21b6;font-weight:700}
.lk-sub{margin:14px 0 6px;font-weight:700;color:#374151;font-size:14.5px}
.lk-ch{display:flex;flex-wrap:wrap;gap:4px;padding:12px;background:#fff;border:1px solid #e5e7eb;border-radius:12px}
.lk-ch span{display:grid;justify-items:center;min-width:30px;border:1px solid #e5e7eb;border-radius:7px;padding:5px 3px 2px;background:#f9fafb;transition:background .25s}
.lk-ch b{font:700 17px "JetBrains Mono",Consolas,monospace;color:#111827;min-height:22px}
.lk-ch small{font-size:11px;color:#9ca3af}
.lk-ch span.res{background:#34d399;border-color:#059669}.lk-ch span.res small{color:#064e3b}
.lk-ch span.key{background:#fcd34d;border-color:#d97706}
.lk-ch span.sc{background:#fef3c7}
.lk-ch span.no{background:#fee2e2;border-color:#fca5a5}.lk-ch span.no b{color:#dc2626;text-decoration:line-through}
.lk-ch span.chg{background:#dbeafe;border-color:#3b82f6}
.lk-ch.out span{background:#ecfdf5;border-color:#a7f3d0}
.lk-f.dis{opacity:.45}
.lk-grid2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:500px){.lk-grid2{grid-template-columns:1fr}}
"""
CSS = CSS1 + CSS2

JS = r"""
/* Урок 13: симулатори и упражнения с проверка – функции с условия, SUMPRODUCT, динамични масиви, текстови функции */
(function(){
const NUM=/^-?\d+(\.\d+)?$/,E=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/"/g,"&quot;");
const COL=c=>String.fromCharCode(65+c);
const fmt=x=>typeof x==="number"?(Number.isInteger(x)?String(x):x.toFixed(2)):String(x);
const RG=s=>{const t=String(s||"").toUpperCase().replace(/[\s$]/g,""),m=t.match(/^([A-Z])(\d+):([A-Z])(\d+)$/);if(!m)return null;
  let c1=m[1].charCodeAt(0)-65,r1=+m[2]-1,c2=m[3].charCodeAt(0)-65,r2=+m[4]-1;if(c1>c2)[c1,c2]=[c2,c1];if(r1>r2)[r1,r2]=[r2,r1];
  return{c1,r1,c2,r2,s:COL(c1)+(r1+1)+":"+COL(c2)+(r2+1)}};
const unq=s=>{s=String(s);const t=s.trim();return /^["„“].*["“”]$/.test(t)?t.slice(1,-1):s};
const bgc=(a,b)=>String(a).localeCompare(String(b),"bg",{sensitivity:"base"});
/* условие като в SUMIFS: "Север", ">1500", "<>Юг", "Л*" */
function crit(c){let s=String(c==null?"":c).trim();s=unq(s);const m=s.match(/^(>=|<=|<>|>|<|=)?(.*)$/);const op=m[1]||"=";let v=unq(m[2].trim());
  const num=NUM.test(v),re=!num&&/[*?]/.test(v)?new RegExp("^"+v.replace(/[.+^${}()|[\]\\]/g,"\\$&").replace(/\*/g,".*").replace(/\?/g,".")+"$","i"):null;
  return{op,v,ok:x=>{x=String(x);
    if(num){if(!NUM.test(x))return op==="<>";const a=+x,b=+v;return op==="="?a===b:op==="<>"?a!==b:op===">"?a>b:op==="<"?a<b:op===">="?a>=b:a<=b}
    if(op==="="||op==="<>"){const eq=re?re.test(x):bgc(x,v)===0;return op==="<>"?!eq:eq}
    if(NUM.test(x))return false;const k=bgc(x,v);return op===">"?k>0:op==="<"?k<0:op===">="?k>=0:k<=0}}}
const critTxt=c=>{const {op,v}=crit(c);return (op==="="?"":op)+(NUM.test(v)?v:'"'+v+'"')};
const critShow=c=>{const t=String(c==null?"":c).trim();if(/^["„“]/.test(t)||/^(>=|<=|<>|>|<|=)/.test(t))return /^(>=|<=|<>|>|<|=)/.test(t)&&!/^["„“]/.test(t)?'"'+t+'"':t;return NUM.test(t)?t:'"'+t+'"'};
function cellOf(W,r,c){return W.data[r]&&W.data[r][c]!=null?String(W.data[r][c]):""}
const colRows=(W,R)=>{const L=[];for(let r=R.r1;r<=R.r2;r++)L.push(r);return L};

/* ---------- изчисляване ---------- */
const K={};
K.ifs={
  name:a=>a.fn,
  toks:a=>{const t=[];if(a.fn!=="COUNTIFS")t.push(["i",a.s,"s"]);for(let j=0;j<2;j++)if(a["c"+j+"r"]){t.push(["r",a["c"+j+"r"],"c"+j+"r"]);t.push(["v",critShow(a["c"+j+"v"]),"c"+j+"v"])}return t},
  run(W,a){const o={c:{},res:null,err:null,st:[]},mk=(r,c,k)=>{const K=r+","+c;(o.c[K]=o.c[K]||[]).push(k)};
    const fn=a.fn,needS=fn!=="COUNTIFS",S=needS?RG(a.s):null;
    if(needS&&!S){o.err="?";o.st.push(`Областта <b class="lk-i">${E(a.s||"")}</b> не е записана правилно – пример: F2:F7.`);return o}
    const C=[];for(let j=0;j<2;j++){const r=a["c"+j+"r"];if(!r)continue;const R=RG(r);
      if(!R||R.c1!==R.c2){o.err="?";o.st.push(`Областта за проверка <b class="lk-r">${E(r)}</b> трябва да е една колона, напр. B2:B7.`);return o}
      if(String(a["c"+j+"v"]??"").trim()===""){o.err="?";o.st.push("Попълнете условието.");return o}
      C.push({R,c:crit(a["c"+j+"v"]),v:a["c"+j+"v"]})}
    if(!C.length){o.err="?";o.st.push("Нужно е поне едно условие.");return o}
    const n=C[0].R.r2-C[0].R.r1+1;
    if(C.some(x=>x.R.r2-x.R.r1+1!==n)||S&&(S.r2-S.r1+1!==n||S.c1!==S.c2)){o.err="#VALUE!";o.st.push(`Всички области трябва да са <b>една колона с еднакъв брой редове</b> → <b class="lk-err">#VALUE!</b>`);return o}
    if(S)o.st.push(`${fn==="SUMIFS"?"Сумира":fn==="AVERAGEIFS"?"Пресмята средното на":fn==="MAXIFS"?"Търси най-голямата стойност в":"Търси най-малката стойност в"} <b class="lk-i">${S.s}</b>, но само за редовете, които отговарят на <b>всички</b> условия:`);
    else o.st.push("Брои редовете, които отговарят на <b>всички</b> условия:");
    C.forEach(x=>o.st.push(`<b class="lk-r">${x.R.s}</b> отговаря на условието <b class="lk-v">${E(critTxt(x.v))}</b>`));
    const vals=[],rows=[],bad=[];
    for(let i=0;i<n;i++){let all=true;
      C.forEach(x=>{const r=x.R.r1+i,ok=x.c.ok(cellOf(W,r,x.R.c1));mk(r,x.R.c1,ok?"key":"no");if(!ok)all=false});
      const r=C[0].R.r1+i;
      if(all){const nc=Math.max(...W.data.map(q=>q.length));for(let c=0;c<nc;c++)mk(r,c,"pt");
        if(S){const sr=S.r1+i;mk(sr,S.c1,"res");vals.push(+cellOf(W,sr,S.c1)||0)}else vals.push(1);rows.push(r+1)}
      else bad.push(r+1)}
    if(S)for(let r=S.r1;r<=S.r2;r++)mk(r,S.c1,"sc");
    o.st.push(rows.length?`Отговарят: ред${rows.length>1?"ове":""} <b>${rows.join(", ")}</b>`+(bad.length?` (редове ${bad.join(", ")} не отговарят – червено)`:"")+".":"Нито един ред не отговаря на всички условия.");
    let res;
    if(fn==="COUNTIFS"){res=vals.length;o.st.push(`Брой: <b class="lk-res">${res}</b>`)}
    else if(fn==="SUMIFS"){res=vals.reduce((x,y)=>x+y,0);o.st.push(`Сума: ${vals.length?vals.join(" + ")+" = ":""}<b class="lk-res">${fmt(res)}</b>`)}
    else if(fn==="AVERAGEIFS"){if(!vals.length){o.err="#DIV/0!";o.st.push('Няма стойности за средно → <b class="lk-err">#DIV/0!</b>');return o}
      res=vals.reduce((x,y)=>x+y,0)/vals.length;o.st.push(`Средно: (${vals.join(" + ")}) / ${vals.length} = <b class="lk-res">${fmt(res)}</b>`)}
    else{res=vals.length?(fn==="MAXIFS"?Math.max(...vals):Math.min(...vals)):0;o.st.push(`${fn==="MAXIFS"?"Най-голямата":"Най-малката"} от ${vals.join(", ")||"(няма → 0)"}: <b class="lk-res">${fmt(res)}</b>`)}
    o.res=fmt(res);return o}};

K.dyn={
  name:a=>a.fn==="SORTU"?"SORT":a.fn,
  toks:a=>a.fn==="UNIQUE"?[["r",a.u,"u"]]:a.fn==="SORTU"?[["raw","UNIQUE("],["r",a.u,"u"],["raw",")"]]
    :a.fn==="SORT"?[["r",a.t,"t"],["i",a.k,"k"],["m",a.o,"o"]]:[["r",a.t,"t"],["glue",[["r",a.fr,"fr"],["v",a.fv,"fv"]]]],
  run(W,a){const o={c:{},res:null,err:null,st:[],sp:null},mk=(r,c,k)=>{const K=r+","+c;(o.c[K]=o.c[K]||[]).push(k)};
    const fn=a.fn;
    if(fn==="UNIQUE"||fn==="SORTU"){const R=RG(a.u);if(!R||R.c1!==R.c2){o.err="?";o.st.push(`Областта <b class="lk-r">${E(a.u||"")}</b> трябва да е една колона, напр. C2:C7.`);return o}
      const seen=[],out=[];
      for(let r=R.r1;r<=R.r2;r++){const v=cellOf(W,r,R.c1);if(seen.some(x=>bgc(x,v)===0)){mk(r,R.c1,"no")}else{seen.push(v);out.push([v]);mk(r,R.c1,"key")}}
      o.st.push(`UNIQUE минава през <b class="lk-r">${R.s}</b> отгоре надолу: всяка стойност се взима при <b>първата</b> ѝ поява (жълто), повторенията се пропускат (червено).`);
      if(fn==="SORTU"){out.sort((x,y)=>bgc(x[0],y[0]));o.st.push("SORT подрежда получения списък по азбучен ред (възходящо).")}
      o.sp=out;o.st.push(`Резултатът – <b>${out.length}</b> ${out.length===1?"стойност":"стойности"} – се „разлива“ надолу от клетката с формулата.`);o.res=JSON.stringify(out);return o}
    const T=RG(a.t);if(!T){o.err="?";o.st.push(`Областта <b class="lk-r">${E(a.t||"")}</b> не е записана правилно – пример: A2:F7.`);return o}
    const rows=[];for(let r=T.r1;r<=T.r2;r++){const q=[];for(let c=T.c1;c<=T.c2;c++)q.push(cellOf(W,r,c));rows.push([r,q])}
    if(fn==="SORT"){const k=+a.k,ord=+a.o,nc=T.c2-T.c1+1;
      if(!(k>=1&&k<=nc)){o.err="#VALUE!";o.st.push(`Номерът на колоната <b class="lk-i">${E(a.k)}</b> трябва да е от 1 до ${nc} → <b class="lk-err">#VALUE!</b>`);return o}
      if(!(ord===1||ord===-1)){o.err="#VALUE!";o.st.push('Редът на сортиране е <b class="lk-m">1</b> (възходящо) или <b class="lk-m">-1</b> (низходящо) → <b class="lk-err">#VALUE!</b>');return o}
      const cc=T.c1+k-1;for(let r=T.r1;r<=T.r2;r++)mk(r,cc,"sc");
      const cmp=(x,y)=>{const p=x[1][k-1],q=y[1][k-1];return (NUM.test(p)&&NUM.test(q)?+p-+q:bgc(p,q))*ord};
      const s=rows.slice().sort(cmp);o.sp=s.map(x=>x[1]);
      o.st.push(`SORT взима цялата таблица <b class="lk-r">${T.s}</b> и подрежда редовете по <b class="lk-i">${k}</b>-та колона (${COL(cc)} – „${E(cellOf(W,0,cc))}“), ${ord===1?"възходящо (от малко към голямо, А→Я)":"низходящо (от голямо към малко)"}.`);
      o.st.push("Изходната таблица не се променя – подреденото копие се разлива от клетката с формулата.");o.res=JSON.stringify(o.sp);return o}
    /* FILTER */
    const F=RG(a.fr);if(!F||F.c1!==F.c2){o.err="?";o.st.push(`Областта за условието <b class="lk-r">${E(a.fr||"")}</b> трябва да е една колона, напр. C2:C7.`);return o}
    if(String(a.fv??"").trim()===""){o.err="?";o.st.push("Попълнете условието.");return o}
    let fv=String(a.fv).trim();if(!/^(>=|<=|<>|>|<|=)/.test(fv))fv="="+fv;const c=crit(fv);
    o.st.push(`FILTER проверява всеки ред: <b class="lk-r">${F.s}</b><b class="lk-v">${E(c.op+(NUM.test(c.v)?c.v:'"'+c.v+'"'))}</b>.`);
    const out=[],ok=[];
    rows.forEach(([r,q],i)=>{const fr=F.r1+i,yes=c.ok(cellOf(W,fr,F.c1));mk(fr,F.c1,yes?"key":"no");
      if(yes){out.push(q);ok.push(r+1);for(let cc=T.c1;cc<=T.c2;cc++)mk(r,cc,"pt")}});
    if(!out.length){o.err="#CALC!";o.st.push('Нито един ред не отговаря → <b class="lk-err">#CALC!</b> (затова се пише трети аргумент, напр. "Няма").');return o}
    o.st.push(`Отговарят редове <b>${ok.join(", ")}</b> – те се разливат като нова таблица (${out.length} ${out.length===1?"ред":"реда"}).`);
    o.sp=out;o.res=JSON.stringify(out);return o}};

const isL=ch=>/\p{L}/u.test(ch);
K.txt={
  name:a=>a.fn,
  toks:a=>{const t=["LEFT","RIGHT","LEN","TRIM","PROPER","UPPER","LOWER"].includes(a.fn)?[["v",'"'+a.t+'"',"t"]]:[];
    if(a.fn==="LEFT"||a.fn==="RIGHT")t.push(["i",a.n,"n"]);
    if(a.fn==="MID")t.push(["v",'"'+a.t+'"',"t"],["r",a.k,"k"],["i",a.n,"n"]);
    if(a.fn==="FIND")t.push(["r",'"'+a.f+'"',"f"],["v",'"'+a.t+'"',"t"]);
    return t},
  run(W,a){const t=unq(String(a.t==null?"":a.t)),o={ch:{},res:null,err:null,st:[],t};
    const mk=(i,k)=>{o.ch[i]=k};const n=Number(String(a.n).trim()),k=Number(String(a.k).trim());
    const L=t.length;
    if(a.fn==="LEN"){for(let i=0;i<L;i++)mk(i,"res");o.res=String(L);o.st.push(`Брои всички знаци – и интервалите, и тиретата: <b class="lk-res">${L}</b>.`);return o}
    if(a.fn==="LEFT"||a.fn==="RIGHT"){if(!(n>=0)||!Number.isInteger(n)){o.err="#VALUE!";o.st.push('Броят знаци трябва да е цяло число ≥ 0 → <b class="lk-err">#VALUE!</b>');return o}
      const m=Math.min(n,L);for(let i=0;i<m;i++)mk(a.fn==="LEFT"?i:L-1-i,"res");
      o.res=a.fn==="LEFT"?t.slice(0,m):t.slice(L-m);
      o.st.push(`${a.fn==="LEFT"?"Взима първите":"Взима последните"} <b class="lk-i">${n}</b> знака ${a.fn==="LEFT"?"отляво":"отдясно"}.`);
      o.st.push(`Резултат: <b class="lk-res">${E(o.res)}</b>`);return o}
    if(a.fn==="MID"){if(!(k>=1)||!Number.isInteger(k)||!(n>=0)||!Number.isInteger(n)){o.err="#VALUE!";o.st.push('Началото трябва да е ≥ 1, а броят – ≥ 0 → <b class="lk-err">#VALUE!</b>');return o}
      for(let i=k-1;i<Math.min(L,k-1+n);i++)mk(i,"res");if(k-1<L)mk(k-1,o.ch[k-1]?"res":"key");
      o.res=t.substr(k-1,n);o.st.push(`Започва от знак № <b class="lk-r">${k}</b> и взима <b class="lk-i">${n}</b> знака.`);o.st.push(`Резултат: <b class="lk-res">${E(o.res)}</b>`);return o}
    if(a.fn==="FIND"){const f=unq(String(a.f==null?"":a.f)),p=t.indexOf(f);
      if(p<0){o.err="#VALUE!";o.st.push(`„${E(f)}“ го няма в текста → <b class="lk-err">#VALUE!</b> (FIND различава малки и главни букви).`);return o}
      for(let i=0;i<p;i++)mk(i,"sc");for(let i=p;i<p+f.length;i++)mk(i,"res");o.res=String(p+1);
      o.st.push(`Търси „<b class="lk-r">${E(f)}</b>“ отляво надясно и връща <b>номера на знака</b>, от който започва: <b class="lk-res">${p+1}</b>.`);return o}
    let out="";
    if(a.fn==="TRIM"){let prev=true;for(let i=0;i<L;i++){const sp=t[i]===" ";const rest=t.slice(i).trim()==="";
        if(sp&&(prev||rest)){mk(i,"no")}else{out+=t[i]}prev=sp}
      o.res=out;o.st.push("Маха интервалите в началото и в края и оставя <b>по един</b> интервал между думите (зачеркнатите).");}
    else{for(let i=0;i<L;i++){const ch=t[i];let nc=a.fn==="UPPER"?ch.toUpperCase():a.fn==="LOWER"?ch.toLowerCase():(i===0||!isL(t[i-1])?ch.toUpperCase():ch.toLowerCase());
        if(nc!==ch)mk(i,"chg");out+=nc}
      o.res=out;o.st.push(a.fn==="UPPER"?"Прави всички букви главни.":a.fn==="LOWER"?"Прави всички букви малки.":"Прави <b>първата буква на всяка дума</b> главна, а останалите – малки.");
      o.st.push("Синьо – буквите, които се променят.")}
    o.st.push(`Резултат: <b class="lk-res">${E(o.res).replace(/ /g,"&nbsp;")}</b>`);return o}};

K.sp={
  name:()=>"SUMPRODUCT",
  toks:a=>a.cr?[["glue",[["raw","("],["r",a.cr,"cr"],["v",a.cv,"cv"],["raw",")"]]],["i",a.x,"x"],["i",a.y,"y"]]:[["i",a.x,"x"],["i",a.y,"y"]],
  run(W,a){const o={c:{},res:null,err:null,st:[],extra:null},mk=(r,c,k)=>{const K=r+","+c;(o.c[K]=o.c[K]||[]).push(k)};
    const X=RG(a.x),Y=RG(a.y);if(!X||!Y){o.err="?";o.st.push("Областите не са записани правилно – пример: C2:C6.");return o}
    const n=X.r2-X.r1+1;if(Y.r2-Y.r1+1!==n){o.err="#VALUE!";o.st.push('Областите трябва да са с еднакъв размер → <b class="lk-err">#VALUE!</b>');return o}
    let C=null,CR=null;if(a.cr){CR=RG(a.cr);C=crit(a.cv)}
    const pr=[],ex=[];let sum=0;
    for(let i=0;i<n;i++){const x=+cellOf(W,X.r1+i,X.c1)||0,y=+cellOf(W,Y.r1+i,Y.c1)||0;mk(X.r1+i,X.c1,"sc");mk(Y.r1+i,Y.c1,"sc");
      let f=1;if(C){f=C.ok(cellOf(W,CR.r1+i,CR.c1))?1:0;mk(CR.r1+i,CR.c1,f?"key":"no")}
      const p=x*y*f;sum+=p;pr.push(p);ex.push(C?[f,x*y,p]:[p])}
    o.extra={head:C?["условие (1/0)","цена × брой","произведение"]:["цена × брой"],rows:ex};
    o.st.push(C?`За всеки ред: условието <b class="lk-r">${CR.s}</b><b class="lk-v">${E(critTxt(a.cv))}</b> дава <b>1</b> (вярно) или <b>0</b> (невярно).`:"");
    o.st.push(`Умножава по двойки: <b class="lk-i">${X.s}</b> × <b class="lk-i">${Y.s}</b>${C?" × условието":""} – виж колоните вдясно.`);
    o.st.push(`Събира произведенията: ${pr.join(" + ")} = <b class="lk-res">${fmt(sum)}</b>`);
    o.st=o.st.filter(Boolean);o.res=fmt(sum);return o}};

/* ---------- рисуване ---------- */
function tbl(W,extra){const n=Math.max(...W.data.map(r=>r.length));
  let h='<div class="lk-tw"><table class="lk-t"><tr><th></th>';for(let c=0;c<n;c++)h+=`<th>${COL(c)}</th>`;
  if(extra)extra.head.forEach((_,j)=>h+=`<th>${COL(n+j)}</th>`);h+="</tr>";
  W.data.forEach((row,r)=>{h+=`<tr><th>${r+1}</th>`;for(let c=0;c<n;c++){const x=row[c]==null?"":String(row[c]);
    h+=`<td data-k="${r},${c}" class="${r===0?"h":""}${NUM.test(x)?" n":""}">${E(x)}</td>`}
    if(extra)extra.head.forEach((t,j)=>{h+=r===0?`<td class="h x">${E(t)}</td>`:`<td class="x n">${extra.rows[r-1]?E(fmt(extra.rows[r-1][j])):""}</td>`});h+="</tr>"});
  return h+"</table></div>"}
function spill(rows,c0){if(!rows||!rows.length)return"";const n=Math.max(...rows.map(r=>r.length));
  let h=`<div class="lk-sub">Резултат – разлива се от ${COL(c0)}2</div><div class="lk-tw"><table class="lk-t"><tr><th></th>`;for(let c=0;c<n;c++)h+=`<th>${COL(c0+c)}</th>`;h+="</tr>";
  rows.forEach((q,i)=>{h+=`<tr><th>${i+2}</th>`+q.map((x,j)=>`<td class="${i===0&&j===0?"sp0":"sp"}${NUM.test(x)?" n":""}">${E(x)}</td>`).join("")+"</tr>"});
  return h+'</table></div><div class="lk-lg"><span><i style="background:#d1fae5;box-shadow:inset 0 0 0 2px #059669"></i>клетката с формулата</span><span><i style="background:#f0fdf4;border:1px dashed #059669"></i>разлят резултат</span></div>'}
function chars(o,t){t=t==null?o.t:t;return '<div class="lk-ch">'+[...t].map((ch,i)=>`<span class="${o&&o.ch?o.ch[i]||"":""}"><b>${ch===" "?"·":E(ch)}</b><small>${i+1}</small></span>`).join("")+"</div>"}
function paint(el,o){const tk=(el._tk=(el._tk||0)+1);
  el.querySelectorAll(".lk-t td[data-k]").forEach(td=>td.classList.remove("rg","sc","pt","key","res","bad","no"));
  if(!o||!o.c)return;[["rg","sc","no"],["pt","key"],["res","bad"]].forEach((ks,i)=>setTimeout(()=>{if(el._tk!==tk)return;
    for(const K in o.c){const td=el.querySelector(`td[data-k="${K}"]`);if(!td)continue;o.c[K].forEach(k=>{if(ks.includes(k))td.classList.add(k)})}},i*300))}
const CL={v:"v",r:"r",i:"i",m:"m"};
function fx(W,a,blank){const k=K[W.k],tok=t=>{if(t[0]==="raw")return E(t[1]);if(t[0]==="glue")return t[1].map(tok).join("");
    if(t[2]===blank)return `<input class="lk-in ${t[0]}" aria-label="липсващата част" placeholder="?" autocomplete="off" spellcheck="false">`;
    return `<span class="lk-${t[0]}">${E(t[1])}</span>`};
  return `<div class="lk-fx">=${k.name(a)}(`+k.toks(a).map(tok).join('<span class="s">;</span>')+")</div>"}
function left(W,o){if(W.k==="txt"){let h='<div class="lk-sub">Текстът – номерата на знаците</div>'+chars(o,o?o.t:unq(W.a.t));
    if(o&&!o.err&&["TRIM","PROPER","UPPER","LOWER","LEFT","RIGHT","MID"].includes(W._a.fn))h+='<div class="lk-sub">Резултат</div>'+chars(null,o.res).replace('lk-ch"','lk-ch out"');return h}
  return tbl(W,o&&o.extra)+(W.k==="dyn"?(o&&o.sp?spill(o.sp,7):""):"")+(W.k==="txt"?"":LEG13)}
const LEG13='<div class="lk-lg"><span><i class="key"></i>отговаря на условието</span><span><i style="background:#fee2e2"></i>не отговаря</span><span><i class="pt"></i>редът влиза</span><span><i class="res"></i>взета стойност</span></div>';
function steps(o,msg){return (msg||"")+`<ol class="lk-st">${o.st.map(s=>`<li>${s}</li>`).join("")}</ol>`}

/* ---------- симулатор ---------- */
function sim(el,W){const a=Object.assign({},W.a);W._a=a;
  const ctl=W.ctl.map(([k,l,o])=>`<div class="lk-f ${W.cls&&W.cls[k]||""}" data-w="${k}"><label for="${el.id}-${k}">${l}</label>`+(o==="in"
      ?`<input id="${el.id}-${k}" data-a="${k}" value="${E(a[k]??"")}" autocomplete="off" spellcheck="false">`
      :`<select id="${el.id}-${k}" data-a="${k}">${o.map(x=>{const [v,t]=Array.isArray(x)?x:[x,x];return `<option value="${E(v)}"${String(v)===String(a[k])?" selected":""}>${E(t)}</option>`}).join("")}</select>`)+"</div>").join("");
  el.innerHTML=`<div class="lk-box"><div><div class="lk-hd">${E(W.title||"")}<small>Опитай</small></div><div class="lk-l"></div></div>
    <div class="lk-p"><h4>${E(W.h||"Симулатор")}</h4><div class="lk-grid2">${ctl}</div><div class="lk-fxw"></div><button class="lk-go" type="button">${E(W.btn||"Изчисли")}</button><div class="lk-out" aria-live="polite"></div></div></div>`;
  const fw=el.querySelector(".lk-fxw"),out=el.querySelector(".lk-out"),lf=el.querySelector(".lk-l");
  const vis=()=>{el.querySelectorAll("[data-w]").forEach(d=>{const s=W.show&&W.show[d.dataset.w];const on=!s||s.some(([k,vals])=>vals.includes(String(a[k])));d.hidden=!on})};
  const upd=()=>{vis();fw.innerHTML=fx(W,a);lf.innerHTML=left(W,null);paint(el,null);out.innerHTML=""};
  el.querySelectorAll("[data-a]").forEach(x=>x.addEventListener(x.tagName==="SELECT"?"change":"input",()=>{a[x.dataset.a]=x.value;upd()}));
  el.querySelector(".lk-go").addEventListener("click",()=>{const o=K[W.k].run(W,a);lf.innerHTML=left(W,o);paint(el,o);
    out.innerHTML=steps(o,o.err?`<div class="lk-msg er">Резултат: ${o.err==="?"?"формулата не може да се изчисли":o.err}</div>`:(W.k==="dyn"?"":`<div class="lk-msg ok">Резултат: ${E(o.res)}</div>`))});
  upd()}

/* ---------- упражнение с проверка ---------- */
const norm=s=>String(s==null?"":s).toUpperCase().replace(/[\s$"„“”]/g,"").replace(",",".");
function exer(el,W){const a=Object.assign({},W.a),bl=W.blank;W._a=a;const want=K[W.k].run(W,a);
  const ask=bl==="="?`<div class="lk-f"><label for="${el.id}-res">Какво ще върне формулата?</label><input id="${el.id}-res" class="lk-in res" style="width:100%" autocomplete="off" spellcheck="false"></div>`
                    :`<p class="lk-hint" style="margin:0 0 4px;font-weight:700;text-transform:uppercase;font-size:12.5px;color:#4b5563">Попълнете липсващата част от формулата:</p>`;
  el.innerHTML=`<div class="lk-box ex"><div><div class="lk-hd">${E(W.title||"")}<small class="e">Упражнение</small></div><div class="lk-l"></div></div>
    <div class="lk-p"><p class="q">${W.q}</p>${ask}${fx(W,a,bl==="="?null:bl)}${W.hint?`<p class="lk-hint">Подсказка: ${W.hint}</p>`:""}
    ${W.k==="dyn"?"":'<div class="lk-two"><div><label>Формулата връща</label><output>?</output></div></div>'}
    <button class="lk-go" type="button">Провери отговора</button><div class="lk-out" aria-live="polite"></div></div></div>`;
  const inp=el.querySelector("input.lk-in"),out=el.querySelector(".lk-out"),res=el.querySelector("output"),lf=el.querySelector(".lk-l");
  const reset=()=>{lf.innerHTML=left(W,null);paint(el,null);out.innerHTML="";if(res){res.textContent="?";res.className=""}};reset();
  const go=()=>{const u=inp.value;if(!u.trim()){inp.focus();out.innerHTML='<div class="lk-msg er">Попълнете полето със знака „?“.</div>';return}
    const b=Object.assign({},a);if(bl!=="=")b[bl]=u;const o=K[W.k].run(W,b);const got=o.err||o.res;
    const ok=bl==="="?norm(u)===norm(want.res):!o.err&&o.res===want.res;
    if(!ok&&o.c)for(const q in o.c)o.c[q]=o.c[q].map(k=>k==="res"?"bad":k);
    const show=ok||bl!=="=";
    lf.innerHTML=left(W,show?o:null);paint(el,show?o:null);
    if(res){res.textContent=show?got:"?";res.className=show?(o.err?"er":ok?"ok":""):""}
    let msg;
    if(ok)msg=`<div class="lk-msg ok">✔ Вярно! ${W.okmsg||""}</div>`;
    else if(bl==="=")msg='<div class="lk-msg no">✘ Не е вярно. Опитайте пак или вижте как се изчислява.</div>';
    else msg='<div class="lk-msg no">✘ Не е вярно. '+(o.err?(o.err==="?"?"Формулата не може да се изчисли.":`С този отговор формулата дава грешка ${o.err}.`)
      :W.k==="dyn"?`С този отговор FILTER връща ${o.sp.length} ${o.sp.length===1?"ред":"реда"} (оцветени в таблицата) – а не това, което търсим.`
      :`С този отговор формулата връща <b>${E(o.res)}</b> (оцветено) – а не това, което търсим.`)+"</div>";
    out.innerHTML=!ok&&bl==="="?msg+'<button class="btn ghost lk-sh" type="button">Покажи как се изчислява</button>':steps(o,msg);
    const sh=out.querySelector(".lk-sh");if(sh)sh.addEventListener("click",()=>{out.innerHTML=steps(want,msg);lf.innerHTML=left(W,want);paint(el,want);if(res){res.textContent=want.err||want.res;res.className=want.err?"er":"ok"}})};
  el.querySelector(".lk-go").addEventListener("click",go);
  inp.addEventListener("keydown",e=>{if(e.key==="Enter")go()});inp.addEventListener("input",reset)}

const C=window.LKW||{};
for(const id in C){const el=document.getElementById(id);if(!el)continue;const W=C[id];if(W.ctl)sim(el,W);else exer(el,W)}
})();
"""

def js():
    return "window.LKW=" + json.dumps(LKW, ensure_ascii=False) + ";\n" + JS
