from gen import *
CUR = 7
# ---------- интерактивни елементи (l08lk.py), преглед, обобщение, упражнения ----------
from l06lk import orig, ORIG
from l13lk import dg
from l08lk import W, set_data, CSS as LKCSS, js as lkjs
from data import sales as _sales
PVS = _sales(500, 88)
set_data(["Дата", "Град", "Продукт", "Категория", "Продавач", "Брой", "Цена", "Сума"], [[r[0].isoformat()] + r[1:5] + [int(x) for x in r[5:]] for r in PVS])
SIM_PV1 = W("lk-pv1", k="pv", title="Продажби – 500 реда", h="Симулатор: PivotTable", a=dict(r="Град", v="Сума"), tools=["drill"])
SIM_PV2 = W("lk-pv2", k="pv", title="Продажби – 500 реда", h="Симулатор: настройки на обобщаващата таблица", a=dict(r="Продавач", c="Категория", v="Сума", f="Град"), tools=["drill", "refresh"])
SIM_PV3 = W("lk-pv3", k="pv", title="Продажби – 500 реда", h="Симулатор: PivotChart", a=dict(r="Дата", grp=True, v="Сума", ch="line"), tools=["chart", "drill"])

def ovc(c, name, full, what, q, d):
    return (f'<div class="lk-ov {c}">{d}<h3><code class="fnl">{name}</code></h3><p class="lk-ovo">{ORIG[name][1]}</p><p class="lk-ovf">{full}</p><p>{what}</p>'
            f'<dl><dt>Въпрос</dt><dd>{q}</dd></dl></div>')
OBZOR = ("obzor", "Преглед", "Обобщаващи таблици – преглед",
  "От стотици и хиляди редове към кратка таблица „град × месец“ – без нито една формула. Полетата се влачат в четири зони, а Excel групира и пресмята.",
  '<div class="lk-ovs">' +
  ovc("bl", "PivotTable", "групира и пресмята", "Rows и Columns – по какво групираме, Values – какво пресмятаме, Filters – кои редове влизат.", "Колко е оборотът на всеки град по месеци?",
      dg(["bbbbb", "b....", "b....", "b...."])) +
  ovc("gr", "Value Field Settings", "сума, брой, средно, %", "Summarize Values By – Sum, Count, Average; Show Values As – % от общото.", "Колко продажби и какъв дял има всеки продавач?",
      dg(["....G", "....G", "....G", "GGGGG"])) +
  ovc("or", "Slicer", "бутони за филтър", "Щракате „Иво“ – таблицата и диаграмата показват само неговите продажби. Group по месеци, Refresh след промяна.", "Как бързо да видя само един продавач?",
      dg(["ooo..", ".....", "yyyyy", "yyyyy"])) +
  ovc("pu", "PivotChart", "диаграма от таблицата", "Свързана е с обобщаващата таблица – сменят се заедно.", "Как да покажа оборота по месеци на графика?",
      dg([".....", "...G.", ".G.GG", "GGGGG"])) +
  '</div>' +
  '<h3 style="margin-top:28px">Откъде идват имената</h3><p>Командите и зоните в панела PivotTable Fields са на английски:</p>' +
  orig("PivotTable", "Rows", "Columns", "Values", "Filters", "Row Labels", "Grand Total", "Value Field Settings", "Summarize Values By", "Sum", "Count", "Average") +
  orig("Show Values As", "% of Grand Total", "Group", "Slicer", "Timeline", "Drill down", "Refresh", "PivotChart") +
  '<h3 style="margin-top:28px">Как се прави обобщаваща таблица – 4 въпроса</h3>' +
  '<div class="lk-steps4">'
  '<div style="--c:#2563eb"><b>1. По какво групираме редовете?</b><span><b>Rows</b> – градове, продавачи, категории, месеци.</span></div>'
  '<div style="--c:#7c3aed"><b>2. Има ли второ деление?</b><span><b>Columns</b> – напр. категориите като колони. Получава се кръстосана таблица.</span></div>'
  '<div style="--c:#059669"><b>3. Какво пресмятаме?</b><span><b>Values</b> – Сума, Брой… и как: Sum, Count, Average, % of Grand Total.</span></div>'
  '<div style="--c:#ea580c"><b>4. Кои редове влизат?</b><span><b>Filters</b> / <b>Slicer</b> – само един продавач, град или период.</span></div></div>')

OBOB = ("obobshtenie", "Обобщение", "Обобщение: настройките на обобщаващата таблица",
  "Всичко от урока на едно място – къде е и за какво служи.",
  '<div class="lk-cmp">' + table(["Команда / зона", "Превод", "За какво", "Къде в Excel", "Пример"], [
    ["<b>PivotTable</b>", ORIG["PivotTable"][1], "създава обобщаваща таблица", "Insert → PivotTable", "500 продажби → 5 града"],
    ["<b>Rows / Columns</b>", "редове / колони", "по какво се групира", "PivotTable Fields", "Град × Категория"],
    ["<b>Values</b>", ORIG["Values"][1], "какво се пресмята", "PivotTable Fields", "Sum of Сума"],
    ["<b>Summarize Values By</b>", ORIG["Summarize Values By"][1], "Sum, Count, Average, Max, Min", "Value Field Settings", "брой продажби – Count"],
    ["<b>Show Values As</b>", ORIG["Show Values As"][1], "%, разлика, натрупване", "Value Field Settings", "% of Grand Total"],
    ["<b>Group</b>", ORIG["Group"][1], "дати по месеци, числа по интервали", "десен бутон → Group", "Януари, Февруари…"],
    ["<b>Filters / Slicer</b>", ORIG["Slicer"][1], "само избраните редове", "PivotTable Analyze → Insert Slicer", "само Иво"],
    ["<b>Двойно щракване</b>", ORIG["Drill down"][1], "редовете зад едно число", "щракване върху число", "коя продажба е в сумата"],
    ["<b>Refresh</b>", ORIG["Refresh"][1], "новите данни в таблицата", "PivotTable Analyze → Refresh (Alt+F5)", "след промяна в листа"],
    ["<b>PivotChart</b>", ORIG["PivotChart"][1], "диаграма, свързана с таблицата", "PivotTable Analyze → PivotChart", "линия по месеци"]]) + '</div>' +
  card("bl", "Да не се объркаме", "<ul>"
    "<li>Числово поле във Values се <b>сумира</b>, текстово се <b>брои</b>. За брой продажби – Count.</li>"
    "<li>Обобщаващата таблица <b>не</b> се обновява сама – след промяна в данните: <b>Refresh</b>.</li>"
    "<li>Дата в Rows дава по ред за всеки ден – групирайте по месеци (<b>Group</b>).</li>"
    "<li>% of Grand Total – дял от всичко; % of Column Total – дял в колоната.</li>"
    "<li>За промяна във времето – Line, за сравнение – Column, за дял от цялото – Pie.</li></ul>"))

PROV = ("proverka", "Упражнения с проверка", "Упражнения с проверка",
  "Подредете полетата в зоните и натиснете „Провери отговора“. Таблицата „Трябва да се получи“ показва целта – стигнете до нея със същите 500 продажби.",
  '<h3 class="lk-grp">Коя зона, коя настройка?</h3>' +
  W("lk-e1", k="pick", title="В коя зона е полето?", q="Щракнете зоната за всеки случай.", tools=["Rows", "Columns", "Values", "Filters"], qs=[
    ["Градовете да са един под друг.", 0, "Rows – стойностите стават редове."],
    ["Полето „Сума“ трябва да се събере.", 2, "Values – там е това, което се пресмята."],
    ["Категориите да са заглавия на колоните.", 1, "Columns – стойностите стават колони."],
    ["Над таблицата да се избира само един продавач.", 3, "Filters (или Slicer – бутони)."],
    ["Колко бройки са продадени (полето „Брой“).", 2, "Values, Sum of Брой."]]) +
  W("lk-e2", k="pick", title="Коя настройка?", q="Щракнете настройката за всеки въпрос.", tools=["Sum", "Count", "Average", "% of Grand Total", "Group", "Refresh"], qs=[
    ["Колко продажби има всеки продавач?", 1, "Count – брои редовете."],
    ["Какъв дял от общия оборот е всеки град?", 3, "Show Values As → % of Grand Total."],
    ["Колко е средната стойност на една продажба за всеки продукт?", 2, "Summarize Values By → Average."],
    ["Сумите по месеци вместо по дни.", 4, "Десен бутон върху дата → Group → Months."],
    ["Променихте число в данните, а таблицата показва старото.", 5, "Refresh (Alt+F5)."],
    ["Общият оборот за всяка категория.", 0, "Sum – по подразбиране за числата."]]) +
  W("lk-e3", k="pick", title="Коя диаграма?", q="Изберете вида PivotChart.", tools=["Column", "Line", "Pie"], qs=[
    ["Как се мени оборотът от януари до юни?", 1, "Line – промяна във времето."],
    ["Кой град продава най-много?", 0, "Column – сравнение между категории."],
    ["Какъв дял от оборота има всяка от 3 категории?", 2, "Pie – части от цялото."]]) +
  '<h3 class="lk-grp">Направете обобщаващата таблица</h3>' +
  W("lk-e4", k="pv", ex=True, title="Продажби – 500 реда", a=dict(), goal=dict(r="Град", v="Сума"), q="Задача: Общият оборот за всеки град.", okmsg="Rows: Град, Values: Sum of Сума.") +
  W("lk-e5", k="pv", ex=True, title="Продажби – 500 реда", a=dict(), goal=dict(r="Продавач", v="Сума", fn="count"), q="Задача: Колко продажби (сделки) има всеки продавач?", okmsg="Rows: Продавач, Values: Сума с Count.") +
  W("lk-e6", k="pv", ex=True, title="Продажби – 500 реда", a=dict(), goal=dict(r="Категория", v="Сума", sh="pct"), q="Задача: Какъв дял от общия оборот има всяка категория?", okmsg="Rows: Категория, Values: Sum of Сума, Show Values As: % of Grand Total.") +
  W("lk-e7", k="pv", ex=True, title="Продажби – 500 реда", a=dict(), goal=dict(r="Дата", grp=True, c="Категория", v="Сума"), q="Задача: Оборотът по месеци (редове) и категории (колони).", okmsg="Rows: Дата, групирана по месеци; Columns: Категория; Values: Sum of Сума.") +
  W("lk-e8", k="pv", ex=True, title="Продажби – 500 реда", a=dict(), goal=dict(r="Продукт", v="Сума", fn="average"), q="Задача: Средната стойност на една продажба за всеки продукт.", okmsg="Rows: Продукт, Values: Сума с Average.") +
  W("lk-e9", k="pv", ex=True, title="Продажби – 500 реда", a=dict(), goal=dict(r="Град", c="Категория", v="Сума", f="Продавач", sel=["Иво"]), q="Задача: Оборотът на Иво по градове и категории.", okmsg="Rows: Град, Columns: Категория, Values: Sum of Сума и Slicer „Продавач“ – само Иво."))

L = dict(
 desc="Хиляди редове продажби се превръщат в кратка таблица „град × месец“ с няколко щраквания – и в диаграма, която се обновява сама.",
 big="🧊",
 words=["PivotTable", "Rows", "Columns", "Values", "Slicer", "PivotChart"],
 bg=["PivotTable", "PivotChart", "Rows", "Columns", "Values", "Filters", "Σ Sum", "Count", "Slicer", "Refresh", "Group", "% of Total", "Grand Total", "📊"],
 sections=[
 ("pivot", "Какво е", "Какво е обобщаваща таблица", "Обобщаващата таблица (<b>PivotTable</b>) групира и обобщава големи данни, без да пишем нито една формула. Сменяме изгледа с влачене на полета.",
  grid(
   card("bl", "Изходни данни", "<p>Трябва да са <b>списък</b>: заглавия в първия ред, без празни редове и обединени клетки, един запис на ред. Най-добре – превърнати в таблица (<kbd>Ctrl</kbd>+<kbd>T</kbd>), за да се включват новите редове.</p>"),
   card("gr", "Създаване", "<ol><li>Щракнете в данните.</li><li><b>Insert → PivotTable</b>.</li><li>Изберете New Worksheet → OK.</li><li>Вдясно е панелът <b>PivotTable Fields</b> – влачете полетата в четирите зони.</li></ol>"),
   card("or", "Четирите зони", table(["Зона", "Какво прави"], [["<b>Rows</b>", "стойностите стават редове (напр. Град)"], ["<b>Columns</b>", "стойностите стават колони (напр. Месец)"], ["<b>Values</b>", "какво се пресмята (Sum of Сума)"], ["<b>Filters</b>", "филтър за цялата таблица (напр. Година)"]])),
  ) + '<h3 style="margin-top:26px">Изпробвайте: четирите зони</h3><p>Сменете полетата в Rows, Columns и Values и вижте как 500-те реда се обобщават. Щракнете число в таблицата – долу се оцветяват редовете, от които е получено (като двойно щракване в Excel).</p>' + SIM_PV1 +
  ex("Пример: от 1200 реда продажби към отговор", "<p>Изходни данни (откъс):</p>" + sheet([["Дата", "Град", "Продукт", "Продавач", "Сума"], ["03.01", "Плевен", "Лаптоп", "Иво", "2400"], ["05.01", "София", "Мишка", "Ема", "375"], ["12.02", "Плевен", "Мишка", "Иво", "200"], ["…", "…", "…", "…", "…"]]) + "<p>Rows: <b>Град</b>, Columns: <b>Продукт</b>, Values: <b>Sum of Сума</b> →</p>" + sheet([["Sum of Сума", "Лаптоп", "Мишка", "Grand Total"], ["Варна", "36 000", "3 100", ("39 100", "g")], ["Плевен", "52 800", "4 900", ("57 700", "g")], ["София", "81 600", "7 250", ("88 850", "g")], [("Grand Total", "g"), ("170 400", "g"), ("15 250", "g"), ("185 650", "y")]]) + "<p>Веднага виждаме: София продава най-много, а лаптопите носят 92% от приходите.</p>")),
 ("nastroiki", "Настройки", "Настройки на обобщаващата таблица", "Обобщаващата таблица може да пресмята не само суми.",
  grid(
   card("gr", "Summarize Values By", "<p>Щракнете полето във Values → <b>Value Field Settings</b>:</p><ul><li><b>Sum</b> – сума (за числа по подразбиране);</li><li><b>Count</b> – брой (за текст по подразбиране) – колко продажби;</li><li><b>Average</b> – средно;</li><li><b>Max / Min</b>.</li></ul>"),
   card("or", "Show Values As", "<ul><li><b>% of Grand Total</b> – дял от общото;</li><li><b>% of Column/Row Total</b>;</li><li><b>Difference From</b> – разлика спрямо предходен месец;</li><li><b>Running Total</b> – натрупана сума;</li><li><b>Rank</b> – класиране.</li></ul>"),
   card("bl", "Групиране", "<p>Десен бутон върху дати → <b>Group</b> → Months, Quarters, Years – по месеци/тримесечия. Числа (възраст) → групи през 10: 10–19, 20–29…</p>"),
   card("rd", "Обновяване!", "<p>Обобщаващата таблица <b>не</b> се обновява сама при промяна в данните. Натиснете <b>Refresh</b> (PivotTable Analyze → Refresh, или <kbd>Alt</kbd>+<kbd>F5</kbd>). Ако сте добавили редове извън областта – Change Data Source (или ползвайте таблица Ctrl+T).</p>"),
  ) + grid(
   card("gr", "Slicer – бутони за филтър", "<p>PivotTable Analyze → <b>Insert Slicer</b> → изберете поле (Продавач). Появяват се бутони – щракате „Иво“ и таблицата показва само неговите продажби. Удобно за табла (dashboards).</p>"),
   card("or", "Timeline", "<p>Insert Timeline – плъзгач за период от време (месеци, тримесечия) за полета с дати.</p>"),
   card("bl", "Детайли (Drill down)", "<p>Двойно щракване върху число (напр. 52 800) отваря нов лист с всички редове, от които е получено. Така проверяваме откъде идва сумата.</p>"),
  ) + '<h3 style="margin-top:26px">Изпробвайте: Value Field Settings, Group, Slicer и Refresh</h3><p>Сменете Sum на Count или Average, покажете числата като % от общото, щракнете бутоните на Slicer-а. „Промени изходните данни“ сменя една сума – таблицата се обновява едва след Refresh.</p>' + SIM_PV2 + ex("Още примери: какви въпроси решава", table(["Въпрос", "Rows", "Columns", "Values"], [["Колко продажби има всеки продавач?", "Продавач", "", "Count of Сума"], ["Каква е средната оценка по предмет и клас?", "Предмет", "Клас", "Average of Оценка"], ["Как се менят приходите по месеци?", "Дата (Group: Months)", "", "Sum of Сума"], ["Какъв % от бюджета е всяка категория разходи?", "Категория", "", "Sum, Show as % of Grand Total"]]))),
 ("diagrami", "Обобщаващи диаграми", "Обобщаващи диаграми (PivotChart)", "PivotChart е диаграма, свързана с обобщаваща таблица. Когато сменим полетата или филтъра в таблицата, диаграмата се сменя също.",
  grid(
   card("gr", "Създаване", "<p>Щракнете в обобщаващата таблица → <b>PivotTable Analyze → PivotChart</b> → изберете вид. Или направо: Insert → <b>PivotChart</b> от изходните данни (създава и таблицата).</p><p>В диаграмата има бутони за полета (▼), с които се филтрира направо.</p>"),
   card("or", "Кой вид диаграма?", table(["Цел", "Вид"], [["сравнение между категории", "Column / Bar"], ["промяна във времето", "Line"], ["дял от цялото (до 5–6 части)", "Pie / Doughnut"], ["две категории наведнъж", "Clustered / Stacked Column"]])),
  ) + '<h3 style="margin-top:26px">Изпробвайте: PivotChart</h3><p>Диаграмата е свързана с таблицата: сменете полето в Rows или вида на диаграмата, добавете Columns – появява се по една линия или стълб за всяка стойност.</p>' + SIM_PV3 + ex("Пример: Sum of Сума по Град (Clustered Column)", '<div style="display:flex;gap:18px;align-items:flex-end;justify-content:center;height:170px;padding:10px">' + ''.join(f'<div style="text-align:center;font-size:13px"><div style="width:56px;height:{h}px;background:{c};border-radius:6px 6px 0 0"></div>{g}<br><b>{v}</b></div>' for g, v, h, c in [("Варна", "39 100", 58, "#3b6fd4"), ("Плевен", "57 700", 86, "#2a8f6f"), ("София", "88 850", 132, "#e8860a")]) + '</div><p>Добавим ли Slicer „Продукт“ и изберем „Мишка“, стълбовете се преизчисляват само за мишките.</p>')),
 ],
 tasks=[
  task("Имате 2000 реда с колони Дата, Магазин, Категория, Сума. Как ще получите общата сума за всеки магазин?", "Insert → PivotTable", "<p>Insert → PivotTable → New Worksheet. <b>Rows: Магазин</b>, <b>Values: Sum of Сума</b>.</p>"),
  task("Същата таблица – искате магазините по редове и категориите по колони. Какво променяте?", "", "<p>Довлачете <b>Категория</b> в зоната <b>Columns</b>.</p>"),
  task("Трябва ви броят на покупките (не сумата) за всеки магазин. Как?", "Value Field Settings", "<p>Щракнете „Sum of Сума“ → Value Field Settings → <b>Count</b>.</p>"),
  task("Искате да видите какъв процент от общия оборот е всеки магазин.", "Show Values As", "<p>Value Field Settings → <b>Show Values As → % of Grand Total</b>.</p>"),
  task("В колона Дата има дни. Как да видите сумите по месеци и тримесечия?", "Group", "<p>Сложете Дата в Rows → десен бутон върху дата → <b>Group</b> → изберете Months и Quarters.</p>"),
  task("Променихте суми в изходните данни, но обобщаващата таблица показва старите числа. Защо и какво правите?", "", "<p>Тя не се преизчислява автоматично. Натиснете <b>Refresh</b> (<kbd>Alt</kbd>+<kbd>F5</kbd>).</p>"),
  task("Учителят иска бутони, с които бързо да избира клас (11а, 11б, 11в) и да вижда средните оценки само за него.", "", "<p>PivotTable Analyze → <b>Insert Slicer</b> → Клас.</p>"),
  task("Една сума в обобщаващата таблица изглежда подозрително голяма. Как да видите от кои редове е получена?", "", "<p>Щракнете два пъти върху числото – Excel създава лист с всички редове зад него (drill down).</p>"),
  task("Каква обобщаваща диаграма ще изберете, за да покажете как се менят приходите по месеци през годината?", "", "<p><b>Line</b> (линейна) – най-добре показва промяна във времето.</p>"),
  task("Направете обобщаваща таблица за средна оценка по предмет (редове) и клас (колони) от списък Ученик, Клас, Предмет, Оценка.", "", "<p>Rows: <b>Предмет</b>, Columns: <b>Клас</b>, Values: <b>Оценка</b> → Value Field Settings → <b>Average</b>.</p>"),
 ],
 quiz=[
  ("Коя команда създава обобщаваща таблица?", ["Data → Subtotal", "Insert → PivotTable", "Home → Format as Table", "Data → Filter"], 1, "Insert → PivotTable."),
  ("В коя зона се слага полето, което се пресмята (напр. Сума)?", ["Rows", "Columns", "Values", "Filters"], 2, "Values съдържа пресмятаните стойности."),
  ("Каква е функцията по подразбиране за числово поле във Values?", ["Count", "Sum", "Average", "Max"], 1, "За числа – Sum; за текст – Count."),
  ("Какво трябва да направите след промяна в изходните данни?", ["нищо", "Refresh", "да изтриете таблицата", "Ctrl+Z"], 1, "Обобщаващата таблица се обновява с Refresh."),
  ("Какво е Slicer?", ["вид диаграма", "бутони за бърз филтър", "формула", "защита"], 1, "Визуален филтър с бутони."),
  ("Как се показват сумите като процент от общото?", ["Group", "Show Values As → % of Grand Total", "Sort", "Filters"], 1, "Show Values As."),
  ("Какво става при двойно щракване върху число в обобщаваща таблица?", ["изтрива се", "отваря се лист с редовете, от които е получено", "сменя се на процент", "нищо"], 1, "Drill down показва детайлите."),
  ("PivotChart се различава от обикновена диаграма, защото:", ["е само кръгова", "е свързана с обобщаваща таблица и се мени с нея", "не може да се филтрира", "не се обновява"], 1, "Свързана е с PivotTable."),
  ("Как да видите сумите по месеци, ако имате дати?", ["Group → Months", "Sort", "Count", "Slicer"], 0, "Групиране на датите."),
  ("За дял от цялото (4 категории) е най-подходяща:", ["Line", "Pie", "Scatter", "Area"], 1, "Кръговата диаграма показва части от цялото."),
 ],
)

# ---------- нагледно в Excel ----------
addto(L, "pivot", '<div class="grid2">' + xl([["Дата", "Град", "Продукт", "Продавач", "Сума"], ["03.01", "Плевен", "Лаптоп", "Иво", "2400"], ["05.01", "София", "Мишка", "Ема", "375"], ["12.02", "Плевен", "Мишка", "Иво", "200"], ["14.02", "Варна", "Лаптоп", "Ема", "1200"]],
   sel="B3", tab="Insert", hi="PivotTable", file="Продажби.xlsx", sheets=("Данни",), cap="Щракнете в данните → <b>Insert → PivotTable</b>.") +
   dlg("PivotTable from table or range", [("#Select a table or range", ), ("Table/Range:", "Данни!$A$1:$E$1201", True), ("#Choose where you want the PivotTable to be placed", ), ("◉ New Worksheet", True), ("○ Existing Worksheet", )], cap="Excel сам маркира целия списък. Изберете New Worksheet → OK.") + '</div>')
addto(L, "pivot", '<div class="grid2">' + pivotpanel(["Дата", "Град", "Продукт", "Продавач", "Сума"], rows=["Град"], cols=["Продукт"], vals=["Sum of Сума"], cap="Панелът вдясно: влачете полетата в четирите зони") +
   xl([["Sum of Сума", "Лаптоп", "Мишка", "Grand Total"], ["Варна", "36 000", "3 100", "39 100"], ["Плевен", "52 800", "4 900", "57 700"], ["София", "81 600", "7 250", "88 850"], ["Grand Total", "170 400", "15 250", "185 650"]],
   sel="B3", fbar="52800", tab="PivotTable Analyze", hi="Refresh", file="Продажби.xlsx", sheets=("Лист2", "Данни"), sheet="Лист2", cap="Готовата обобщаваща таблица е на нов лист. При промяна в данните – <b>PivotTable Analyze → Refresh</b>.") + '</div>')
addto(L, "nastroiki", '<div class="grid2">' + dlg("Value Field Settings", [("Source Name:", "Сума"), ("Custom Name:", "Sum of Сума"), ("#Summarize value field by", ), ("html", '<div class="in" style="font-family:inherit"><b style="background:#cce4d5">Sum</b><br>Count<br>Average<br>Max<br>Min</div>')], tabs=["Summarize Values By", "Show Values As"], tabon="Summarize Values By", cap="Щракнете полето в зоната Values → Value Field Settings") +
   dlg("Insert Slicers", [("☐ Дата", ), ("☐ Град", ), ("☐ Продукт", ), ("☑ Продавач", True), ("html", '<div class="sec">Резултат:</div><div class="zn" style="grid-template-columns:1fr"><div><b>Продавач</b><em>Ема</em><em style="background:#1d6f42;color:#fff">Иво</em><em>Петя</em></div></div>')], cap="PivotTable Analyze → Insert Slicer → бутони за филтър") + '</div>')

# ---------- файл за практика ----------
from data import sales
S = sales(500, 88)
rows = [["Дата", "Град", "Продукт", "Категория", "Продавач", "Брой", "Цена", "Сума"]] + S
def grp(i, j=7, f=sum):
    d = {}
    for r in S: d.setdefault(r[i], []).append(r[j])
    return {k: f(v) for k, v in d.items()}
byc = grp(1); bys = grp(4, 7, len); bycat = grp(3); tot = sum(r[7] for r in S)
bym = {}
for r in S: bym[r[0].month] = bym.get(r[0].month, 0) + r[7]
MN = ["", "Януари", "Февруари", "Март", "Април", "Май", "Юни", "Юли"]
bm = max(bym, key=bym.get)
avgp = grp(2, 7, lambda v: sum(v) / len(v))
f = lambda x: f"{x:,}".replace(",", " ")
L["file"] = dict(name="urok-8-pivot.xlsx", title="500 продажби за първото полугодие", about="Идеални данни за обобщаващи таблици.",
 sheets=[dict(name="Данни", rows=rows, fmt={"G2:H501": "#,##0"})],
 tasks=[
  task("Направете обобщаваща таблица: Rows = Град, Values = Sum of Сума. Кой град има най-голям оборот?", "Insert → PivotTable", "<p>" + ", ".join(f"{k}: <b>{f(v)}</b>" for k, v in sorted(byc.items(), key=lambda x: -x[1])) + f". Общо: {f(tot)}.</p>"),
  task("Сменете функцията на Count. Колко продажби има всеки продавач?", "Value Field Settings → Count", "<p>" + ", ".join(f"{k}: <b>{v}</b>" for k, v in sorted(bys.items(), key=lambda x: -x[1])) + ".</p>"),
  task("Rows = Категория, Values = Сума с Show Values As → % of Grand Total. Какъв дял имат компютрите?", "", "<p>" + ", ".join(f"{k}: <b>{v/tot*100:.1f}%</b>" for k, v in sorted(bycat.items(), key=lambda x: -x[1])) + ".</p>"),
  task("Rows = Дата, групирайте по месеци. Кой месец е с най-голям оборот?", "десен бутон → Group → Months", f"<p><b>{MN[bm]}</b> – {f(bym[bm])}. " + ", ".join(f"{MN[k]} {f(v)}" for k, v in sorted(bym.items())) + ".</p>"),
  task("Средната сума на една продажба по продукти: кой продукт има най-висока?", "Average", "<p>" + ", ".join(f"{k}: {v:.2f}" for k, v in sorted(avgp.items(), key=lambda x: -x[1])) + ".</p>"),
  task("Направете Rows = Град, Columns = Категория, Values = Сума и добавете Slicer „Продавач“. Колко е оборотът на Иво в София?", "щракнете „Иво“ в Slicer-а", f"<p><b>{f(sum(r[7] for r in S if r[4]=='Иво' and r[1]=='София'))}</b>.</p>"),
  task("От таблицата в задача 1 направете PivotChart (Clustered Column). Добавете Timeline по Дата и изберете само март.", "PivotTable Analyze → PivotChart; Insert Timeline", "<p>Стълбовете показват оборота по градове само за март: " + ", ".join(f"{k} {f(sum(r[7] for r in S if r[1]==k and r[0].month==3))}" for k in sorted(byc)) + ".</p>"),
 ])

L["sections"].insert(0, OBZOR)
L["sections"].append(OBOB)
L["sections"].append(PROV)
L["css"] = L.get("css", "") + LKCSS
import fxclick
L["css"] += fxclick.CSS
L["js"] = lkjs() + fxclick.JS
