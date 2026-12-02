/* Изображения за урок 3 (упражнение в GIMP). Рисуват се в браузъра, затова няма отделни файлове.
   Ползват се от urok-3-gimp-uprazhnenie.html (условия и файлове за изтегляне)
   и от urok-3-reshenia.html (решения и образци на готовото). */
window.U3=(()=>{
const cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const rnd=seed=>()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296};
function noise(c,amt,seed){const x=c.getContext('2d'),d=x.getImageData(0,0,c.width,c.height),p=d.data,r=rnd(seed);for(let i=0;i<p.length;i+=4){const n=(r()-.5)*amt;p[i]+=n;p[i+1]+=n;p[i+2]+=n}x.putImageData(d,0,0);return c}
const circ=(x,X,Y,R)=>{x.beginPath();x.arc(X,Y,R,0,7);x.fill()};

/* ---------- 1. Стара снимка: избеляла, с петна, драскотини, прегъвка и скъсан ъгъл ---------- */
function oldScene(){const c=cv(700,500),x=c.getContext('2d');
 let g=x.createLinearGradient(0,0,0,300);g.addColorStop(0,'#c9d3dc');g.addColorStop(1,'#eef0f0');x.fillStyle=g;x.fillRect(0,0,700,320);
 x.fillStyle='#fff';[[140,80,40],[180,70,50],[225,85,36],[480,60,30],[515,52,40],[555,64,30]].forEach(([a,b,r])=>circ(x,a,b,r));
 g=x.createLinearGradient(0,300,0,500);g.addColorStop(0,'#8a9a6a');g.addColorStop(1,'#4d5a38');x.fillStyle=g;x.fillRect(0,300,700,200);
 x.fillStyle='#b9ad92';x.beginPath();x.moveTo(300,500);x.lineTo(345,330);x.lineTo(375,330);x.lineTo(430,500);x.fill();
 x.fillStyle='#e8e2d4';x.fillRect(250,200,240,135);x.fillStyle='#5c4636';x.beginPath();x.moveTo(230,205);x.lineTo(370,120);x.lineTo(510,205);x.fill();
 x.fillStyle='#4a3a2e';x.fillRect(420,130,26,50);x.fillStyle='#6a5240';x.fillRect(340,250,46,85);x.fillStyle='#2e2e34';x.fillRect(272,230,48,44);x.fillRect(410,230,48,44);
 x.fillStyle='#e8e2d4';x.fillRect(294,230,4,44);x.fillRect(272,250,48,4);x.fillRect(432,230,4,44);x.fillRect(410,250,48,4);
 x.fillStyle='#4a3a2a';x.fillRect(560,210,22,140);x.fillStyle='#3d5230';[[570,190,60],[530,215,44],[612,212,46],[575,150,46],[545,170,38],[605,170,40]].forEach(([a,b,r])=>circ(x,a,b,r));
 x.fillStyle='#d8cfbc';for(let i=0;i<9;i++)x.fillRect(20+i*24,300,8,54);x.fillRect(14,312,216,6);x.fillRect(14,334,216,6);
 x.fillStyle='#2f2a26';x.fillRect(150,330,14,36);circ(x,157,322,9);x.fillRect(146,340,22,4);
 const d=x.getImageData(0,0,700,500),p=d.data;for(let i=0;i<p.length;i+=4){const L=.3*p[i]+.59*p[i+1]+.11*p[i+2];p[i]=Math.min(255,L+14);p[i+1]=L*.94+6;p[i+2]=L*.8}x.putImageData(d,0,0);
 return noise(c,10,11)}
function old(){const s=oldScene(),c=cv(700,500),x=c.getContext('2d');x.drawImage(s,0,0);
 const d=x.getImageData(0,0,700,500),p=d.data;for(let i=0;i<p.length;i+=4){p[i]=100+p[i]*.45;p[i+1]=92+p[i+1]*.45;p[i+2]=78+p[i+2]*.45}x.putImageData(d,0,0);
 const r=rnd(42);
 for(let i=0;i<34;i++){const X=20+r()*640,Y=20+r()*440,R=1.5+r()*4.5,w=r()<.75;x.fillStyle=w?'rgba(250,246,236,.95)':'rgba(40,30,22,.85)';x.beginPath();x.ellipse(X,Y,R,R*(.6+r()*.5),r()*3,0,7);x.fill()}
 x.lineCap='round';x.strokeStyle='rgba(248,244,232,.9)';x.lineWidth=1.6;
 x.beginPath();x.moveTo(90,30);x.bezierCurveTo(130,160,110,300,170,470);x.stroke();
 x.beginPath();x.moveTo(470,40);x.bezierCurveTo(500,120,455,200,520,290);x.stroke();
 x.strokeStyle='rgba(255,252,242,.55)';x.lineWidth=5;x.beginPath();x.moveTo(0,382);x.lineTo(700,352);x.stroke();
 x.strokeStyle='rgba(255,255,250,.8)';x.lineWidth=1.5;x.beginPath();x.moveTo(0,382);x.lineTo(700,352);x.stroke();
 x.fillStyle='#f3eee2';x.beginPath();x.moveTo(700,430);x.lineTo(690,446);x.lineTo(676,452);x.lineTo(668,470);x.lineTo(652,478);x.lineTo(646,500);x.lineTo(700,500);x.fill();
 return c}
/* образец: поправена и изрязана (без скъсания ъгъл) */
function oldFixed(){const s=oldScene(),c=cv(640,450),x=c.getContext('2d');x.drawImage(s,0,0,640,450,0,0,640,450);return c}

/* ---------- 2. Езеро с излишни елементи: стълб с жици, кофа за боклук, дата в ъгъла ---------- */
function lake(clean){const c=cv(900,560),x=c.getContext('2d');
 let g=x.createLinearGradient(0,0,0,260);g.addColorStop(0,'#5fa8e0');g.addColorStop(1,'#cfe7f6');x.fillStyle=g;x.fillRect(0,0,900,300);
 const r=rnd(7);x.fillStyle='rgba(255,255,255,.22)';[[180,80],[560,60],[700,120]].forEach(([a,b])=>{for(let i=0;i<14;i++)circ(x,a+(r()-.5)*150,b+(r()-.5)*30,18+r()*22)});
 x.fillStyle='#7f93ab';x.beginPath();x.moveTo(0,250);x.lineTo(120,170);x.lineTo(210,230);x.lineTo(330,140);x.lineTo(470,240);x.lineTo(560,200);x.lineTo(680,150);x.lineTo(800,220);x.lineTo(900,190);x.lineTo(900,300);x.lineTo(0,300);x.fill();
 x.fillStyle='#4f6b4a';x.beginPath();x.moveTo(0,290);x.quadraticCurveTo(200,240,420,285);x.quadraticCurveTo(650,250,900,280);x.lineTo(900,310);x.lineTo(0,310);x.fill();
 g=x.createLinearGradient(0,300,0,400);g.addColorStop(0,'#6fa9cf');g.addColorStop(1,'#3d7aa6');x.fillStyle=g;x.fillRect(0,300,900,100);
 x.strokeStyle='rgba(255,255,255,.35)';x.lineWidth=2;for(let i=0;i<22;i++){const X=r()*860,Y=315+r()*75;x.beginPath();x.moveTo(X,Y);x.lineTo(X+20+r()*40,Y);x.stroke()}
 g=x.createLinearGradient(0,390,0,560);g.addColorStop(0,'#7fae4e');g.addColorStop(1,'#4f7f2c');x.fillStyle=g;x.beginPath();x.moveTo(0,400);x.quadraticCurveTo(450,380,900,405);x.lineTo(900,560);x.lineTo(0,560);x.fill();
 x.lineWidth=2;for(let i=0;i<900;i++){const X=r()*900,Y=410+r()*150;x.strokeStyle=r()<.5?'rgba(40,80,20,.45)':'rgba(170,210,110,.4)';x.beginPath();x.moveTo(X,Y);x.lineTo(X+(r()-.5)*6,Y-6-r()*8);x.stroke()}
 if(!clean){
  x.strokeStyle='#2a2a2a';x.lineWidth=2;x.beginPath();x.moveTo(0,96);x.quadraticCurveTo(380,150,736,92);x.stroke();x.beginPath();x.moveTo(0,122);x.quadraticCurveTo(380,176,784,92);x.stroke();
  x.fillStyle='#4a3a2c';x.fillRect(754,70,12,345);x.fillRect(726,86,68,8);x.fillStyle='#ddd';circ(x,736,90,4);circ(x,784,90,4);
  x.fillStyle='rgba(0,0,0,.25)';x.beginPath();x.ellipse(262,500,40,8,0,0,7);x.fill();
  g=x.createLinearGradient(230,0,295,0);g.addColorStop(0,'#3b5d4b');g.addColorStop(.5,'#5f8a72');g.addColorStop(1,'#2f4a3c');x.fillStyle=g;x.beginPath();x.moveTo(232,430);x.lineTo(292,430);x.lineTo(286,500);x.lineTo(238,500);x.fill();
  x.fillStyle='#2a3f33';x.fillRect(226,422,72,12);x.fillStyle='#fff';x.fillRect(254,450,16,16);x.fillStyle='#2f4a3c';x.font='700 13px sans-serif';x.textAlign='center';x.fillText('♻',262,463);
  x.font='700 26px "PT Mono", monospace';x.textAlign='right';x.fillStyle='rgba(255,140,0,.35)';x.fillText("02.12.2026",884,542);x.fillStyle='#ff9a1f';x.fillText("02.12.2026",882,540)}
 return noise(c,8,21)}

/* ---------- 3. Слънчоглед 3000 × 2000 px – за промяна на размера ---------- */
function sunDesign(x){
 let g=x.createLinearGradient(0,0,0,330);g.addColorStop(0,'#4f9fe0');g.addColorStop(1,'#cfe8f8');x.fillStyle=g;x.fillRect(0,0,900,340);
 x.fillStyle='rgba(255,255,255,.6)';[[150,90,30],[190,80,38],[230,95,28],[700,60,24],[735,54,32],[770,66,24]].forEach(([a,b,r])=>circ(x,a,b,r));
 g=x.createLinearGradient(0,320,0,600);g.addColorStop(0,'#6f9a3a');g.addColorStop(1,'#2f5a1c');x.fillStyle=g;x.fillRect(0,320,900,280);
 const r=rnd(3);for(let i=0;i<260;i++){const X=r()*900,Y=330+Math.pow(r(),1.6)*90,s=2+(Y-330)/18;x.fillStyle='#f2c21b';circ(x,X,Y,s);x.fillStyle='#5a3a12';circ(x,X,Y,s*.45)}
 x.strokeStyle='#3f7a22';x.lineWidth=14;x.beginPath();x.moveTo(560,600);x.quadraticCurveTo(585,450,570,300);x.stroke();
 x.fillStyle='#4d8f2a';x.beginPath();x.moveTo(574,470);x.quadraticCurveTo(650,420,690,450);x.quadraticCurveTo(640,500,574,470);x.fill();x.beginPath();x.moveTo(570,520);x.quadraticCurveTo(490,470,450,500);x.quadraticCurveTo(500,550,570,520);x.fill();
 for(let k=0;k<2;k++)for(let i=0;i<22;i++){const a=i/22*Math.PI*2+k*.14;x.save();x.translate(570,280);x.rotate(a);x.fillStyle=k?'#ffd43b':'#f0b400';x.beginPath();x.ellipse(0,-98,16,40,0,0,7);x.fill();x.restore()}
 g=x.createRadialGradient(560,270,10,570,280,72);g.addColorStop(0,'#7a4a1a');g.addColorStop(1,'#3a2208');x.fillStyle=g;circ(x,570,280,72);
 x.fillStyle='rgba(255,210,120,.35)';for(let i=0;i<180;i++){const a=i*2.39996,d=5*Math.sqrt(i);circ(x,570+Math.cos(a)*d,280+Math.sin(a)*d,1.6)}}
function sunBig(){const c=cv(3000,2000),x=c.getContext('2d');x.scale(3000/900,2000/600);sunDesign(x);return noise(c,6,5)}
function sunWeb(){const c=cv(1200,800),x=c.getContext('2d');x.scale(1200/900,800/600);sunDesign(x);return c}
function sunAvatar(){const c=cv(400,400),x=c.getContext('2d');x.scale(400/300,400/300);x.translate(-420,-130);sunDesign(x);return c}
function sunFrame(){const c=cv(1260,860),x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,1260,860);x.drawImage(sunWeb(),30,30);return c}

/* ---------- 4. Плакат: сцена и китара на бял фон ---------- */
function stage(){const c=cv(1000,700),x=c.getContext('2d');
 let g=x.createLinearGradient(0,0,0,560);g.addColorStop(0,'#1b1238');g.addColorStop(1,'#07050f');x.fillStyle=g;x.fillRect(0,0,1000,700);
 x.globalCompositeOperation='lighter';[[250,'rgba(255,220,140,.16)'],[500,'rgba(160,200,255,.14)'],[750,'rgba(255,220,140,.16)']].forEach(([X,col])=>{g=x.createLinearGradient(0,0,0,560);g.addColorStop(0,col);g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.beginPath();x.moveTo(X-18,0);x.lineTo(X+18,0);x.lineTo(X+150,560);x.lineTo(X-150,560);x.fill()});
 x.globalCompositeOperation='source-over';
 const r=rnd(17);x.fillStyle='rgba(255,255,255,.75)';for(let i=0;i<70;i++)circ(x,r()*1000,r()*480,.8+r()*1.8);
 g=x.createLinearGradient(0,540,0,700);g.addColorStop(0,'#5a3820');g.addColorStop(1,'#2a180c');x.fillStyle=g;x.beginPath();x.moveTo(60,540);x.lineTo(940,540);x.lineTo(1000,700);x.lineTo(0,700);x.fill();
 x.strokeStyle='rgba(0,0,0,.35)';x.lineWidth=2;for(let i=1;i<7;i++){x.beginPath();x.moveTo(60-i*9,540+i*23);x.lineTo(940+i*9,540+i*23);x.stroke()}
 [[0,1],[1000,-1]].forEach(([X0,s])=>{for(let i=0;i<6;i++){g=x.createLinearGradient(X0+s*i*22,0,X0+s*(i*22+22),0);g.addColorStop(0,'#5e0f1a');g.addColorStop(.5,'#a3192b');g.addColorStop(1,'#4a0a14');x.fillStyle=g;x.fillRect(Math.min(X0+s*i*22,X0+s*(i*22+22)),0,22,600)}});
 g=x.createLinearGradient(0,0,0,60);g.addColorStop(0,'#7a1020');g.addColorStop(1,'#a3192b');x.fillStyle=g;x.beginPath();x.moveTo(0,0);x.lineTo(1000,0);x.lineTo(1000,50);for(let i=10;i>=0;i--)x.quadraticCurveTo(i*100+50,80,i*100,50);x.fill();
 return noise(c,5,8)}
function guitarDraw(x){
 let g=x.createRadialGradient(270,520,30,300,560,230);g.addColorStop(0,'#f0a654');g.addColorStop(.7,'#c46a22');g.addColorStop(1,'#7a3a10');x.fillStyle=g;
 x.beginPath();x.ellipse(300,600,170,160,0,0,7);x.fill();x.beginPath();x.ellipse(300,410,122,112,0,0,7);x.fill();x.fillRect(205,420,190,120);
 x.strokeStyle='#3a1c08';x.lineWidth=6;x.beginPath();x.ellipse(300,600,167,157,0,.62,Math.PI-.62);x.stroke();
 x.fillStyle='#1a0e06';circ(x,300,455,44);x.strokeStyle='#e8c890';x.lineWidth=4;x.beginPath();x.arc(300,455,54,0,7);x.stroke();
 x.fillStyle='#3a1c08';x.fillRect(240,640,120,22);
 x.fillStyle='#5a3418';x.fillRect(276,80,48,300);x.strokeStyle='#d8c8a0';x.lineWidth=2;for(let i=0;i<9;i++){const Y=110+i*30;x.beginPath();x.moveTo(276,Y);x.lineTo(324,Y);x.stroke()}
 x.fillStyle='#3a2210';x.beginPath();x.moveTo(266,96);x.lineTo(334,96);x.lineTo(342,22);x.quadraticCurveTo(300,6,258,22);x.closePath();x.fill();
 x.fillStyle='#c0c0c0';[[256,40],[254,62],[252,84],[344,40],[346,62],[348,84]].forEach(([a,b])=>circ(x,a,b,7));
 x.strokeStyle='rgba(235,235,235,.9)';x.lineWidth=1.2;for(let i=0;i<6;i++){x.beginPath();x.moveTo(284+i*6.4,40+Math.abs(i-2.5)*14);x.lineTo(284+i*6.4,648);x.stroke()}}
function guitar(transparent){const c=cv(600,800),x=c.getContext('2d');if(!transparent){x.fillStyle='#fff';x.fillRect(0,0,600,800)}guitarDraw(x);return c}
function poster(){const c=cv(1000,700),x=c.getContext('2d');x.drawImage(stage(),0,0);
 x.save();x.shadowColor='rgba(0,0,0,.65)';x.shadowBlur=24;x.shadowOffsetX=14;x.shadowOffsetY=14;x.translate(735,350);x.rotate(15*Math.PI/180);x.scale(.72,.72);x.drawImage(guitar(true),-300,-420);x.restore();
 x.textAlign='left';x.fillStyle='#fff';x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=10;x.font='800 76px Manrope, sans-serif';x.fillText('Коледен',90,230);x.fillText('концерт',90,310);
 x.fillStyle='#ffd23f';x.font='700 30px Manrope, sans-serif';x.fillText('18 декември · 18:00',92,380);x.fillStyle='#fff';x.fillText('Актова зала',92,422);return c}

/* ---------- 5. Червена кола на улица (и червена пощенска кутия, която трябва да остане червена) ---------- */
const RED={b:'#c8202a',d:'#7e1016',l:'#ff6b5a'},BLUE={b:'#1f5fc8',d:'#0f2f70',l:'#6aa0ff'};
function car(pal){const c=cv(900,560),x=c.getContext('2d');
 let g=x.createLinearGradient(0,310,0,450);g.addColorStop(0,pal.l);g.addColorStop(.45,pal.b);g.addColorStop(1,pal.d);x.fillStyle=g;
 x.beginPath();x.moveTo(380,372);x.lineTo(420,312);x.quadraticCurveTo(425,305,440,305);x.lineTo(560,305);x.quadraticCurveTo(575,305,582,314);x.lineTo(628,372);x.closePath();x.fill();
 x.beginPath();x.roundRect(290,366,370,82,26);x.fill();
 g=x.createLinearGradient(0,318,0,366);g.addColorStop(0,'#d9eef9');g.addColorStop(1,'#8fb8d0');x.fillStyle=g;
 x.beginPath();x.moveTo(400,366);x.lineTo(430,322);x.lineTo(495,322);x.lineTo(495,366);x.fill();x.beginPath();x.moveTo(507,366);x.lineTo(507,322);x.lineTo(568,322);x.lineTo(604,366);x.fill();
 x.strokeStyle=pal.d;x.lineWidth=3;x.beginPath();x.moveTo(501,318);x.lineTo(501,440);x.stroke();x.beginPath();x.moveTo(400,372);x.lineTo(400,440);x.stroke();
 x.fillStyle='#ddd';x.fillRect(470,384,22,6);x.fillRect(520,384,22,6);
 x.fillStyle='#ffe58a';x.beginPath();x.ellipse(648,392,10,12,0,0,7);x.fill();x.fillStyle=pal.d;x.fillRect(292,384,10,20);
 x.fillStyle='#2a2a2a';x.fillRect(296,430,358,14);
 [[380,448],[575,448]].forEach(([X,Y])=>{x.fillStyle='#151515';circ(x,X,Y,38);x.fillStyle='#b8b8b8';circ(x,X,Y,19);x.fillStyle='#777';circ(x,X,Y,6)});
 return c}
function street(){const c=cv(900,560),x=c.getContext('2d');
 x.fillStyle='#bcd9ee';x.fillRect(0,0,900,60);
 x.fillStyle='#e3cfaa';x.fillRect(0,40,900,330);x.fillStyle='#cdb68e';x.fillRect(0,40,900,14);
 for(let i=0;i<5;i++){const X=40+i*180;x.fillStyle='#6d7f8f';x.fillRect(X,90,90,110);x.fillStyle='#fff';x.fillRect(X+43,90,4,110);x.fillRect(X,143,90,4);x.fillStyle='#b9a37c';x.fillRect(X-6,200,102,8)}
 x.fillStyle='#6a4a30';x.fillRect(745,230,70,140);x.fillStyle='#d9b45a';circ(x,803,302,4);
 x.fillStyle='#c41e2a';x.beginPath();x.roundRect(96,250,64,80,8);x.fill();x.fillStyle='#1a1a1a';x.fillRect(106,266,44,6);x.fillStyle='#ffd23f';x.font='800 14px sans-serif';x.textAlign='center';x.fillText('ПОЩА',128,312);
 x.fillStyle='#8a5a3a';x.fillRect(660,322,44,48);x.fillStyle='#3f8f3a';[[682,300,26],[666,312,18],[698,310,18]].forEach(([a,b,r])=>circ(x,a,b,r));
 x.fillStyle='#b8b8b4';x.fillRect(0,370,900,36);x.fillStyle='#8f8f8a';x.fillRect(0,402,900,8);
 x.fillStyle='#55585c';x.fillRect(0,410,900,150);x.fillStyle='#eee';for(let i=0;i<9;i++)x.fillRect(20+i*110,512,60,8);
 x.fillStyle='rgba(0,0,0,.35)';x.beginPath();x.ellipse(475,486,200,14,0,0,7);x.fill();
 return c}
function streetCar(pal){const c=street(),x=c.getContext('2d');x.drawImage(car(pal||RED),0,0);return noise(c,6,13)}
function gray(c){const x=c.getContext('2d'),d=x.getImageData(0,0,c.width,c.height),p=d.data;for(let i=0;i<p.length;i+=4){const L=.3*p[i]+.59*p[i+1]+.11*p[i+2];p[i]=p[i+1]=p[i+2]=L}x.putImageData(d,0,0);return c}
function streetBlue(){const c=streetCar(),x=c.getContext('2d');x.drawImage(car(BLUE),0,0);return c}
function streetSplash(){const c=gray(streetCar()),x=c.getContext('2d');x.drawImage(car(RED),0,0);return c}

/* надпис „ОБРАЗЕЦ“ върху образците */
function wm(c){const x=c.getContext('2d');x.save();x.translate(c.width/2,c.height/2);x.rotate(-.42);x.font=`800 ${Math.round(c.width/11)}px Manrope, sans-serif`;x.textAlign='center';x.textBaseline='middle';x.fillStyle='rgba(255,255,255,.3)';x.strokeStyle='rgba(0,0,0,.22)';x.lineWidth=Math.max(1.5,c.width/400);
 for(let k=-1;k<=1;k++){x.fillText('ОБРАЗЕЦ',0,k*c.height*.45);x.strokeText('ОБРАЗЕЦ',0,k*c.height*.45)}x.restore();return c}
/* шахматна дъска под прозрачно изображение */
function onChecker(src){const c=cv(src.width,src.height),x=c.getContext('2d');for(let y=0;y<c.height;y+=20)for(let X=0;X<c.width;X+=20){x.fillStyle=((X+y)/20)%2?'#cfcfcf':'#9a9a9a';x.fillRect(X,y,20,20)}x.drawImage(src,0,0);return c}

/* ZIP без компресия (само за изтегляне на всички файлове наведнъж) */
const crcT=(()=>{const t=new Uint32Array(256);for(let n=0;n<256;n++){let c=n;for(let k=0;k<8;k++)c=c&1?0xEDB88320^(c>>>1):c>>>1;t[n]=c>>>0}return t})();
const crc32=b=>{let c=0xFFFFFFFF;for(let i=0;i<b.length;i++)c=crcT[(c^b[i])&255]^(c>>>8);return(c^0xFFFFFFFF)>>>0};
const bytes=url=>{const s=atob(url.split(',')[1]),b=new Uint8Array(s.length);for(let i=0;i<s.length;i++)b[i]=s.charCodeAt(i);return b};
function zip(files){/* files: [[име, dataURL]] */
 const enc=new TextEncoder(),parts=[],cen=[];let off=0;const T=0,D=((2026-1980)<<9)|(12<<5)|2;
 for(const [name,url] of files){const n=enc.encode(name),d=bytes(url),crc=crc32(d),h=new DataView(new ArrayBuffer(30));
  h.setUint32(0,0x04034b50,true);h.setUint16(4,20,true);h.setUint16(6,0x0800,true);h.setUint16(10,T,true);h.setUint16(12,D,true);h.setUint32(14,crc,true);h.setUint32(18,d.length,true);h.setUint32(22,d.length,true);h.setUint16(26,n.length,true);
  parts.push(h,n,d);const e=new DataView(new ArrayBuffer(46));e.setUint32(0,0x02014b50,true);e.setUint16(4,20,true);e.setUint16(6,20,true);e.setUint16(8,0x0800,true);e.setUint16(12,T,true);e.setUint16(14,D,true);e.setUint32(16,crc,true);e.setUint32(20,d.length,true);e.setUint32(24,d.length,true);e.setUint16(28,n.length,true);e.setUint32(42,off,true);
  cen.push(e,n);off+=30+n.length+d.length}
 const size=cen.reduce((s,p)=>s+p.byteLength,0),end=new DataView(new ArrayBuffer(22));end.setUint32(0,0x06054b50,true);end.setUint16(8,files.length,true);end.setUint16(10,files.length,true);end.setUint32(12,size,true);end.setUint32(16,off,true);
 return new Blob([...parts,...cen,end],{type:'application/zip'})}

const fonts=()=>document.fonts?Promise.all([document.fonts.load('800 50px Manrope'),document.fonts.load('700 26px "PT Mono"')]).catch(()=>{}):Promise.resolve();
return {cv,old,oldFixed,lake,sunBig,sunWeb,sunAvatar,sunFrame,stage,guitar,poster,streetCar,streetBlue,streetSplash,wm,onChecker,zip,fonts};
})();
