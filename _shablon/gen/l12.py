from gen import *
CUR = 11
L = dict(
 desc="Данните рядко се раждат в Excel. Как да вземем таблица от CSV файл, от уеб страница или от база данни – и да я обновяваме с едно щракване.",
 big="📥",
 words=["CSV", "TXT", "Get Data", "Power Query", "Web", "Refresh"],
 bg=["CSV", "TXT", "JSON", "XML", "Get Data", "Power Query", "From Web", "From Text", "Refresh", "UTF-8", ";", ",", "Tab", "Text to Columns", "Access", "SQL"],
 sections=[
 ("iztochnici", "Източници", "Откъде идват данните", "Програмите, сайтовете и устройствата изнасят данни в стандартни формати, които Excel може да прочете.",
  table(["Формат", "Какво е", "Пример"], [["<b>CSV</b> (.csv)", "текст, стойностите са разделени със запетая или точка и запетая", "изнесени оценки от електронен дневник, банково извлечение"], ["<b>TXT</b> (.txt)", "текст с разделител табулация или фиксирана ширина", "отчет от стара счетоводна програма, данни от датчик"], ["<b>XML / JSON</b>", "структуриран текст с етикети", "данни от отворени API, портал за отворени данни"], ["<b>Уеб страница</b>", "HTML таблица", "валутни курсове, класиране в спорта, статистика на НСИ"], ["<b>База данни</b>", "Access, SQL Server, MySQL", "склад, клиенти на фирма"], ["<b>Друг Excel файл</b>", ".xlsx", "отчети от няколко клона"]]) +
  ex("Как изглежда един CSV файл, отворен в Notepad", fx("Име;Клас;Математика;БЕЛ\nАни Петрова;11а;6;5\nБорис Иванов;11а;4;5\nВики Колева;11б;5;6", "всеки ред е запис, точката и запетаята отделя колоните") + "<p>Excel го превръща в таблица с 4 колони и 3 реда данни.</p>")),
 ("text", "Текстови файлове", "Внасяне на текстови и CSV файлове", "Има два пътя: директно отваряне и – по-добрият – <b>Data → Get Data</b>.",
  grid(
   card("gr", "Data → From Text/CSV", "<ol><li><b>Data → Get Data → From File → From Text/CSV</b> (или бутона From Text/CSV).</li><li>Изберете файла.</li><li>В прегледа проверете <b>File Origin</b> (кодировка – за кирилица <b>65001: Unicode (UTF-8)</b> или 1251: Cyrillic) и <b>Delimiter</b> (Semicolon, Comma, Tab).</li><li><b>Load</b> – данните влизат като таблица в нов лист; <b>Transform Data</b> – отваря Power Query за почистване.</li></ol>"),
   card("or", "Чести проблеми", table(["Проблем", "Решение"], [["кирилицата е „Ð˜Ð¼Ðµ“", "сменете File Origin на UTF-8"], ["всичко е в една колона", "грешен разделител – изберете ; или ,"], ["0888… става 888…", "задайте колоната като Text"], ["датите са разбъркани (месец/ден)", "задайте Locale/регион на източника"], ["числата са текст (вляво)", "десетичният знак е различен: 3.5 и 3,5"]])),
  ) + grid(
   card("bl", "Text to Columns", "<p>Ако данните вече са в една колона (напр. „Петров;Иван;11а“): маркирайте я → <b>Data → Text to Columns</b> → Delimited → изберете разделителя → Finish.</p><p>Fixed width – когато всяка колона заема точно определен брой знаци.</p>"),
   card("gr", "Обратно: запис като CSV", "<p>File → Save As → <b>CSV UTF-8 (Comma delimited)</b>. Записва се само активният лист и само стойностите (без формули и форматиране). Използва се, за да се качат данни в друга система.</p>"),
  )),
 ("web", "От уеб и бази", "Данни от уеб страница и от бази данни", "Excel може да взема таблици директно от интернет или от база данни и да ги обновява.",
  grid(
   card("gr", "Data → From Web", "<ol><li>Копирайте адреса на страница с таблица (напр. валутни курсове на централна банка или класиране на лига).</li><li><b>Data → From Web</b> → поставете URL → OK.</li><li>В <b>Navigator</b> изберете таблицата (Table 0, Table 1…) – вдясно има преглед.</li><li><b>Load</b>.</li></ol>" + tip("След ден натиснете <b>Refresh</b> – Excel взема новите курсове, без да копирате ръчно.")),
   card("bl", "От база данни", "<p><b>Data → Get Data → From Database</b> → From Microsoft Access Database / From SQL Server. Избирате таблици или заявки. Данните остават в базата – Excel е „прозорец“ към тях.</p><p><b>Къде:</b> отчет за продажбите от склада на фирма, който се обновява всяка сутрин.</p>"),
   card("or", "От друга работна книга и папка", "<p><b>From Workbook</b> – лист от друг Excel файл.<br><b>From Folder</b> – обединява всички файлове от папка (напр. 12 месечни отчета) в една таблица. Новите файлове в папката влизат при Refresh.</p>"),
  )),
 ("powerquery", "Power Query", "Почистване с Power Query и обновяване", "Power Query (Transform Data) е редакторът, в който подготвяме данните, преди да влязат в листа. Всяка стъпка се записва и се повтаря автоматично при Refresh.",
  grid(
   card("gr", "Често използвани стъпки", "<ul><li><b>Remove Columns</b> – махане на ненужни колони;</li><li><b>Remove Rows → Remove Duplicates / Blank Rows</b>;</li><li><b>Data Type</b> – число, дата, текст;</li><li><b>Split Column</b> – по разделител (име и фамилия);</li><li><b>Replace Values</b> – „н/а“ → празно;</li><li><b>Filter</b> – само нужните редове;</li><li><b>Trim</b> – премахва излишни интервали.</li></ul>"),
   card("or", "Applied Steps", "<p>Вдясно е списъкът <b>Applied Steps</b> – като рецепта. Може да се изтрие или промени стъпка. Накрая: <b>Close &amp; Load</b>.</p><p>Следващия месец пускате нов файл на същото място → <b>Refresh</b> → всички стъпки се изпълняват отново.</p>"),
   card("bl", "Обновяване и връзки", "<ul><li><b>Data → Refresh All</b> (<kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>F5</kbd>).</li><li><b>Queries &amp; Connections</b> – списък с връзките.</li><li>Properties → <b>Refresh every N minutes</b> / <b>Refresh data when opening the file</b>.</li></ul>"),
  ) + ex("Пример: месечен отчет от електронния дневник", "<ol><li>От дневника изнасяте оценките като CSV.</li><li>Data → From Text/CSV → <b>Transform Data</b>.</li><li>Махате колоните „ЕГН“ и „Телефон“ (лични данни), задавате тип Number на оценките, филтрирате само класа.</li><li>Close &amp; Load → правите обобщаваща таблица по предмети.</li><li>Следващия месец замествате CSV файла с новия → <b>Refresh All</b> → отчетът е готов за секунди.</li></ol>")),
 ],
 tasks=[
  task("Получихте файл „uchenici.csv“. Как да го внесете в Excel така, че кирилицата да се вижда правилно?", "File Origin", "<p>Data → <b>From Text/CSV</b> → изберете файла → File Origin: <b>65001: Unicode (UTF-8)</b> (или 1251 Cyrillic, ако е по-стар файл) → Load.</p>"),
  task("След отваряне на CSV всички данни са в колона A, разделени с „;“. Как да ги разделите по колони?", "Text to Columns", "<p>Маркирайте колона A → Data → <b>Text to Columns</b> → Delimited → отметка <b>Semicolon</b> → Finish.</p>"),
  task("Телефонните номера 0888123456 се показват като 888123456. Как да го избегнете при внасяне?", "", "<p>В Power Query (или в стъпка 3 на Text to Columns) задайте типа на колоната като <b>Text</b>.</p>"),
  task("Искате всеки ден в таблицата да са актуалните валутни курсове от сайта на банка. Как?", "", "<p>Data → <b>From Web</b> → URL на страницата → изберете таблицата в Navigator → Load. После всеки ден <b>Refresh</b> или Properties → Refresh when opening the file.</p>"),
  task("Имате 12 файла с еднакви колони – по един за месец – в една папка. Как да ги обедините в една таблица?", "", "<p>Data → Get Data → From File → <b>From Folder</b> → изберете папката → <b>Combine &amp; Load</b>.</p>"),
  task("Внесените данни съдържат повтарящи се редове и празни редове. Как да ги почистите така, че почистването да се повтаря при всяко обновяване?", "Power Query", "<p>Transform Data → Home → Remove Rows → <b>Remove Duplicates</b> и <b>Remove Blank Rows</b> → Close &amp; Load. Стъпките се пазят в Applied Steps и се изпълняват при Refresh.</p>"),
  task("Трябва да изпратите таблицата към друга програма, която чете само CSV. Как я записвате и какво ще се загуби?", "", "<p>File → Save As → <b>CSV UTF-8</b>. Записва се само активният лист, само стойностите – формулите, форматирането, диаграмите и другите листове се губят.</p>"),
  task("Колона „Пълно име“ съдържа „Петров Иван“. Как да я разделите на Фамилия и Име?", "разделител интервал", "<p>Data → Text to Columns → Delimited → <b>Space</b>; или в Power Query → <b>Split Column → By Delimiter</b> → Space. (Може и Flash Fill – <kbd>Ctrl</kbd>+<kbd>E</kbd>.)</p>"),
  task("Преди да споделите внесен отчет с родителите, какво трябва да премахнете?", "", "<p>Личните данни – ЕГН, адреси, телефони, имейли – в Power Query с <b>Remove Columns</b>, за да не влязат изобщо в листа.</p>"),
 ],
 quiz=[
  ("Какво е CSV файл?", ["картинка", "текстов файл със стойности, разделени със запетая или точка и запетая", "база данни", "Excel с формули"], 1, "Comma-Separated Values."),
  ("Къде е командата за внасяне на CSV?", ["Insert → CSV", "Data → From Text/CSV", "File → Print", "Home → Paste"], 1, "Data → Get Data → From Text/CSV."),
  ("Кирилицата се вижда като странни знаци. Какво сменяте?", ["шрифта", "File Origin (кодировката) на UTF-8", "разделителя", "формата на клетката"], 1, "Кодировката определя как се четат буквите."),
  ("Всички данни са в една колона. Вероятната причина е:", ["грешен разделител", "грешна кодировка", "твърде много редове", "защитен файл"], 0, "Изберете правилния Delimiter."),
  ("Коя команда разделя текст от една колона в няколко?", ["Merge", "Text to Columns", "Sort", "Subtotal"], 1, "Data → Text to Columns."),
  ("Какво прави Refresh при внесени данни?", ["изтрива ги", "взема отново данните от източника", "сортира ги", "записва файла"], 1, "Обновява от източника."),
  ("Какво е Power Query?", ["вид диаграма", "редактор за внасяне и почистване на данни", "функция за търсене", "защита"], 1, "Transform Data отваря Power Query."),
  ("Какво пази Applied Steps?", ["резервни копия", "стъпките за почистване, които се повтарят при Refresh", "паролите", "формулите в листа"], 1, "Записаната „рецепта“."),
  ("Какво се губи при запис като CSV?", ["нищо", "формулите, форматирането и другите листове", "само цветовете", "само числата"], 1, "CSV пази само стойностите на един лист."),
  ("Как се обединяват много еднакви файлове от папка?", ["From Folder", "From Web", "Copy/Paste", "Merge Cells"], 0, "Get Data → From Folder → Combine."),
 ],
)

# ---------- нагледно в Excel ----------
addto(L, "text", '<div class="grid2">' + xl([["", "", ""], ["", "", ""], ["", "", ""]], sel="A1", fbar="", tab="Data", hi="From Text/CSV", file="Книга1.xlsx", cap="<b>Data → From Text/CSV</b> → изберете файла.") +
   dlg("uchenici.csv", [("File Origin:", "65001: Unicode (UTF-8) ▾", True), ("Delimiter:", "Semicolon ▾", True), ("Data Type Detection:", "Based on first 200 rows ▾"),
       ("html", '<table><tr><th>Име</th><th>Клас</th><th>Математика</th><th>БЕЛ</th></tr><tr><td>Ани Петрова</td><td>11а</td><td>6</td><td>5</td></tr><tr><td>Борис Иванов</td><td>11а</td><td>4</td><td>5</td></tr><tr><td>Вики Колева</td><td>11б</td><td>5</td><td>6</td></tr></table>')],
       btns=("Load ▾", "Transform Data", "Cancel"), hibtn="Load ▾", cap="Прозорецът за преглед: проверете кодировката и разделителя, после Load") + '</div>', first=True)
addto(L, "text", '<div class="grid2">' + dlg("Convert Text to Columns Wizard – Step 2 of 3", [("#Delimiters", ), ("☐ Tab", ), ("☑ Semicolon", True), ("☐ Comma", ), ("☐ Space", ), ("html", '<table><tr><td>Петров</td><td>Иван</td><td>11а</td></tr><tr><td>Колева</td><td>Мария</td><td>11б</td></tr></table>')], btns=("< Back", "Next >", "Finish"), hibtn="Finish", cap="Data → Text to Columns → Delimited → Semicolon") +
   xl([["Петров;Иван;11а", "", ""], ["Колева;Мария;11б", "", ""], ["Димов;Петър;11а", "", ""]], sel="A1", rng="A1:A3", tab="Data", hi="Text to Columns", file="Ученици.xlsx", cap="Преди: всичко е в колона A. След Finish: фамилия в A, име в B, клас в C.") + '</div>')
addto(L, "powerquery", '<figure class="xlw"><div class="xl-title"><span>Power Query Editor – uchenici</span><i>— ▢ ✕</i></div><div class="xl-tabs"><span class="on">Home</span><span>Transform</span><span>Add Column</span><span>View</span></div>'
   '<div class="xl-rib"><div class="xl-grp has"><div class="xl-btns"><span class="xl-b hi">Close &amp; Load<i class="xl-m">1</i></span><span class="xl-b">Refresh Preview</span><span class="xl-b">Remove Columns</span><span class="xl-b">Remove Rows ▾</span><span class="xl-b">Split Column ▾</span><span class="xl-b">Data Type: Whole Number ▾</span><span class="xl-b">Replace Values</span></div><div class="xl-gn">Home</div></div></div>'
   '<div style="display:grid;grid-template-columns:minmax(0,1fr) 190px"><div class="xl-grid"><table><tr><th>ABC Име</th><th>ABC Клас</th><th>1²3 Математика</th><th>1²3 БЕЛ</th></tr><tr><td>Ани Петрова</td><td>11а</td><td class="n">6</td><td class="n">5</td></tr><tr><td>Борис Иванов</td><td>11а</td><td class="n">4</td><td class="n">5</td></tr><tr><td>Вики Колева</td><td>11б</td><td class="n">5</td><td class="n">6</td></tr></table></div>'
   '<div style="border-left:1px solid #ddd;padding:8px;font-size:12px"><b>Query Settings</b><br><br><b>APPLIED STEPS</b><div style="position:relative">Source<br>Promoted Headers<br>Changed Type<br>Removed Columns<br><span style="background:#cce4d5">Removed Duplicates</span><i class="xl-m" style="top:0;right:0">2</i></div></div></div>'
   '<figcaption><b class="k">1</b><b>Close &amp; Load</b> – данните отиват в листа · <b class="k">2</b><b>Applied Steps</b> – записаните стъпки; повтарят се при всяко Refresh</figcaption></figure>', first=True)

# ---------- файл за практика ----------
import random
R = random.Random(1212)
FN = ["Ани", "Борис", "Вики", "Галин", "Деси", "Емил", "Жана", "Зарко", "Ива", "Йоан", "Калина", "Лъчо", "Мария", "Никола", "Олга", "Петър", "Рая", "Стефан", "Теди", "Цвети", "Ясен", "Христо", "Юлия", "Филип", "Божана"]
LN = ["Петров", "Иванов", "Колев", "Димитров", "Стоянов", "Георгиев", "Николов", "Тодоров", "Илиев", "Маринов"]
recs = []
for i, fn in enumerate(FN):
    ln = R.choice(LN) + ("а" if fn in ("Ани", "Вики", "Деси", "Жана", "Ива", "Калина", "Мария", "Олга", "Рая", "Теди", "Цвети", "Юлия", "Божана") else "")
    recs.append([f"{fn} {ln}", R.choice(["11а", "11б", "11в"]), R.randint(2, 6), R.randint(2, 6), R.randint(2, 6), f"08{R.randint(80,99)}{R.randint(100000,999999)}"])
csv = "Име;Клас;Математика;БЕЛ;Информатика;Телефон\r\n" + "".join(";".join(map(str, r)) + "\r\n" for r in recs)
n11a = sum(1 for r in recs if r[1] == "11а")
avg_m = sum(r[2] for r in recs) / len(recs)
txt = "Дата\tГрад\tТемпература\r\n" + "".join(f"{d:02d}.11.2026\t{c}\t{R.randint(-2, 16)}\r\n" for d in range(1, 11) for c in ("София", "Плевен"))
one = [["Данни"]] + [[f"{r[0].split()[1]};{r[0].split()[0]};{r[1]}"] for r in recs[:12]]
dirty = [["Имейл", "Град"]]
base = [(f"{r[0].split()[0].lower()}@mail.bg", R.choice(["София", "Плевен", " Варна", "плевен"])) for r in recs[:18]]
for e, c in base: dirty.append([e, c])
for _ in range(5): dirty.append(list(R.choice(base)))
uniq = len(set((r[0], r[1]) for r in dirty[1:]))
L["file"] = dict(name="urok-12-danni.xlsx", title="Файлове от „външни източници“", about="Освен Excel файла изтеглете и uchenici.csv и temperaturi.txt.",
 extra=[("uchenici.csv", "﻿" + csv), ("temperaturi.txt", txt)],
 sheets=[dict(name="Една колона", rows=one), dict(name="Абонати", rows=dirty)],
 tasks=[
  task("Внесете <b>uchenici.csv</b> с Data → From Text/CSV (UTF-8, разделител точка и запетая). Колко реда с ученици има? Колко са от 11а?", "COUNTA, COUNTIF", f"<p><b>{len(recs)}</b> ученици, от тях <b>{n11a}</b> в 11а.</p>"),
  task("При първото внасяне обърнете внимание на колона „Телефон“ – изчезнала ли е нулата в началото? Внесете файла отново с <b>Transform Data</b>, махнете колоната „Телефон“ (лични данни), проверете, че оценките са с тип Whole Number, и натиснете Close &amp; Load. Каква е средната оценка по математика?", "Remove Columns; после =AVERAGE(...)", f"<p>Средна оценка по математика: <b>{avg_m:.2f}</b>.</p>"),
  task("Внесете <b>temperaturi.txt</b> (разделител Tab). Каква е средната температура в София за 1–10 ноември?", "AVERAGEIF", fx('=AVERAGEIF(B2:B21; "София"; C2:C21)', "→ " + f"<b>{sum(int(l.split(chr(9))[2]) for l in txt.splitlines()[1:] if 'София' in l)/10:.1f}</b>")),
  task("Лист „Една колона“: разделете данните на Фамилия, Име и Клас с Text to Columns.", "Delimited → Semicolon", "<p>Data → Text to Columns → Delimited → Semicolon → Finish. Получавате 3 колони.</p>"),
  task("Лист „Абонати“: градовете са написани различно (интервали, малки букви). Почистете колона B с формула в C2.", "TRIM и PROPER", fx("=PROPER(TRIM(B2))", "„ Варна“ → „Варна“, „плевен“ → „Плевен“")),
  task("Лист „Абонати“: с Data → Remove Duplicates (по двете колони) премахнете повтарящите се редове. Колко реда остават?", "", f"<p>Остават <b>{uniq}</b> реда (без заглавието). Excel съобщава колко дубликата е премахнал: {len(dirty)-1-uniq}.</p>"),
  task("Запишете лист „Абонати“ като CSV UTF-8 и го отворете в Notepad. Как изглеждат данните?", "File → Save As → CSV UTF-8", "<p>Всеки ред е запис, стойностите са разделени със запетая или точка и запетая (според регионалните настройки). Няма форматиране и формули.</p>"),
 ])
