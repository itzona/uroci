# Интерактивните елементи на урок 6 (търсене): преглед, симулатори и упражнения с проверка.
# Всеки елемент е <div class="lk" id="…"></div>; настройките му са в LKW (речник id → настройки) и се рисуват от JS.
# f: V = VLOOKUP, H = HLOOKUP, L = LOOKUP (векторна форма), X = XLOOKUP, D = LOOKUP при несортирани данни.
# a: аргументите (v – какво търсим, r – къде, i – номер на колона/ред, m – FALSE/TRUE, r2 – вектор/област на резултатите).
# Симулатор: ctl = {аргумент: списък от стойности или [стойност, надпис] | "in" – поле за писане}.
# Упражнение: q – задачата, blank – кой аргумент се попълва ("=" – пише се резултатът), ok – верните отговори.
import json

LKW = {}
def W(id, **cfg):
    LKW[id] = cfg
    return f'<div class="lk" id="{id}"></div>'

def chip(k, t): return f'<span class="lk-{k}">{t}</span>'

def diag(kind):
    """малка схема 5×4: къде се търси и откъде се връща"""
    cells = []
    for r in range(4):
        for c in range(5):
            k = ""
            if kind == "V":
                k = "key" if (r, c) == (2, 0) else "res" if (r, c) == (2, 3) else "pt" if r == 2 else "sc" if c == 0 else ""
            elif kind == "H":
                k = "key" if (r, c) == (0, 2) else "res" if (r, c) == (3, 2) else "pt" if c == 2 else "sc" if r == 0 else ""
            elif kind == "L":
                k = "key" if (r, c) == (2, 1) else "res" if (r, c) == (2, 3) else "sc" if c == 1 else "rg" if c == 3 else ""
            elif kind == "X":
                k = "key" if (r, c) == (1, 3) else "res" if (r, c) == (1, 0) else "pt" if r == 1 else "sc" if c == 3 else ""
            cells.append(f'<i class="{k}"></i>')
    arrow = {"V": "→", "H": "↓", "L": "→", "X": "←"}[kind]
    return f'<div class="lk-dg" aria-hidden="true">{"".join(cells)}<b>{arrow}</b></div>'

# откъде идва името на функцията: (английските думи, превод на български)
ORIG = {
 "VLOOKUP": ("Vertical Lookup", "вертикално търсене"), "HLOOKUP": ("Horizontal Lookup", "хоризонтално търсене"),
 "LOOKUP": ("Look up", "търся, справям се – търсене"), "XLOOKUP": ("eXtended Lookup", "разширено търсене"),
 "INDEX": ("Index", "индекс, указател – стойността на дадено място"), "MATCH": ("Match", "съвпадение – на кое място е стойността"),
 "TRIM": ("Trim", "подрязвам – маха излишните интервали"), "IFERROR": ("If Error", "ако е грешка"),
 "SUMIFS": ("Sum + Ifs", "сумирай, ако… (няколко условия)"), "COUNTIFS": ("Count + Ifs", "преброй, ако… (няколко условия)"),
 "AVERAGEIFS": ("Average + Ifs", "средно, ако… (няколко условия)"), "MAXIFS": ("Maximum + Ifs", "най-голямото, ако…"),
 "MINIFS": ("Minimum + Ifs", "най-малкото, ако…"), "SUMPRODUCT": ("Sum of Products", "сбор от произведения"),
 "UNIQUE": ("Unique", "единствен, уникален – без повторения"), "SORT": ("Sort", "сортирай, подреди"), "SORTBY": ("Sort By", "подреди по…"),
 "FILTER": ("Filter", "филтрирай, пресей"), "CLEAN": ("Clean", "почисти"), "PROPER": ("Proper case", "правилни главни букви – Всяка Дума С Главна"),
 "UPPER": ("Upper case", "главни букви"), "LOWER": ("Lower case", "малки букви"), "LEFT": ("Left", "отляво"), "RIGHT": ("Right", "отдясно"),
 "MID": ("Middle", "от средата"), "LEN": ("Length", "дължина"), "FIND": ("Find", "намери"), "SUBSTITUTE": ("Substitute", "замести"),
 "TEXTJOIN": ("Text Join", "съедини текст"), "VALUE": ("Value", "стойност – текст в число"), "DATE": ("Date", "дата"), "MONTH": ("Month", "месец"),
 "AVERAGE": ("Average", "средно (аритметично)"), "MEDIAN": ("Median", "медиана – средната по ред стойност"),
 "MODE.SNGL": ("Mode + Single", "мода (най-честата стойност) + единична – само една"),
 "MIN": ("Minimum", "най-малкото"), "MAX": ("Maximum", "най-голямото"), "COUNT": ("Count", "преброй (числата)"),
 "COUNTIF": ("Count + If", "преброй, ако…"), "AVERAGEIF": ("Average + If", "средно, ако…"),
 "STDEV.S": ("Standard Deviation + Sample", "стандартно отклонение – за извадка"),
 "STDEV.P": ("Standard Deviation + Population", "стандартно отклонение – за цялата съвкупност"),
 "VAR.S": ("Variance + Sample", "дисперсия (разсейване) – за извадка"),
 "RANK.EQ": ("Rank + Equal", "място в класирането; равните – на едно място"),
 "LARGE": ("Large", "голям – k-тото по големина"), "SMALL": ("Small", "малък – k-тото най-малко"),
 "QUARTILE.INC": ("Quartile + Inclusive", "квартил (четвъртина), включително 0 и 4"),
 "PERCENTILE.INC": ("Percentile + Inclusive", "перцентил (процентна граница), включително 0 и 1"),
 "FREQUENCY": ("Frequency", "честота – колко пъти"), "TRIMMEAN": ("Trimmed Mean", "подрязано средно – без крайните стойности"),
 "CORREL": ("Correlation", "корелация – връзка между две величини"),
 "FORECAST.LINEAR": ("Forecast + Linear", "прогноза по права линия"), "SLOPE": ("Slope", "наклон"),
 "What-If Analysis": ("What-If Analysis", "анализ „Какво ще стане, ако…“"), "Scenario Manager": ("Scenario Manager", "диспечер (управител) на сценарии"),
 "Goal Seek": ("Goal Seek", "търсене на цел"), "Data Table": ("Data Table", "таблица с данни"), "Solver": ("Solver", "решаващ – намира решение при много условия"),
 "Set cell": ("Set cell", "задай клетка – клетката с резултата"), "To value": ("To value", "към стойност – желаният резултат"),
 "By changing cell": ("By changing cell", "като се сменя клетка – входната клетка"), "Changing cells": ("Changing cells", "променящи се клетки"),
 "Row input cell": ("Row input cell", "входна клетка за реда"), "Column input cell": ("Column input cell", "входна клетка за колоната"),
 "Summary": ("Summary", "обобщение – отчет за сравнение"), "Show": ("Show", "покажи – прилага сценария"),
 "CSV": ("Comma-Separated Values", "стойности, разделени със запетая"), "TXT": ("Text", "текст – обикновен текстов файл"),
 "UTF-8": ("Unicode Transformation Format – 8-bit", "кодиране на Unicode с 8-битови части – всички азбуки"),
 "XML": ("eXtensible Markup Language", "разширяем език за маркиране"), "JSON": ("JavaScript Object Notation", "запис на обекти като в JavaScript"),
 "SQL": ("Structured Query Language", "език за структурирани заявки към бази данни"), "Get Data": ("Get Data", "вземи данни"),
 "From Text/CSV": ("From Text/CSV", "от текстов/CSV файл"), "From Web": ("From Web", "от уеб страница"), "From Folder": ("From Folder", "от папка"),
 "From Database": ("From Database", "от база данни"), "Power Query": ("Power Query", "мощна заявка – редактор за внасяне и почистване"),
 "Transform Data": ("Transform Data", "преобразувай данните"), "Applied Steps": ("Applied Steps", "приложени стъпки"),
 "Text to Columns": ("Text to Columns", "текст в колони"), "File Origin": ("File Origin", "произход на файла – кодировката му"),
 "Delimiter": ("Delimiter", "разделител"), "Load": ("Load", "зареди – в листа"), "Refresh": ("Refresh", "обнови – вземи данните отново"),
 "Navigator": ("Navigator", "навигатор – избор на таблица"), "Close & Load": ("Close & Load", "затвори и зареди"),
 "Data Validation": ("Data Validation", "проверка (валидиране) на данните"), "Allow": ("Allow", "разреши – какво е позволено"),
 "Whole number": ("Whole number", "цяло число"), "Decimal": ("Decimal", "десетично (дробно) число"), "List": ("List", "списък – падащ"),
 "Text length": ("Text length", "дължина на текста"), "Custom": ("Custom", "по избор – по формула"),
 "Input Message": ("Input Message", "съобщение при въвеждане – подсказка"), "Error Alert": ("Error Alert", "предупреждение за грешка"),
 "Stop": ("Stop", "спри – не позволява"), "Warning": ("Warning", "предупреждение – пита"), "Information": ("Information", "информация – само съобщава"),
 "Circle Invalid Data": ("Circle Invalid Data", "огради невалидните данни"), "Locked": ("Locked", "заключена"), "Hidden": ("Hidden", "скрита – формулата"),
 "Protect Sheet": ("Protect Sheet", "защити листа"), "Unprotect Sheet": ("Unprotect Sheet", "махни защитата на листа"),
 "Protect Workbook": ("Protect Workbook", "защити работната книга – структурата"), "Encrypt with Password": ("Encrypt with Password", "шифровай с парола"),
 "Mark as Final": ("Mark as Final", "отбележи като окончателен"), "Allow Edit Ranges": ("Allow Edit Ranges", "разреши редактиране на области"),
 "Read-only": ("Read-only", "само за четене"),
 "PivotTable": ("Pivot + Table", "обобщаваща таблица – „въртяща се“: полетата се местят"), "PivotChart": ("Pivot + Chart", "обобщаваща диаграма"),
 "Rows": ("Rows", "редове"), "Columns": ("Columns", "колони"), "Values": ("Values", "стойности – какво се пресмята"), "Filters": ("Filters", "филтри"),
 "Value Field Settings": ("Value Field Settings", "настройки на полето за стойности"), "Summarize Values By": ("Summarize Values By", "обобщи стойностите чрез"),
 "Show Values As": ("Show Values As", "покажи стойностите като"), "% of Grand Total": ("% of Grand Total", "% от общия сбор"),
 "Sum": ("Sum", "сума"), "Count": ("Count", "брой"), "Average": ("Average", "средно"),
 "Group": ("Group", "групирай – напр. датите по месеци"), "Slicer": ("Slicer", "„резачка“ – бутони за филтър"), "Timeline": ("Timeline", "времева линия – филтър по период"),
 "Grand Total": ("Grand Total", "общ сбор"), "Row Labels": ("Row Labels", "етикети на редовете"), "Drill down": ("Drill down", "„пробий надолу“ – виж детайлите"), "GDPR": ("General Data Protection Regulation", "Общ регламент за защита на данните (ЕС)"),
}
def orig(*fns):
    """ред с етикети: ИМЕ ← английските думи – превод (ако името е самите думи – само ИМЕ – превод)"""
    return '<div class="fn-or">' + ''.join(f'<span><b><code class="fnl">{f}</code></b> ← <code class="fo" lang="en">{ORIG[f][0]}</code> – {ORIG[f][1]}</span>' if ORIG[f][0] != f
                                           else f'<span><b><code class="fnl">{f}</code></b> – {ORIG[f][1]}</span>' for f in fns) + '</div>'
def origt(f): return f'<code class="fo" lang="en">{ORIG[f][0]}</code> – {ORIG[f][1]}'

def ovcard(c, name, full, what, where, ret, kind):
    return (f'<div class="lk-ov {c}">{diag(kind)}<h3>{name}</h3><p class="lk-ovo">{origt(name)}</p>' + (f'<p class="lk-ovf">{full}</p>' if full else '') +
            f'<p>{what}</p><dl><dt>Търси в</dt><dd>{where}</dd><dt>Връща</dt><dd>{ret}</dd></dl></div>')

LEG = ('<div class="lk-lg"><span><i class="sc"></i>търси тук</span><span><i class="key"></i>намерено</span>'
       '<span><i class="pt"></i>същият ред / колона</span><span><i class="res"></i>резултат</span></div>')

CSS = r"""
/* текстът – през цялата ширина на кутията; два примера един до друг */
main .band p{max-width:none}.mid{max-width:none}
.lk-2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;align-items:start;margin:8px 0}.lk-2>div{min-width:0}
@media(max-width:760px){.lk-2{grid-template-columns:1fr}}
/* ---------- урок 6: цветове на аргументите ---------- */
.lk-v{color:#c2410c;background:#ffedd5}.lk-r{color:#1d4ed8;background:#dbeafe}.lk-i{color:#047857;background:#d1fae5}.lk-m{color:#6d28d9;background:#ede9fe}
span.lk-v,span.lk-r,span.lk-i,span.lk-m,b.lk-v,b.lk-r,b.lk-i,b.lk-m{padding:1px 6px;border-radius:5px;font-weight:700}
.lk-fx{font:600 15px "JetBrains Mono",Consolas,monospace;font-variant-ligatures:none;background:#f8fafc;border:1px solid #e5e7eb;border-radius:10px;padding:12px 16px;margin:12px 0;overflow-wrap:anywhere;line-height:2;text-align:left}
.lk-fx .s{color:#94a3b8;padding:0 2px}
.lk-fx span{white-space:nowrap}
/* преглед */
.lk-ovs{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:16px;margin:18px 0}
.lk-ov{background:#fff;border:1px solid #e5e7eb;border-top:4px solid var(--c);border-radius:14px;padding:16px 16px 12px;box-shadow:0 8px 22px -16px rgba(0,0,0,.35);text-align:center}
.lk-ov.gr{--c:#10b981}.lk-ov.bl{--c:#3b82f6}.lk-ov.or{--c:#f59e0b}.lk-ov.pu{--c:#8b5cf6}
.lk-ov h3{margin:10px 0 0;font-size:21px}.lk-ov .lk-ovf{margin:0 0 6px;color:var(--c);font-weight:700;font-size:14px}
.lk-ov p{margin:4px 0;color:#4b5563;font-size:15px}
.lk-ov p.lk-ovo{margin:2px 0 0;font-size:14px;color:#374151}.lk-ov p.lk-ovo i{color:var(--c);font-weight:700}
.fn-or{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 12px}.fn-or span{background:#f3f4f6;border:1px solid #e5e7eb;border-radius:8px;padding:4px 10px;font-size:14px;color:#374151;text-align:left}
code.fo{font:italic 700 1em Inter,"Nunito Sans",sans-serif;color:var(--acc,#1d6f42);background:none;padding:0;border:0}
.lk-ov p.lk-ovo code.fo{color:var(--c)}code.fnl{font:inherit;background:none;padding:0;border:0;color:inherit}
.lk-f[hidden]{display:none}
.lk-ov dl{display:grid;grid-template-columns:auto 1fr;gap:3px 8px;text-align:left;margin:10px 0 0;font-size:14px;border-top:1px dashed #e5e7eb;padding-top:8px}
.lk-ov dt{font-weight:700;color:#374151}.lk-ov dd{margin:0;color:#4b5563}
.lk-dg{position:relative;display:inline-grid;grid-template-columns:repeat(5,22px);gap:3px;padding:6px;background:#f8fafc;border-radius:8px}
.lk-dg i{display:block;height:15px;border-radius:3px;background:#e5e7eb}
.lk-dg b{position:absolute;right:-22px;top:50%;transform:translateY(-50%);color:var(--c);font-size:18px}
.lk-dg i.sc,.lk-lg i.sc{background:#fde68a}.lk-dg i.key,.lk-lg i.key{background:#f59e0b}.lk-dg i.pt,.lk-lg i.pt{background:#bbf7d0}.lk-dg i.res,.lk-lg i.res{background:#10b981}.lk-dg i.rg{background:#93c5fd}
.lk-steps4{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px;margin:14px 0;counter-reset:s}
.lk-steps4>div{background:#fff;border:1px solid #e5e7eb;border-left:5px solid var(--c);border-radius:12px;padding:10px 14px;text-align:left}
.lk-steps4>div>b{display:block;color:var(--c)}.lk-steps4>div span{font-size:14.5px;color:#4b5563}
.lk-cmp td:first-child{font-weight:700;white-space:nowrap}
.lk-cmp td.ok{color:#047857;font-weight:700}.lk-cmp td.no{color:#b91c1c;font-weight:700}
/* симулатор и упражнение */
.lk{margin:20px 0;text-align:left}
.lk-box{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:22px;align-items:start;background:#fff;border:1px solid #e5e7eb;border-radius:16px;padding:18px;box-shadow:0 10px 26px -18px rgba(0,0,0,.4)}
.lk-box.ex{background:#f5f9ff;border-color:#cfe0fb}
@media(max-width:760px){.lk-box{grid-template-columns:1fr;padding:14px}}
.lk-hd{display:flex;justify-content:space-between;align-items:center;gap:8px;margin:0 0 8px;font-weight:700;color:#374151}
.lk-hd small{background:#d1fae5;color:#047857;border-radius:6px;padding:2px 8px;font-size:12px}
.lk-hd small.e{background:#dbeafe;color:#1d4ed8}
.lk-tw{overflow-x:auto;border:1px solid #e5e7eb;border-radius:10px}
.lk-t{border-collapse:collapse;width:100%;min-width:0;margin:0;border-radius:0;background:#fff;font-size:15px}
.lk-t th,.lk-t td{border:1px solid #eef0f3;padding:8px 12px;text-align:left;white-space:nowrap;transition:background .25s,color .25s}
.lk-t th{background:#f3f4f6;color:#6b7280;font-size:12.5px;text-align:center;font-weight:600}
.lk-t td.h{font-weight:700;background:#f9fafb;color:#374151}.lk-t td.n{text-align:right;font-variant-numeric:tabular-nums}
.lk-t td.rg{background:#eff6ff}
.lk-t td.sc{background:#fef3c7}
.lk-t td.pt{background:#dcfce7}
.lk-t td.key{background:#fcd34d;font-weight:800;color:#1f2937}
.lk-t td.res{background:#34d399;font-weight:800;color:#064e3b;box-shadow:inset 0 0 0 2px #059669}
.lk-t td.bad{background:#fca5a5;font-weight:800;color:#7f1d1d;box-shadow:inset 0 0 0 2px #dc2626}
.lk-lg{display:flex;flex-wrap:wrap;gap:6px 14px;margin:8px 2px 0;font-size:13px;color:#6b7280}
.lk-lg span{display:inline-flex;align-items:center;gap:5px}.lk-lg i{display:inline-block;width:14px;height:14px;border-radius:3px}
.lk-p h4{margin:0 0 10px;font-size:18px}.lk-p .q{font-weight:700;color:#1e3a8a;margin:0 0 12px}
.lk-f{display:grid;gap:4px;margin:0 0 12px}
.lk-f label{font-size:13.5px;font-weight:700;color:#4b5563}
.lk-f select,.lk-f input,.lk-in{font:inherit;font-size:16px;padding:9px 12px;border:1px solid #d1d5db;border-radius:9px;background:#fff;min-width:0;border-left:5px solid var(--k,#d1d5db)}
.lk-f.v{--k:#ea580c}.lk-f.r{--k:#2563eb}.lk-f.i,.lk-f.r2{--k:#059669}.lk-f.m{--k:#7c3aed}
.lk-in{width:7.5em;font:700 15px "JetBrains Mono",Consolas,monospace;padding:5px 8px;text-align:center;border-left-width:1px;border:2px solid var(--k)}
.lk-in.v{--k:#ea580c}.lk-in.r{--k:#2563eb}.lk-in.i,.lk-in.r2{--k:#059669}.lk-in.m{--k:#7c3aed}.lk-in.res{--k:#111827;width:9em}
.lk-in:focus,.lk-f select:focus,.lk-f input:focus{outline:3px solid #bfdbfe}
.lk-two{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:0 0 12px}
.lk-two div{display:grid;gap:4px}.lk-two label{font-size:12.5px;font-weight:700;color:#4b5563;text-transform:uppercase}
.lk-two output,.lk-two span{display:block;border:1px solid #d1d5db;border-radius:9px;background:#fff;padding:9px 12px;font:700 16px "JetBrains Mono",Consolas,monospace;min-height:44px}
.lk-two output{background:#f3f4f6;text-align:center}.lk-two output.ok{background:#34d399;color:#064e3b;border-color:#059669}.lk-two output.er{background:#fee2e2;color:#b91c1c;border-color:#fca5a5}
.lk-go{display:inline-block;border:0;border-radius:10px;background:var(--acc,#1d6f42);color:#fff;font:700 16px Inter,sans-serif;padding:11px 22px;cursor:pointer;width:100%}
.lk-box.ex .lk-go{background:#2563eb;width:auto}
.lk-go:hover{filter:brightness(1.08)}
.lk-hint{font-size:13.5px;color:#6b7280;margin:-4px 0 12px}
.lk-out{margin-top:12px}
.lk-msg{border-radius:10px;padding:10px 14px;font-weight:700;margin:0 0 8px}
.lk-msg.ok{background:#dcfce7;color:#065f46}.lk-msg.no{background:#fee2e2;color:#991b1b}.lk-msg.er{background:#fff7ed;color:#9a3412}
.lk-st{margin:0;padding-left:22px;font-size:15px;color:#374151}.lk-st li{margin:5px 0}
.lk-res{background:#34d399;color:#064e3b;padding:1px 7px;border-radius:5px;font-weight:800}
.lk-err{background:#fee2e2;color:#b91c1c;padding:1px 7px;border-radius:5px;font-weight:800}
.lk-ck{display:flex;align-items:center;gap:8px;font-weight:700;margin:0 0 12px;cursor:pointer}
.lk-ck input{width:20px;height:20px;accent-color:var(--acc,#1d6f42)}
.lk-dl{display:grid;gap:8px;margin:8px 0 0}.lk-dl div{border-radius:10px;padding:9px 12px;font-size:15px}
.lk-dl .bad{background:#fee2e2;color:#7f1d1d}.lk-dl .good{background:#dcfce7;color:#064e3b}
.lk-n{color:#be185d;background:#fce7f3}span.lk-n,b.lk-n{padding:1px 6px;border-radius:5px;font-weight:700}
.lk-fx .lk-mt{white-space:normal;border:1.5px dashed #be185d;border-radius:7px;padding:1px 4px;background:#fdf2f8}
.lk-lg i.rg{background:#eff6ff;box-shadow:inset 0 0 0 1px #93c5fd}
.lk-md{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:0 0 12px}
.lk-md button{font:inherit;font-size:14.5px;font-weight:700;border:1px solid #d1d5db;border-radius:999px;background:#fff;padding:7px 14px;cursor:pointer;color:#374151}
.lk-md button.on{background:var(--acc,#1d6f42);border-color:var(--acc,#1d6f42);color:#fff}
.lk-t td[data-n]{position:relative}
.lk-t td[data-n]::before{content:attr(data-n);position:absolute;top:1px;right:3px;font:700 10.5px/1.2 Inter,sans-serif;color:#be185d}
.lk-red .lk-rr{margin:6px 0;animation:lkin .35s ease}
@keyframes lkin{from{opacity:0;transform:translateY(-4px)}to{opacity:1;transform:none}}
.lk-grp{margin:30px 0 4px;font-size:20px;text-align:left;border-bottom:2px solid #e5e7eb;padding-bottom:6px}
"""

JS = r"""
/* Урок 6: симулатори и упражнения с проверка за VLOOKUP, HLOOKUP, LOOKUP и XLOOKUP */
(function(){
const NUM=/^-?\d+(\.\d+)?$/,E=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/"/g,"&quot;");
const COL=c=>String.fromCharCode(65+c);
const FN={V:"VLOOKUP",H:"HLOOKUP",L:"LOOKUP",X:"XLOOKUP",D:"LOOKUP"};
const ARGS={V:["v","r","i","m"],H:["v","r","i","m"],L:["v","r","r2"],X:["v","r","r2"]};
const LAB={v:"Какво търсим? (търсена стойност)",r:"Къде търсим? (областта)",i:"Номер на колона",m:"Как търсим?",r2:"Откъде връщаме?"};
const LABH={i:"Номер на ред"},LABL={r:"Вектор за търсене",r2:"Вектор на резултатите"};
const lab=(f,k)=>(f==="H"&&LABH[k])||(f==="L"&&LABL[k])||LAB[k];
/* сравнение като в Excel: числата са преди текста, без значение малки/главни букви */
const cmp=(a,b)=>{a=String(a);b=String(b);const na=NUM.test(a),nb=NUM.test(b);
  if(na&&nb)return Math.sign(+a-+b);if(na!==nb)return na?-1:1;return a.localeCompare(b,"bg",{sensitivity:"base"})};
/* точно – първото съвпадение; приблизително – двоично търсене (както Excel): разполовява списъка; щом попадне на
   равна стойност, спира (и минава през повторенията ѝ); иначе – последната стойност <= търсената */
const find=(arr,v,ap)=>{if(!ap)return arr.findIndex(x=>cmp(x,v)===0);let lo=0,hi=arr.length-1;
  while(lo<=hi){const m=(lo+hi)>>1,k=cmp(arr[m],v);if(k===0){let j=m;while(j+1<arr.length&&cmp(arr[j+1],v)===0)j++;return j}if(k<0)lo=m+1;else hi=m-1}return hi};
const RG=s=>{const t=String(s||"").toUpperCase().replace(/[\s$]/g,""),m=t.match(/^([A-Z])(\d+):([A-Z])(\d+)$/);if(!m)return null;
  let c1=m[1].charCodeAt(0)-65,r1=+m[2]-1,c2=m[3].charCodeAt(0)-65,r2=+m[4]-1;if(c1>c2)[c1,c2]=[c2,c1];if(r1>r2)[r1,r2]=[r2,r1];
  return{c1,r1,c2,r2,s:COL(c1)+(r1+1)+":"+COL(c2)+(r2+1)}};
const approx=m=>!/^(FALSE|0|ЛЪЖА)$/i.test(String(m==null?"TRUE":m).trim());
const norm=s=>String(s==null?"":s).toUpperCase().replace(/[\s$"„“”]/g,"");
function val(W,s){s=String(s==null?"":s);const t=s.trim();
  if(/^["„“].*["“”]$/.test(t))return t.slice(1,-1);
  const m=t.toUpperCase().match(/^\$?([A-Z])\$?(\d+)$/);
  if(m){if(W.cell&&W.cell.ref===m[1]+m[2])return String(W.cell.val);const r=+m[2]-1,c=m[1].charCodeAt(0)-65;if(W.data[r]&&W.data[r][c]!=null)return String(W.data[r][c])}
  return s}
const shown=(W,k,x)=>{x=String(x==null?"":x);if(k!=="v")return x;const t=x.trim();
  if(/^\$?[A-Z]\$?\d+$/i.test(t)||NUM.test(t)||/^["„“]/.test(t))return t;return '"'+x+'"'};

function run(W,a){
  const f=W.f==="D"?"L":W.f,o={c:{},res:null,err:null,st:[],rc:null};
  const mk=(r,c,k)=>{const K=r+","+c;(o.c[K]=o.c[K]||[]).push(k)};
  const cell=(r,c)=>W.data[r]&&W.data[r][c]!=null?String(W.data[r][c]):"";
  const v=val(W,a.v),vs=`<b class="lk-v">${E(v)}</b>`;
  const R=RG(a.r);
  if(!R){o.err="?";o.st.push(`Областта <b class="lk-r">${E(a.r||"")}</b> не е записана правилно – пример: A2:C5.`);return o}
  const rs=`<b class="lk-r">${R.s}</b>`;
  const nf=(ap)=>{let s=ap?`Всички стойности в ${rs} са по-големи от ${vs} – няма по-малка или равна → <b class="lk-err">#N/A</b>.`
      :`Стойността ${vs} я няма в ${rs} → <b class="lk-err">#N/A</b>.`;
    if(String(v)!==String(v).trim())s+=` В търсената стойност има <b>излишни интервали</b> – тук помага функцията TRIM.`;
    o.err="#N/A";o.st.push(s);return o};
  if(f==="V"||f==="H"){
    const V=f==="V",n=Number(String(a.i).trim()),ap=approx(a.m),N=V?R.c2-R.c1+1:R.r2-R.r1+1;
    for(let r=R.r1;r<=R.r2;r++)for(let c=R.c1;c<=R.c2;c++)mk(r,c,"rg");
    const arr=[];
    if(V)for(let r=R.r1;r<=R.r2;r++){arr.push(cell(r,R.c1));mk(r,R.c1,"sc")}
    else for(let c=R.c1;c<=R.c2;c++){arr.push(cell(R.r1,c));mk(R.r1,c,"sc")}
    o.st.push(V?`Търси ${vs} в <b>първата колона</b> на областта ${rs} – колона ${COL(R.c1)} (отгоре надолу).`
              :`Търси ${vs} в <b>първия ред</b> на областта ${rs} – ред ${R.r1+1} (отляво надясно).`);
    if(!(n>=1)||!Number.isInteger(n)){o.err="#VALUE!";o.st.push(`Номерът на ${V?"колоната":"реда"} <b class="lk-i">${E(a.i)}</b> трябва да е цяло число 1, 2, 3… → <b class="lk-err">#VALUE!</b>`);return o}
    if(n>N){o.err="#REF!";o.st.push(`Областта ${rs} има само ${N} ${V?"колони":"реда"}, а номерът е <b class="lk-i">${n}</b> → <b class="lk-err">#REF!</b>`);return o}
    const k=find(arr,v,ap);if(k<0)return nf(ap);
    const kr=V?R.r1+k:R.r1,kc=V?R.c1:R.c1+k;
    if(V)for(let c=R.c1;c<=R.c2;c++)mk(kr,c,"pt");else for(let r=R.r1;r<=R.r2;r++)mk(r,kc,"pt");
    mk(kr,kc,"key");
    const at=V?`на ред ${kr+1}`:`в колона ${kc+1>0?COL(kc):""}`;
    o.st.push(cmp(arr[k],v)===0?`Намира я ${at}.`:`Точно такава стойност няма. С <b class="lk-m">TRUE</b> взима <b>най-близката по-малка</b>: <b>${E(arr[k])}</b> ${at}.`);
    const rr=V?kr:R.r1+n-1,rc=V?R.c1+n-1:kc;mk(rr,rc,"res");o.res=cell(rr,rc);o.rc=[rr,rc];
    o.st.push(V?`Брои <b class="lk-i">${n}</b> ${n==1?"колона":"колони"} от началото на областта (${COL(R.c1)} е 1-ва) → колона ${COL(rc)}.`
              :`Брои <b class="lk-i">${n}</b> ${n==1?"ред":"реда"} от началото на областта (ред ${R.r1+1} е 1-ви) → ред ${rr+1}.`);
    o.st.push(`Резултат: <b class="lk-res">${E(o.res)}</b> (клетка ${COL(rc)}${rr+1}).`);return o}
  /* LOOKUP (векторна форма) и XLOOKUP */
  const R2=RG(a.r2);
  if(!R2){o.err="?";o.st.push(`Областта <b class="lk-i">${E(a.r2||"")}</b> не е записана правилно – пример: B2:B6.`);return o}
  const vec=Q=>{const L=[];for(let r=Q.r1;r<=Q.r2;r++)for(let c=Q.c1;c<=Q.c2;c++)L.push([r,c]);return L};
  if(R.r1!==R.r2&&R.c1!==R.c2||R2.r1!==R2.r2&&R2.c1!==R2.c2){o.err="?";o.st.push("Всяка от двете области трябва да е <b>един ред или една колона</b>.");return o}
  const A=vec(R),B=vec(R2),arr=A.map(([r,c])=>cell(r,c));
  A.forEach(([r,c])=>mk(r,c,"sc"));B.forEach(([r,c])=>mk(r,c,"rg"));
  const ap=f==="L";
  o.st.push(ap?`Търси ${vs} във вектора за търсене ${rs} (стойностите му трябва да са <b>подредени възходящо</b>).`:`Търси <b>точно</b> ${vs} в ${rs}.`);
  const k=find(arr,v,ap);if(k<0)return nf(ap);
  mk(A[k][0],A[k][1],"key");
  o.st.push(cmp(arr[k],v)===0?`Намира я на ${k+1}-о място (клетка ${COL(A[k][1])}${A[k][0]+1}).`
     :`Точно такава стойност няма – LOOKUP взима <b>най-близката по-малка</b>: <b>${E(arr[k])}</b> (${k+1}-о място).`);
  if(k>=B.length){o.err="#N/A";o.st.push(`Областта <b class="lk-i">${R2.s}</b> е по-къса – няма ${k+1}-о място → <b class="lk-err">#N/A</b>.`);return o}
  const [rr,rc]=B[k];mk(rr,rc,"res");o.res=cell(rr,rc);o.rc=[rr,rc];
  o.st.push(`Взима стойността на <b>същото (${k+1}-о) място</b> в <b class="lk-i">${R2.s}</b>`+(f==="X"&&rc<A[k][1]?" – вляво от колоната, в която търси (VLOOKUP не може така)":"")+".");
  o.st.push(`Резултат: <b class="lk-res">${E(o.res)}</b> (клетка ${COL(rc)}${rr+1}).`);return o}

function tbl(W){const n=Math.max(...W.data.map(r=>r.length));
  let h='<div class="lk-tw"><table class="lk-t"><tr><th></th>';for(let c=0;c<n;c++)h+=`<th>${COL(c)}</th>`;h+="</tr>";
  W.data.forEach((row,r)=>{h+=`<tr><th>${r+1}</th>`;for(let c=0;c<n;c++){const x=row[c]==null?"":String(row[c]);
    h+=`<td data-k="${r},${c}" class="${r===0&&W.head!==false?"h":""}${NUM.test(x)?" n":""}">${E(x)}</td>`}h+="</tr>"});
  return h+"</table></div>"+(W.f==="D"?"":%LEG%)}
function paint(el,o){const tk=(el._tk=(el._tk||0)+1);
  el.querySelectorAll(".lk-t td").forEach(td=>td.classList.remove("rg","sc","pt","key","res","bad"));
  if(!o)return;const ph=[["rg","sc"],["pt","key"],["res","bad"]];
  ph.forEach((ks,i)=>setTimeout(()=>{if(el._tk!==tk)return;
    for(const K in o.c){const td=el.querySelector(`td[data-k="${K}"]`);if(!td)continue;o.c[K].forEach(k=>{if(ks.includes(k))td.classList.add(k)})}},i*380))}
function fx(W,a,blank){const ks=ARGS[W.f==="D"?"L":W.f];
  return `<div class="lk-fx">=${FN[W.f]}(`+ks.filter(k=>k!=="m"||a.m!=null).map(k=>{const cl=k==="r2"?"i":k;
    if(k===blank)return `<input class="lk-in ${k}" aria-label="${lab(W.f,k)}" placeholder="?" autocomplete="off" spellcheck="false">`;
    return `<span class="lk-${cl}" data-a="${k}">${E(shown(W,k,a[k]))}</span>`}).join('<span class="s">;</span>')+")</div>"}
function outHTML(o,msg){return (msg||"")+`<ol class="lk-st">${o.st.map(s=>`<li>${s}</li>`).join("")}</ol>`}

/* ---------- симулатор ---------- */
function sim(el,W){const a=Object.assign({},W.a),f=W.f;let ctl="";
  for(const k in W.ctl){const o=W.ctl[k],cl=k;
    ctl+=`<div class="lk-f ${cl}"><label for="${el.id}-${k}">${(W.lab&&W.lab[k])||lab(f,k)}</label>`+(o==="in"
      ?`<input id="${el.id}-${k}" data-a="${k}" value="${E(a[k])}" autocomplete="off" spellcheck="false">`
      :`<select id="${el.id}-${k}" data-a="${k}">${o.map(x=>{const [v,t]=Array.isArray(x)?x:[x,x];return `<option value="${E(v)}"${String(v)===String(a[k])?" selected":""}>${E(t)}</option>`}).join("")}</select>`)+"</div>"}
  el.innerHTML=`<div class="lk-box"><div><div class="lk-hd">${E(W.title||"Таблица")}<small>Опитай</small></div>${tbl(W)}</div>
    <div class="lk-p"><h4>Симулатор: ${FN[f]}</h4>${ctl}<div class="lk-fxw"></div><button class="lk-go" type="button">Изпълни ${FN[f]}</button><div class="lk-out" aria-live="polite"></div></div></div>`;
  const fw=el.querySelector(".lk-fxw"),out=el.querySelector(".lk-out");
  const upd=()=>{fw.innerHTML=fx(W,a);paint(el,null);out.innerHTML=""};
  el.querySelectorAll("[data-a]").forEach(x=>{if(x.tagName==="SPAN")return;x.addEventListener(x.tagName==="SELECT"?"change":"input",()=>{a[x.dataset.a]=x.value;upd()})});
  el.querySelector(".lk-go").addEventListener("click",()=>{const o=run(W,a);paint(el,o);
    out.innerHTML=outHTML(o,o.err?`<div class="lk-msg er">Резултат: ${o.err==="?"?"формулата не може да се изчисли":o.err}</div>`:`<div class="lk-msg ok">Резултат: ${E(o.res)}</div>`)});
  upd()}

/* ---------- упражнение с проверка ---------- */
function exer(el,W){const a=Object.assign({},W.a),f=W.f,bl=W.blank;
  const two=W.cell?`<div class="lk-two"><div><label>Търсена стойност (${W.cell.ref})</label><span>${E(W.cell.val)}</span></div><div><label>Резултат (${W.cell.res||"F2"})</label><output>?</output></div></div>`
                  :`<div class="lk-two"><div><label>Формулата връща</label><output>?</output></div></div>`;
  const ask=bl==="="?`<div class="lk-f"><label for="${el.id}-res">Какво ще върне формулата?</label><input id="${el.id}-res" class="lk-in res" style="width:100%" autocomplete="off" spellcheck="false"></div>`
                    :`<p class="lk-hint" style="margin:0 0 4px;font-weight:700;text-transform:uppercase;font-size:12.5px;color:#4b5563">Попълнете липсващата част от формулата:</p>`;
  el.innerHTML=`<div class="lk-box ex"><div><div class="lk-hd">${E(W.title||"Таблица")}<small class="e">Упражнение</small></div>${tbl(W)}</div>
    <div class="lk-p"><p class="q">${W.q}</p>${two}${ask}${fx(W,a,bl==="="?null:bl)}${W.hint?`<p class="lk-hint">Подсказка: ${W.hint}</p>`:""}
    <button class="lk-go" type="button">Провери отговора</button><div class="lk-out" aria-live="polite"></div></div></div>`;
  const inp=el.querySelector("input.lk-in"),out=el.querySelector(".lk-out"),res=el.querySelector("output");
  const go=()=>{const u=inp.value;if(!u.trim()){inp.focus();out.innerHTML='<div class="lk-msg er">Попълнете полето със знака „?“.</div>';return}
    const b=Object.assign({},a);if(bl!=="=")b[bl]=u;const o=run(W,b);
    const got=o.err?o.err:o.res;
    const ok=bl==="="?norm(u)===norm(got):(W.ok||[a[bl]]).some(x=>norm(x)===norm(u));
    if(!ok)for(const K in o.c)o.c[K]=o.c[K].map(k=>k==="res"?"bad":k);
    paint(el,o);
    if(ok||bl!=="="){res.textContent=got;res.className=o.err?"er":ok?"ok":""}else{res.textContent="?";res.className=""}
    let msg;
    if(ok)msg=`<div class="lk-msg ok">✔ Вярно! ${W.okmsg||""}</div>`;
    else if(bl==="=")msg=`<div class="lk-msg no">✘ Не е вярно. Проследете стъпките – в таблицата е оцветено какво взима формулата.</div>`;
    else msg=`<div class="lk-msg no">✘ Не е вярно. `+(o.err?(o.err==="?"?"Формулата не може да се изчисли.":`С този отговор формулата дава грешка ${o.err}.`):`С този отговор формулата взима <b>${E(o.res)}</b> (оцветено в таблицата) – а не това, което търсим.`)+"</div>";
    out.innerHTML=bl==="="&&!ok?msg+`<button class="btn ghost lk-sh" type="button">Покажи как се изчислява</button>`:outHTML(o,msg);
    const sh=out.querySelector(".lk-sh");if(sh)sh.addEventListener("click",()=>{out.innerHTML=outHTML(o,msg);res.textContent=got;res.className=o.err?"er":"ok"});
    if(bl==="="&&!ok)paint(el,{c:Object.fromEntries(Object.entries(o.c).filter(([,v])=>!v.includes("res")).map(([k,v])=>[k,v.filter(x=>x==="rg"||x==="sc")]))})};
  el.querySelector(".lk-go").addEventListener("click",go);
  inp.addEventListener("keydown",e=>{if(e.key==="Enter")go()});
  inp.addEventListener("input",()=>{paint(el,null);out.innerHTML="";res.textContent="?";res.className=""})}

/* ---------- LOOKUP при несортирани данни ---------- */
function danger(el,W){let sorted=false;
  const draw=()=>{const rows=W.rows.slice();if(sorted)rows.sort((x,y)=>cmp(x[0],y[0]));
    const D={f:"D",data:[W.head].concat(rows),head:true},n=rows.length;
    const codes=W.rows.map(r=>r[0]).slice().sort((x,y)=>cmp(x,y));
    const sel=el.querySelector("select");const v=sel?sel.value:W.v;
    el.innerHTML=`<div class="lk-box"><div><div class="lk-hd">${E(W.title)}<small>Опитай</small></div>${tbl(D)}
      <div class="lk-lg"><span><i class="key"></i>верният ред</span><span><i class="res"></i>LOOKUP – вярно</span><span><i style="background:#fca5a5"></i>LOOKUP – грешно</span></div></div>
      <div class="lk-p"><h4>Сортирани или не?</h4>
      <label class="lk-ck"><input type="checkbox"${sorted?" checked":""}> Подреди кодовете във възходящ ред</label>
      <div class="lk-f v"><label for="${el.id}-v">Кой код търсим?</label><select id="${el.id}-v">${codes.map(c=>`<option${String(c)===String(v)?" selected":""}>${E(c)}</option>`).join("")}</select></div>
      <div class="lk-fx">=LOOKUP(<span class="lk-v">${E(v)}</span><span class="s">;</span><span class="lk-r">A2:A${n+1}</span><span class="s">;</span><span class="lk-i">B2:B${n+1}</span>)</div>
      <div class="lk-fx">=VLOOKUP(<span class="lk-v">${E(v)}</span><span class="s">;</span><span class="lk-r">A2:B${n+1}</span><span class="s">;</span><span class="lk-i">2</span><span class="s">;</span><span class="lk-m">FALSE</span>)</div>
      <button class="lk-go" type="button">Сравни двете формули</button><div class="lk-out" aria-live="polite"></div></div></div>`;
    el.querySelector("input").addEventListener("change",e=>{sorted=e.target.checked;draw()});
    el.querySelector("select").addEventListener("change",()=>draw());
    el.querySelector(".lk-go").addEventListener("click",()=>{const v=el.querySelector("select").value;
      const arr=rows.map(r=>r[0]),k=find(arr,v,true),t=arr.findIndex(x=>cmp(x,v)===0),c={};
      c[(t+1)+",0"]=["key"];c[(t+1)+",1"]=["pt"];
      const good=k===t,lr=k<0?"#N/A":rows[k][1];if(k>=0)c[(k+1)+",1"]=[good?"res":"bad"];
      paint(el,{c});
      el.querySelector(".lk-out").innerHTML=`<div class="lk-dl"><div class="${good?"good":"bad"}"><b>LOOKUP</b> → ${E(lr)} ${good?"✔ вярно":"✘ грешно"+(k<0?" – „не намира“ код, който го има":" – взима друг ред")}</div>
        <div class="good"><b>VLOOKUP … FALSE</b> → ${E(rows[t][1])} ✔ точно съвпадение, без значение от реда</div></div>`
        +(good?"":`<p class="lk-hint" style="margin-top:8px">LOOKUP „разполовява“ списъка, като предполага, че е подреден – при несортирани данни тръгва в грешна посока. Отметнете „Подреди“ и опитайте пак.</p>`)})};
  draw()}

/* ---------- MATCH, INDEX и INDEX + MATCH ---------- */
function im(el,W){const D=W.data,nr=D.length-1,nc=D[0].length;let md=W.mode||0,tk=0;
  const a={v:"Линия",mr:"B2:B5",ir:"C2:C5",n:"3",c:"3",h:"Цена"};
  const cell=(r,c)=>D[r]&&D[r][c]!=null?String(D[r][c]):"";
  const vec=R=>{const L=[];for(let r=R.r1;r<=R.r2;r++)for(let c=R.c1;c<=R.c2;c++)L.push([r,c]);return L};
  const colName=R=>R.c1===R.c2&&R.r1>0?` (${cell(0,R.c1)})`:R.r1===R.r2&&R.r1===0?" (заглавията)":R.c1!==R.c2&&R.r1!==R.r2?" (цялата таблица)":"";
  const MR=["B2:B5","A2:A5","A1:D1"],IR=["C2:C5","A2:A5","D2:D5","A2:D5"],MODES=["MATCH","INDEX","INDEX + MATCH","INDEX + 2 × MATCH"];
  const q=s=>`"${s}"`;
  const fxS={
    m:()=>`=MATCH(<span class="lk-v">${E(q(a.v))}</span><span class="s">;</span><span class="lk-r">${a.mr}</span><span class="s">;</span><span class="lk-m">0</span>)`,
    i:()=>{const R=RG(a.ir),two=R.c1!==R.c2;return `=INDEX(<span class="lk-i">${a.ir}</span><span class="s">;</span><span class="lk-n">${a.n}</span>${two?`<span class="s">;</span><span class="lk-n">${a.c}</span>`:""})`},
    im:()=>`=INDEX(<span class="lk-i">${a.ir}</span><span class="s">;</span><span class="lk-mt"><span>MATCH(</span><span class="lk-v">${E(q(a.v))}</span><span class="s">;</span><span class="lk-r">B2:B5</span><span class="s">;</span><span class="lk-m">0</span>)</span>)`,
    i2:()=>`=INDEX(<span class="lk-i">A2:D5</span><span class="s">;</span><span class="lk-mt"><span>MATCH(</span><span class="lk-v">${E(q(a.v))}</span><span class="s">;</span><span class="lk-r">B2:B5</span><span class="s">;</span><span class="lk-m">0</span>)</span><span class="s">;</span><span class="lk-mt"><span>MATCH(</span><span class="lk-v">${E(q(a.h))}</span><span class="s">;</span><span class="lk-r">A1:D1</span><span class="s">;</span><span class="lk-m">0</span>)</span>)`};
  /* MATCH: позицията на v в областта */
  const match=(v,rs,o,tag)=>{const R=RG(rs),L=vec(R);L.forEach(([r,c],i)=>{o.mk(r,c,"sc");o.b[r+","+c]=(o.b[r+","+c]?o.b[r+","+c]+" ":"")+(tag||"")+(i+1)});
    const k=L.findIndex(([r,c])=>cmp(cell(r,c),v)===0);
    o.st.push(`<b>MATCH</b> търси <b class="lk-v">${E(v)}</b> в <b class="lk-r">${R.s}</b>${colName(R)} и брои ${R.r1===R.r2?"отляво надясно":"отгоре надолу"}: 1, 2, 3…`);
    if(k<0){o.err="#N/A";o.st.push(`<b class="lk-v">${E(v)}</b> я няма в областта → <b class="lk-err">#N/A</b> (от англ. Not Available – няма я).`);return null}
    o.mk(L[k][0],L[k][1],"key");o.st.push(`Намира я на <b class="lk-n">${k+1}</b>-о място (клетка ${COL(L[k][1])}${L[k][0]+1}) → MATCH връща <b class="lk-n">${k+1}</b> – номер, а не текста.`);return k+1};
  /* INDEX: стойността на ред n (и колона c) в областта */
  const index=(rs,n,c,o,nob)=>{const R=RG(rs),two=R.c1!==R.c2&&R.r1!==R.r2,N=R.r1===R.r2?R.c2-R.c1+1:R.r2-R.r1+1;
    vec(R).forEach(([r,cc])=>o.mk(r,cc,"rg"));
    if(nob);else if(two){for(let r=R.r1;r<=R.r2;r++)o.b[r+","+R.c1]=(o.b[r+","+R.c1]?o.b[r+","+R.c1]+" ":"")+"р"+(r-R.r1+1);for(let cc=R.c1;cc<=R.c2;cc++){const K=R.r1+","+cc;o.b[K]=(o.b[K]?o.b[K]+" ":"")+"к"+(cc-R.c1+1)}}
    else vec(R).forEach(([r,cc],i)=>{o.b[r+","+cc]=(o.b[r+","+cc]?o.b[r+","+cc]+" ":"")+(i+1)});
    o.st.push(`<b>INDEX</b> взима областта <b class="lk-i">${R.s}</b>${colName(R)} и брои ${two?`<b class="lk-n">${n}</b> реда надолу и <b class="lk-n">${c}</b> колони надясно`:`<b class="lk-n">${n}</b> ${R.r1===R.r2?"клетки надясно":"клетки надолу"}`} – не търси нищо.`);
    if(n>N||two&&c>R.c2-R.c1+1){o.err="#REF!";o.st.push(`Областта има само ${N} ${two||R.r1!==R.r2?"реда":"клетки"}${two?` и ${R.c2-R.c1+1} колони`:""} → <b class="lk-err">#REF!</b> (няма такова място).`);return null}
    const rr=R.r1===R.r2?R.r1:R.r1+n-1,rc=two?R.c1+c-1:R.r1===R.r2?R.c1+n-1:R.c1;
    if(two){for(let cc=R.c1;cc<=R.c2;cc++)o.mk(rr,cc,"pt");for(let r=R.r1;r<=R.r2;r++)o.mk(r,rc,"pt")}
    o.mk(rr,rc,"res");o.res=cell(rr,rc);o.st.push(`На това място (клетка ${COL(rc)}${rr+1}) е <b class="lk-res">${E(o.res)}</b>.`);return o.res};
  const calc=()=>{const o={c:{},b:{},st:[],res:null,err:null,red:[]};o.mk=(r,c,k)=>{const K=r+","+c;(o.c[K]=o.c[K]||[]).push(k)};
    if(md===0){const k=match(a.v,a.mr,o);o.res=k;o.red=[k==null?o.err:String(k)]}
    else if(md===1){index(a.ir,+a.n,+a.c,o);o.red=[o.err||o.res]}
    else if(md===2){const k=match(a.v,"B2:B5",o);if(k==null)o.red=[`=INDEX(<span class="lk-i">${a.ir}</span><span class="s">;</span><b class="lk-err">#N/A</b>)`,"#N/A"];
      else{o.st.push(`Числото <b class="lk-n">${k}</b> става вторият аргумент на INDEX: <code class="fnl">=INDEX(${a.ir}; ${k})</code>.`);index(a.ir,k,1,o);
        o.red=[`=INDEX(<span class="lk-i">${a.ir}</span><span class="s">;</span><span class="lk-n">${k}</span>)`,o.err||o.res]}}
    else{const k=match(a.v,"B2:B5",o,"р"),j=k==null?null:match(a.h,"A1:D1",o,"к");
      if(k==null||j==null)o.red=["#N/A"];
      else{o.st.push(`Двете числа (ред <b class="lk-n">${k}</b>, колона <b class="lk-n">${j}</b>) влизат в INDEX: <code class="fnl">=INDEX(A2:D5; ${k}; ${j})</code>.`);index("A2:D5",k,j,o,1);
        o.red=[`=INDEX(<span class="lk-i">A2:D5</span><span class="s">;</span><span class="lk-n">${k}</span><span class="s">;</span><span class="lk-n">${j}</span>)`,o.err||o.res]}}
    return o};
  const opt=(k,L)=>`<select id="${el.id}-${k}" data-a="${k}">${L.map(x=>{const [v,t]=Array.isArray(x)?x:[x,x];return `<option value="${E(v)}"${String(v)===String(a[k])?" selected":""}>${E(t)}</option>`}).join("")}</select>`;
  const fld=(k,l,L,cl)=>`<div class="lk-f ${cl}"><label for="${el.id}-${k}">${l}</label>${opt(k,L)}</div>`;
  const vals=rs=>{const R=RG(rs);return vec(R).map(([r,c])=>cell(r,c)).concat(R.r1===0?["Отстъпка"]:R.c1===1?["Гума"]:["P09"]).map((x,i,A)=>i===A.length-1?[x,x+" (няма я – грешка)"]:x)};
  const rname=rs=>[rs,rs+colName(RG(rs))];
  const ctl=()=>{
    if(md===0)return fld("mr","Къде търсим? (областта – един ред или колона)",MR.map(rname),"r")+fld("v","Какво търсим?",vals(a.mr),"v");
    if(md===1){const R=RG(a.ir),two=R.c1!==R.c2,N=R.r2-R.r1+1;return fld("ir","Откъде взимаме? (областта)",IR.map(rname),"i")+fld("n","Номер на реда",Array.from({length:N+1},(_,i)=>[i+1,i+1+(i===N?" (извън областта)":"")]),"n")+(two?fld("c","Номер на колоната",[1,2,3,4].map(x=>[x,x+" ("+cell(0,x-1)+")"]),"n"):"")}
    if(md===2)return fld("v","Кой продукт търсим? (в B2:B5)",vals("B2:B5"),"v")+fld("ir","Какво да върне? (областта на INDEX)",IR.slice(0,3).map(rname),"i");
    return fld("v","Кой продукт? (ред – в B2:B5)",vals("B2:B5"),"v")+fld("h","Коя колона? (заглавие – в A1:D1)",D[0].concat(["Отстъпка"]).map((x,i)=>i===nc?[x,x+" (няма я – грешка)"]:x),"v")};
  const EXP=["MATCH отговаря на въпроса <b>„На кое място е?“</b> – връща номер (позиция), а не стойност.",
    "INDEX отговаря на въпроса <b>„Какво има на място N?“</b> – вие казвате номера, тя връща стойността.",
    "Заедно: <b>MATCH</b> намира <b>на кое място</b> е продуктът, а <b>INDEX</b> взима от <b>същото място</b> в друга колона – дори вляво (кода).",
    "Две MATCH: едното намира <b>реда</b> (продукта), другото – <b>колоната</b> (заглавието), INDEX връща пресечната точка."];
  const draw=()=>{const fk=["m","i","im","i2"][md];
    el.innerHTML=`<div class="lk-md" role="tablist">${MODES.map((m,i)=>`<button type="button" class="${i===md?"on":""}" data-md="${i}">${m}</button>`).join("")}</div>
      <div class="lk-box"><div><div class="lk-hd">${E(W.title||"Таблица")}<small>Опитай</small></div>${tbl({f:"D",data:D})}
      <div class="lk-lg">${md===1?"":'<span><i class="sc"></i>MATCH търси тук (номерата са местата)</span><span><i class="key"></i>намерено</span>'}${md===0?"":'<span><i class="rg"></i>областта на INDEX</span><span><i class="res"></i>резултат</span>'}</div></div>
      <div class="lk-p"><h4>Симулатор: ${MODES[md]}</h4><p class="lk-hint" style="margin:0 0 12px">${EXP[md]}</p>${ctl()}<div class="lk-fx">${fxS[fk]()}</div>
      <button class="lk-go" type="button">Изпълни</button><div class="lk-red"></div><div class="lk-out" aria-live="polite"></div></div></div>`;
    el.querySelectorAll(".lk-md button").forEach(b=>b.addEventListener("click",()=>{md=+b.dataset.md;if(md===2&&a.ir==="A2:D5")a.ir="C2:C5";draw()}));
    el.querySelectorAll("select[data-a]").forEach(x=>x.addEventListener("change",()=>{a[x.dataset.a]=x.value;
      if(x.dataset.a==="mr"){const L=vals(a.mr).map(v=>Array.isArray(v)?v[0]:v);if(!L.includes(a.v))a.v=L[0]}
      if(x.dataset.a==="ir"){const R=RG(a.ir);if(+a.n>R.r2-R.r1+1)a.n="1"}draw()}));
    el.querySelector(".lk-go").addEventListener("click",go)};
  const go=()=>{const o=calc(),t=++tk;paint(el,o);
    el.querySelectorAll(".lk-t td").forEach(td=>{const b=o.b[td.dataset.k];if(b)td.dataset.n=b;else delete td.dataset.n});
    const red=el.querySelector(".lk-red"),out=el.querySelector(".lk-out");red.innerHTML="";out.innerHTML="";
    const L=o.red.map((x,i)=>i===o.red.length-1?`<div class="lk-fx lk-rr"><span class="s">→</span> ${String(x).startsWith("#")?`<b class="lk-err">${E(x)}</b>`:`<b class="lk-res">${E(x)}</b>`}</div>`:`<div class="lk-fx lk-rr"><span class="s">→</span> ${x}</div>`);
    L.forEach((h,i)=>setTimeout(()=>{if(t!==tk)return;red.insertAdjacentHTML("beforeend",h);if(i===L.length-1)out.innerHTML=`<ol class="lk-st">${o.st.map(s=>`<li>${s}</li>`).join("")}</ol>`},400+i*500))};
  draw()}

const C=window.LKW||{};
for(const id in C){const el=document.getElementById(id);if(!el)continue;const W=C[id];
  if(W.f==="IM")im(el,W);else if(W.f==="D")danger(el,W);else if(W.ctl)sim(el,W);else exer(el,W)}
})();
""".replace("%LEG%", json.dumps(LEG))

def js():
    return "window.LKW=" + json.dumps(LKW, ensure_ascii=False) + ";\n" + JS
