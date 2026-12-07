# -*- coding: utf-8 -*-
"""Добавя български превод към английските надписи в уроците по обработка на данни (11-klas/danni).
Употреба: python3 _danni/prevod.py 11-klas/danni/urok-*.html
Скриптът се пуска върху файлове без превод (разпознава class="tr-bg" и ги пропуска).
"""
import re, sys, json, html
sys.path.insert(0, __file__.rsplit('/',1)[0])
from rechnik import UI, FN, ERR

W = r"A-Za-z0-9_"
def alt(keys):
    return "|".join(re.escape(k) for k in sorted(keys, key=len, reverse=True))
# UI: дума/фраза с граници; FN: главни букви, без продължение с .X; ERR: с #
RX = re.compile(
    r"(?P<err>(?:%s))|(?<![%s.#])(?P<fn>(?:%s))(?![%s]|\.[A-Z])|(?<![%s.#])(?P<ui>(?:%s))(?![%s])"
    % (alt(ERR), W, alt(FN), W, W, alt(UI), W))

VOID = {'br','img','input','meta','link','hr','col','source','wbr'}
SKIP_TAGS = {'script','style','code','kbd','button','title','h1','nav','footer','svg','textarea','pre'}
SKIP_CLS = re.compile(r'\b(hart|tag|pager|xl-f|xl-nb|xl-fx|xl-title|xl-sheets|xl-m|k|num|site-footer)\b')
MOCK_CLS = re.compile(r'\b(xlw|xdw|xl-grid)\b')
BOX_CLS = re.compile(r'\b(task|card|tip|ex|dl|xlw|xdw|grid2|hint)\b')

def fn_note(name, short=False):
    en, bg = FN[name]
    return "(англ. %s – „%s“)" % (en, bg)
def err_note(name):
    en, bg = ERR[name]
    return "(англ. %s – „%s“)" % (en, bg)

def already_glossed(text, end):
    # вече има превод в скоби веднага след думата, напр. „Custom List (потребителски…)“
    return re.match(r"\s*\(\s*[А-Яа-я„]", text[end:]) is not None

def wrapped_in_parens(text, s, e):
    if text[s:e] in ('Select All',): return False
    # „обединени (Merge) клетки“ – английското вече е превод на българското
    before = text[:s].rstrip()
    return (before.endswith('(') and text[e:].lstrip().startswith(')')
            and re.search(r'[А-Яа-я„“]\W*$', before[:-1].rstrip()) is not None)

def process_text(t, ctx, seen_box, seen_fn, avoid=''):
    """t – суров HTML текст (с ентитита). ctx: 'mock' или 'prose'."""
    raw = html.unescape(t)
    if ctx == 'mock' and raw.strip().startswith('='):
        return t
    out, pos = [], 0
    # работим върху суровия текст, но пазим ентититата: заменяме само в unescaped и после escape-ваме
    res = []
    for m in RX.finditer(raw):
        s, e = m.span()
        word = m.group(0)
        if ctx == 'prose' and (wrapped_in_parens(raw, s, e) or already_glossed(raw, e)):
            continue
        note = None
        if ctx == 'mock':
            if m.group('ui'):
                note = '<small class="tr-bg">%s</small>' % UI[word]
            elif m.group('fn'):
                if raw[e:e+1] == '(': continue
                note = '<small class="tr-bg">%s</small>' % FN[word][1]
            else:
                note = '<small class="tr-bg">%s</small>' % ERR[word][1]
        else:
            if m.group('ui'):
                if word in seen_box: continue
                # в теста: преводът не бива да подсказва верния отговор
                if avoid and any(w[:4] in avoid for w in re.findall(r'[а-я]{4,}', UI[word].lower())): continue
                seen_box.add(word)
                note = ' <span class="tr-bg">(%s)</span>' % UI[word]
            elif m.group('fn'):
                # във формула (=SUM(…) или SUM(…)) не се вмъква нищо
                if raw[e:e+1] == '(' or raw[:s].rstrip().endswith('='): continue
                if word in seen_fn: continue
                seen_fn.add(word)
                note = ' <span class="tr-bg">%s</span>' % fn_note(word)
            else:
                if word in seen_fn: continue
                seen_fn.add(word)
                # грешката може да е последвана от ! или ?
                note = ' <span class="tr-bg">%s</span>' % err_note(word)
        if ctx == 'mock':
            # „Column:“ и „Cell Values ▾“ – преводът идва след двоеточието/стрелката
            mm = re.match(r'\s*[:▾…]+', raw[e:])
            if mm: e += len(mm.group(0))
        res.append((e, note))
    if not res: return t
    # вмъкваме бележките в оригиналния (escape-нат) текст: намираме съответната позиция
    # преобразуваме позиции raw→t
    mp = []  # raw index -> t index
    i = 0
    while i < len(t):
        if t[i] == '&':
            m = re.match(r'&(#\d+|#x[0-9a-fA-F]+|[A-Za-z]+);', t[i:])
            if m:
                mp.append(i); i += len(m.group(0)); continue
        mp.append(i); i += 1
    mp.append(len(t))
    out, last = [], 0
    for e, note in res:
        ti = mp[e]
        # не разделяй „Data → Sort“… просто вмъкни след думата; ако след нея има „!“/„?“ на грешка – след тях
        out.append(t[last:ti]); out.append(note); last = ti
    out.append(t[last:])
    return ''.join(out)

TOK = re.compile(r'<!--.*?-->|<[^>]+>|[^<]+', re.S)
TAGRX = re.compile(r'<\s*(/)?\s*([a-zA-Z0-9]+)([^>]*)>', re.S)

def process_html(src):
    stack = []  # (tag, cls, boxid)
    out = []
    seen = {}   # box id -> set
    sec_fn = {}  # section id -> set
    box_counter = [0]
    for tk in TOK.finditer(src):
        tok = tk.group(0)
        if tok.startswith('<!--'):
            out.append(tok); continue
        m = TAGRX.match(tok) if tok.startswith('<') else None
        if m:
            close, tag, rest = m.group(1), m.group(2).lower(), m.group(3)
            if close:
                while stack:
                    x = stack.pop()
                    if x[0] == tag: break
            elif tag not in VOID and not rest.rstrip().endswith('/'):
                cm = re.search(r'class\s*=\s*"([^"]*)"', rest)
                cls = cm.group(1) if cm else ''
                box_counter[0] += 1
                stack.append((tag, cls, box_counter[0]))
            out.append(tok); continue
        if tok.startswith('<'):
            out.append(tok); continue
        # текст
        tags = [x[0] for x in stack]
        if 'body' not in tags or any(t in SKIP_TAGS for t in tags) or any(SKIP_CLS.search(x[1]) for x in stack):
            out.append(tok); continue
        if 'header' in tags and not ('p' in tags):
            out.append(tok); continue
        mock = 'figcaption' not in tags and any(MOCK_CLS.search(x[1]) or (x[0]=='table' and re.search(r'\bsh\b', x[1])) for x in stack)
        # кутия за еднократен превод
        box = None
        for x in reversed(stack):
            if BOX_CLS.search(x[1]) or x[0] in ('p','li','h2','h3','h4','td','th','figcaption') and not box:
                box = x[2]
                if BOX_CLS.search(x[1]): break
        # най-външната кутия-контейнер (карта/задача) е ключът
        for x in stack:
            if BOX_CLS.search(x[1]):
                box = x[2]; break
        sec = None
        for x in reversed(stack):
            if x[0] in ('section','header'):
                sec = x[2]; break
        if any(x[0] == 'h2' for x in stack):
            # в заглавията на разделите – само кратък превод на командите, без произход на функциите
            sfn = set(FN) | set(ERR)
        else:
            sfn = sec_fn.setdefault(sec, set())
        out.append(process_text(tok, 'mock' if mock else 'prose', seen.setdefault(box, set()), sfn))
    return ''.join(out)

def process_quiz(src):
    m = re.search(r'const QUIZ=(\[.*?\]);\s*\n', src, re.S)
    if not m: return src
    try:
        Q = json.loads(m.group(1))
    except Exception as ex:
        print('  QUIZ не е JSON:', ex); return src
    seen_fn = set()
    for q in Q:
        seen_ui = set()
        q[0] = process_text(q[0], 'prose', seen_ui, set(FN) | set(ERR), avoid=html.unescape(re.sub('<[^>]+>', '', q[1][q[2]])).lower())  # без произход в самия въпрос – да не подсказва
        q[1] = [process_text(a, 'prose', set(), set(FN) | set(ERR)) for a in q[1]]
        q[3] = process_text(q[3], 'prose', seen_ui, seen_fn)
    js = json.dumps(Q, ensure_ascii=False)
    return src[:m.start(1)] + js + src[m.end(1):]

if __name__ == '__main__':
    for f in sys.argv[1:]:
        s = open(f, encoding='utf-8').read()
        if 'tr-bg' in s:
            print('пропускам (вече преведен):', f); continue
        s2 = process_html(s)
        s2 = process_quiz(s2)
        open(f, 'w', encoding='utf-8').write(s2)
        print('готово:', f, s2.count('tr-bg'), 'превода')
