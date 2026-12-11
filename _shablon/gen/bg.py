# Превод на командите от Excel и обяснение на съкращенията – общо за всички уроци от Модул 1.
# gen.py го пуска върху всеки урок (post); за ръчно писан урок: python3 bg.py ../../11-klas/danni/urok-3-....html
# 1) всяка английска команда в текста получава превод: Data (Данни), Goal Seek (Търсене на цел) …
#    (в Excel на български командите са преведени, а имената на функциите остават на английски);
# 2) съкращение (VLOOKUP, PMT, CSV, #N/A, ДДС …) – при първото срещане в текста: откъде идва и какво значи;
# 3) раздел „Речник“ в края на теорията – всички съкращения, функции и команди от урока на английски и на български.
import re, html, sys

# ---------- команди: английски → български (както са в Excel на български) ----------
GL = {
 # раздели на лентата
 "File": "Файл", "Home": "Начало", "Insert": "Вмъкване", "Page Layout": "Оформление на страница", "Formulas": "Формули",
 "Data": "Данни", "Review": "Преглед", "View": "Изглед", "Developer": "Разработчик", "Help": "Помощ",
 "Table Design": "Проектиране на таблица", "PivotTable Analyze": "Анализ на обобщена таблица", "Design": "Проектиране",
 # Начало
 "Paste": "Поставяне", "Cut": "Изрязване", "Copy": "Копиране", "Format Painter": "Копиране на формат", "Merge & Center": "Обединяване и центриране",
 "Wrap Text": "Пренасяне на текста", "Conditional Formatting": "Условно форматиране", "Format as Table": "Форматиране като таблица",
 "Cell Styles": "Стилове на клетки", "Format Cells": "Форматиране на клетки", "AutoSum": "Автосумиране", "Fill": "Попълване",
 "Sort & Filter": "Сортиране и филтриране", "Find & Select": "Намиране и избор", "Find & Replace": "Намиране и замяна",
 "Currency": "Валута", "Percentage": "Процент", "General": "Общ", "Number": "Число", "Date": "Дата",
 # условно форматиране
 "Highlight Cells Rules": "Правила за осветяване на клетки", "Top/Bottom Rules": "Правила за първи/последни", "Data Bars": "Ленти с данни",
 "Color Scales": "Цветови скали", "Color Scale": "Цветова скала", "Icon Sets": "Набори от икони", "New Rule": "Ново правило", "Clear Rules": "Изчистване на правила",
 "Clear Rules from Selected Cells": "Изчистване на правилата от избраните клетки", "Clear Rules from Entire Sheet": "Изчистване на правилата от целия лист",
 "Manage Rules": "Управление на правила", "Greater Than": "По-голямо от", "Less Than": "По-малко от", "Between": "Между", "Equal To": "Равно на",
 "Text that Contains": "Текст, който съдържа", "A Date Occurring": "Дата, която се случва", "Duplicate Values": "Дублирани стойности",
 "Above Average": "Над средното", "Below Average": "Под средното", "Stop If True": "Спри, ако е истина", "Light Red Fill": "Светлочервена запълка",
 "Use a formula to determine which cells to format": "Използвайте формула, за да определите кои клетки да се форматират",
 # Вмъкване
 "PivotTable": "Обобщена таблица", "PivotChart": "Обобщена диаграма", "Recommended PivotTables": "Препоръчани обобщени таблици",
 "Recommended Charts": "Препоръчани диаграми", "Table": "Таблица", "Chart": "Диаграма", "Slicer": "Сегментатор", "Slicers": "Сегментатори",
 "Insert Slicer": "Вмъкване на сегментатор", "Timeline": "Времева линия", "Insert Timeline": "Вмъкване на времева линия",
 "Clustered Column": "Групирана колонна", "Stacked Column": "Натрупана колонна", "Histogram": "Хистограма", "Pie": "Кръгова",
 "Doughnut": "Кръгова с отвор", "Add Trendline": "Добавяне на линия на тенденцията", "Trendline": "Линия на тенденцията",
 # Формули
 "Insert Function": "Вмъкване на функция", "Function Arguments": "Аргументи на функцията", "Function Library": "Библиотека с функции",
 "Financial": "Финансови", "Logical": "Логически", "Date & Time": "Дата и час", "Lookup & Reference": "Търсене и препратки",
 "Math & Trig": "Математически и тригонометрични", "More Functions": "Още функции", "Statistical": "Статистически",
 "Name Manager": "Диспечер на имената", "Defined Names": "Дефинирани имена", "Define Name": "Дефиниране на име",
 "Use in Formula": "Използване във формула", "Create from Selection": "Създаване от селекцията",
 "Create Names from Selection": "Създаване на имена от селекцията", "Paste Names": "Поставяне на имена", "Name Box": "Поле за име",
 "New Name": "Ново име", "Formula AutoComplete": "Автодовършване на формули", "Autocomplete": "автодовършване",
 "Trace Precedents": "Проследяване на предшестващите", "Show Formulas": "Показване на формулите",
 "Calculation Options": "Опции за изчисление", "Automatic Except for Data Tables": "Автоматично, без таблиците с данни",
 "Formula result": "Резултат от формулата",
 # Данни
 "Get Data": "Получаване на данни", "Get & Transform Data": "Получаване и трансформиране на данни", "From Text/CSV": "От текст/CSV",
 "From Web": "От уеб", "From Folder": "От папка", "From File": "От файл", "From Workbook": "От работна книга", "From Database": "От база данни",
 "From Table/Range": "От таблица/диапазон", "From Microsoft Access Database": "От база данни на Microsoft Access",
 "From SQL Server": "От SQL Server", "Refresh All": "Обнови всички", "Refresh": "Обновяване", "Queries & Connections": "Заявки и връзки",
 "Edit Links": "Редактиране на връзките", "Sort": "Сортиране", "Filter": "Филтър", "Advanced": "Разширени", "Advanced Filter": "Разширен филтър",
 "Text to Columns": "Текст в колони", "Flash Fill": "Мигновено попълване", "Remove Duplicates": "Премахване на дубликати",
 "Data Validation": "Проверка на данните", "Circle Invalid Data": "Ограждане на невалидните данни", "What-If Analysis": "Анализ „Какво-ако“",
 "Goal Seek": "Търсене на цел", "Scenario Manager": "Диспечер на сценарии", "Data Table": "Таблица с данни", "Forecast Sheet": "Лист с прогноза",
 "Group": "Групиране", "Subtotal": "Междинен сбор", "Solver": "Решаване", "Transform Data": "Трансформиране на данни",
 "Close & Load": "Затвори и зареди", "Load": "Зареждане", "Navigator": "Навигатор", "Remove Columns": "Премахване на колони",
 "Remove Rows": "Премахване на редове", "Remove Blank Rows": "Премахване на празните редове", "Split Column": "Разделяне на колона",
 "By Delimiter": "По разделител", "Replace Values": "Заместване на стойности", "Applied Steps": "Приложени стъпки", "Data Type": "Тип данни",
 "Delimited": "С разделители", "Delimiter": "Разделител", "Fixed width": "Фиксирана ширина", "File Origin": "Източник на файла",
 "Semicolon": "Точка и запетая", "Comma": "Запетая", "Space": "Интервал", "Combine & Load": "Обединяване и зареждане",
 "Data Model": "Модел на данни", "Sort A to Z": "Сортиране от А до Я", "Sort Z to A": "Сортиране от Я до А",
 "Sort Smallest to Largest": "Сортиране от най-малкото към най-голямото", "Add Level": "Добавяне на ниво", "Custom List": "Потребителски списък",
 "Number Filters": "Числови филтри", "Text Filters": "Текстови филтри", "Date Filters": "Филтри за дати", "Begins With": "Започва с",
 "Contains": "Съдържа", "This Month": "Този месец", "Last Week": "Миналата седмица", "Expand the selection": "Разширяване на селекцията",
 "Remove All": "Премахване на всички", "At each change in": "При всяка промяна в", "Use function": "Използване на функция",
 "Add subtotal to": "Добавяне на междинен сбор към", "Scenario Summary": "Обобщение на сценариите", "Set cell": "Задаване на клетка",
 "To value": "До стойност", "By changing cell": "Чрез промяна на клетка", "Changing cells": "Променящи се клетки", "Result cells": "Клетки с резултат",
 "Row input cell": "Входна клетка за ред", "Column input cell": "Входна клетка за колона", "Set Objective": "Задаване на цел",
 "By Changing Variable Cells": "Чрез промяна на клетките с променливи", "Subject to the Constraints": "При ограниченията",
 "Solving Method": "Метод за решаване", "Simplex LP": "Симплекс метод", "Solver Add-in": "Добавка Solver", "Add-ins": "Добавки",
 "Excel Add-ins": "Добавки на Excel", "Options": "Опции",
 # проверка на данните и защита
 "Settings": "Настройки", "Input Message": "Входно съобщение", "Error Alert": "Предупреждение за грешка", "Whole Number": "Цяло число",
 "Whole number": "цяло число", "Decimal": "Десетично", "Custom": "По избор", "Protect Sheet": "Защита на лист", "Unprotect Sheet": "Премахване на защитата на листа",
 "Protect Workbook": "Защита на работната книга", "Allow Edit Ranges": "Разрешаване на редактиране на диапазони", "Protection": "Защита",
 "Locked": "Заключена", "Hidden": "Скрита", "Encrypt with Password": "Шифроване с парола", "Mark as Final": "Маркиране като окончателен",
 "Version History": "Хронология на версиите", "Save As": "Записване като", "General Options": "Общи опции", "Tools": "Инструменти",
 "Info": "Информация", "Select unlocked cells": "Избиране на незаключените клетки", "Use AutoFilter": "Използване на автофилтър",
 "Warning": "Предупреждение", "Information": "Информация",
 # обобщени таблици
 "PivotTable Fields": "Полета на обобщената таблица", "Rows": "Редове", "Columns": "Колони", "Values": "Стойности", "Filters": "Филтри",
 "Value Field Settings": "Настройки на полето за стойност", "Summarize Values By": "Обобщаване на стойностите по",
 "Show Values As": "Показване на стойностите като", "% of Grand Total": "% от общия сбор", "% of Column Total": "% от сбора на колоната",
 "% of Row Total": "% от сбора на реда", "Difference From": "Разлика от", "Running Total": "Текущ сбор", "Grand Total": "Общ сбор",
 "Change Data Source": "Промяна на източника на данни", "Report Connections": "Връзки на отчета", "Total Row": "Ред за общ сбор",
 # изглед
 "Freeze Panes": "Фиксиране на прозорците", "Freeze Top Row": "Фиксиране на горния ред", "Freeze First Column": "Фиксиране на първата колона",
 # таблици и имена (урок 5)
 "Table Name": "Име на таблица", "Create Table": "Създаване на таблица", "My table has headers": "Таблицата има заглавия",
 "Top row": "горен ред", "Left column": "лява колона", "Bottom row": "долен ред", "Right column": "дясна колона",
 "Refers to": "препраща към", "Refers To": "препраща към", "Workbook": "работна книга", "Scope": "обхват", "Comment": "коментар",
 "Value": "стойност", "Name": "име", "Allow": "разреши", "List": "списък", "Source": "източник", "Edit…": "Редактиране", "New…": "Създаване",
 "Delete": "Изтриване", "Close": "Затвори", "Cancel": "Отказ",
 "Create names from values in the": "Създаване на имена от стойностите в", "Where is the data for your table?": "Къде са данните за таблицата?",
 # обобщаване, диалози и др.
 "Sum": "Сума", "Sum of": "Сума от", "Count": "Брой", "Count of": "Брой от", "Average": "Средно", "Average of": "Средно от", "Max": "Максимум", "Min": "Минимум",
 "Top 10": "Първите 10", "Top": "Първи", "Bottom": "Последни", "Total": "Общо", "Finish": "Готово", "Items": "Елементи", "Months": "Месеци", "Quarters": "Тримесечия",
 "Years": "Години", "Summary": "Обобщение", "By changing": "Чрез промяна на", "Text length": "Дължина на текста", "Stop": "Стоп", "Structure": "Структура",
 "New Worksheet": "Нов работен лист", "Existing Worksheet": "Съществуващ работен лист", "Edit": "Редактиране", "Add": "Добавяне", "Solve": "Решаване",
 "Line": "Линейна", "Bar": "Лентова", "Scatter": "Точкова", "Scenario name": "Име на сценарий", "Show": "Показване", "Properties": "Свойства",
 "Select All": "Избиране на всички", "Smallest to Largest": "От най-малкото към най-голямото", "Largest to Smallest": "От най-голямото към най-малкото",
 "Then by": "След това по", "Sort by": "Сортиране по", "Order": "Ред", "Selected Cells": "избраните клетки", "Entire Sheet": "целия лист",
 "Minimum": "Минимум", "Maximum": "Максимум", "Error message": "Съобщение за грешка", "Rename": "Преименуване", "Rank": "Ранг",
 "Drill down": "Детайлизиране", "Show as": "Показване като", "Constraints": "Ограничения", "Manage": "Управление", "Go": "Отиди",
 "Capitalize Each Word": "Всяка дума с главна буква", "Range": "Диапазон", "Dashboard": "Табло", "Format cells": "Форматиране на клетки",
 "Run": "Изпълнение", "Debug": "Отстраняване на грешки", "Reset": "Нулиране", "Module": "Модул", "Modules": "Модули",
 "Insert Module": "Вмъкване на модул", "Macros": "Макроси", "Record Macro": "Записване на макрос", "Stop Recording": "Спиране на записа",
 "Use Relative References": "Използване на относителни препратки", "Visual Basic": "редакторът на макросите",
 "Microsoft Excel Objects": "Обекти на Microsoft Excel", "Train Model": "Обучи модела", "Preview": "Преглед",
 "Command Prompt": "Команден ред", "Task Manager": "Диспечер на задачите", "End task": "Край на задачата",
 "Display R-squared value on chart": "Показване на стойността на R² в диаграмата", "Display Equation on chart": "Показване на уравнението в диаграмата",
}
# думи, които се превеждат само ако са удебелени (<b>…</b>) или в стрелка „→“ – иначе може да са част от обикновен английски текст
WEAK = {"Data", "Table", "Chart", "Filter", "Sort", "Group", "Load", "Custom", "List", "Value", "Name", "Source", "Comment", "Scope",
        "Workbook", "Allow", "Number", "Date", "General", "Fill", "Paste", "Cut", "Copy", "Pie", "Rows", "Columns", "Values",
        "Filters", "Settings", "Tools", "Info", "Hidden", "Locked", "Options", "Contains", "Between", "Decimal", "Space", "Comma",
        "Semicolon", "Warning", "Information", "Advanced", "Delete", "Close", "Cancel", "Design", "Home", "File", "Insert", "View",
        "Help", "Review", "Delimiter", "Delimited", "Protection", "Refresh", "Timeline", "Histogram", "Doughnut", "Trendline",
        "Sum", "Count", "Average", "Max", "Min", "Top", "Bottom", "Total", "Finish", "Items", "Months", "Quarters", "Years", "Summary", "Stop",
        "Structure", "Edit", "Add", "Solve", "Line", "Bar", "Scatter", "Show", "Properties", "Order", "Minimum", "Maximum", "Rename", "Rank",
        "Constraints", "Manage", "Go", "Range", "Dashboard"}

# ---------- съкращения: откъде идват и какво значат ----------
# (пълно име на английски, значение на български); при първото срещане в текста се пише в скоби
AB = {
 "VLOOKUP": ("Vertical Lookup", "вертикално търсене – по колона"), "HLOOKUP": ("Horizontal Lookup", "хоризонтално търсене – по ред"),
 "XLOOKUP": ("eXtended Lookup", "разширено търсене"), "IFERROR": ("If Error", "ако е грешка"), "IFS": ("If-s", "няколко условия „ако“"),
 "SUMIF": ("Sum If", "сумирай, ако"), "SUMIFS": ("Sum Ifs", "сумирай при няколко условия"), "COUNTIF": ("Count If", "преброй, ако"),
 "COUNTIFS": ("Count Ifs", "преброй при няколко условия"), "AVERAGEIF": ("Average If", "средно, ако"), "AVERAGEIFS": ("Average Ifs", "средно при няколко условия"),
 "MAXIFS": ("Max Ifs", "най-голямото при условия"), "MINIFS": ("Min Ifs", "най-малкото при условия"), "COUNTA": ("Count All", "преброй непразните клетки"),
 "COUNTBLANK": ("Count Blank", "преброй празните клетки"), "SUMPRODUCT": ("Sum of Products", "сбор от произведенията"),
 "PMT": ("Payment", "плащане – периодичната вноска"), "IPMT": ("Interest Payment", "лихвената част от вноската"),
 "PPMT": ("Principal Payment", "частта от вноската за главницата"), "FV": ("Future Value", "бъдеща стойност"), "PV": ("Present Value", "настояща стойност"),
 "NPER": ("Number of Periods", "брой периоди"), "NPV": ("Net Present Value", "нетна настояща стойност"),
 "STDEV": ("Standard Deviation", "стандартно отклонение"), "STDEV.S": ("Standard Deviation – Sample", "стандартно отклонение на извадка"),
 "STDEV.P": ("Standard Deviation – Population", "стандартно отклонение на цялата съвкупност"), "VAR": ("Variance", "дисперсия"),
 "VAR.S": ("Variance – Sample", "дисперсия на извадка"), "VAR.P": ("Variance – Population", "дисперсия на цялата съвкупност"),
 "CORREL": ("Correlation", "корелация – връзка между две редици"), "TRIMMEAN": ("Trimmed Mean", "средно без крайните стойности"),
 "MODE.SNGL": ("Mode – Single", "мода – една най-честа стойност"), "RANK.EQ": ("Rank – Equal", "ранг; равните получават еднакво място"),
 "ISNA": ("Is N/A", "дали е грешка #N/A"), "ISNUMBER": ("Is Number", "дали е число"), "ISBLANK": ("Is Blank", "дали клетката е празна"),
 "LEN": ("Length", "дължина на текста"), "MID": ("Middle", "част от средата на текста"), "TEXTJOIN": ("Text Join", "съединяване на текстове"),
 "SORTBY": ("Sort By", "сортиране по друга колона"),
 "CSV": ("Comma-Separated Values", "стойности, разделени със запетая"), "TXT": ("Text", "текстов файл"),
 "XLSX": ("eXcel Spreadsheet, XML", "файл на Excel (X – записан като XML)"), "XML": ("eXtensible Markup Language", "разширяем език за маркиране"),
 "JSON": ("JavaScript Object Notation", "запис на обекти като в JavaScript"), "HTML": ("HyperText Markup Language", "език за маркиране на хипертекст – уеб страници"),
 "API": ("Application Programming Interface", "интерфейс, през който програми обменят данни"), "URL": ("Uniform Resource Locator", "адрес в интернет"),
 "SQL": ("Structured Query Language", "език за заявки към бази данни"), "UTF-8": ("Unicode Transformation Format, 8-bit", "кодиране на Unicode, което пази кирилицата"),
 "KPI": ("Key Performance Indicator", "ключов показател за резултат"), "GDPR": ("General Data Protection Regulation", "Общ регламент за защита на данните, ОРЗД"),
 "PISA": ("Programme for International Student Assessment", "международно изследване на учениците"), "LP": ("Linear Programming", "линейно оптимиране"),
 "R1C1": ("Row 1, Column 1", "ред 1, колона 1 – друг начин за адрес"),
 "Ctrl": ("Control", "клавиш за управление"), "Alt": ("Alternate", "клавиш за алтернативни команди"), "Esc": ("Escape", "отказ, излизане"),
 "Del": ("Delete", "изтриване"), "PgDn": ("Page Down", "страница надолу"), "PgUp": ("Page Up", "страница нагоре"),
 "#N/A": ("Not Available", "няма такава стойност – търсеното не е намерено"), "#REF!": ("Reference", "невалидна препратка"),
 "#VALUE!": ("Value", "грешна стойност в аргумент"), "#NAME?": ("Name", "непознато име – напр. грешно изписана функция"),
 "#DIV/0!": ("Division by 0", "деление на нула"), "#SPILL!": ("Spill", "резултатът няма място да се „разлее“ в съседните клетки"),
 "#NUM!": ("Number", "невъзможно число"), "#NULL!": ("Null", "празно сечение на две области"),
 "str": ("string", "низ – текст"), "int": ("integer", "цяло число"), "float": ("floating point number", "число с плаваща запетая – дробно число"),
 "bool": ("Boolean – по името на математика Джордж Бул", "булева стойност: True или False"), "len": ("length", "дължина"), "elif": ("else if", "иначе, ако"),
 "def": ("define", "дефинирай – създай функция"), "IDE": ("Integrated Development Environment", "среда за писане и пускане на програми"),
 "IDLE": ("Integrated Development and Learning Environment", "средата за програмиране, която идва с Python"), ".py": ("Python", "файл с програма на Python"),
 "VBA": ("Visual Basic for Applications", "езикът на макросите в Excel и Word"), "MsgBox": ("Message Box", "прозорче със съобщение"),
 "Dim": ("Dimension", "обяви променлива"), ".xlsm": ("eXcel Spreadsheet, Macro-enabled", "работна книга с макроси"), ".xlsx": ("eXcel Spreadsheet, XML", "работна книга без макроси"),
 ".xlsb": ("eXcel Spreadsheet, Binary", "двоична работна книга"), ".ods": ("OpenDocument Spreadsheet", "електронна таблица на LibreOffice"),
 "PDF": ("Portable Document Format", "преносим формат за документи"), "AI": ("Artificial Intelligence", "изкуствен интелект"),
 "LAN": ("Local Area Network", "локална мрежа"), "WAN": ("Wide Area Network", "глобална мрежа"), "IP": ("Internet Protocol", "интернет протокол – адрес на устройство в мрежата"),
 "DNS": ("Domain Name System", "система, която превръща имена на сайтове в IP адреси"), "Mbps": ("Megabits per second", "мегабита в секунда – скорост"),
 "USB": ("Universal Serial Bus", "универсален сериен порт"), "RAM": ("Random Access Memory", "оперативна памет"), "CPU": ("Central Processing Unit", "процесор"),
 "SSD": ("Solid-State Drive", "диск без движещи се части"), "HDD": ("Hard Disk Drive", "твърд диск"), "Wi-Fi": ("Wireless Fidelity", "безжична мрежа"),
 "LLM": ("Large Language Model", "голям езиков модел"), "GPT": ("Generative Pre-trained Transformer", "генеративен предварително обучен модел"),
 "CC BY": ("Creative Commons – Attribution", "свободен лиценз с посочване на автора"), "cmd": ("command", "команда – командният ред на Windows"),
 "OK": ("Okay", "добре, потвърди"),
 # български съкращения
 "ДДС": (None, "данък добавена стойност"), "ЕГН": (None, "единен граждански номер"), "НСИ": (None, "Национален статистически институт"),
 "БЕЛ": (None, "български език и литература"), "ЕТ": (None, "електронна таблица"), "ОРЗД": (None, "Общ регламент относно защитата на данните"),
 "ИТ": (None, "информационни технологии"), "ИИ": (None, "изкуствен интелект"), "КМИТ": (None, "компютърно моделиране и информационни технологии"),
 "ИКТ": (None, "информационни и комуникационни технологии"), "ЕС": (None, "Европейски съюз"),
}
# функции – имената им остават на английски и в Excel на български; в речника – какво значи името
FN = {
 "SUM": "сбор", "AVERAGE": "средно аритметично", "MIN": "минимум – най-малкото", "MAX": "максимум – най-голямото", "COUNT": "преброй числата",
 "IF": "ако", "AND": "и", "OR": "или", "NOT": "не", "CHOOSE": "избери", "TRUE": "истина", "FALSE": "лъжа",
 "LOOKUP": "търсене", "INDEX": "индекс – стойността на дадено място", "MATCH": "съвпадение – мястото на стойността", "TRIM": "подрязване на излишните интервали",
 "CLEAN": "почистване на непечатими знаци", "UPPER": "главни букви", "LOWER": "малки букви", "PROPER": "Всяка Дума С Главна", "LEFT": "отляво",
 "RIGHT": "отдясно", "FIND": "намери", "SUBSTITUTE": "замести", "TEXT": "текст", "CONCAT": "съединяване",
 "ROUND": "закръгляне", "ROUNDUP": "закръгляне нагоре", "ROUNDDOWN": "закръгляне надолу", "TODAY": "днес", "NOW": "сега", "DATE": "дата",
 "YEAR": "година", "MONTH": "месец", "DAY": "ден", "HOUR": "час", "WEEKDAY": "ден от седмицата", "RATE": "лихвен процент", "MEDIAN": "медиана – средната по големина",
 "MODE": "мода – най-честата стойност", "RANK": "ранг – място в класиране", "LARGE": "k-тото по големина", "SMALL": "k-тото най-малко",
 "PERCENTILE": "процентил", "QUARTILE": "квартил", "FREQUENCY": "честота", "FORECAST": "прогноза", "SUBTOTAL": "междинен сбор",
 "UNIQUE": "уникални – без повторения", "SORT": "сортиране", "FILTER": "филтриране", "TABLE": "таблица",
}

# ---------- команди: български → английски (за уроците, в които командите са написани на български) ----------
BGEN = {
 # раздели и общи
 "Файл": "File", "Начало": "Home", "Вмъкване": "Insert", "Оформление на страница": "Page Layout", "Формули": "Formulas", "Данни": "Data",
 "Преглед": "Review", "Изглед": "View", "Разработчик": "Developer", "Запиши като": "Save As", "Запиши": "Save", "Опции": "Options", "Опции…": "Options…",
 "Свойства": "Properties", "Отблокиране": "Unblock", "Изтриване": "Delete", "Изчистване": "Clear", "Изчистване на форматите": "Clear Formats",
 # форматиране
 "Форматиране": "Format", "Клетки": "Cells", "Форматиране на клетки": "Format Cells", "Подравняване": "Alignment", "Граници": "Borders", "Шрифт": "Font",
 "Обедини и центрирай": "Merge & Center", "Обединяване и центриране": "Merge & Center", "Пренеси текста": "Wrap Text", "Пренасяне на текста": "Wrap Text",
 "Цвят на запълване": "Fill Color", "Условно форматиране": "Conditional Formatting", "Σ Автосумиране": "Σ AutoSum", "Автосумиране": "AutoSum",
 # сортиране, търсене
 "Сортиране": "Sort", "Сортиране възходящо": "Sort Ascending", "Сортиране низходящо": "Sort Descending", "Сортиране по:": "Sort by:",
 "Добавяне на ниво": "Add Level", "След това по:": "Then by:", "Намиране и избор": "Find & Select", "Намери": "Find", "Намери всички": "Find All",
 "Намери следващото": "Find Next", "Замени": "Replace", "Замени с": "Replace with", "Замени всички": "Replace All",
 "Съвпадение на малки/главни букви": "Match case", "„Разшири маркираната област“": "Expand the selection", "„Моите данни имат заглавия“": "My data has headers",
 "„цялото съдържание на клетката“": "Match entire cell contents",
 # диаграми
 "Диаграми": "Charts", "Диаграма": "Chart", "Препоръчани диаграми": "Recommended Charts", "Всички диаграми": "All Charts", "Комбинирана": "Combo",
 "Конструктор на диаграми": "Chart Design", "Добавяне на елемент": "Add Chart Element", "Премести диаграмата": "Move Chart", "Нов лист": "New sheet",
 "Заглавия на осите": "Axis Titles", "Форматиране на редове от данни": "Format Data Series", "Форматиране на ред от данни": "Format Data Series",
 "Вторична ос Y": "Secondary Axis", "Вторична ос": "Secondary Axis", "Промяна на типа диаграма на реда": "Change Series Chart Type",
 "Колонна групирана": "Clustered Column", "Колонна": "Column", "Линейна": "Line", "Кръгова": "Pie", "Точкова": "Scatter", "Хистограма": "Histogram",
 "Линия с маркери": "Line with Markers", "Колона и линия": "Clustered Column – Line", "Легенда": "Legend", "Етикети на данни": "Data Labels",
 "Мрежови линии": "Gridlines", "Оси": "Axes", "Област на построяване": "Plot Area", "Ред от данни": "Data Series", "Напред": "Next", "Готово": "Finish",
 "Фиксиране на прозорците": "Freeze Panes", "Фиксиране на горния ред": "Freeze Top Row",
 # макроси
 "Макроси": "Macros", "Записване на макрос": "Record Macro", "⏺ Записване": "⏺ Record Macro", "⏹ Спри": "⏹ Stop Recording",
 "Използване на относителни препратки": "Use Relative References", "Защита на макросите": "Macro Security", "Разреши съдържанието": "Enable Content",
 "„Забрани VBA макросите с уведомяване“": "Disable VBA macros with notification", "Присвояване на макрос": "Assign Macro", "Изпълни": "Run",
 "Редактиране на текст": "Edit Text", "Фигури": "Shapes", "Бутон": "Button", "Тази работна книга": "This Workbook", "Лична работна книга с макроси": "Personal Macro Workbook",
 "Нов модул": "New Module", "Клавишна комбинация": "Shortcut key",
 # облачни документи
 "История на версиите": "Version history", "Коментиращ": "Commenter", "Редактор": "Editor", "Зрител": "Viewer", "Ограничен": "Restricted",
 "Общ достъп": "Share", "Всеки, който има връзката": "Anyone with the link", "Коментари": "Comments",
 # Windows и телефон
 "Настройки": "Settings", "Система": "System", "Съхранение": "Storage", "Поверителност": "Privacy", "Поверителност и сигурност": "Privacy & security",
 "Поверителност и защита": "Privacy & security", "Мениджър на разрешенията": "Permission manager", "Диспечер на задачите": "Task Manager",
 "Край на задачата": "End task", "Отстраняване на неизправности": "Troubleshoot", "Защита на Windows": "Windows Security", "Команден ред": "Command Prompt",
 "Google Формуляри": "Google Forms", "Google Таблици": "Google Sheets",
}
_BALT = "|".join(re.escape(k) for k in sorted(BGEN, key=len, reverse=True))
_RXB = re.compile(r"(?<![\wА-Яа-я„])(" + _BALT + r")(?![\wА-Яа-я])")
_LATQ = re.compile(r"\s*\(\s*[A-Za-z]")


# ---------- Python и VBA: думите в кода и какво значат (в речника) ----------
PY = {
 "print": "отпечатай – изведи на екрана", "input": "въведи – прочети от клавиатурата", "if": "ако", "elif": "иначе, ако (else if)", "else": "иначе",
 "while": "докато", "for": "за (всеки)", "in": "в", "range": "диапазон – поредица от числа", "and": "и", "or": "или", "not": "не",
 "True": "истина", "False": "лъжа", "break": "прекъсни", "continue": "продължи", "def": "дефинирай функция", "return": "върни",
 "import": "внеси (модул)", "from": "от", "as": "като", "append": "добави в края", "len": "дължина (length)", "int": "цяло число (integer)",
 "float": "дробно число (floating point)", "str": "текст (string)", "bool": "булева стойност (Boolean)", "round": "закръгли", "sum": "сбор",
 "max": "максимум", "min": "минимум", "sorted": "сортиран", "sort": "сортирай", "upper": "главни букви", "lower": "малки букви",
 "split": "раздели", "join": "съедини", "replace": "замени", "count": "преброй", "index": "индекс – място", "abs": "абсолютна стойност", "type": "тип",
 "list": "списък", "dict": "речник (dictionary)", "None": "нищо", "pass": "пропусни", "random": "случаен", "randint": "случайно цяло число (random integer)",
}
VBA = {
 "Sub": "подпрограма (subroutine)", "End Sub": "край на подпрограмата", "Dim": "обяви променлива (dimension)", "As": "като", "Integer": "цяло число",
 "Long": "голямо цяло число", "String": "текст", "Range": "област от клетки", "Cells": "клетки (по номер на ред и колона)", "Value": "стойност",
 "If": "ако", "Then": "тогава", "Else": "иначе", "ElseIf": "иначе, ако", "End If": "край на условието", "For": "за", "To": "до", "Next": "следващ",
 "Do While": "прави, докато", "Loop": "повтори", "MsgBox": "прозорче със съобщение (Message Box)", "InputBox": "прозорче за въвеждане",
 "Font": "шрифт", "Bold": "удебелен", "Interior": "вътрешност (запълване)", "Color": "цвят", "ClearFormats": "изчисти форматите",
 "Worksheets": "работни листове", "ActiveSheet": "активният лист", "Option Explicit": "задължително обявяване на променливите",
 "Private": "частна (само за този модул)", "Target": "целта – променената клетка", "Application": "приложението (Excel)",
 "Worksheet_Change": "събитие: промяна на лист", "Workbook_Open": "събитие: отваряне на книгата", "Rows": "редове", "Count": "брой", "End": "край",
}
_RXPY = re.compile(r"(?<![\w.])(" + "|".join(sorted(PY, key=len, reverse=True)) + r")(?![\w])")
_RXVB = re.compile(r"(?<![\w.])(" + "|".join(re.escape(k) for k in sorted(VBA, key=len, reverse=True)) + r")(?![\w])")

ABK = sorted(AB, key=len, reverse=True)
_RXA = re.compile("|".join(
    (r"(?<![\w#.])" if k[0].isalnum() else r"(?<![\w])") + re.escape(k) + (r"(?![\w]|\.[A-Z])" if k[-1].isalnum() else "") for k in ABK))
_RXF = re.compile(r"(?<![\w.#])(" + "|".join(sorted(FN, key=len, reverse=True)) + r")(?=\s*\(|\b(?![.\w]))")

_ALT = "|".join("(?:&amp;|&)".join(re.escape(p) for p in k.split("&")) for k in sorted(GL, key=len, reverse=True))
_K = lambda m: html.unescape(m.group(1))  # ключът в GL (в HTML „&“ е „&amp;“)
_RX = re.compile(r"(?<![\w@\[%])(" + _ALT + r")(?![\w\]])")
_SKIP = re.compile(r'^<(script|style|code|kbd|nav|title|h1|svg)\b|class="[^"]*\b(xl-title|xl-tabs|xl-rib|xl-fb|xl-grid|xl-sheets|xl-menu|n5-ac|hart|in|n5-f|sh|gl|py|pyc|k7box|xlwin)\b|^<pre\b')
_NOAB = {"h2", "h3", "h4", "th", "button", "a", "summary", "label"}  # тук не се добавя обяснение на съкращение (заглавия, бутони…)
_VOID = {"br", "input", "img", "meta", "link", "hr", "wbr", "col"}
_BGQ = re.compile(r"\s*\(\s*[А-Яа-я„%]")

def _tr(t, small):
    return f' <small class="tr">({t})</small>' if small else f' <span class="tr">({t})</span>'

def _ab(k):
    en, bg = AB[k]
    return f' <span class="abr">(от англ. <i lang="en">{en}</i> – {bg})</span>' if en else f' <span class="abr">({bg})</span>'

class _Ctx:
    def __init__(self): self.seen = set(); self.cmd = set(); self.bcmd = set()

def _same(rest, k):
    """в скобите след командата вече е преводът ѝ?"""
    p = rest.lstrip(" (").lower()
    return p.startswith(GL[k].lower()[:4]) or p.startswith(GL[k].lower().split()[0][:5])

def _cmd_ok(txt, m, rest, strong, k):
    """дали да се добави превод на командата"""
    before = txt[:m.start()]
    if re.search(r"[А-Яа-я„“0-9]\s*\($", before): return False          # „Проверка на данните (Data Validation)“ – вече преведено
    if _BGQ.match(rest) and _same(rest, k): return False                # „Data (Данни)“ – вече преведено
    if rest.lstrip().startswith("–") and k in ("Name", "Value", "Scope", "Comment", "Refers To"): return False
    if k in WEAK and not strong and "→" not in txt and not rest.lstrip().startswith("→") and not before.rstrip().endswith("→"): return False
    return True

def _text(tokens, i, txt, small, strong, noab, C, bold=False):
    hold = []
    def next_text():
        j = i + 1
        while j < len(tokens) and tokens[j].startswith("</"): j += 1
        return tokens[j] if j < len(tokens) else ""
    def prev_text():
        j = i - 1
        while j >= 0 and tokens[j].startswith("<"): j -= 1
        return tokens[j] if j >= 0 else ""
    def in_paren(m):
        """терминът е в скоби веднага след „(“ – значи е превод на предходното"""
        b = txt[:m.start()]; r = txt[m.end():]
        if not b.strip(" „\""): b = prev_text() + b
        if not r.strip(" “\""): r = r + next_text()
        return b.rstrip(" „\"").endswith("(") and r.lstrip(" “\"").startswith(")")
    # команди, написани на български → английското име (само удебелени или в „→“)
    def repb(m):
        k = m.group(1); rest = txt[m.end():]; before = txt[:m.start()]
        if not rest.strip(): rest = next_text()
        arrow = "→" in txt or rest.lstrip().startswith("→") or before.rstrip().endswith("→")
        if not (bold or arrow) or re.match(r"\s*\d", rest) or in_paren(m): return m.group(0)
        if _LATQ.match(rest) or re.search(r"[A-Za-z]\s*\($", before): return m.group(0)
        C.bcmd.add(k)
        hold.append(_tr(BGEN[k], small).replace('class="tr">', 'class="tr" lang="en">'))
        return m.group(0) + f"\x00{len(hold) - 1}\x00"
    txt = _RXB.sub(repb, txt)
    # команди
    def rep(m):
        k = _K(m); rest = txt[m.end():]
        if not rest.strip(): rest = next_text()
        if not _cmd_ok(txt, m, rest, strong, k) or in_paren(m) or rest.startswith("-"): return m.group(0)
        C.cmd.add(k)
        return m.group(0) + _tr(GL[k], small)
    txt = _RX.sub(rep, txt)
    # съкращения – първото срещане в обикновен текст
    if not noab:
        def repa(m):
            k = m.group(0)
            if k in C.seen: return k
            en, bg = AB[k]
            near = txt[max(0, m.start() - 120): m.end() + 160].lower()
            C.seen.add(k)
            if (en and en.split()[0].lower() in near) or bg.split()[0].lower() in near: return k   # вече е обяснено наблизо
            rest = txt[m.end():]
            if rest.startswith(("(", ")", "!", "?", ":", "/", "-", "=")) or (rest.startswith(".") and rest[1:2].isalnum()): return k
            return k + _ab(k)
        txt = _RXA.sub(repa, txt)
    return re.sub(r"\x00(\d+)\x00", lambda m: hold[int(m.group(1))], txt)

def _walk(out, C):
    tok = re.split(r"(<[^>]+>)", out)
    st = []  # (таг, пропусни?, диалог?, удебелено?, без обяснения?)
    inmain = False
    for i, t in enumerate(tok):
        if t.startswith("<"):
            if t.startswith("<main"): inmain = True
            if t.startswith("</main"): inmain = False
            m = re.match(r"<(/?)([a-zA-Z0-9]+)", t)
            if not m or t.startswith("<!"): continue
            name = m.group(2).lower()
            if m.group(1):
                while st and st.pop()[0] != name: pass
            elif name not in _VOID and not t.endswith("/>"):
                par = st[-1] if st else ("", False, False, False, False)
                st.append((name, par[1] or bool(_SKIP.search(t)) or (par[2] and name == "td"), par[2] or 'class="xdl"' in t,
                           par[3] or name in ("b", "strong", "h3", "h4", "th"), par[4] or name in _NOAB or 'class="xdl"' in t or 'class="k"' in t))
            continue
        if not inmain or not t.strip() or not st or st[-1][1]: continue
        tok[i] = _text(tok, i, t, st[-1][2], st[-1][3], st[-1][4], C, any(x[0] in ("b", "strong") for x in st))
    return "".join(tok)

def plain(s):
    """превод в обикновен текст (въпросите от теста)"""
    hold = []
    def repb(m):
        k = m.group(1)
        if ("→" not in s and not s[:m.start()].endswith("<b>")) or _LATQ.match(s[m.end():]): return m.group(0)
        hold.append(f" ({BGEN[k]})"); return m.group(0) + f"\x00{len(hold) - 1}\x00"
    s = _RXB.sub(repb, s)
    def rep(m):
        k = _K(m); rest = s[m.end():]
        if (_BGQ.match(rest) and _same(rest, k)) or re.search(r"[А-Яа-я„“]\s*\($", s[:m.start()]) or rest.startswith("-"): return m.group(0)
        if k in WEAK and "→" not in s and not s[:m.start()].endswith("<b>"): return m.group(0)
        return f"{m.group(0)} ({GL[k]})"
    s = _RX.sub(rep, s)
    return re.sub(r"\x00(\d+)\x00", lambda m: hold[int(m.group(1))], s)

def _code(main):
    """текстът на кода в урока (Python, VBA)"""
    parts = re.findall(r'<(?:pre|code)[^>]*>(.*?)</(?:pre|code)>|<div class="py"[^>]*>(.*?)</div>', main, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", " ", " ".join(a + b for a, b in parts)))

def _found(main):
    txt = html.unescape(re.sub(r"<[^>]+>", " ", main))
    ab = []
    for m in _RXA.finditer(txt):
        if m.group(0) not in ab: ab.append(m.group(0))
    fn = []
    for m in _RXF.finditer(txt):
        if m.group(1) not in fn and m.group(1) not in AB: fn.append(m.group(1))
    return ab, fn

def glossary(main, cmds, bcmds=()):
    ab, fn = _found(main)
    code = _code(main)
    vba = "Sub " in code or "End Sub" in code
    py = [] if vba else [k for k in PY if re.search(r"(?<![\w])" + re.escape(k) + r"(?![\w])", code)]
    if py and not re.search(r"\b(print|input|def|import|for|while)\b", code): py = []
    vb = [k for k in VBA if vba and re.search(r"(?<![\w.])" + re.escape(k) + r"(?![\w])", code)]
    E = lambda s: html.escape(s, quote=False)
    h = ""
    if ab:
        src = lambda k: (f'<i lang="en">{E(AB[k][0])}</i><br>' if AB[k][0] else "") + E(AB[k][1])
        rows = "".join(f'<tr><td><b>{E(k)}</b></td><td>{src(k)}</td></tr>' for k in ab)
        h += f'<div class="card fn bl gl"><h3>Съкращения</h3><div class="scroll"><table><tr><th>Съкращение</th><th>Идва от (англ.) и какво значи</th></tr>{rows}</table></div></div>'
    if fn:
        rows = "".join(f'<tr><td><b>{k}</b></td><td>{E(FN[k])}</td></tr>' for k in sorted(fn))
        h += f'<div class="card fn gr gl"><h3>Функции</h3><p class="note">В Excel на български имената на функциите са същите – на английски. Разделителят между аргументите е <b>;</b> (точка и запетая), а при английски регионални настройки – <b>,</b> (запетая).</p><div class="scroll"><table><tr><th>Функция</th><th>Какво значи името</th></tr>{rows}</table></div></div>'
    for name, d, note in (("Python", py, "Думите в Python са на английски – ето какво значат."), ("VBA", vb, "Думите във VBA са на английски – ето какво значат.")):
        if d:
            rows = "".join(f'<tr><td lang="en"><b>{E(k)}</b></td><td>{E(PY[k] if name == "Python" else VBA[k])}</td></tr>' for k in d)
            h += f'<div class="card fn gr gl"><h3>Команди в {name}</h3><p class="note">{note}</p><div class="scroll"><table><tr><th>Дума</th><th>Какво значи</th></tr>{rows}</table></div></div>'
    if cmds or bcmds:
        rows = "".join(f'<tr><td lang="en">{E(k)}</td><td>{E(GL[k][:1].upper() + GL[k][1:])}</td></tr>' for k in GL if k in cmds)
        seen = {GL[k].lower() for k in cmds}
        rows += "".join(f'<tr><td lang="en">{E(BGEN[k])}</td><td>{E(k.strip("„“"))}</td></tr>' for k in BGEN if k in bcmds and k.lower() not in seen)
        h += f'<div class="card fn or gl"><h3>Команди</h3><p class="note">Програмата може да е на английски или на български – търсете командата по името, което виждате.</p><div class="scroll"><table><tr><th>На английски</th><th>На български</th></tr>{rows}</table></div></div>'
    if not h: return ""
    return f'''<section class="band" id="rechnik">
  <div class="wrap">
    <h2>Речник на урока</h2>
    <p class="muted">Съкращенията и командите от урока – откъде идват и как се казват на английски и на български.</p>
    <details class="gl-dd"><summary><span class="gl-o">Покажи речника</span><span class="gl-c">Скрий речника</span></summary>
<div class="glw">{h}</div>
    </details>
  </div>
</section>
'''

def _alt(out):
    """редуване на светли и цветни ленти"""
    a, b = out.index("<main>"), out.index("</main>")
    k = [0]
    def alt(m):
        r = f'<section class="band{" alt" if k[0] % 2 else ""}" id="'; k[0] += 1; return r
    return out[:a] + re.sub(r'<section class="band(?: alt)?" id="', alt, out[a:b]) + out[b:]

def _nav_end(out):
    """връзката „Речник“ – последна в лентата със съдържанието"""
    a = out.index("<main>")
    nav = re.search(r'<nav aria-label="Съдържание">.*?</nav>', out[:a], flags=re.S)
    if not nav: return out
    nv = nav.group(0).replace('<a href="#rechnik">Речник</a>', '')
    nv = re.sub(r'(\s*</div>\s*</nav>)$', r'<a href="#rechnik">Речник</a>\1', nv)
    return out[:nav.start()] + nv + out[nav.end():]

def to_end(out):
    """стар урок: речникът се мести най-накрая и се скрива зад бутон"""
    m = re.search(r'<section class="band(?: alt)?" id="rechnik">.*?</section>\n*', out, flags=re.S)
    if not m or 'class="gl-dd"' in m.group(0): return out
    sec = m.group(0)
    h = re.search(r'<div class="glw">.*</div>(?=\s*</div>\s*</section>)', sec, flags=re.S).group(0)
    p = re.search(r'<p class="muted">.*?</p>', sec, flags=re.S)
    new = ('<section class="band" id="rechnik">\n  <div class="wrap">\n    <h2>Речник на урока</h2>\n'
           + (f'    {p.group(0)}\n' if p else '')
           + '    <details class="gl-dd"><summary><span class="gl-o">Покажи речника</span><span class="gl-c">Скрий речника</span></summary>\n'
           + h + '\n    </details>\n  </div>\n</section>\n')
    out = out[:m.start()] + out[m.end():]
    b = out.index("</main>")
    out = out[:b] + new + out[b:]
    return _alt(_nav_end(out))

def process(out):
    if 'id="rechnik"' in out: return out
    C = _Ctx()
    out = _walk(out, C)
    a, b = out.index("<main>"), out.index("</main>")
    main = out[a:b]
    g = glossary(main, C.cmd, C.bcmd)
    if g:
        # речникът – най-накрая на урока, скрит зад бутон
        b = out.index("</main>")
        out = out[:b] + g + out[b:]
        out = _alt(_nav_end(out))
    return out

def quiz(out):
    """ръчно писан урок: превод на командите във въпросите от теста (QUIZ=[…])"""
    m = re.search(r"(const QUIZ\s*=\s*)(\[.*?\]);\s*\n", out, flags=re.S)
    if not m: return out
    q = re.sub(r'"((?:[^"\\]|\\.)*)"', lambda x: '"' + plain(x.group(1)) + '"', m.group(2))
    return out[:m.start(2)] + q + out[m.end(2):]

if __name__ == "__main__":
    for f in sys.argv[1:]:
        s = open(f).read()
        n = to_end(s) if 'id="rechnik"' in s else process(quiz(s))
        if n != s: open(f, "w").write(n); print("OK", f)
        else: print("без промяна", f)
