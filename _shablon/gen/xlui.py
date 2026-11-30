# Нагледни компоненти „прозорец на Excel“, диалози и файлове за практика
import html, re, os
E = lambda s: html.escape(str(s), quote=False)
RIB = {
 "Home": [("Clipboard", ["📋 Paste", "✂ Cut", "Format Painter"]), ("Font", ["B", "I", "U", "A▾", "🎨"]), ("Alignment", ["≡", "Merge & Center", "Wrap Text"]), ("Number", ["General ▾", "€", "%", ",", ".0←"]), ("Styles", ["Conditional Formatting", "Format as Table", "Cell Styles"]), ("Cells", ["Insert", "Delete", "Format"]), ("Editing", ["Σ AutoSum", "Fill", "Sort & Filter", "Find & Select"])],
 "Insert": [("Tables", ["PivotTable", "Recommended PivotTables", "Table"]), ("Charts", ["📊 Column", "📈 Line", "◔ Pie", "Recommended Charts", "PivotChart"]), ("Filters", ["Slicer", "Timeline"])],
 "Formulas": [("Function Library", ["fx Insert Function", "Σ AutoSum", "Financial", "Logical", "Text", "Date & Time", "Lookup & Reference", "Math & Trig", "More Functions"]), ("Defined Names", ["Name Manager", "Define Name", "Use in Formula", "Create from Selection"]), ("Formula Auditing", ["Trace Precedents", "Show Formulas"])],
 "Data": [("Get & Transform Data", ["Get Data", "From Text/CSV", "From Web", "From Table/Range"]), ("Queries & Connections", ["Refresh All", "Queries & Connections"]), ("Sort & Filter", ["A→Z", "Z→A", "Sort", "Filter", "Advanced"]), ("Data Tools", ["Text to Columns", "Flash Fill", "Remove Duplicates", "Data Validation"]), ("Forecast", ["What-If Analysis", "Forecast Sheet"]), ("Outline", ["Group", "Subtotal"]), ("Analyze", ["Solver"])],
 "Review": [("Proofing", ["Spelling"]), ("Comments", ["New Comment"]), ("Protect", ["Protect Sheet", "Protect Workbook", "Allow Edit Ranges"])],
 "View": [("Workbook Views", ["Normal", "Page Layout"]), ("Show", ["Gridlines", "Headings"]), ("Window", ["New Window", "Freeze Panes", "Split", "Hide"])],
 "PivotTable Analyze": [("PivotTable", ["Options"]), ("Filter", ["Insert Slicer", "Insert Timeline"]), ("Data", ["Refresh", "Change Data Source"]), ("Tools", ["PivotChart", "Recommended PivotTables"])],
}
TABS = ["File", "Home", "Insert", "Page Layout", "Formulas", "Data", "Review", "View"]

def _addr(a):
    m = re.match(r"([A-Z]+)(\d+)$", a); c = 0
    for ch in m.group(1): c = c * 26 + ord(ch) - 64
    return c, int(m.group(2))

def _inrng(c, r, rng):
    if not rng: return False
    for part in rng.split(","):
        a, _, b = part.strip().partition(":"); b = b or a
        c1, r1 = _addr(a); c2, r2 = _addr(b)
        if c1 <= c <= c2 and r1 <= r <= r2: return True
    return False

def xl(rows, sel=None, f=None, tab="Home", hi=None, menu=None, menuhi=None, rng=None, box=None, file="Книга1.xlsx",
       sheets=("Лист1",), sheet=None, cap="", col0="A", start=1, fbar=None, nb=None, ribbon=True):
    """rows – стойностите, както се виждат в клетките; f – {"D2": "=B2*C2"} формули;
    sel – избрана клетка; hi – бутон за отбелязване в лентата; rng – маркирана област; box – област с пунктир"""
    f = f or {}
    c0 = _addr(col0 + "1")[0]
    n = max(len(r) for r in rows)
    letters = []
    for i in range(n):
        k = c0 + i; s = ""
        while k: k, rem = divmod(k - 1, 26); s = chr(65 + rem) + s
        letters.append(s)
    sc, sr = _addr(sel) if sel else (0, 0)
    tabs = list(TABS) + ([tab] if tab not in TABS else [])
    h = f'<figure class="xlw"><div class="xl-title"><span>📗 {E(file)} – Excel</span><i>— ▢ ✕</i></div>'
    h += '<div class="xl-tabs">' + ''.join(f'<span class="{"on" if t == tab else ""}">{E(t)}</span>' for t in tabs) + '</div>'
    k = 0
    if ribbon:
        h += '<div class="xl-rib">'
        h = h[:-0] if False else h
        if not (hi and any(hi in b for _, b in RIB.get(tab, []))): h = h.replace('<div class="xl-rib">', '<div class="xl-rib nohi">')
        for g, btns in RIB.get(tab, []):
            h += f'<div class="xl-grp{" has" if hi in btns else ""}"><div class="xl-btns">'
            for b in btns:
                if hi and b == hi:
                    k += 1; h += f'<span class="xl-b hi">{E(b)}<i class="xl-m">{k}</i></span>'
                else: h += f'<span class="xl-b">{E(b)}</span>'
            h += f'</div><div class="xl-gn">{E(g)}</div></div>'
        h += '</div>'
    if menu:
        h += '<div class="xl-menu">' + ''.join(f'<div class="{"hi" if m == menuhi else ("mh" if m.startswith("—") else "")}">{E(m.lstrip("—"))}</div>' for m in menu) + '</div>'
    ftxt = fbar if fbar is not None else (f.get(sel) if sel and sel in f else (rows[sr - start][sc - c0] if sel and 0 <= sr - start < len(rows) and 0 <= sc - c0 < len(rows[sr - start]) else ""))
    if isinstance(ftxt, tuple): ftxt = ftxt[0]
    h += f'<div class="xl-fb"><span class="xl-nb">{E(nb or sel or "")}<i class="xl-m">{k+1}</i></span><span class="xl-fx">fx</span><span class="xl-f">{E(ftxt)}<i class="xl-m">{k+2}</i></span></div>'
    h += '<div class="xl-grid"><table><tr><th></th>' + ''.join(f'<th class="{"on" if c0 + i == sc else ""}">{l}</th>' for i, l in enumerate(letters)) + '</tr>'
    for i, r in enumerate(rows):
        rn = start + i
        h += f'<tr><th class="{"on" if rn == sr else ""}">{rn}</th>'
        for j in range(n):
            v = r[j] if j < len(r) else ""
            cls = []
            if isinstance(v, tuple): v, extra = v; cls += extra.split()
            s = str(v); cc = c0 + j
            if i == 0 and start == 1 and s and not s[0].isdigit(): cls.append("h")
            if re.fullmatch(r"-?[\d  .,]+%?( €)?", s): cls.append("n")
            if _inrng(cc, rn, rng): cls.append("rg")
            if _inrng(cc, rn, box): cls.append("b")
            if cc == sc and rn == sr: cls.append("sel")
            h += f'<td class="{" ".join(cls)}">{E(s)}</td>'
        h += '</tr>'
    h += '</table></div>'
    sh = sheet or sheets[0]
    h += '<div class="xl-sheets">' + ''.join(f'<span class="{"on" if s == sh else ""}">{E(s)}</span>' for s in sheets) + '<span>⊕</span></div>'
    parts = []
    if hi: parts.append(f'<b class="k">1</b>бутонът <b>{E(hi)}</b> в раздел <b>{E(tab)}</b>' + (f' → <b>{E(menuhi)}</b>' if menuhi else ''))
    parts.append(f'<b class="k">{k+1}</b><b>Name Box</b> – адресът на избраната клетка')
    parts.append(f'<b class="k">{k+2}</b><b>лентата за формули</b> – тук се пише и се вижда формулата; в клетката се вижда резултатът')
    h += '<figcaption>' + ' · '.join(parts) + (f'<br>{cap}' if cap else '') + '</figcaption></figure>'
    return h

def dlg(title, rows, btns=("OK", "Cancel"), hibtn="OK", tabs=None, tabon=None, cap=""):
    """rows: ("Етикет", "стойност"[, True=отбелязано]) – поле; ("☑ текст"[, True]) – отметка; ("#Раздел",) – заглавие;
    ("html", "<…>") – готов HTML"""
    h = f'<figure class="xdw"><div class="xdl"><div class="t"><span>{E(title)}</span><i>? ✕</i></div>'
    if tabs: h += '<div class="tb">' + ''.join(f'<span class="{"on" if t == tabon else ""}">{E(t)}</span>' for t in tabs) + '</div>'
    h += '<div class="bd">'
    for r in rows:
        if r[0] == "html": h += r[1]; continue
        if r[0].startswith("#"): h += f'<div class="sec">{E(r[0][1:])}</div>'; continue
        if r[0][:1] in "☑☐◉○" and len(r) <= 2 and (len(r) == 1 or isinstance(r[1], bool)):
            h += f'<span class="ck{" hi" if len(r) > 1 and r[1] else ""}">{E(r[0])}</span>'; continue
        hl = len(r) > 2 and r[2]
        h += f'<div class="r"><span>{E(r[0])}</span><span class="in{" hi" if hl else ""}">{E(r[1])}</span></div>'
    h += '</div><div class="ft">' + ''.join(f'<span class="{"hi" if b == hibtn else ""}">{E(b)}</span>' for b in btns) + '</div></div>'
    return h + (f'<figcaption>{cap}</figcaption>' if cap else '') + '</figure>'

def pivotpanel(fields, filt=(), rows=(), cols=(), vals=(), cap=""):
    z = lambda name, xs: f'<div><b>{name}</b>' + ''.join(f'<em>{E(x)}</em>' for x in xs) + '</div>'
    body = ''.join(f'<span class="ck">{"☑" if any(fl in x for x in list(rows)+list(cols)+list(vals)+list(filt)) else "☐"} {E(fl)}</span>' for fl in fields)
    body += '<div class="sec">Влачете полетата в зоните:</div><div class="zn">' + z("▼ Filters", filt) + z("▥ Columns", cols) + z("≡ Rows", rows) + z("Σ Values", vals) + '</div>'
    return dlg("PivotTable Fields", [("html", body)], btns=(), cap=cap)
