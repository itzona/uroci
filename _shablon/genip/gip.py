# Генератор на уроците „Интерактивни презентации“ за 11. клас – interaktivni/ip11-*.html.
# Пускане: cd _shablon/genip && python3 gip.py [u01 u12 …]   (без аргументи – всички уроци)
# Съдържанието на всеки урок е в uNN.py; списъкът с файловете и заглавията е в P на interaktivni/ip.js
# (третото поле там е номерът на урока в годишното разпределение). Интерактивните демонстрации са в interaktivni/ip11.js.
import html, json, sys, os, importlib, re
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "../../interaktivni/")
V = dict(ipjs_mod="20261210b", css="20261210d", js="20261210b", ip="20261232", ipjs="20261127", fmt="20261205", foot="20261128", top="20261203f", totop="20261202c")
E = lambda s: html.escape(s, quote=False)
OFF = 6  # урок 1 от програмата е P[7]

TYPES = {"НЗ": "Нови знания", "УПР": "Упражнение", "ПК": "Представяне и оценяване", "ОС": "Обобщение"}

# ---------- съдържание ----------
def card(c, title, body): return f'<div class="card fn {c}"><h3>{title}</h3>{body}</div>'
def grid(*cs):
    g = ";grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr))" if len(cs) % 4 == 0 else ""
    return f'<div class="grid" style="margin-top:20px{g}">' + ''.join(cs) + '</div>'
def grid2(a, b): return f'<div class="grid2" style="margin-top:18px"><div>{a}</div><div>{b}</div></div>'
def mid(*cs): return '<div class="mid stack2">' + ''.join(cs) + '</div>'
def fx(code, small=""): return f'<div class="fx"><code>{E(code)}</code>' + (f'<small>{small}</small>' if small else '') + '</div>'
def tip(t): return f'<div class="tip">{t}</div>'
def note(t): return f'<p class="note">{t}</p>'
def ex(title, body): return f'<div class="ex"><b class="t">{title}</b>{body}</div>'
def box(i, style="margin-top:16px"): return f'<div id="{i}" style="{style}"></div>'
def ul(*xs): return '<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
def ol(*xs): return '<ol>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ol>'
def table(head, rows, cls="stack"):
    return (f'<div class="scroll"><table class="{cls}"><thead><tr>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr></thead><tbody>' +
            ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in rows) + '</tbody></table></div>')
def path(*xs):
    """път в менютата: path("Animations|Анимации", "Trigger|Тригер") → Анимации (Animations) → Тригер (Trigger)"""
    out = []
    for x in xs:
        if "|" in x:
            en, bg = x.split("|", 1); out.append(f'<b>{bg}</b> ({en})')
        else: out.append(f'<b>{x}</b>')
    return '<span class="mp">' + ' → '.join(out) + '</span>'
def cmd(en, bg): return f'<b>{bg}</b> ({en})'

def slide(title, body="", cls="", cap=""):
    """схематичен слайд 16:9; cls: good / bad / dark …; cap – надпис под слайда"""
    s = f'<div class="sl {cls}"><div class="sl-in">' + (f'<h4>{title}</h4>' if title else '') + body + '</div></div>'
    return f'<figure class="slf">{s}' + (f'<figcaption>{cap}</figcaption>' if cap else '') + '</figure>'

def pair(title, intro, bad, good, why_bad=(), why_good=()):
    """визуален пример „лошо – добре“: bad и good са (заглавие, съдържание[, допълнителен клас]) на схематичен слайд"""
    def side(sl, cls, lab, why):
        c = f'<b class="{"no" if cls == "bad" else "ok"}">{lab}</b>'
        if isinstance(sl, str):  # готов HTML (напр. няколко малки слайда) с рамка в цвета на оценката
            return f'<figure class="slf"><div class="seq {cls}">{sl}</div><figcaption>{c}</figcaption></figure>' + (ul(*why) if why else "")
        return slide(sl[0], sl[1], (cls + " " + (sl[2] if len(sl) > 2 else "")).strip(), c) + (ul(*why) if why else "")
    return (f'<div class="vx"><h3>{title}</h3>' + (f'<p>{intro}</p>' if intro else '') +
            f'<div class="pair"><div>{side(bad, "bad", "✘ Лошо", why_bad)}</div><div>{side(good, "good", "✔ Добре", why_good)}</div></div></div>')

def task(text, hint, ans):
    return ('<div class="task"><div class="num">{N}</div><div class="b"><p>' + text + '</p>' +
            (f'<div class="hint">Подсказка: {hint}</div>' if hint else '') +
            f'<button class="btn ghost tg" type="button" aria-expanded="false">Покажи отговора</button><div class="ans" hidden>{ans}</div></div></div>')

def goal(title, text, meta=("1 учебен час", "индивидуално")):
    return f'<div class="goal"><h3>{title}</h3><p>{text}</p><div class="time">' + ''.join(f'<span>{m}</span>' for m in meta) + '</div></div>'

def steps(*xs): return '<ol class="req">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ol>'

def crit(rows, total=True):
    """критерии за оценяване: [(критерий, точки), …]"""
    s = sum(p for _, p in rows)
    return ('<div class="scroll"><table class="crit"><thead><tr><th>Критерий</th><th>Точки</th></tr></thead><tbody>' +
            ''.join(f'<tr><td>{c}</td><td>{p}</td></tr>' for c, p in rows) +
            (f'<tr><td><b>Общо</b></td><td><b>{s}</b></td></tr>' if total else '') + '</tbody></table></div>')

def js_obj(o): return json.dumps(o, ensure_ascii=False)

# ---------- страница ----------
def plist():
    js = open(os.path.join(OUT, "ip.js"), encoding="utf-8").read()
    body = js[js.index("const P=[") + len("const P="):]
    body = body[:body.index("\n];") + 3]
    return json.loads(body.rstrip(";"))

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
LEFT = ["left:6%;top:8%", "left:64%;top:2%", "left:74%;top:44%", "left:0;top:58%", "left:56%;top:84%", "left:4%;top:86%"]

def build(m):
    P = plist(); n = m.CUR; cur = OFF + n
    f, title, lab = P[cur]
    typ = TYPES[m.TYPE]
    tag = f"Урок {n} · {typ} · 11 клас"
    words = ''.join(f'<span class="w" style="{LEFT[i]}">{E(w)}</span>' for i, w in enumerate(m.WORDS[:6]))
    secs = m.SECTIONS  # [(id, етикет, html[, заглавие, увод])]
    navl = ''.join(f'<a href="#{s[0]}">{s[1]}</a>' for s in secs)
    tasks = getattr(m, "TASKS", [])
    if tasks: navl += '<a href="#zadachi">Задачи</a>'
    quiz = getattr(m, "QUIZ", [])
    if quiz: navl += '<a href="#test">Тест</a>'
    main = ''
    for k, s in enumerate(secs):
        alt = " alt" if k % 2 else ""
        th = s[3] if len(s) > 3 and s[3] else s[1]
        intro = f'\n    <p class="muted">{s[4]}</p>' if len(s) > 4 and s[4] else ''
        main += f'<section class="band{alt}" id="{s[0]}">\n  <div class="wrap">\n    <h2>{th}</h2>{intro}\n{s[2]}\n  </div>\n</section>\n'
    k = len(secs)
    if tasks:
        alt = " alt" if k % 2 else ""; k += 1
        main += (f'<section class="band{alt}" id="zadachi">\n  <div class="wrap" style="max-width:900px">\n    <h2>Задачи за упражнение</h2>\n'
                 '    <p class="muted">Опитай да решиш задачите сам, преди да видиш отговора.</p>\n    <div style="margin-top:18px">\n' +
                 '\n'.join(t.replace("{N}", str(i + 1)) for i, t in enumerate(tasks)) + '\n    </div>\n  </div>\n</section>\n')
    if quiz:
        alt = " alt" if k % 2 else ""
        main += (f'<section class="band{alt}" id="test">\n  <div class="wrap" style="max-width:820px">\n    <h2>{getattr(m, "QUIZ_TITLE", "Тест: провери знанията си")}</h2>\n'
                 f'    <p class="muted">{len(quiz)} въпроса. Щом избереш отговор, ще видиш дали е верен и защо. Накрая натисни „Провери“ за общия резултат.</p>\n'
                 '    <form id="quiz" style="margin-top:18px"></form>\n    <div class="row"><button class="btn" id="check" type="button">Провери</button><button class="btn ghost" id="again" type="button">Започни отначало</button><span id="score" aria-live="polite"></span></div>\n  </div>\n</section>\n')
    # предишен / следващ урок от програмата за 11. клас
    def pl(i, cls_, arrow):
        p = P[i]
        return f'<a{cls_} href="{p[0]}"><small>{arrow[0]}Урок {p[2]}{arrow[1]}</small>{E(p[1])}</a>'
    pager = (pl(cur - 1, '', ('← ', '')) if n > 1 else '<a href="11-klas.html"><small>← Начало</small>Интерактивни презентации</a>') + \
            (pl(cur + 1, ' class="nx"', ('', ' →')) if n < 36 else '<a class="nx" href="11-klas.html"><small>Начало →</small>Интерактивни презентации</a>')
    for q in quiz: assert 0 <= q[2] < len(q[1]), (m.__name__, q[0])
    qz = json.dumps([[qesc(q[0]), [qesc(a) for a in q[1]], q[2], qesc(q[3])] for q in quiz], ensure_ascii=False)
    js = getattr(m, "JS", "")
    doc = f'''<!DOCTYPE html>
<html lang="bg">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Урок {n}: {E(title)} – Интерактивни презентации, 11 клас</title>
<meta name="description" content="{E(m.DESC)}">
<link rel="icon" type="image/svg+xml" href="../icons/interaktivni.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@600;800;900&family=Nunito+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700&family=JetBrains+Mono:wght@700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="ip-urok.css?v={V["ip"]}">
<link rel="stylesheet" href="../urok-format.css?v={V["fmt"]}">
<link rel="stylesheet" href="ip11.css?v={V["css"]}">
<link rel="stylesheet" href="../footer.css?v={V["foot"]}">
</head>
<body>
<script src="../site-top.js?v={V["top"]}"></script>
<!-- Генерирано от _shablon/genip/{m.__name__}.py – промените се правят там. -->

<header class="hero xl">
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

{footer("../")}

<script>const CUR={cur};</script>
<script src="ip.js?v={V["ipjs_mod"]}"></script>
<script src="ip11.js?v={V["js"]}"></script>
<script>
{{
{js}
}}
document.addEventListener("click",e=>{{const b=e.target.closest(".task .tg");if(!b)return;const a=b.nextElementSibling;a.hidden=!a.hidden;b.textContent=a.hidden?"Покажи отговора":"Скрий отговора";b.setAttribute("aria-expanded",!a.hidden)}});
/* [въпрос, [отговори], индекс на верния (от 0), обяснение] */
const QUIZ={qz};
</script>
<script src="ip-urok.js?v={V["ipjs"]}"></script>
{QUIZJS if quiz else ""}
<script src="../totop.js?v={V["totop"]}" defer></script>
</body>
</html>
'''
    assert not re.search(r'<h[1-4][^>]*>[^<]*[\U0001F300-\U0001FAFF]', doc), m.__name__ + ": емоджи в заглавие"
    open(os.path.join(OUT, f), "w", encoding="utf-8").write(doc)
    print("✔", f)

if __name__ == "__main__":
    sys.path.insert(0, D)
    names = sys.argv[1:] or sorted(n[:-3] for n in os.listdir(D) if re.fullmatch(r'u\d\d\.py', n))
    for n in names: build(importlib.import_module(n))
