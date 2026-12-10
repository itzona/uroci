# Генератор на уроците от Модул 1 (11-klas/danni) по шаблона _shablon/urok.html
# Пускане: cd _shablon/gen && python3 gen.py l01 l02 … (OUT по-долу е папката на модула). Урок 3 е ръчно писан и не се генерира.
import html, json, sys, importlib, os, datetime
from xlui import xl, dlg, pivotpanel
import bg as BG
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../11-klas/danni/")
VCSS = "20261210u6"; VJS = "20261207c"
E = lambda s: html.escape(s, quote=False)

# ---------- помощни функции за съдържанието ----------
def fx(code, small=""):
    return f'<div class="fx"><code>{E(code)}</code>' + (f'<small>{small}</small>' if small else '') + '</div>'

def card(c, title, body):
    return f'<div class="card fn {c}"><h3>{title}</h3>{body}</div>'

def ex(title, body):
    return f'<div class="ex"><b class="t">{title}</b>{body}</div>'

def tip(t): return f'<div class="tip">💡 {t}</div>'
def lbl(t): return f'<div class="lbl">{t}</div>'

def sheet(rows, start=1, cols=None, nums=None):
    """rows: списък от редове; клетка е текст или (текст, клас). Числата се подравняват вдясно,
    текст, започващ с '=', е формула. Първият ред е заглавен (удебелен)."""
    n = max(len(r) for r in rows)
    letters = cols or [chr(65 + i) for i in range(n)]
    h = '<div class="scroll"><table class="sh"><tr><th></th>' + ''.join(f'<th>{l}</th>' for l in letters) + '</tr>'
    for i, r in enumerate(rows):
        h += f'<tr><th>{nums[i] if nums else start + i}</th>'
        for c in r:
            cls = []
            if isinstance(c, tuple): c, extra = c; cls += extra.split()
            s = str(c)
            if s.startswith('='): cls.append('f')
            elif i == 0 and start == 1: cls.append('h')
            elif s.replace(' ', '').replace(',', '').replace('.', '').replace('%', '').replace('-', '').replace('лв', '').replace('€', '').isdigit(): cls.append('n')
            h += f'<td class="{" ".join(cls)}">{E(s)}</td>' if cls else f'<td>{E(s)}</td>'
        h += '</tr>'
    return h + '</table></div>'

def table(head, rows):
    return ('<div class="scroll"><table><tr>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr>' +
            ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in rows) + '</table></div>')

def grid(*cards): return '<div class="grid" style="margin-top:20px">' + ''.join(cards) + '</div>'
def mid(*cards): return '<div class="mid stack2">' + ''.join(cards) + '</div>'

def task(text, hint, ans):
    """ans: формула (низ, започващ с '=' или 'код:') или готов HTML"""
    if isinstance(ans, str) and (ans.startswith('=') or ans.startswith('код:')):
        ans = fx(ans[4:] if ans.startswith('код:') else ans)
    return (f'<div class="task"><div class="num">{{N}}</div><div class="b"><p>{text}</p>' +
            (f'<div class="hint">Подсказка: {hint}</div>' if hint else '') +
            f'<button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden>{ans}</div></div></div>')

# ---------- практика с файл ----------
def write_xlsx(F):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter
    os.makedirs(OUT + "files", exist_ok=True)
    wb = Workbook(); wb.remove(wb.active)
    for sh in F["sheets"]:
        ws = wb.create_sheet(sh["name"])
        for r in sh["rows"]: ws.append(list(r))
        if sh.get("header", True):
            for c in ws[1]:
                c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1D6F42"); c.alignment = Alignment(horizontal="center", wrap_text=True)
            ws.freeze_panes = "A2"
        for addr, color in sh.get("fill", {}).items():
            for row in ws[addr] if ":" in addr else [[ws[addr]]]:
                for c in row:
                    c.fill = PatternFill("solid", fgColor=color)
                    if c.font and c.font.color is not None and c.font.color.rgb in ("00FFFFFF", "FFFFFFFF"):
                        c.font = Font(bold=True, color="1A1A1A")  # светъл фон в заглавния ред – тъмен текст, за да се чете
        for addr, fmt in sh.get("fmt", {}).items():
            for row in ws[addr] if ":" in addr else [[ws[addr]]]:
                for c in row: c.number_format = fmt
        for addr in sh.get("bold", []): ws[addr].font = Font(bold=True)
        for i, col in enumerate(ws.columns, 1):
            w = max((len(str(c.value)) if c.value is not None and not str(c.value).startswith("=") else 8) for c in col)
            ws.column_dimensions[get_column_letter(i)].width = min(max(9, w + 2), 40)
            for c in col:
                if isinstance(c.value, (datetime.date, datetime.datetime)) and not c.number_format.startswith("d"):
                    c.number_format = "dd.mm.yyyy"
        for addr, w in sh.get("widths", {}).items(): ws.column_dimensions[addr].width = w
    from openpyxl.workbook.defined_name import DefinedName
    for nm, ref in F.get("names", []):  # имена с обхват „работна книга“
        wb.defined_names[nm] = DefinedName(nm, attr_text=ref)
    for sh in F["sheets"]:
        for nm, ref in sh.get("names", []):  # имена с обхват „лист“
            wb[sh["name"]].defined_names[nm] = DefinedName(nm, attr_text=ref)
    wb.calculation.fullCalcOnLoad = True
    wb.save(OUT + "files/" + F["name"])
    for name, text in F.get("extra", []):
        open(OUT + "files/" + name, "w", encoding="utf-8", newline="").write(text)

def praktika(F, alt):
    if "blocks" in F:  # няколко файла: [(файл, [задачи]), …]
        h, n = "", 0
        for B, tasks in F["blocks"]:
            write_xlsx(B)
            sheets = ', '.join(f'„{sh["name"]}“' for sh in B["sheets"])
            h += f'<h3 class="pr-h">{B["title"]}</h3><div class="dl"><div class="ic">📗</div><div class="tx"><b>{B["name"]}</b><small>Листове: {sheets}. {B.get("about", "")}</small></div><a class="btn" href="files/{B["name"]}" download>⬇ Изтегли</a></div>'
            for t in tasks: n += 1; h += t.replace('{N}', str(n), 1)
        return f'''<section class="band{" alt" if alt else ""}" id="praktika">
  <div class="wrap" style="max-width:900px">
    <h2>Практика с файлове в Excel</h2>
    <p class="muted">{F.get("intro", "Изтегли файловете, отвори ги в Excel и реши задачите. Отговорите са пресметнати за данните във файловете – сравни своя резултат.")}</p>
    <div style="margin-top:18px">
{h}
    </div>
  </div>
</section>

'''
    write_xlsx(F)
    links = f'<a class="btn" href="files/{F["name"]}" download>⬇ Изтегли {F["name"]}</a>' + ''.join(
        f' <a class="btn ghost" href="files/{n}" download>⬇ {n}</a>' for n, _ in F.get("extra", []))
    sheets = ', '.join(f'„{sh["name"]}“' for sh in F["sheets"])
    ts = ''.join(t.replace('{N}', str(i + 1), 1) for i, t in enumerate(F["tasks"]))
    return f'''<section class="band{" alt" if alt else ""}" id="praktika">
  <div class="wrap" style="max-width:900px">
    <h2>Практика с файл в Excel</h2>
    <p class="muted">Изтегли файла, отвори го в Excel и реши задачите. Отговорите са пресметнати за данните във файла – сравни своя резултат.</p>
    <div class="dl"><div class="ic">📗</div><div class="tx"><b>{F["title"]}</b><small>Листове: {sheets}. {F.get("about", "")}</small></div>{links}</div>
    <div style="margin-top:18px">
{ts}
    </div>
  </div>
</section>

'''

# ---------- страницата ----------
HEAD = '''<!DOCTYPE html>
<html lang="bg">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="icon" type="image/svg+xml" href="../../icons/danni.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@600;800;900&family=Nunito+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700&family=JetBrains+Mono:wght@700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../interaktivni/ip-urok.css?v=20261232">
<link rel="stylesheet" href="../../urok-format.css?v=20261205">
<link rel="stylesheet" href="danni.css?v={vcss}">
<link rel="stylesheet" href="../../footer.css?v=20261128">
</head>
<body>
<script src="../../site-top.js?v=20261203f"></script>
'''
FOOT = '''<footer class="site-footer">
  <div class="sf-inner">
    <div class="sf-top">
      <div class="sf-brand">
        <div class="sf-logo" aria-hidden="true">&lt;/&gt;</div>
        <div class="sf-brand-text">
          <div class="sf-name">IT Зона</div>
          <div class="sf-tagline">Образователен портал по информационни технологии</div>
        </div>
      </div>
      <ul class="sf-links" aria-label="Навигация във футъра">
        <li><a href="https://itzona.github.io/">Начало</a></li>
        <li><a href="../../6-klas/index.html">6. клас</a></li>
        <li><a href="../../7-klas/index.html">7. клас</a></li>
        <li><a href="../../9-klas/index.html">9. клас</a></li>
        <li><a href="../../10-klas/index.html">10. клас</a></li>
        <li><a href="../../11-klas/index.html">11. клас</a></li>
        <li><a href="../../12-klas/index.html">12. клас</a></li>
      </ul>
    </div>
    <div class="sf-copy">© 2026 IT Зона · Учебни материали с образователна цел</div>
  </div>
</footer>
'''
QUIZJS = '''<script src="../../interaktivni/ip-urok.js?v=20261127"></script>
<script>
/* Тест: верен или грешен отговор и обяснение веднага след избора */
(function(){const form=document.getElementById("quiz"),sc=document.getElementById("score");if(!form)return;
  const upd=()=>{const n=form.querySelectorAll(".qz.answered").length,ok=form.querySelectorAll(".qz.right").length;
    sc.textContent=n?`Верни: ${ok} от ${n} отговорени (общо ${QUIZ.length})`:""};
  form.addEventListener("change",e=>{const inp=e.target;if(inp.type!=="radio")return;
    const i=+inp.name.slice(1),q=QUIZ[i],box=inp.closest(".qz"),j=+inp.value,ok=j===q[2];
    box.querySelectorAll("input").forEach(x=>x.disabled=true);
    document.getElementById(`l${i}_${q[2]}`).classList.add("ok");if(!ok)document.getElementById(`l${i}_${j}`).classList.add("bad");
    const v=document.createElement("p");v.className="verdict "+(ok?"yes":"no");
    v.innerHTML=ok?"✔ Вярно!":`✘ Грешно. Верният отговор е: <b>${q[1][q[2]]}</b>`;
    box.querySelector(".why").before(v);box.classList.add("answered");if(ok)box.classList.add("right");upd()});
  document.getElementById("again").addEventListener("click",()=>{sc.textContent=""});
})();
</script>
<script src="../../totop.js?v=20261202c" defer></script>
</body>
</html>
'''

# Списък на уроците: (файл, кратко заглавие) – същият като P в danni.js
LESSONS = [
 ("urok-1-et-osnovni.html", "Електронни таблици – основни функционални характеристики"),
 ("urok-2-spravki.html", "Изготвяне на справки: сортиране, филтриране, междинни суми"),
 ("urok-3-logicheski-funkcii.html", "Логически функции, вложен IF и CHOOSE в Excel"),
 ("urok-4-uslovno-formatirane.html", "Условно форматиране"),
 ("urok-5-imena-na-oblasti.html", "Имена на области и приложения"),
 ("urok-6-tarsene-i-prepratki.html", "Функции за търсене и препратки. Връзки между листове"),
 ("urok-7-zashtita.html", "Защита на данните в електронни таблици"),
 ("urok-8-obobshtavashti-tablici.html", "Обобщаващи таблици и диаграми"),
 ("urok-9-finansovi-funkcii.html", "Вградени функции за финансови данни"),
 ("urok-10-statisticheski-funkcii.html", "Вградени функции за статистически данни"),
 ("urok-11-scenarii.html", "Сценарии: какво ще стане, ако…"),
 ("urok-12-vanshni-iztochnici.html", "Четене на данни от външни източници"),
 ("urok-13-golemi-obemi.html", "Функции за работа с големи обеми от данни"),
 ("urok-14-slozhni-problemi.html", "Големи обеми от данни за решаване на сложни проблеми"),
 ("urok-15-test.html", "Обобщителен тест: електронни таблици за големи обеми от данни"),
]

def page(cur, L):
    f, short = LESSONS[cur]
    n = cur + 1
    words = L["words"]
    pos = [("6%", "8%"), ("64%", "2%"), ("76%", "44%"), ("0", "58%"), ("56%", "84%"), ("30%", "36%")]
    hart = ''.join(f'<span class="w" style="left:{pos[i][0]};top:{pos[i][1]}">{E(w)}</span>' for i, w in enumerate(words[:6]))
    out = HEAD.format(title=f'Урок {n}: {L.get("title", short)} – Обработка и анализ на данни, 11 клас', vcss=VCSS)
    if L.get("css"): out = out.replace('</head>', f'<style>\n{L["css"]}\n</style>\n</head>')
    out += f'''
<header class="hero xl">
  <div class="wrap">
    <div>
      <span class="tag">Урок {n} · Обработка и анализ на данни · 11 клас</span>
      <h1>{L.get("title", short)}</h1>
      <p>{L["desc"]}</p>
    </div>
    <div class="hart" aria-hidden="true"><div class="big">{L["big"]}</div>{hart}</div>
  </div>
</header>

<nav aria-label="Съдържание">
  <div class="wrap">
'''
    secs = L["sections"]  # (id, кратко име, заглавие, увод, вътрешност)
    if secs:
        out += '    <details><summary>Теория</summary><div class="menu">' + ''.join(f'<a href="#{s[0]}">{s[1]}</a>' for s in secs) + '</div></details>'
    out += ('<a href="#zadachi">Задачи</a>' if L.get("tasks") else '') + ('<a href="#praktika">Практика</a>' if L.get("file") else '') + '<a href="#test">Тест</a>\n  </div>\n</nav>\n\n<main>\n'
    k = 0
    for s in secs:
        sid, _, h2, intro, inner = s
        out += f'<section class="band{" alt" if k % 2 else ""}" id="{sid}">\n  <div class="wrap">\n    <h2>{h2}</h2>\n'
        if intro: out += f'    <p class="muted">{intro}</p>\n'
        out += inner + '\n  </div>\n</section>\n\n'
        k += 1
    if L.get("tasks"):
        ts = ''.join(t.replace('{N}', str(i + 1), 1) for i, t in enumerate(L["tasks"]))
        out += f'''<section class="band{" alt" if k % 2 else ""}" id="zadachi">
  <div class="wrap" style="max-width:900px">
    <h2>Задачи за упражнение</h2>
    <p class="muted">Опитайте да решите задачите сами – в тетрадка или в Excel, – преди да видите отговора.</p>
    <div style="margin-top:18px">
{ts}
    </div>
  </div>
</section>

'''
        k += 1
    if L.get("file"):
        out += praktika(L["file"], k % 2)
        k += 1
    q = L["quiz"]
    out += f'''<section class="band{" alt" if k % 2 else ""}" id="test">
  <div class="wrap" style="max-width:820px">
    <h2>{L.get("testh", "Тест: провери знанията си")}</h2>
    <p class="muted">{len(q)} въпроса. Щом избереш отговор, ще видиш дали е верен и защо. Накрая натисни „Провери“ за общия резултат.</p>
    <form id="quiz" style="margin-top:18px"></form>
    <div class="row"><button class="btn" id="check" type="button">Провери</button><button class="btn ghost" id="again" type="button">Започни отначало</button><span id="score" aria-live="polite"></span></div>
  </div>
</section>
</main>

'''
    prev = f'<a href="{LESSONS[cur-1][0]}"><small>← Урок {n-1}</small>{LESSONS[cur-1][1]}</a>' if cur > 0 else '<a href="index.html"><small>← Към модула</small>Обработка и анализ на данни</a>'
    nxt = f'<a class="nx" href="{LESSONS[cur+1][0]}"><small>Урок {n+1} →</small>{LESSONS[cur+1][1]}</a>' if cur + 1 < len(LESSONS) else '<a class="nx" href="index.html"><small>Към модула →</small>Всички уроци</a>'
    out += f'<section class="band"><div class="wrap pager">{prev}{nxt}</div></section>\n\n' + FOOT
    import random
    qq = []
    if not L.get("nobg"): q = [(BG.plain(a), [BG.plain(x) for x in b], c, BG.plain(d)) for a, b, c, d in q]
    for a, b, c, d in q:  # разбъркване на отговорите (стабилно), за да не е верният винаги на едно място
        idx = list(range(len(b))); random.Random(sum(map(ord, a))).shuffle(idx)
        qq.append([E(a), [E(b[i]) for i in idx], idx.index(c), E(d)])
    qj = json.dumps(qq, ensure_ascii=False)
    bg = json.dumps(L["bg"], ensure_ascii=False)
    out += f'''
<script>const CUR={cur};
/* плаващи думи във фона според темата */
window.LESSON_BG={bg};</script>
<script src="danni.js?v={VJS}"></script>
<script>
/* „Покажи отговора“ в задачите */
document.querySelector("main").addEventListener("click",e=>{{const b=e.target.closest(".task .tg");if(!b)return;const a=b.nextElementSibling;a.hidden=!a.hidden;b.textContent=a.hidden?"Покажи отговора":"Скрий отговора";b.setAttribute("aria-expanded",!a.hidden)}});
/* [въпрос, [отговори], индекс на верния (от 0), обяснение] */
const QUIZ={qj};
</script>
''' + QUIZJS
    if L.get("post"): out = L["post"](out)
    if not L.get("nobg"): out = BG.process(out)  # превод на командите, обяснение на съкращенията, речник
    if L.get("js"): out = out.replace('</body>', f'<script>\n{L["js"]}\n</script>\n</body>')
    open(OUT + f, "w").write(out)
    print("OK", f, len(out))

if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(__file__))
    for name in sys.argv[1:]:
        m = importlib.import_module(name)
        page(m.CUR, m.L)

def addto(L, sid, h, first=False):
    """добавя HTML (напр. xl(...)) в началото или края на раздел с id sid"""
    for i, s in enumerate(L["sections"]):
        if s[0] == sid:
            L["sections"][i] = s[:4] + ((h + s[4]) if first else (s[4] + h),)
            return
    raise KeyError(sid)

def num(x, d=2):
    """число по български: 1 234,56 → тук ползваме точка за десетичен знак, както в уроците"""
    s = f"{x:,.{d}f}".replace(",", " ")
    return s
