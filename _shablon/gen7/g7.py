# Генератор на уроците за 7. клас (КМИТ) – 7-klas/kmit/. Пускане: cd _shablon/gen7 && python3 g7.py [t08 p16 …]
# Без аргументи генерира всички уроци. Съдържанието е във файловете tNN.py (таблични данни) и pNN.py (Python).
# Изходът на примерите с Python (data-out) се изчислява, като кодът се изпълни тук (освен ако има input()).
import html, json, sys, os, importlib, subprocess, re
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "../../7-klas/kmit/")
V = dict(js="20261212a", css="20261213gl", mk="20261230", mkjs="20261230", ip="20261232", ipjs="20261127", foot="20261128", top="20261203f", totop="20261202c")
E = lambda s: html.escape(s, quote=False)
sys.path.insert(0, os.path.join(D, "../gen")); import bg as BG  # превод на командите, съкращения, речник (общо с 11. клас)
EQ = lambda s: html.escape(s, quote=True)

# ---------- съдържание ----------
def card(c, title, body): return f'<div class="card fn {c}"><h3>{title}</h3>{body}</div>'
def grid(*cs): return '<div class="grid" style="margin-top:20px">' + ''.join(cs) + '</div>'
def grid2(a, b): return f'<div class="grid2" style="margin-top:18px"><div>{a}</div><div>{b}</div></div>'
def mid(*cs): return '<div class="mid stack2">' + ''.join(cs) + '</div>'
def fx(code, small=""): return f'<div class="fx"><code>{E(code)}</code>' + (f'<small>{small}</small>' if small else '') + '</div>'
def tip(t): return f'<div class="tip">{t}</div>'
def note(t): return f'<p class="note">{t}</p>'
def ex(title, body): return f'<div class="ex"><b class="t">{title}</b>{body}</div>'
def box(i, style="margin-top:14px"): return f'<div id="{i}" style="{style}"></div>'
def ul(*xs): return '<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
def ol(*xs): return '<ol>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ol>'
def table(head, rows): return ('<div class="scroll"><table class="stack"><thead><tr>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr></thead><tbody>' +
            ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in rows) + '</tbody></table></div>')

def sheet(head, rows, hl=(), title="", r0=1):
    """статична електронна таблица: head – заглавният ред (ред 1), rows – данните; hl – клетки за открояване ("B3")."""
    L = lambda i: chr(65 + i)
    num = lambda s: re.fullmatch(r'-?\d+([.,]\d+)?( ?(лв\.?|€|%|°C|мм|кг|км))?', str(s)) is not None
    h = (f'<div class="k7t">{title}</div>' if title else '') + '<div class="scroll"><table class="k7s"><thead><tr><th class="rn"></th>' + ''.join(f'<th class="cl">{L(i)}</th>' for i in range(len(head))) + '</tr></thead><tbody>'
    def row(r, n, hdr=False):
        o = ('<tr class="hdr">' if hdr else '<tr>') + f'<th class="rn">{n}</th>'
        for i, c in enumerate(r):
            s = str(c); cls = []
            if s.startswith('='): cls.append('f')
            elif num(s) and not hdr: cls.append('n')
            if f'{L(i)}{n}' in hl: cls.append('sel')
            o += f'<td class="{" ".join(cls)}">{E(s)}</td>' if cls else f'<td>{E(s)}</td>'
        return o + '</tr>'
    if head: h += row(head, r0, True)
    for k, r in enumerate(rows): h += row(r, k + r0 + 1)
    return '<div class="k7box">' + h + '</tbody></table></div></div>'

def pyc(code, title="Python", notes=()):
    """код с номера на редовете; notes – [("1-2", "обяснение"), …]"""
    s = f'<pre class="pyc" data-title="{EQ(title)}">\n{E(code.strip(chr(10)))}\n</pre>'
    if notes: s += '<ol class="lx">' + ''.join(f'<li data-l="{a}">{b}</li>' for a, b in notes) + '</ol>'
    return s

def runpy(code):
    r = subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True, timeout=10)
    if r.returncode: raise SystemExit("Грешка в пример:\n" + code + "\n" + r.stderr)
    return r.stdout.rstrip()

def py(code, title="Опитай сам – можеш да променяш кода", out=None):
    code = code.strip("\n")
    if out is None and "input(" not in code: out = runpy(code)
    o = f' data-out="{EQ(out)}"' if out else ''
    return f'<div class="py" data-title="{EQ(title)}"{o}>\n{E(code)}\n</div>'

def task(text, hint, ans):
    """ans: низ, започващ с '=' (формула) или 'код:' (код), или готов HTML"""
    if isinstance(ans, str) and ans.startswith('='): ans = fx(ans)
    elif isinstance(ans, str) and ans.startswith('код:'): ans = f'<pre class="pyc" data-title="Решение">\n{E(ans[4:].strip(chr(10)))}\n</pre>'
    return ('<div class="task"><div class="num">{N}</div><div class="b"><p>' + text + '</p>' +
            (f'<div class="hint">Подсказка: {hint}</div>' if hint else '') +
            f'<button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden>{ans}</div></div></div>')

def goal(title, text, meta=("1 учебен час", "индивидуално")):
    return f'<div class="goal"><h3>{title}</h3><p>{text}</p><div class="time">' + ''.join(f'<span>{m}</span>' for m in meta) + '</div></div>'

def steps(*xs):
    return '<ol class="req">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ol>'


def xlsx(name, head, rows, title=None, widths=None):
    """записва файл с данни за упражнението в 7-klas/kmit/files/ и връща бутон за изтегляне.
    Числата (и текст като 4,5) се записват като числа; клетки, започващи с '=', са формули."""
    return xlsx_book(name, [("Данни", title, head, rows, widths)])

def xlsx_book(name, sheets, label=None):
    """книга с няколко листа: sheets = [(име на листа, заглавие или None, head, rows[, widths]), …].
    При заглавие то е в A1, а таблицата започва от ред 3."""
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
    os.makedirs(os.path.join(OUT, "files"), exist_ok=True)
    wb = Workbook(); wb.remove(wb.active)
    for sh in sheets:
        sname, title, head, rows = sh[:4]; widths = sh[4] if len(sh) > 4 else None
        ws = wb.create_sheet(sname)
        r0 = 1
        if title: ws.cell(1, 1, title).font = Font(bold=True, size=14); r0 = 3
        for j, h in enumerate(head):
            c = ws.cell(r0, j + 1, h); c.font = Font(bold=True)
            if len(sheets) > 1: c.fill = PatternFill("solid", fgColor="DBEAFE")
        for i, r in enumerate(rows):
            for j, v in enumerate(r):
                if isinstance(v, str) and re.fullmatch(r'-?\d+([.,]\d+)?', v): v = float(v.replace(',', '.')) if re.search('[.,]', v) else int(v)
                ws.cell(r0 + 1 + i, j + 1, v)
        for j in range(len(head)):
            w = (widths or {}).get(j) or max(len(str(head[j])), *(len(str(r[j])) for r in rows if j < len(r))) + 3
            ws.column_dimensions[chr(65 + j)].width = w
    wb.save(os.path.join(OUT, "files", name))
    return f'<p><a class="btn" href="files/{name}" download>{label or "Изтегли файла " + name}</a></p>'

# ---------- страница ----------
SEC = {8: ("Обработка на таблични данни", "s8"), 15: ("Компютърно моделиране с Python", "s15")}
POS = [(0, "Преговор и входно ниво"), (2, "Компютърна система"), (6, "Текстообработка"), (11, "Обработка на таблични данни"), (19, "Компютърно моделиране с Python"), (28, "Компютърно моделиране с JavaScript")]
LEFT = ["left:6%;top:8%", "left:64%;top:2%", "left:74%;top:44%", "left:0;top:58%", "left:56%;top:84%", "left:4%;top:86%"]

def P():
    js = open(os.path.join(OUT, "kmit.js"), encoding="utf-8").read()
    body = js[js.index("const P=["):js.index("]];") + 2]
    return json.loads(body[len("const P="):])

def footer(pre):
    links = [("https://itzona.github.io/", "Начало"), (pre + "6-klas/index.html", "6. клас"), (pre + "7-klas/index.html", "7. клас"), (pre + "9-klas/index.html", "9. клас"),
             (pre + "10-klas/index.html", "10. клас"), (pre + "11-klas/index.html", "11. клас"), (pre + "12-klas/index.html", "12. клас")]
    return ('<footer class="site-footer">\n  <div class="sf-inner">\n    <div class="sf-top">\n      <div class="sf-brand">\n        <div class="sf-logo" aria-hidden="true">&lt;/&gt;</div>\n'
            '        <div class="sf-brand-text">\n          <div class="sf-name">IT Зона</div>\n          <div class="sf-tagline">Образователен портал по информационни технологии</div>\n        </div>\n      </div>\n'
            '      <ul class="sf-links" aria-label="Навигация във футъра">\n' + ''.join(f'        <li><a href="{h}">{t}</a></li>\n' for h, t in links) +
            '      </ul>\n    </div>\n    <div class="sf-copy">© 2026 IT Зона · Учебни материали с образователна цел</div>\n  </div>\n</footer>')

QUIZJS = '''<script>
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
</script>'''

def qesc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def build(m):
    plist = P(); cur = m.CUR; f, title, lab = plist[cur]
    sec_name = [n for i, n in POS if i <= cur][-1]
    cls = "s8" if 11 <= cur <= 18 else "s15"
    isTest = lab == "Т"
    num = "" if isTest else f"Урок {lab} · "
    tag = getattr(m, "TAG", f"{num}{sec_name} · 7 клас")
    words = ''.join(f'<span class="w" style="{LEFT[i]}">{E(w)}</span>' for i, w in enumerate(m.WORDS[:6]))
    secs = m.SECTIONS  # [(id, label, html, alt?)]
    theory = [s for s in secs if not s[0].startswith("_")]
    extra = getattr(m, "NAV_EXTRA", [])
    navl = ''
    if len(theory) > 1 and not isTest:
        navl = '<details><summary>Теория</summary><div class="menu">' + ''.join(f'<a href="#{s[0]}">{s[1]}</a>' for s in theory) + '</div></details>'
    else:
        navl = ''.join(f'<a href="#{s[0]}">{s[1]}</a>' for s in theory)
    navl += ''.join(f'<a href="#{i}">{t}</a>' for i, t in extra)
    tasks = getattr(m, "TASKS", [])
    if tasks: navl += '<a href="#zadachi">Задачи</a>'
    quiz = getattr(m, "QUIZ", [])
    if quiz: navl += '<a href="#test">Тест</a>'
    main = ''
    for k, s in enumerate(secs):
        sid = s[0].lstrip("_"); alt = " alt" if k % 2 else ""
        title_h = s[3] if len(s) > 3 and s[3] else s[1]
        intro = f'<p class="muted">{s[4]}</p>' if len(s) > 4 and s[4] else ''
        main += f'<section class="band{alt}" id="{sid}">\n  <div class="wrap">\n    <h2>{title_h}</h2>\n    {intro}\n{s[2]}\n  </div>\n</section>\n'
    k = len(secs)
    if tasks:
        alt = " alt" if k % 2 else ""; k += 1
        main += (f'<section class="band{alt}" id="zadachi">\n  <div class="wrap" style="max-width:900px">\n    <h2>Задачи за упражнение</h2>\n'
                 '    <p class="muted">Опитай да решиш задачите сам, преди да видиш отговора.</p>\n    <div style="margin-top:18px">\n' +
                 '\n'.join(t.replace("{N}", str(i + 1)) for i, t in enumerate(tasks)) + '\n    </div>\n  </div>\n</section>\n')
    if quiz:
        alt = " alt" if k % 2 else ""
        main += (f'<section class="band{alt}" id="test">\n  <div class="wrap" style="max-width:820px">\n    <h2>{"Тест" if isTest else "Тест: провери знанията си"}</h2>\n'
                 f'    <p class="muted">{len(quiz)} въпроса. Щом избереш отговор, ще видиш дали е верен и защо. Накрая натисни „Провери“ за общия резултат.</p>\n'
                 '    <form id="quiz" style="margin-top:18px"></form>\n    <div class="row"><button class="btn" id="check" type="button">Провери</button><button class="btn ghost" id="again" type="button">Започни отначало</button><span id="score" aria-live="polite"></span></div>\n  </div>\n</section>\n')
    # предишен / следващ готов урок
    ready = [i for i, p in enumerate(plist) if p[0]]
    j = ready.index(cur)
    def pl(i, cls_, arrow):
        p = plist[i]; lb = "Тест" if p[2] == "Т" else f"Урок {p[2]}"
        return f'<a{cls_} href="{p[0]}"><small>{arrow[0]}{lb}{arrow[1]}</small>{E(p[1])}</a>'
    pager = (pl(ready[j - 1], '', ('← ', '')) if j > 0 else '<span></span>') + (pl(ready[j + 1], ' class="nx"', ('', ' →')) if j + 1 < len(ready) else '')
    quiz = [(BG.plain(q[0]), [BG.plain(a) for a in q[1]], q[2], BG.plain(q[3])) for q in quiz]
    qz = json.dumps([[qesc(q[0]), [qesc(a) for a in q[1]], q[2], qesc(q[3])] for q in quiz], ensure_ascii=False)
    js = getattr(m, "JS", "")
    doc = f'''<!DOCTYPE html>
<html lang="bg">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{"" if isTest else f"Урок {lab}: "}{E(title)} – КМИТ, 7 клас</title>
<link rel="icon" type="image/svg+xml" href="../../icons/7-klas.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@600;800;900&family=Nunito+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700&family=JetBrains+Mono:wght@700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../interaktivni/ip-urok.css?v={V["ip"]}">
<link rel="stylesheet" href="../../urok-format.css?v=20261205">
<link rel="stylesheet" href="../../interaktivni/mk.css?v={V["mk"]}">
<link rel="stylesheet" href="kmit.css?v={V["css"]}">
<link rel="stylesheet" href="../../footer.css?v={V["foot"]}">
</head>
<body class="{cls}">
<script src="../../site-top.js?v={V["top"]}"></script>
<!-- Генерирано от _shablon/gen7/{m.__name__}.py – промените се правят там. -->

<header class="hero xl {cls}">
  <div class="wrap">
    <div>
      <span class="tag">{tag}</span>
      <h1>{E(title)}</h1>
      <p>{m.DESC}</p>
    </div>
    <div class="hart" aria-hidden="true"><div class="big">{getattr(m, "BIG", "💡")}</div>{words}</div>
  </div>
</header>

<nav aria-label="Съдържание">
  <div class="wrap">
    {navl}
  </div>
</nav>

<main>
{main}</main>

<section class="band"><div class="wrap pager">{pager}</div></section>

{footer("../../")}

<script>const CUR={cur};</script>
<script src="kmit.js?v={V["js"]}"></script>
<script src="../../interaktivni/mk.js?v={V["mkjs"]}"></script>
<script>
{{
{js}
IT.init();MK.init();
}}
document.addEventListener("click",e=>{{const b=e.target.closest(".task .tg");if(!b)return;const a=b.nextElementSibling;a.hidden=!a.hidden;b.textContent=a.hidden?"Покажи отговора":"Скрий отговора";b.setAttribute("aria-expanded",!a.hidden)}});
/* [въпрос, [отговори], индекс на верния (от 0), обяснение] */
const QUIZ={qz};
</script>
<script src="../../interaktivni/ip-urok.js?v={V["ipjs"]}"></script>
{QUIZJS if quiz else ""}
<script src="../../totop.js?v={V["totop"]}" defer></script>
</body>
</html>
'''
    doc = BG.process(doc)
    open(os.path.join(OUT, f), "w", encoding="utf-8").write(doc)
    print("✔", f)

if __name__ == "__main__":
    sys.path.insert(0, D)
    names = sys.argv[1:] or sorted(n[:-3] for n in os.listdir(D) if re.fullmatch(r'[tp]\d\d\w*\.py', n))
    for n in names: build(importlib.import_module(n))
