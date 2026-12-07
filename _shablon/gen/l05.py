from gen import *
import random, datetime
CUR = 4

# ---------- данни за файловете ----------
R = random.Random(510)
PRODS = ["Тетрадка", "Химикал", "Молив", "Гума", "Линия", "Лепило", "Ножица", "Папка", "Маркер", "Коректор"]
BASE = [1.80, 0.90, 0.45, 0.35, 0.70, 1.60, 2.40, 0.85, 1.30, 1.95]
SUPS = ["Офис Плюс", "Буквар", "Хартийка", "Евтино"]
PR = [[round(b * R.uniform(0.85, 1.2), 2) for _ in SUPS] for b in BASE]
avg = lambda xs: sum(xs) / len(xs)
f2 = lambda x: f"{x:.2f}"

DAYS = [datetime.date(2026, 12, d) for d in range(1, 15)]
CITY = {"София": (2.0, 3.0), "Пловдив": (4.0, 3.0), "Варна": (6.0, 2.5)}
T = {c: [round(m + R.uniform(-s, s), 1) for _ in DAYS] for c, (m, s) in CITY.items()}

SKL = ["Тетрадка", "Химикал", "Молив", "Гума", "Линия", "Лепило", "Ножица", "Папка", "Маркер", "Коректор", "Скоч", "Острилка"]
SK_P = [1.95, 0.99, 0.49, 0.39, 0.79, 1.69, 2.59, 0.89, 1.39, 2.09, 1.19, 0.69]
SK_Q = [R.randint(20, 120) for _ in SKL]
SK_TOT = sum(p * q for p, q in zip(SK_P, SK_Q))
SK_BAD = sum(p * q for p, q in zip(SK_P[:9], SK_Q[:9]))

KL = ["8а", "8б", "9а", "9б", "10а", "10б", "11а", "11б", "12а", "12б"]
BZ_IN = [R.randrange(180, 620, 10) for _ in KL]
BZ_P = [R.choice([0.1, 0.15, 0.2, 0.25, 0.3]) for _ in KL]
BZ_D = [a * p for a, p in zip(BZ_IN, BZ_P)]
BZ_NEW = (350, 0.2)

PRH = [("Януари", 4550, 3750), ("Февруари", 4950, 4400), ("Март", 4500, 3650), ("Април", 5900, 3050), ("Май", 6250, 5500), ("Юни", 7450, 4950),
       ("Юли", 6450, 5700), ("Август", 6550, 4500), ("Септември", 8600, 5200), ("Октомври", 7400, 2750), ("Ноември", 8000, 4100), ("Декември", 4250, 3950)]

def eur(x): return f"{x:,.2f}".replace(",", " ") + " €"

# ---------- нагледни елементи (собствени за урока) ----------
def svg(path): return f'<svg class="ln" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>'

LIVE = '''<div class="n5-live" id="n5live">
<p class="n5-q">Щракнете върху име във формулата – ще видите кои клетки „крие“ то.</p>
<div class="n5-f">= SUM( <button type="button" data-n="Приходи">Приходи</button> ) − SUM( <button type="button" data-n="Разходи">Разходи</button> ) * <button type="button" data-n="Данък">Данък</button></div>
<div class="scroll"><table class="sh n5-t"><tr><th></th><th>A</th><th>B</th><th>C</th><th>D</th><th>E</th></tr>
<tr><th>1</th><td class="h">Месец</td><td class="h">Приходи</td><td class="h">Разходи</td><td class="h">Данък</td><td class="h">Печалба</td></tr>
<tr><th>2</th><td>Октомври</td><td class="n" data-c="Приходи">2 400</td><td class="n" data-c="Разходи">1 500</td><td class="n" data-c="Данък">10%</td><td></td></tr>
<tr><th>3</th><td>Ноември</td><td class="n" data-c="Приходи">2 900</td><td class="n" data-c="Разходи">1 700</td><td></td><td></td></tr>
<tr><th>4</th><td>Декември</td><td class="n" data-c="Приходи">3 700</td><td class="n" data-c="Разходи">2 000</td><td></td><td class="n">3 480</td></tr>
</table></div>
<p class="n5-a" id="n5addr" aria-live="polite">Без имена същата формула е <code>=SUM(B2:B4)-SUM(C2:C4)*$D$2</code> – трудно е да се каже какво смята.</p>
</div>'''

SCOPE = '''<div class="n5-scope">
<div class="n5-wb"><div class="n5-wbt">Работна книга „Успех.xlsx“ <span class="n5-gl">Глобално име: <b>Брой_ученици</b> – вижда се от всеки лист</span></div>
<div class="n5-sh"><div class="n5-st">Лист1</div><span class="n5-lo">Среден_успех</span><small>локално: само в Лист1</small></div>
<div class="n5-sh"><div class="n5-st">Лист2</div><span class="n5-lo">Среден_успех</span><small>локално: само в Лист2</small></div>
<div class="n5-sh"><div class="n5-st">Лист3</div><span class="n5-lo">Среден_успех</span><small>локално: само в Лист3</small></div>
</div>
<p class="n5-cap">Три имена „Среден_успех“ в една книга са позволени: всяко е уникално в своя лист. От Лист3 стигаме до това на Лист1 така: <code>=Лист1!Среден_успех</code></p>
</div>'''

CHECK = '''<div class="n5-chk">
<label for="n5in"><b>Проверете име:</b> напишете го, както бихте го написали в Name Box</label>
<input id="n5in" type="text" autocomplete="off" spellcheck="false" placeholder="напр. Общо приходи">
<div id="n5out" class="n5-out" aria-live="polite">Опитайте: <button type="button">Общо приходи</button> <button type="button">2026_оценки</button> <button type="button">B12</button> <button type="button">_бонус</button> <button type="button">Цена.без.ДДС</button> <button type="button">r2c3</button></div>
</div>'''

AC = '''<figure class="xlw"><div class="xl-title"><span>📗 kancelaria.xlsx – Excel</span><i>— ▢ ✕</i></div>
<div class="xl-fb"><span class="xl-nb">F2</span><span class="xl-fx">fx</span><span class="xl-f">=AVERAGE(Хи</span></div>
<div class="n5-acw"><div class="n5-ac"><div class="hi"><i>▦</i>Химикал</div><div><i>▦</i>Хартийка</div><div class="fn"><i>ƒ</i>HYPGEOM.DIST</div></div>
<p>Пишете първите букви – Excel предлага имената (▦) и функциите (ƒ). Изберете с <kbd>↓</kbd> и натиснете <kbd>Tab</kbd>.</p></div>
<figcaption><b>Formula AutoComplete</b> – падащият списък, който се появява, докато пишете формулата.</figcaption></figure>'''

STEPS = lambda *xs: '<ol class="n5-steps">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ol>'

CSS = '''
.n5-live{max-width:760px;margin:18px auto;background:#fff;border:1px solid #dfe8e2;border-radius:14px;padding:14px 16px;text-align:center}
.n5-q{margin:0 0 8px;color:#33443a}
.n5-f{font:700 17px "JetBrains Mono",Consolas,monospace;font-variant-ligatures:none;color:#0f4a2a;margin:6px 0 10px;line-height:2}
.n5-f button{font:inherit;color:#fff;background:var(--acc);border:0;border-radius:8px;padding:2px 10px;cursor:pointer}
.n5-f button.on{background:#e0a800;color:#222}
.n5-t td.on{background:#fff3c4;outline:2px solid #e0a800;outline-offset:-2px}
.n5-a{margin:8px 0 0;font-size:15px}.n5-a code{white-space:normal}
.n5-cmp{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:14px;max-width:900px;margin:18px auto}
.n5-cmp>div{background:#fff;border:1px solid #dfe8e2;border-radius:14px;padding:12px 16px}
.n5-cmp h3{margin:0 0 8px;font-size:16px}.n5-cmp .bad h3{color:#9c0006}.n5-cmp .ok h3{color:var(--acc)}
.n5-cmp .fx{margin:6px 0}
.n5-scope{max-width:860px;margin:18px auto}
.n5-wb{border:2px solid var(--acc);border-radius:16px;padding:12px;background:#f3faf5;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:10px}
.n5-wbt{grid-column:1/-1;font-weight:800;color:var(--acc);display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;justify-content:center}
.n5-gl{font-weight:600;color:#222;background:#fff3c4;border:1px solid #e0c46a;border-radius:20px;padding:3px 12px}
.n5-sh{background:#fff;border:1px solid #c9d3cc;border-radius:10px;padding:10px;text-align:center}
.n5-st{font-weight:700;border-bottom:2px solid var(--acc);display:inline-block;margin-bottom:8px;padding:0 10px}
.n5-lo{display:block;background:#e3f1e8;border:1px solid #9fcfb0;border-radius:8px;padding:4px 8px;font:700 14px "JetBrains Mono",Consolas,monospace}
.n5-sh small{color:#5b6b61}
.n5-cap{text-align:center;margin:10px auto 0;max-width:720px}
.n5-chk{max-width:640px;margin:18px auto;background:#fff;border:1px solid #dfe8e2;border-radius:14px;padding:14px 16px}
.n5-chk label{display:block;margin-bottom:8px}
.n5-chk input{width:100%;box-sizing:border-box;font:600 17px "JetBrains Mono",Consolas,monospace;padding:9px 12px;border:2px solid #c9d3cc;border-radius:10px}
.n5-chk input:focus{outline:none;border-color:var(--acc)}
.n5-out{margin-top:10px;min-height:28px;font-size:15.5px}
.n5-out button{font:600 13px "JetBrains Mono",Consolas,monospace;background:#eef2ef;border:1px solid #c9d3cc;border-radius:16px;padding:3px 10px;margin:3px 2px;cursor:pointer}
.n5-out .yes{color:#0f6b35;font-weight:700}.n5-out .no{color:#b42318;font-weight:700}
.n5-acw{padding:6px 12px 12px;display:flex;flex-wrap:wrap;gap:12px 18px;align-items:flex-start}
.n5-ac{margin-left:150px;min-width:190px;border:1px solid #bdbdbd;background:#fff;box-shadow:0 6px 16px -8px rgba(0,0,0,.4);border-radius:4px;padding:3px 0}
.n5-ac div{padding:4px 12px}.n5-ac div.hi{background:#d3e7da;font-weight:700}.n5-ac i{font-style:normal;color:#1d6f42;margin-right:8px}.n5-ac .fn i{color:#7a5a00}
.n5-acw p{flex:1;min-width:200px;margin:0}
@media(max-width:640px){.n5-ac{margin-left:0}}
.n5-steps{max-width:760px;margin:10px auto;padding-left:22px;text-align:left}.n5-steps li{margin:5px 0}
.n5-nmb{margin-bottom:6px}.n5-nmb span{border:1px solid #8a8a8a;background:#fdfdfd;border-radius:3px;padding:2px 10px;margin-right:4px}
.pr-h{text-align:center;margin:30px 0 4px;color:var(--acc)}
'''

JS = r'''
/* формула с имена: щракване върху име оцветява клетките му */
(function(){const w=document.getElementById("n5live");if(!w)return;const A={"Приходи":"B2:B4 – приходите за трите месеца","Разходи":"C2:C4 – разходите","Данък":"$D$2 – една клетка с данъка"};
w.addEventListener("click",e=>{const b=e.target.closest("button[data-n]");if(!b)return;const n=b.dataset.n,on=!b.classList.contains("on");
w.querySelectorAll("button[data-n]").forEach(x=>x.classList.remove("on"));w.querySelectorAll("td[data-c]").forEach(x=>x.classList.remove("on"));
if(on){b.classList.add("on");w.querySelectorAll(`td[data-c="${n}"]`).forEach(x=>x.classList.add("on"));
document.getElementById("n5addr").innerHTML=`Името <b>${n}</b> сочи <b>${A[n]}</b>.`}})})();
/* проверка дали едно име е позволено */
(function(){const inp=document.getElementById("n5in"),out=document.getElementById("n5out");if(!inp)return;const start=out.innerHTML;
function col(s){let c=0;for(const ch of s.toUpperCase())c=c*26+ch.charCodeAt(0)-64;return c}
function check(v){if(!v)return null;
 if(v.length>255)return[0,"Името е по-дълго от 255 знака."];
 if(/\s/.test(v))return[0,"Има интервал. Вместо интервал сложете долна черта: <code>"+v.trim().replace(/\s+/g,"_")+"</code>"];
 if(!/^[\p{L}_\\]/u.test(v))return[0,"Започва с „"+v[0]+"“. Първият знак трябва да е буква, долна черта _ или \\."];
 const bad=v.slice(1).match(/[^\p{L}\p{N}._\\]/u);if(bad)return[0,"Знакът „"+bad[0]+"“ не е позволен. Ползвайте букви, цифри, точка и долна черта."];
 const m=v.match(/^([A-Za-z]{1,3})(\d+)$/);if(m&&col(m[1])<=16384&&+m[2]>=1&&+m[2]<=1048576)return[0,"Съвпада с адреса на клетка <b>"+v.toUpperCase()+"</b> – Excel няма да знае дали имате предвид клетката или името."];
 if(/^[RrCc]$/.test(v)||/^[Rr]\d*[Cc]\d*$/.test(v))return[0,"Прилича на адрес в стил R1C1 (ред/колона) – не е позволено."];
 return[1,"Името е позволено."+(v!==v.toLowerCase()?" Помнете: Excel не различава главни и малки букви – <code>"+v+"</code> и <code>"+v.toLowerCase()+"</code> са едно и също име.":"")]}
function show(){const r=check(inp.value);out.innerHTML=r?`<span class="${r[0]?"yes":"no"}">${r[0]?"✔ Да.":"✘ Не."}</span> ${r[1]}`:start}
inp.addEventListener("input",show);out.addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;inp.value=b.textContent;show();inp.focus()})})();
'''

# ---------- Excel прозорци ----------
X_NB = xl([["Продукт", "Офис Плюс", "Буквар", "Хартийка", "Евтино"]] + [[PRODS[i]] + [f2(x) for x in PR[i]] for i in range(3)],
          sel="B1", rng="B1:E1", nb="Доставчици", file="kancelaria.xlsx", sheets=("Цени",), ribbon=False,
          cap="Маркираме B1:E1, щракваме в <b>Name Box</b>, където пишеше B1,, пишем <b>Доставчици</b> и натискаме <kbd>Enter</kbd>.")
X_CS = xl([["Продукт", "Офис Плюс", "Буквар", "Хартийка", "Евтино"]] + [[PRODS[i]] + [f2(x) for x in PR[i]] for i in range(4)],
          sel="A1", rng="A1:E5", tab="Formulas", hi="Create from Selection", file="kancelaria.xlsx", sheets=("Цени",),
          cap="Маркираме цялата таблица <b>заедно със заглавията</b> (A1:E5) и щракваме <b>Create from Selection</b>.")
D_CS = dlg("Create Names from Selection", [("#Create names from values in the:",), ("☑ Top row", True), ("☑ Left column", True), ("☐ Bottom row",), ("☐ Right column",)],
           cap="Горен ред → имена на колоните (Офис_Плюс, Буквар…), лява колона → имена на редовете (Тетрадка, Химикал…).")
D_NEW = dlg("New Name", [("Name:", "Температури_декември", True), ("Scope:", "Workbook ▾", True), ("Comment:", "дневни температури в °C"), ("Refers to:", "=София!$B$2:$B$15", True)],
            cap="Formulas → <b>Define Name</b>. Scope: Workbook = цялата книга, или избран лист.")
X_UF = xl([["Продукт", "Офис Плюс", "Буквар", "Хартийка", "Евтино", "Средна цена"]] + [[PRODS[i]] + [f2(x) for x in PR[i]] + ["" if i else f2(avg(PR[0]))] for i in range(3)],
          sel="F2", f={"F2": "=AVERAGE(Тетрадка)"}, tab="Formulas", hi="Use in Formula", menu=["—Имена в книгата", "Буквар", "Доставчици", "Евтино", "Тетрадка", "Химикал", "Paste Names…"], menuhi="Тетрадка",
          file="kancelaria.xlsx", sheets=("Цени",), cap="Започваме формулата <code>=AVERAGE(</code>, после <b>Use in Formula</b> → избираме името. Excel го вмъква вместо нас.")
D_NM = dlg("Name Manager", [("html", '<div class="n5-nmb"><span>New…</span> <span>Edit…</span> <span>Delete</span> <span style="float:right">Filter ▾</span></div><table><tr><th>Name</th><th>Value</th><th>Refers To</th><th>Scope</th><th>Comment</th></tr>'
    '<tr><td>▦ Буквар</td><td>{"' + f2(PR[0][1]) + '";"' + f2(PR[1][1]) + '";…}</td><td>=Цени!$C$2:$C$11</td><td>Workbook</td><td></td></tr>'
    '<tr><td>▦ ДДС</td><td>0.2</td><td>=0.2</td><td>Workbook</td><td>ставка</td></tr>'
    '<tr style="background:#d3e7da"><td>▦ Тетрадка</td><td>{"' + '";"'.join(f2(x) for x in PR[0][:2]) + '";…}</td><td>=Цени!$B$2:$E$2</td><td>Workbook</td><td></td></tr>'
    '<tr><td>▦ Темп</td><td>{…}</td><td>=Варна!$B$2:$B$15</td><td>Варна</td><td></td></tr>'
    '<tr><td>▦ Стари_цени</td><td>#REF!</td><td>=#REF!</td><td>Workbook</td><td></td></tr></table>'
    '<div class="r"><span>Refers to:</span><span class="in hi">✗ ✓ =Цени!$B$2:$E$2</span></div>')], btns=("Close",), hibtn="",
    cap="Formulas → <b>Name Manager</b> (<kbd>Ctrl</kbd>+<kbd>F3</kbd>). „Стари_цени“ сочи изтрита област (#REF!) – трябва да се изтрие или поправи.")
D_CT = dlg("Create Table", [("#Where is the data for your table?",), ("", "=$A$1:$C$11", True), ("☑ My table has headers", True)], cap="<kbd>Ctrl</kbd>+<kbd>T</kbd> – прави обикновената област „умна“ таблица.")
X_ST = xl([["Клас", "Приход", "Дарение %", "Дарение"], ["8а", eur(BZ_IN[0]), f"{BZ_P[0]:.0%}", eur(BZ_D[0])], ["8б", eur(BZ_IN[1]), f"{BZ_P[1]:.0%}", eur(BZ_D[1])], ["9а", eur(BZ_IN[2]), f"{BZ_P[2]:.0%}", eur(BZ_D[2])], ["9б", eur(BZ_IN[3]), f"{BZ_P[3]:.0%}", eur(BZ_D[3])]],
          sel="D2", f={"D2": "=[@Приход]*[@[Дарение %]]"}, rng="D2:D5", tab="Table Design", file="bazar.xlsx", sheets=("Базар",), ribbon=False,
          cap="Пишем формулата само в D2 и натискаме <kbd>Enter</kbd> – Excel я копира в цялата колона (<b>изчисляема колона</b>, зелено).")

L = dict(
 desc="Вместо =SUM(C20:C30) пишем =SUM(Приходи). Името е „етикет“ на клетка или област – формулите стават ясни като изречение, а грешките – по-малко.",
 big="🏷️",
 words=["Name Box", "=SUM(Приходи)", "Name Manager", "Scope", "[@Цена]", "Ctrl+F3"],
 bg=["Name Box", "Ctrl+F3", "Name Manager", "=SUM(Приходи)", "Scope", "Workbook"],
 css=CSS, js=JS,
 sections=[
 ("ime", "Какво е име", "Какво е име и защо е полезно",
  "Помните ли телефонен номер наизуст? Едва ли – в телефона пише <b>„Мама“</b>, а не 0888 123 456. Името в Excel е същото: <b>кратък, смислен етикет</b>, който замества адреса на клетка, област, константа или формула.",
  LIVE +
  '<div class="n5-cmp"><div class="bad"><h3>Без имена</h3>' + fx("=SUM(C20:C30)", "какво има в C20:C30?") + fx("=PRODUCT(A1; 0.2)", "какво е 0.2?") + fx("=AVERAGE(D2:D15)", "чии са тези числа?") +
  '</div><div class="ok"><h3>С имена</h3>' + fx("=SUM(Приходи)", "сбор на приходите") + fx("=PRODUCT(Цена; ДДС)", "цена по ставката на ДДС") + fx("=AVERAGE(Температури)", "средна температура") + '</div></div>' +
  grid(card("gr", "Разбираеми формули", "<p>Формулата се чете като изречение: <code>=Цена*Брой</code>. Лесно се проверява и обяснява на друг.</p>"),
       card("or", "По-малко грешки", "<p>Името сочи винаги <b>едно и също място</b> (като абсолютен адрес $A$1). При копиране на формулата не „избягва“.</p>"),
       card("bl", "Бърза работа", "<p>Избирате името от <b>Name Box</b> и Excel маркира областта. Променяте областта на едно място – всички формули се обновяват.</p>"))),
 ("vidove", "Видове и обхват", "Видове имена и обхват",
  "Има два вида имена. И всяко име има <b>обхват</b> – мястото, в което Excel го „познава“.",
  grid(card("gr", "Дефинирано име", "<p>Име на <b>клетка, област, константа или формула</b>. Създавате го вие (или Excel – напр. при печат). Пример: <code>Приходи</code> → B2:B13, <code>ДДС</code> → 0.2.</p>"),
       card("bl", "Име на таблица", "<p>Когато превърнете данни в таблица (<kbd>Ctrl</kbd>+<kbd>T</kbd>), Excel ѝ дава име <b>Table1</b>, <b>Table2</b>… Можете да го смените, напр. на <code>Базар</code>.</p>"),
       card("or", "Обхват (Scope)", "<p><b>Работна книга</b> (глобално) – името важи във всички листове.<br><b>Работен лист</b> (локално) – само в един лист.</p>")) +
  SCOPE +
  mid(card("rd", "Името е уникално в своя обхват", "<p>В един и същ обхват не може да има две еднакви имена. В <b>различни</b> обхвати – може. За да ползвате локално име от друг лист, пишете името на листа и удивителен знак: <code>Лист1!Среден_успех</code>.</p>"))),
 ("pravila", "Правила", "Правила за имената",
  "Excel е строг към имената. Запомнете шестте правила – и ги проверете в полето отдолу.",
  '<div class="scroll"><table class="tt"><tr><th>Правило</th><th>Вярно</th><th>Грешно</th></tr>'
  '<tr><td>Първият знак е буква, долна черта _ или \\</td><td><code>Оценки</code>, <code>_бонус</code></td><td><code>2026_оценки</code></td></tr>'
  '<tr><td>После – букви, цифри, точка и долна черта</td><td><code>Клас_11а</code>, <code>Цена.с.ДДС</code></td><td><code>Цена-ДДС</code>, <code>Сума%</code></td></tr>'
  '<tr><td>Без интервали (ползвайте _ или .)</td><td><code>Общо_приходи</code></td><td><code>Общо приходи</code></td></tr>'
  '<tr><td>Не може да съвпада с адрес на клетка</td><td><code>Курс_EUR</code></td><td><code>B12</code>, <code>EUR1</code>, <code>R2C3</code></td></tr>'
  '<tr><td>Най-много 255 знака</td><td>кратко и ясно</td><td>цяло изречение</td></tr>'
  '<tr><td>Главни и малки букви не се различават</td><td colspan="2"><code>ПРИХОДИ</code> = <code>приходи</code> – това е едно и също име</td></tr></table></div>' +
  CHECK),
 ("syzdavane", "Създаване", "Как се създава име: три начина",
  "Изберете начина според задачата: за едно име – Name Box, за много имена наведнъж – Create from Selection, а за повече настройки – New Name.",
  '<h3 class="pr-h">1. Полето Name Box – най-бързо</h3>' +
  STEPS("Маркирайте клетката или областта (напр. <b>B1:E1</b>).", "Щракнете в <b>Name Box</b> – полето вляво от лентата за формули, в което пише адресът.", "Напишете името (<b>Доставчици</b>) и натиснете <kbd>Enter</kbd>. Без Enter името не се записва!") + X_NB +
  '<h3 class="pr-h">2. Create from Selection – имена от заглавията</h3>' +
  STEPS("Маркирайте таблицата <b>заедно</b> със заглавията на редовете и колоните.", "<b>Formulas → Defined Names → Create from Selection</b> (<kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>F3</kbd>).", "Отметнете къде са етикетите: <b>Top row</b> (горен ред) и/или <b>Left column</b> (лява колона) → OK.") +
  '<div class="grid2">' + X_CS + D_CS + '</div>' +
  tip("Интервалите в заглавията Excel сам заменя с долна черта: „Офис Плюс“ става <code>Офис_Плюс</code>.") +
  '<h3 class="pr-h">3. Диалогът New Name – най-много възможности</h3>' +
  STEPS("Маркирайте областта.", "<b>Formulas → Define Name</b>.", "Попълнете <b>Name</b> – името, <b>Scope</b> – книга или лист, <b>Comment</b> – по желание, до 255 знака, и проверете <b>Refers to</b> – адреса → OK.") +
  '<div class="grid2">' + D_NEW + card("bl", "Кога е по-добър?", "<ul><li>Когато искате <b>локален</b> обхват (само за един лист).</li><li>Когато искате <b>коментар</b> към името.</li><li>Когато името е за <b>константа</b>: Refers to: <code>=0.2</code> – тогава <code>ДДС</code> е просто числото 0.2, без клетка.</li></ul>") + '</div>'),
 ("izpolzvane", "Използване", "Как се използва име във формула",
  "Името се пише във формулата на мястото на адреса. Excel предлага три удобни начина да го въведете.",
  grid(card("gr", "1. Пишете го", "<p>Просто напишете името като аргумент: <code>=SUM(Буквар)</code>.</p>"),
       card("or", "2. Autocomplete", "<p>Започнете да пишете – в падащия списък <b>Formula AutoComplete</b> се появяват валидните имена.</p>"),
       card("bl", "3. Use in Formula", "<p><b>Formulas → Defined Names → Use in Formula</b> – избирате име от списъка. Или натиснете <kbd>F3</kbd>.</p>")) +
  '<div class="grid2">' + AC + X_UF + '</div>' +
  ex("Къде още помагат имената", "<ul><li><b>Падащ списък:</b> Data → Data Validation → Allow: List → Source: <code>=Доставчици</code> – в клетката се избира само от списъка.</li>"
     "<li><b>Бързо отиване:</b> изберете име от стрелката на Name Box и Excel маркира областта, дори да е на друг лист.</li>"
     "<li><b>Пресичане:</b> интервалът между две имена връща общата им клетка – <code>=Химикал Буквар</code> дава цената на химикала при Буквар.</li></ul>")),
 ("upravlenie", "Name Manager", "Управление на имената: Name Manager",
  "Всички имена в книгата са на едно място – в диспечера на имената. Отваря се от <b>Formulas → Name Manager</b> или с <kbd>Ctrl</kbd>+<kbd>F3</kbd>.",
  D_NM +
  '<div class="scroll"><table class="tt"><tr><th>Колона</th><th>Какво показва</th></tr><tr><td><b>Name</b></td><td>името</td></tr><tr><td><b>Value</b></td><td>текущата стойност – число, текст или списък от стойности</td></tr><tr><td><b>Refers To</b></td><td>към какво сочи – адрес, константа или формула</td></tr><tr><td><b>Scope</b></td><td>обхват – Workbook или името на листа</td></tr><tr><td><b>Comment</b></td><td>коментарът (ако има)</td></tr></table></div>' +
  grid(card("gr", "Бутоните", "<ul><li><b>New…</b> – ново име</li><li><b>Edit…</b> – промяна на името или адреса</li><li><b>Delete</b> – изтриване</li><li><b>Filter</b> – само имената с грешки, само локалните и т.н.</li></ul>"),
       card("or", "Бърза поправка", "<p>Изберете име и поправете адреса направо в полето <b>Refers to</b> долу. После щракнете <b>✓</b> – за запис, или <b>✗</b> – за отказ.</p>"),
       card("rd", "Преименуване", "<p>Ако смените името (Edit…), Excel го сменя <b>във всички формули</b> в книгата. Нищо не се „чупи“.</p>"))),
 ("tablici", "Таблици", "Таблици и структурирани препратки",
  "Когато превърнете данните в таблица, Excel дава имена на таблицата и на всяка колона. Във формулите вместо адреси се появяват тези имена – това са <b>структурирани препратки</b>.",
  '<div class="grid2">' + D_CT + card("gr", "Как се чете", fx("=[@Приход]*[@[Дарение %]]", "<b>@</b> = „от този ред“; [Приход] = колоната Приход") + fx("=SUM(Базар[Дарение])", "цялата колона Дарение на таблицата Базар") + "<p>Ако името на колоната има интервал или знак (напр. %), се огражда с още едни скоби: <code>[@[Дарение %]]</code>.</p>") + '</div>' +
  STEPS("Щракнете в данните и натиснете <kbd>Ctrl</kbd>+<kbd>T</kbd> → отметка <b>My table has headers</b> → OK.", "В D2 напишете <b>=</b> и <b>щракнете</b> клетката B2 (не пишете адреса!). Появява се <code>[@Приход]</code>.", "Напишете <b>*</b> и щракнете C2 – появява се <code>[@[Дарение %]]</code>. Натиснете <kbd>Enter</kbd>.") +
  X_ST +
  '<div class="n5-cmp"><div class="ok"><h3>Защо е по-добре</h3><ul><li>Формулата се копира сама в цялата колона.</li><li>Нов ред в таблицата – формулата и сборовете се разширяват сами.</li><li>Ясно е какво се смята.</li></ul></div>'
  '<div class="bad"><h3>Ако напишете =B2*C2</h3><p>Excel пак ще копира формулата надолу, но без имена – трудно се вижда какво изчислява колоната.</p></div></div>' +
  mid(card("bl", "Име на таблицата", "<p>Excel я нарича <b>Table1</b>. За смяна: щракнете в таблицата → раздел <b>Table Design</b> → поле <b>Table Name</b> (вляво) → напишете <code>Базар</code> → <kbd>Enter</kbd>.</p>"))),
 ],
 tasks=[
  task("Кои от тези имена са позволени: <code>Брой ученици</code>, <code>Брой_ученици</code>, <code>1_срок</code>, <code>_1_срок</code>, <code>C3</code>, <code>Цена.EUR</code>?", "буква или _ в началото, без интервали, не адрес", "<p>Позволени: <b>Брой_ученици</b>, <b>_1_срок</b>, <b>Цена.EUR</b>. Не: „Брой ученици“ (интервал), „1_срок“ (започва с цифра), „C3“ (адрес на клетка).</p>"),
  task("Името <code>Курс</code> сочи клетка $F$1. В B2 пише <code>=A2*Курс</code>. Каква формула ще има в B3, ако копирате B2 надолу?", "името е като абсолютен адрес", "=A3*Курс"),
  task("Таблица има заглавия в първия ред (Месец, Приход, Разход) и имената на месеците в колона A. Как с <b>едно</b> действие да получите имена за всички колони и всички месеци?", "Create from Selection", "<p>Маркирайте цялата таблица със заглавията → Formulas → <b>Create from Selection</b> → отметнете <b>Top row</b> и <b>Left column</b> → OK.</p>"),
  task("В листовете „8а“ и „8б“ има локално име <code>Успех</code>. Как от лист „Общо“ ще изчислите средния успех на 8а?", "името на листа + !", "=AVERAGE('8а'!Успех)"),
  task("Искате да запишете ставка на ДДС 20%, но <b>без</b> да заемате клетка. Как?", "New Name → Refers to", "<p>Formulas → Define Name → Name: <b>ДДС</b> → Refers to: <code>=0.2</code> → OK. После <code>=Цена*(1+ДДС)</code>.</p>"),
  task("В Name Manager едно име показва Value: <b>#REF!</b>. Какво се е случило и какво правите?", "", "<p>Областта, към която сочи, е изтрита. Изберете името → <b>Edit…</b> и задайте нова област или <b>Delete</b>, ако вече не трябва.</p>"),
  task("Таблицата <code>Оценки</code> има колони „Ученик“ и „Годишна оценка“. Напишете формула за средната годишна оценка със структурирана препратка.", "колона с интервал – двойни скоби", "=AVERAGE(Оценки[Годишна оценка])"),
 ],
 file=dict(blocks=[
  (dict(name="urok-5-prihodi.xlsx", title="Файл 1: Приходи и разходи за годината",
        about="Жълтата клетка F1 е ставката на ДДС.",
        sheets=[dict(name="Приходи", rows=[["Месец", "Приход", "Разход", "", "ДДС", 0.2]] + [list(r) for r in PRH], fill={"F1": "FFF3C4"}, fmt={"F1": "0%"})]),
   [task("Дайте име <b>Приходи</b> на B2:B13, <b>Разходи</b> на C2:C13 и <b>ДДС</b> на F1 чрез Name Box. Напишете формулите за общия приход, общия разход и печалбата.", "Name Box", fx("=SUM(Приходи)", f"→ <b>{sum(r[1] for r in PRH):,}</b>".replace(",", " ")) + fx("=SUM(Разходи)", f"→ <b>{sum(r[2] for r in PRH):,}</b>".replace(",", " ")) + fx("=SUM(Приходи)-SUM(Разходи)", f"→ <b>{sum(r[1]-r[2] for r in PRH):,}</b>".replace(",", " "))),
    task("Пресметнете ДДС върху общия приход с имената от предната задача.", "", fx("=SUM(Приходи)*ДДС", f"→ <b>{sum(r[1] for r in PRH)*0.2:,.2f}</b>".replace(",", " "))),
    task("Какъв е средният месечен приход и кой е най-големият месечен разход? Използвайте имената.", "AVERAGE, MAX", fx("=AVERAGE(Приходи)", f"→ <b>{sum(r[1] for r in PRH)/12:,.2f}</b>".replace(",", " ")) + fx("=MAX(Разходи)", f"→ <b>{max(r[2] for r in PRH):,}</b> (юли)".replace(",", " "))),
   ]),
  (dict(name="urok-5-kancelaria.xlsx", title="Файл 2: Цени на канцеларски материали",
        about="Цените (в €) на 10 продукта при 4 доставчици.",
        sheets=[dict(name="Цени", rows=[["Продукт"] + SUPS] + [[PRODS[i]] + PR[i] for i in range(10)], fmt={"B2:E11": '0.00 "€"'})]),
   [task("Дайте име <b>Доставчици</b> на клетките B1:E1 чрез <b>Name Box</b>. Как ще проверите, че е станало?", "стрелката до Name Box", "<p>Маркирайте B1:E1 → щракнете в Name Box → <b>Доставчици</b> → <kbd>Enter</kbd>. Проверка: от стрелката ▾ на Name Box изберете „Доставчици“ – Excel маркира B1:E1.</p>"),
    task("Маркирайте A1:E11 и с <b>Create from Selection</b> (Top row + Left column) създайте имена. Колко нови имена се появяват в Name Box? Как се казва името на първия доставчик?", "4 колони + 10 реда", "<p><b>14</b> имена: 4 за доставчиците и 10 за продуктите. Първият доставчик е <code>Офис_Плюс</code> – интервалът е заменен с долна черта.</p>"),
    task("В F1 напишете „Средна цена“, а в F2 – средната цена на тетрадката с име. Довършете колоната за всички продукти с <b>Use in Formula</b>.", "=AVERAGE(Тетрадка)", fx("=AVERAGE(Тетрадка)", f"→ <b>{f2(avg(PR[0]))} €</b>") + fx("=AVERAGE(Химикал)", f"→ <b>{f2(avg(PR[1]))} €</b>") + f"<p>Най-евтин средно е продуктът <b>{PRODS[min(range(10), key=lambda i: avg(PR[i]))]}</b> ({f2(min(avg(p) for p in PR))} €).</p>"),
    task("Колко ще струва по един брой от всеки продукт при доставчика Евтино? А при Буквар?", "SUM с името на колоната", fx("=SUM(Евтино)", f"→ <b>{f2(sum(p[3] for p in PR))} €</b>") + fx("=SUM(Буквар)", f"→ <b>{f2(sum(p[1] for p in PR))} €</b>")),
    task("Бонус: каква е цената на маркера при Хартийка? Използвайте пресичане на две имена.", "интервал между имената", fx("=Маркер Хартийка", f"→ <b>{f2(PR[8][2])} €</b>")),
   ]),
  (dict(name="urok-5-vremeto.xlsx", title="Файл 3: Времето в три града (обхват на имената)",
        about="Дневни температури (°C) от 1 до 14 декември.",
        sheets=[dict(name=c, rows=[["Дата", "Температура"]] + [[d, t] for d, t in zip(DAYS, T[c])], fmt={"B2:B15": "0.0"}) for c in CITY] +
               [dict(name="Сравнение", rows=[["Град", "Средна температура"], ["София"], ["Пловдив"], ["Варна"]])]),
   [task("В листа „София“ маркирайте B2:B15 → <b>Formulas → Define Name</b> → Name: <b>Темп</b>, Scope: <b>София</b> → OK. Направете същото в „Пловдив“ и „Варна“. Защо Excel позволява три имена „Темп“?", "обхват", "<p>Всяко име е <b>локално</b> – с обхват своя лист. В различни обхвати едно и също име е разрешено; в Name Manager ще видите три реда „Темп“ с различен Scope.</p>"),
    task("Във всеки град в D2 напишете <code>=AVERAGE(Темп)</code>. Какви са резултатите?", "", ''.join(fx("=AVERAGE(Темп)", f"{c} → <b>{avg(T[c]):.2f} °C</b>") for c in CITY)),
    task("В лист „Сравнение“ напишете в B2 <code>=AVERAGE(Темп)</code>. Какво се получава и защо? Как да го поправите?", "името на листа + !", "<p>Получава се <b>#NAME?</b> – в лист „Сравнение“ няма име Темп. Поправка:</p>" + ''.join(fx(f"=AVERAGE({c}!Темп)", f"→ <b>{avg(T[c]):.2f}</b>") for c in CITY)),
   ]),
  (dict(name="urok-5-sklad.xlsx", title="Файл 4: Склад с готови имена (Name Manager)",
        about="Във файла вече има имена – някои от тях са сгрешени.",
        names=[("Цена", "Склад!$B$2:$B$13"), ("Брой", "Склад!$C$2:$C$10"), ("Продукти", "Склад!$A$2:$A$13"), ("ДДС", "0.2"), ("Стари_цени", "#REF!")],
        sheets=[dict(name="Склад", rows=[["Продукт", "Цена", "Брой", "", "Показател", "Стойност"]] + [[SKL[i], SK_P[i], SK_Q[i]] + ([""] if i < 3 else []) + (["Обща стойност", "=SUMPRODUCT(Цена,Брой)"] if i == 0 else ["С ДДС", "=F2*(1+ДДС)"] if i == 1 else ["Брой продукти", "=COUNTA(Продукти)"] if i == 2 else []) for i in range(12)],
                     fmt={"B2:B13": '0.00 "€"', "F2:F3": '0.00 "€"'}, widths={"E": 16, "F": 14})]),
   [task("Отворете <b>Name Manager</b> (<kbd>Ctrl</kbd>+<kbd>F3</kbd>). Колко имена има и кое е с грешка? Изтрийте го.", "колоната Value", "<p><b>5</b> имена: Брой, ДДС, Продукти, Стари_цени, Цена. <b>Стари_цени</b> показва #REF! – изберете го → <b>Delete</b>.</p>"),
    task("В F2 „Обща стойност“ показва <b>#VALUE!</b>. Намерете в Name Manager защо и поправете името чрез полето Refers to и бутона ✓.", "сравнете адресите на Цена и Брой", f"<p>Името <b>Брой</b> сочи C2:C10, а данните са до ред 13 (Цена е B2:B13 – областите са с различен размер). Изберете Брой → в Refers to напишете <code>=Склад!$C$2:$C$13</code> → ✓.</p>" + fx("=SUMPRODUCT(Цена;Брой)", f"→ <b>{eur(SK_TOT)}</b>; в F3 с ДДС → <b>{eur(SK_TOT * 1.2)}</b>")),
    task("Преименувайте името <b>Цена</b> на <b>Ед_цена</b> (Edit…). Какво стана с формулата в F2?", "", "<p>Excel я промени сам: <code>=SUMPRODUCT(Ед_цена;Брой)</code>. Резултатът е същият.</p>"),
    task("Създайте с New Name име <b>Отстъпка</b> за константата 5% (Refers to: <code>=0.05</code>) и в F5 пресметнете стойността на склада с ДДС и отстъпка.", "", fx("=F3*(1-Отстъпка)", f"→ <b>{eur(SK_TOT * 1.2 * 0.95)}</b>")),
   ]),
  (dict(name="urok-5-bazar.xlsx", title="Файл 5: Благотворителен базар (таблици)",
        about="Приходът на всеки клас и какъв процент дарява.",
        sheets=[dict(name="Базар", rows=[["Клас", "Приход", "Дарение %", "Дарение"]] + [[KL[i], BZ_IN[i], BZ_P[i]] for i in range(10)], fmt={"B2:B11": '0.00 "€"', "C2:C11": "0%"})]),
   [task("Превърнете данните в таблица (<kbd>Ctrl</kbd>+<kbd>T</kbd>). В D2 въведете формулата за дарението, като <b>щракате</b> клетките. Каква формула се получава?", "", fx("=[@Приход]*[@[Дарение %]]", f"в D2 → <b>{eur(BZ_D[0])}</b>; Excel попълва цялата колона")),
    task("Сменете името на таблицата на <b>Базар</b> (Table Design → Table Name). Под таблицата пресметнете общото дарение.", "Базар[Дарение]", fx("=SUM(Базар[Дарение])", f"→ <b>{eur(sum(BZ_D))}</b>")),
    task(f"Добавете нов ред точно под таблицата: <b>12в</b>, приход <b>{BZ_NEW[0]}</b>, дарение <b>{BZ_NEW[1]:.0%}</b>. Какво се случва с колоната Дарение и със сбора?", "", f"<p>Таблицата се разширява сама, формулата се появява в новия ред (<b>{eur(BZ_NEW[0] * BZ_NEW[1])}</b>), а общото дарение става <b>{eur(sum(BZ_D) + BZ_NEW[0] * BZ_NEW[1])}</b>.</p>"),
   ]),
 ]),
 quiz=[
  ["Какво е име в Excel?", ["смислен етикет за клетка, област, константа или формула", "името на файла", "заглавието на диаграма", "името на листа"], 0, "Името замества адрес (или константа/формула) със смислена дума."],
  ["Кое име е позволено?", ["Общ приход", "Общ_приход", "1Квартал", "D5"], 1, "Без интервали, не започва с цифра и не съвпада с адрес."],
  ["Кой е най-бързият начин да дадете име на маркирана област?", ["да го напишете в Name Box и Enter", "Insert → Name", "Data → Sort", "File → Save As"], 0, "Name Box е полето вляво от лентата за формули."],
  ["Какво прави Create from Selection?", ["създава имена от етикетите на редовете/колоните", "изтрива всички имена", "сортира таблицата", "създава диаграма"], 0, "Текстът от заглавията става име на съответния ред или колона."],
  ["Какво означава обхват „Работна книга“ (Workbook)?", ["името се вижда във всички листове", "името е само за един лист", "името е заключено", "името е временно"], 0, "Глобално ниво – цялата книга."],
  ["В Лист1 има локално име Среден_успех. Как се ползва от Лист2?", ["=Лист1!Среден_успех", "=Среден_успех!Лист1", "=Среден_успех", "не може"], 0, "Пред името се пише името на листа и удивителен знак."],
  ["Коя комбинация отваря Name Manager?", ["Ctrl+F3", "Ctrl+T", "Ctrl+N", "F4"], 0, "Ctrl+F3 = Formulas → Name Manager."],
  ["Преименувате име в Name Manager. Какво става с формулите, които го ползват?", ["Excel ги обновява автоматично", "дават грешка #NAME?", "изтриват се", "трябва да се поправят на ръка"], 0, "Всяка употреба на името в книгата също се променя."],
  ["Какво означава @ в =[@Приход]*[@Брой]?", ["стойността от същия ред на таблицата", "цялата колона", "имейл адрес", "абсолютен адрес"], 0, "@ = „този ред“."],
  ["Коя клавишна комбинация създава таблица от данните?", ["Ctrl+T", "Ctrl+F3", "Ctrl+Shift+F3", "Ctrl+A"], 0, "Ctrl+T отваря Create Table."],
  ["Как се казва новата таблица по подразбиране и къде се сменя името ѝ?", ["Table1; Table Design → Table Name", "Лист1; с десен бутон", "Книга1; File → Info", "Таблица; Home → Format"], 0, "Excel дава Table1, Table2…; името се сменя в Table Design → Table Name."],
  ["Може ли име да сочи константа, а не клетка?", ["да, напр. Refers to: =0.2", "не", "само текст", "само в таблица"], 0, "В New Name полето Refers to приема и константа."],
 ],
)

# ---------- превод на български на английските термини от Excel ----------
import re as _re
GL = {
 "Formula AutoComplete": "Автодовършване на формули", "Create Names from Selection": "Създаване на имена от селекцията",
 "Create from Selection": "Създаване от селекцията", "Name Manager": "Диспечер на имената", "Defined Names": "Дефинирани имена",
 "Define Name": "Дефиниране на име", "Use in Formula": "Използване във формула", "Paste Names": "Поставяне на имена",
 "Name Box": "Поле за име", "New Name": "Ново име", "Data Validation": "Проверка на данните", "Table Design": "Проектиране на таблица",
 "Table Name": "Име на таблица", "Create Table": "Създаване на таблица", "My table has headers": "Таблицата има заглавия",
 "Top row": "горен ред", "Left column": "лява колона", "Bottom row": "долен ред", "Right column": "дясна колона",
 "Refers to": "препраща към", "Refers To": "препраща към", "Autocomplete": "автодовършване", "Workbook": "работна книга",
 "Formulas": "Формули", "Scope": "обхват", "Comment": "коментар", "Value": "стойност", "Name": "име", "Allow": "разреши", "List": "списък",
 "Source": "източник", "Data": "Данни", "Edit…": "Редактиране", "New…": "Създаване", "Delete": "Изтриване", "Filter": "Филтър",
 "Close": "Затвори", "Cancel": "Отказ", "Whole number": "цяло число", "Insert Function": "Вмъкване на функция",
 "Create names from values in the": "Създаване на имена от стойностите в", "Where is the data for your table?": "Къде са данните за таблицата?",
}
_ALT = "|".join(_re.escape(k) for k in sorted(GL, key=len, reverse=True))
_RX = _re.compile(r"(?<![\w@\[])(" + _ALT + r")(?![\w\]])")
_SKIP = _re.compile(r'^<(script|style|code|kbd|nav|title)\b|class="[^"]*\b(xl-title|xl-tabs|xl-rib|xl-fb|xl-grid|xl-sheets|xl-menu|n5-ac|fx|hart|in|n5-f|sh)\b')
_VOID = {"br", "input", "img", "meta", "link", "hr", "wbr"}
_BGQ = _re.compile(r"\s*\(\s*[А-Яа-я„]")

def _bg(tokens, i, txt, small):
    def rep(m):
        rest = txt[m.end():]
        if not rest.strip():  # проверка в следващите елементи: вече има превод в скоби?
            j = i + 1
            while j < len(tokens) and tokens[j].startswith("</"): j += 1
            rest = tokens[j] if j < len(tokens) else ""
        if _re.search(r"[А-Яа-я„“]\s*\($", txt[:m.start()]): return m.group(0)
        t0 = GL[m.group(1)].lower()[:4]
        if (_BGQ.match(rest) and rest.lstrip(" (").lower().startswith(t0)) or (rest.lstrip().startswith("–") and m.group(1) in ("Name", "Value", "Scope", "Comment", "Refers To")): return m.group(0)
        t = GL[m.group(1)]
        return m.group(0) + (f' <small class="tr">({t})</small>' if small else f" ({t})")
    return _RX.sub(rep, txt)

def post(out):
    tok = _re.split(r"(<[^>]+>)", out)
    st = []  # стек: (таг, пропусни?, диалог?)
    for i, t in enumerate(tok):
        if t.startswith("<"):
            m = _re.match(r"<(/?)([a-zA-Z0-9]+)", t)
            if not m or t.startswith("<!"): continue
            name = m.group(2).lower()
            if m.group(1):
                while st and st.pop()[0] != name: pass
            elif name not in _VOID and not t.endswith("/>"):
                par = st[-1] if st else ("", False, False)
                st.append((name, par[1] or bool(_SKIP.search(t)) or (par[2] and name == "td"), par[2] or 'class="xdl"' in t))
            continue
        if not t.strip() or (st and st[-1][1]) or not st or "<main>" not in "".join(tok[:i]): continue
        tok[i] = _bg(tok, i, t, st[-1][2])
    return "".join(tok)

def _qbg(s):  # за теста (обикновен текст)
    return _RX.sub(lambda m: m.group(0) if _BGQ.match(s[m.end():]) or _re.search(r"[А-Яа-я„“]\s*\($", s[:m.start()]) else f"{m.group(0)} ({GL[m.group(1)]})", s)
L["quiz"] = [[_qbg(a), [_qbg(x) for x in b], c, _qbg(d)] for a, b, c, d in L["quiz"]]
L["post"] = post
L["css"] += "\n.tr{color:#6b7a70;font-weight:400;font-size:.92em}\n.xdl .ft .tr{color:inherit;opacity:.8}\n"
