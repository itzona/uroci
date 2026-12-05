const fs=require('fs');
const {Document,Packer,Paragraph,TextRun,Table,TableRow,TableCell,WidthType,ShadingType,AlignmentType,HeadingLevel,LevelFormat,PageBreak,BorderStyle,Footer,PageNumber,TableLayoutType}=require('docx');
const D=JSON.parse(fs.readFileSync(__dirname+'/temi.json','utf8'));
const OUT=process.env.OUT||(__dirname+'/../9-klas/');
const BASE='https://itzona.github.io/uroci/9-klas/';
const W=9866, BLUE='2563EB', LB='E8EEFC';
const bd={style:BorderStyle.SINGLE,size:4,color:'C7CDD6'};const borders={top:bd,bottom:bd,left:bd,right:bd};
const P=(t,o={})=>new Paragraph({spacing:{after:80},...o,children:Array.isArray(t)?t:[new TextRun(t)]});
const R=(t,o={})=>new TextRun({text:t,...o});
function cell(children,w,o={}){return new TableCell({borders,width:{size:w,type:WidthType.DXA},margins:{top:50,bottom:50,left:90,right:90},
  shading:o.fill?{type:ShadingType.CLEAR,color:'auto',fill:o.fill}:undefined,children:children.map(c=>typeof c==='string'?new Paragraph({spacing:{after:0},children:[R(c,{bold:o.bold,color:o.color})]}):c)});}
const bullet=(t,lvl=0)=>new Paragraph({numbering:{reference:'b',level:lvl},spacing:{after:20},children:Array.isArray(t)?t:[R(t)]});
const cond=['Изберете подходящ дизайн. Добавете ефекти по ваш избор.','Спазвайте правилото 6x6.','Заглавие: центрирано, размер на шрифта 32–44 pt, получер.','Основен текст: двустранно подравнен, размер на шрифта 24–32 pt.','Вмъкнете подходящи изображения. Форматирайте ги по ваш избор.','Прикачете подходящ клип, хиперлинк към сайтове с информация.','Посочете използваните източници.','Подгответе упражнения/въпроси за останалите след представянето на презентацията (минимум 5).','Добавете слайд „Кой какво е направил“ – с какво е участвал всеки член на отбора.'];
const ch=[];
ch.push(new Paragraph({heading:HeadingLevel.TITLE,children:[R('Задание за презентация')]}));
ch.push(P([R('Информационни технологии · 9. клас · Компютърни мрежи и услуги',{color:'4B5563'})],{spacing:{after:200}}));
ch.push(P([R('Отборите и датите на представяне се записват в отделна таблица за класа.',{italics:true,color:'4B5563'})],{spacing:{after:120}}));
ch.push(new Paragraph({heading:HeadingLevel.HEADING_1,children:[R('Задача')]}));
ch.push(P('Създайте презентация, която да съдържа минимум 10 слайда, като използвате Google Slides/PowerPoint.'));
cond.forEach(t=>ch.push(new Paragraph({numbering:{reference:'n',level:0},spacing:{after:20},children:[R(t)]})));
ch.push(P([R('Съдържанието следва плана за избраната тема по-долу – всички точки и подточки са задължителни.',{bold:true})],{spacing:{before:120,after:120}}));
ch.push(new Paragraph({heading:HeadingLevel.HEADING_1,children:[R('Изисквания към презентацията')]}));
ch.push(new Table({width:{size:W,type:WidthType.DXA},columnWidths:[2600,W-2600],layout:TableLayoutType.FIXED,rows:D.REQ.map(([a,b])=>new TableRow({cantSplit:true,children:[cell([a],2600,{bold:true,fill:'F5F7FA'}),cell([b],W-2600)]}))}));
ch.push(new Paragraph({heading:HeadingLevel.HEADING_1,children:[R('Структура на всяка презентация')]}));
{const SW=[3000,W-3000];const ST=[['1. Заглавен слайд','тема, имената на отбора, клас'],['2. Съдържание','точките на темата'],['3 … N. Основна част','по плана на темата – по една идея на слайд'],['Клип и връзки','видео + хиперлинкове'],['Обобщение','3–5 извода'],['Въпроси към класа','минимум 5'],['Източници','всички използвани'],['Кой какво е направил','име – задачи на всеки член на отбора'],['Край','„Благодаря за вниманието!“']];
ch.push(new Table({width:{size:W,type:WidthType.DXA},columnWidths:SW,layout:TableLayoutType.FIXED,rows:ST.map(([a,b])=>new TableRow({cantSplit:true,children:[cell([a],SW[0],{bold:true,fill:'F5F7FA'}),cell([b],SW[1])]}))}));
}
ch.push(new Paragraph({heading:HeadingLevel.HEADING_1,children:[R('Как се прави')]}));
{const HW=[2800,3533,3533];const HT=[['Дизайн','Тема (Theme)','Проектиране (Design) → Теми'],['Нов слайд','Ctrl+M','Ctrl+M'],['Центриране / двустранно','Ctrl+Shift+E / Ctrl+Shift+J','Ctrl+E / Ctrl+J'],['Изображение','Вмъкване → Изображение','Вмъкване → Картини'],['Клип','Вмъкване → Видеоклип','Вмъкване → Видео'],['Хиперлинк','Ctrl+K','Ctrl+K'],['Преход / анимация','Слайд → Преход; Вмъкване → Анимация','Преходи; Анимации'],['Бележки на лектора','полето под слайда','Изглед → Бележки'],['Показване','Слайдшоу (Ctrl+F5)','F5']];
ch.push(new Table({width:{size:W,type:WidthType.DXA},columnWidths:HW,layout:TableLayoutType.FIXED,rows:[new TableRow({tableHeader:true,children:['Действие','Google Slides','PowerPoint'].map((h,k)=>cell([h],HW[k],{bold:true,fill:LB}))}),...HT.map(r=>new TableRow({cantSplit:true,children:r.map((c,k)=>cell([c],HW[k],{bold:k===0}))}))]}));
}
ch.push(new Paragraph({heading:HeadingLevel.HEADING_1,children:[R('Как се посочва източник')]}));
ch.push(P([R('Автор/институция. '),R('Заглавие на страницата.',{italics:true}),R(' адрес на сайта, посетен на дата.')]));
ch.push(P([R('Пример: Комисия за защита на личните данни. '),R('Права на субектите на данни.',{italics:true}),R(' cpdp.bg, посетен на 10.12.2026 г.')]));
ch.push(P([R('„Google“, „интернет“ и „YouTube“ '),R('не са',{bold:true}),R(' източници.')]));
const CW=[800,6066,3000];
D.TOP.forEach((t,i)=>{
  const [title,fn,sl,sites]=t;
  ch.push(new Paragraph({heading:HeadingLevel.HEADING_1,pageBreakBefore:true,children:[R(`Тема ${i+1}. ${title}`)]}));
  ch.push(P([R('По един слайд за всеки ред от плана (сложните точки може да се разделят на два слайда). Колоната „Визуално“ е предложение.',{italics:true,color:'4B5563',size:20})]));
  const rows=[new TableRow({tableHeader:true,children:[cell(['№'],CW[0],{bold:true,fill:LB}),cell(['Съдържание – задължителни точки и подточки'],CW[1],{bold:true,fill:LB}),cell(['Визуално'],CW[2],{bold:true,fill:LB})]})];
  let n=1;
  const add=(head,subs,vis)=>rows.push(new TableRow({cantSplit:true,children:[
    cell([new Paragraph({alignment:AlignmentType.CENTER,spacing:{after:0},children:[R(String(n++),{bold:true,color:BLUE})]})],CW[0]),
    cell([new Paragraph({spacing:{after:subs.length?20:0},children:[R(head,{bold:true})]}),...subs.map(s=>new Paragraph({numbering:{reference:'b',level:0},spacing:{after:0},children:[R(s,{size:20})]}))],CW[1]),
    cell([new Paragraph({spacing:{after:0},children:[R(vis,{size:20,color:'4B5563'})]})],CW[2])]}));
  add(`Заглавен слайд – „${title}“`,['имената на отбора, клас, учебна година'],'изображение по темата');
  add('Съдържание',['точките на презентацията'],'хиперлинкове към слайдовете');
  sl.forEach(([a,subs,v])=>add(a,subs,v));
  add('Клип и връзки',['кратък клип по темата','хиперлинкове към сайтове с информация'],'видео + връзки');
  add('Обобщение',['3–5 най-важни извода'],'кратки точки');
  add('Въпроси и упражнения към класа',['минимум 5, с отговори в бележките на лектора'],'с избор, вярно/невярно, свържи');
  add('Използвани източници',['всички сайтове, изображения и клипове'],'списък');
  add('Кой какво е направил',['за всеки член на отбора: име и с какво е участвал (кои слайдове, текст, изображения, клип, въпроси)'],'таблица: име – задачи');
  add('Край',['„Благодаря за вниманието!“'],'');
  ch.push(new Table({width:{size:W,type:WidthType.DXA},columnWidths:CW,layout:TableLayoutType.FIXED,rows}));
});
ch.push(new Paragraph({heading:HeadingLevel.HEADING_1,pageBreakBefore:true,children:[R('Преди да предадеш')]}));
['Поне 10 слайда; заглавен слайд с тема, имената на отбора и клас.','Всички точки и подточки от плана на темата.','Подходящ дизайн, еднакъв за всички слайдове.','Заглавия 32–44 pt, получер, центрирани.','Текст 24–32 pt, двустранно подравнен.','Правило 6x6 на всеки слайд.','Добър контраст, 3–4 цвята.','Изображения – подходящи, форматирани, неразтегнати.','Преходи/анимации, които не разсейват.','Клип, който тръгва.','Поне един работещ хиперлинк.','Слайд с използваните източници.','Слайд „Кой какво е направил“ – всеки член на отбора.','Поне 5 въпроса/упражнения и отговорите им.','Проверен правопис.','Репетирано представяне (7–10 минути); всеки знае своята част.','Презентацията е споделена/предадена на учителя.'].forEach(t=>ch.push(new Paragraph({spacing:{after:30},indent:{left:360,hanging:360},children:[R('☐  '+t)]})));
ch.push(new Paragraph({heading:HeadingLevel.HEADING_1,children:[R('Критерии за оценяване')]}));
{const RW=[6466,1700,1700];const RB=[['Съдържание – всички точки от плана, вярно, със свои думи',6],['Минимум 10 слайда и структура',2],['Правило 6x6, правопис',2],['Шрифт и подравняване',2],['Дизайн и цветове',2],['Изображения',2],['Ефекти',1],['Клип и хиперлинк',2],['Източници',2],['Минимум 5 въпроса към класа',2],['Представяне',3]];
const ctr=(t,o={})=>new Paragraph({alignment:AlignmentType.CENTER,spacing:{after:0},children:[R(String(t),o)]});
ch.push(new Table({width:{size:W,type:WidthType.DXA},columnWidths:RW,layout:TableLayoutType.FIXED,rows:[new TableRow({tableHeader:true,children:[cell(['Критерий'],RW[0],{bold:true,fill:LB}),cell([ctr('Максимум',{bold:true})],RW[1],{fill:LB}),cell([ctr('Точки',{bold:true})],RW[2],{fill:LB})]}),...RB.map(([a,b])=>new TableRow({cantSplit:true,children:[cell([a],RW[0]),cell([ctr(b)],RW[1]),cell([''],RW[2])]})),new TableRow({children:[cell(['Общо'],RW[0],{bold:true,fill:LB}),cell([ctr(26,{bold:true})],RW[1],{fill:LB}),cell([''],RW[2],{fill:LB})]})]}));}
ch.push(new Paragraph({heading:HeadingLevel.HEADING_1,children:[R('Нашите въпроси към класа (чернова)')]}));
{const QW=[700,W-700];ch.push(new Table({width:{size:W,type:WidthType.DXA},columnWidths:QW,layout:TableLayoutType.FIXED,rows:[1,2,3,4,5].map(n=>new TableRow({cantSplit:true,height:{value:520,rule:'atLeast'},children:[cell([new Paragraph({alignment:AlignmentType.CENTER,spacing:{after:0},children:[R(String(n),{bold:true})]})],QW[0]),cell([''],QW[1])]}))}));}
const DOCOPT=(children,ft='Задание за презентация · 9. клас · стр. ')=>({
  styles:{default:{document:{run:{font:'Arial',size:22}}},paragraphStyles:[
    {id:'Title',name:'Title',basedOn:'Normal',next:'Normal',run:{font:'Arial',size:40,bold:true,color:'1E3A8A'},paragraph:{spacing:{before:0,after:60},keepNext:true}},
    {id:'Heading1',name:'Heading 1',basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:'Arial',size:30,bold:true,color:'1E3A8A'},paragraph:{spacing:{before:240,after:120},keepNext:true,outlineLevel:0,border:{bottom:{style:BorderStyle.SINGLE,size:12,color:BLUE,space:2}}}},
    {id:'Heading2',name:'Heading 2',basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:'Arial',size:24,bold:true,color:'1E3A8A'},paragraph:{spacing:{before:200,after:80},keepNext:true,outlineLevel:1}}]},
  numbering:{config:[
    {reference:'b',levels:[{level:0,format:LevelFormat.BULLET,text:'•',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:360,hanging:240}}}}]},
    {reference:'n',levels:[{level:0,format:LevelFormat.DECIMAL,text:'%1.',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:500,hanging:360}}}}]},
    {reference:'n2',levels:[{level:0,format:LevelFormat.DECIMAL,text:'%1.',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:500,hanging:360}}}}]}]},
  sections:[{properties:{page:{margin:{top:1020,bottom:1020,left:1020,right:1020}}},
    footers:{default:new Footer({children:[new Paragraph({alignment:AlignmentType.RIGHT,children:[R(ft,{size:16,color:'888888'}),new TextRun({children:[PageNumber.CURRENT],size:16,color:'888888'})]})]})},
    children}]});
const doc=new Document(DOCOPT(ch));
Packer.toBuffer(doc).then(b=>{fs.writeFileSync(OUT+'temi-prezentaciya.docx',b);console.log('ok')});
const ch2=[];
ch2.push(new Paragraph({heading:HeadingLevel.TITLE,children:[R('Презентации – отбори и теми')]}));
ch2.push(P([R('Информационни технологии · 9. клас · Компютърни мрежи и услуги',{color:'4B5563'})],{spacing:{after:240}}));
ch2.push(P([R('Клас: ',{bold:true,size:26}),R('__________',{size:26}),R('      Учебна година: ',{bold:true,size:26}),R('__________',{size:26})],{spacing:{after:240}}));
{const TW=[3700,4166,2000];const hd=new TableRow({tableHeader:true,children:[cell(['Тема'],TW[0],{bold:true,fill:LB}),cell(['Отбор – имена на учениците'],TW[1],{bold:true,fill:LB}),cell(['Дата на представяне'],TW[2],{bold:true,fill:LB})]});
ch2.push(new Table({width:{size:W,type:WidthType.DXA},columnWidths:TW,layout:TableLayoutType.FIXED,rows:[hd,...D.TOP.map((t,i)=>new TableRow({cantSplit:true,height:{value:2100,rule:'atLeast'},children:[cell([new Paragraph({spacing:{after:0},children:[R((i+1)+'. ',{bold:true}),R(t[0])]})],TW[0]),cell([''],TW[1]),cell([''],TW[2])]}))]}));}
ch2.push(P([R('Изискванията и планът за всяка тема са в заданието за презентация.',{italics:true,color:'4B5563'})],{spacing:{before:200}}));
const doc2=new Document(DOCOPT(ch2,'Презентации – отбори и теми · 9. клас · стр. '));
Packer.toBuffer(doc2).then(b=>{fs.writeFileSync(OUT+'otbori-prezentaciya.docx',b);console.log('ok2')});
