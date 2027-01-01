// Mangoes v Coconuts: invented teams and people
const G='#ffcb5b',CR='#fffaf0',MI='#a6e2c2',MG={kit:'#ffb52e',kitD:'#e58a24',cap:'#2f9a4f',skn:'#a8683c'},CO={kit:'#45bda9',kitD:'#2b8f86',cap:'#7a4a2e',skn:'#8a5236'};
const bf=(mood,o={})=>({tache:1,mood,...o}),wf=(mood,o={})=>({mood,...o}),cf=(mood,o={})=>({beard:1,mood,...o});
const P=(c,x,y,s,t,f,o={})=>cric(c,x,y,s,{t,...MG,pads:1,gloves:1,face:bf(f.mood||f,{blink:blinkAt(t,.6),...(f.mood?f:{})}),...o});
const B=(c,x,y,s,t,f,o={})=>cric(c,x,y,s,{t,...CO,face:wf(f.mood||f,{blink:blinkAt(t,1.7),...(f.mood?f:{})}),...o});
const K=(c,x,y,s,t,f,o={})=>cric(c,x,y,s,{t,...CO,skn:'#b9783f',face:cf(f.mood||f,{blink:blinkAt(t,2.6),...(f.mood?f:{})}),...o});
const pf=(t,sp,mood)=>c=>pface(c,0,14,1.35,{t,cap:MG.cap,skin:MG.skn,tache:1,mood,open:say(sp,t),blink:blinkAt(t,.2)});
const wfS=(t,sp,mood,o={})=>c=>pface(c,0,14,1.35,{t,cap:CO.cap,skin:CO.skn,mood,open:say(sp,t),blink:blinkAt(t,.9),...o});
const haha=(c,t,t0,pts)=>pts.forEach(([x,y,z,r],i)=>{const k=seg(t,t0+i*.09,t0+.22+i*.09);if(k>0)at(c,x,y+S(t*13+i)*9,back(k),r,()=>txt(c,'HA HA',0,0,z,{f:i%2?'#ffe9a8':'#ff9d78',st:'#1b1045',sw:z*.22}))});
const stars=(c,x,y,r,t,n=5,col='#fff3a8')=>{for(let i=0;i<n;i++){const a=t*4+i*TAU/n;spark(c,x+C(a)*r,y+S(a)*r*.38,24,t*3+i,col)}};
const conf=(c,t,a=1)=>{for(let i=0;i<46;i++){const q=(t*.32+rnd(i))%1;c.globalAlpha=a*(1-q*.5);at(c,rnd(i+7)*W+S(t*2+i)*30,-60+q*1500,1,t*5+i,()=>rr(c,-9,-5,20,11,2,['#ffcb5b','#ff7d5c','#5fd0c0','#ff9fb0','#8fb8ff'][i%5]))}c.globalAlpha=1};
const zig=(x0,y0,x1,y1,n,a,sd)=>[...Array(n+1)].map((_,i)=>[lerp(x0,x1,i/n)+(i&&i<n?(rnd(i+sd)-.5)*a:0),lerp(y0,y1,i/n)+(i&&i<n?(rnd(i+sd+40)-.5)*a*.4:0)]);
function pour(c,x,y,x1,y1,k,t){if(k<=0)return;const p=[[x,y],[x+34,y+6,lerp(x,x1,k),lerp(y,y1,k)]];line(c,p,26,'#b9713a');line(c,p,11,'#d99a5c')}
function glass(c,x,y,s,rot,full=1){at(c,x,y,s,rot,()=>{c.beginPath();c.moveTo(-34,-52);c.lineTo(34,-52);c.lineTo(25,46);c.lineTo(-25,46);c.closePath();c.fillStyle='#e9f6ff88';c.fill();c.beginPath();c.moveTo(-34+18*(1-full),-38+60*(1-full));c.lineTo(33-4*(1-full),-38+60*(1-full));c.lineTo(25,46);c.lineTo(-25,46);c.closePath();c.fillStyle='#b9713a';c.fill();c.lineWidth=5;c.strokeStyle='#ffffffcc';c.beginPath();c.moveTo(-34,-52);c.lineTo(-25,46);c.lineTo(25,46);c.lineTo(34,-52);c.stroke()})}

SC.hook=(c,t)=>{cam(c,1.02+.05*eio(seg(t,0,EN('hook'))),540,960,0,0,()=>{ground(c,t,{dim:.42});bigscreen(c,t,{h:480,y:560,head:null});});
  title(c,t,[['What if a screen',100,CR],['could read',104,CR],['MINDS?',200,G]],352);
  B(c,385,1385,1.15,t,{mood:t>1.95?'worry':'fierce',look:[.8,0],sweat:t>1.95?1:0},{L:[2.3,.9],R:[.9,2.2]});P(c,695,1385,1.15,t,{mood:t>2.4?'worry':'fierce',look:[.8,0],sweat:t>2.4?1:0},{flip:-1,L:[2.3,.9],R:[.9,2.2]});
  bubble(c,"I'm scared!",285,895,seg(t,1.85,2.1),{sz:62,tx:50,dx:70});bubble(c,'Me too!',800,895,seg(t,2.35,2.6),{sz:62,tx:-50,dx:-80});
  whiskers(c,140,1400,.56,{t,look:[.7,-.6],brow:1,blink:blinkAt(t,1)});iffy(c,945,1305,.54,{t,stand:1,look:[-.7,-.6],brow:1.2,blink:blinkAt(t,2)})};

SC.vs=(c,t)=>{const s0=ST('vs'),a=eo(seg(t,s0,s0+.4)),b=eo(seg(t,s0+.12,s0+.52)),L=LN.set,z=seg(t,wt('set',5),L.t1);const side=(l)=>{c.save();c.beginPath();if(l){c.moveTo(-10,-10);c.lineTo(640,-10);c.lineTo(440,H+10);c.lineTo(-10,H+10)}else{c.moveTo(640,-10);c.lineTo(W+10,-10);c.lineTo(W+10,H+10);c.lineTo(440,H+10)}c.closePath();c.clip();
    c.fillStyle=l?lg(c,0,0,500,H,[0,'#ffcf5a'],[1,'#e8622f']):lg(c,1080,0,500,H,[0,'#58d6c0'],[1,'#1b5f86']);c.fillRect(0,0,W,H);for(let i=0;i<16;i++){const y=((i*137+t*900)%2200)-140;c.globalAlpha=.22;line(c,[[l?-20:500,y],[l?600:W+20,y-60]],10+(i%3)*9,'#fff')}c.globalAlpha=1};
  side(1);P(c,lerp(-320,255,a),1690,2.75+.14*z,t,{mood:'fierce',look:[.7,.1]},{L:[2.2,1.3],R:[.9,1.9]});c.restore();side(0);B(c,lerp(1400,835,b),1690,2.75+.14*z,t,{mood:'fierce',look:[.7,.1]},{flip:-1,L:[2.2,1.3],R:[.9,1.9]});c.restore();
  line(c,[[640,-20],[440,H+20]],20,CR);badge(c,'last over!',540,410,seg(t,L.t0,L.t0+.3),{sz:96,rot:-.04,col:CR});
  stamp(c,'MANGOES',250,1190,seg(t,wt('set',2),wt('set',2)+.2),'#d8541f',-.05,92);stamp(c,'COCONUTS',812,1290,seg(t,wt('set',4),wt('set',4)+.2),'#1b6f80',-.05,88);at(c,548,610,back(seg(t,wt('set',3),wt('set',3)+.25)),-.1,()=>txt(c,'v',0,0,210,{f:G,st:'#1b1045',sw:40}))};

SC.oops=(c,t)=>{const L=LN.oops,tl=eio(seg(t,wt('oops',1),wt('oops',2)+.15)),pk=seg(t,wt('oops',2),wt('oops',2)+.3),z=t>L.t1-.55?1:0,sh=z*S(t*80)*8;cam(c,1,540,960,sh,0,()=>{
  c.fillStyle=lg(c,0,0,0,H,[0,'#3b2a7a'],[.6,'#8a4a8c'],[1,'#3a1f5a']);c.fillRect(-60,-60,W+120,H+120);rr(c,120,300,840,440,30,'#1b1440');c.save();c.beginPath();c.roundRect(146,326,788,388,16);c.clip();c.translate(146,120);c.scale(.73,.73);ground(c,t);c.restore();rr(c,-60,1330,W+120,700,0,'#2a1750');
  whiskers(c,815,1300,.86,{t,look:[-.5,.5],brow:1.4,scared:z,ears:z*.6,blink:z?0:blinkAt(t,.5),aL:[3.5,4.3],aR:[-.4,-1.2],smile:0});
  rr(c,520,1092,500,290,26,'#1b1440');rr(c,530,1080,480,290,26,lg(c,0,1080,0,1370,[0,'#f06a52'],[1,'#a8344c']));rr(c,556,1104,428,92,14,'#17302a');txt(c,z?'#!?%&':'SCOREBOARD',770,1154,z?84:66,{f:z?'#ff9d78':G});for(let i=0;i<5;i++){circ(c,596+i*86,1246,25,'#1b1440');circ(c,596+i*86,1246,18,(z?S(t*40+i*2)>0:i%2)?'#ffe98a':'#7a3a4c')}[0,1,2,3].forEach(i=>{rr(c,590+i*104,1290,14,62,7,'#5a1a34');rr(c,577+i*104,1300+20*S(i*2+(z?t*20:0)),40,18,8,CR)});
  iffy(c,265,1275,1.0,{t,stand:1,open:say('I',t),look:[.8,-.1+tl*.4],brow:1.5,blink:blinkAt(t,2),smile:.1,aR:[-.45,-.2],aL:[3.3,4.3]});
  pour(c,548,1000,640,1086,pk*(1-seg(t,L.t1-.1,L.t1+.15)),t);glass(c,496,1000,1.15,tl*1.75,1-.8*pk);
  if(z)[[560,1080,420,880],[980,1080,1050,860],[760,1076,690,830],[900,1080,930,800]].forEach(([a,b,d,e],i)=>{if(S(t*33+i*1.7)>-.2)bolt(c,zig(a,b,d,e,5,90,i*9+Math.floor(t*14)),11)})});if(z){c.globalAlpha=.25*Math.abs(S(t*50));c.fillStyle='#dff0ff';c.fillRect(0,0,W,H);c.globalAlpha=1}};

SC.zap=(c,t)=>{const s0=ST('zap'),L=LN.bz,on=seg(t,s0+.35,s0+.7),e=seg(t,wt('bz',1),wt('bz',1)+.3);cam(c,1.03,540,960,(1-seg(t,s0,s0+.7))*S(t*70)*10,0,()=>{nightGround(c,t,{dim:.7});bigscreen(c,t,{on,flick:t<s0+1.1,head:null,h:470,y:560,fn:c=>{if(e<=0)return;const lx=S(t*2.6)*26;[-1,1].forEach(k=>{at(c,k*150,-48,[1,back(e)],0,()=>{ell(c,0,0,110,92,CR);circ(c,lx,8,46,'#2b1a6a');circ(c,lx,8,24,'#0c0a24');circ(c,lx-16,-12,13,'#fff')})});const q=seg(t,wt('bz',5),wt('bz',6)+.15);at(c,0,150,back(q),0,()=>txt(c,'MIND READER: ON',0,0,96,{f:'#a6f0d2',st:'#140e3a',sw:16}))}});
    if(t<s0+.75)[0,1].forEach(i=>bolt(c,zig(300+i*480,1500,360+i*360,800,8,170,i*20+Math.floor(t*16)),16))});
  whiskers(c,250,1400,.86,{t,open:say('W',t),look:[.4,-1],brow:1.3,blink:blinkAt(t,.5),aL:[3.5,4.4],scared:.35});iffy(c,815,1290,.84,{t,stand:1,look:[-.4,-1],brow:1.5,smile:-.2,aR:[-.5,-2.3],aL:[2.2,1.2]})};

SC.geyser=(c,t)=>{const L=LN.geyser,af=t>L.t1;cam(c,1.02,540,960,0,0,()=>{ground(c,t,{dim:.34});bigscreen(c,t,{face:pf(t,'P','worry'),rows:['Did I switch','off the geyser?'],k:seg(t,L.t0,L.t0+.8),sz:88});dots(c,540,850,360,790,t,af?0:1);
    P(c,540,1500,1.72,t,af?{mood:'shock',sweat:1,look:[0,-.6]}:{mood:'fierce',look:[.5,.1]},{bat:af?2.9:.35,L:af?[3.9,4.9]:[2.2,1.3],R:af?[1.1,1.4]:[-.2,-1.2]})});
  haha(c,t,L.t1+.05,[[190,930,86,-.15],[890,960,96,.14],[170,1160,76,.1],[915,1190,80,-.1]])};

SC.dont=(c,t)=>{const L=LN.dont,h=wt('dont',4);cam(c,1.02,540,960,0,0,()=>{ground(c,t,{dim:.34});bigscreen(c,t,{face:wfS(t,'B','worry',{sweat:1}),rows:t<h?["Please don't",'hit me.']:["PLEASE DON'T",'HIT ME!'],k:t<h?seg(t,L.t0,L.t0+.5):seg(t,h,h+.3)*.5+.5,sz:92,col:t<h?'#ffe9a8':'#ffb0a0'});dots(c,330,860,340,790,t);
    P(c,850,1400,1.05,t,{mood:t>h?'smug':'fierce',look:[.6,-.4]},{flip:-1,bat:.3,R:[-.2,-1.2]});B(c,350,1500,1.72,t,{mood:'fierce',look:[.6,.1]},{lean:.08,L:[2.3,1.4],R:[-.8,-1.3]});seam(c,350+1.72*(46+C(-.8)*56+C(-1.3)*56+30),1500+1.72*(-232+S(-.8)*56+S(-1.3)*56-26),42,0)});haha(c,t,L.t1+.02,[[880,930,78,.12],[640,1010,66,-.1]])};

SC.plan=(c,t)=>{const L=LN.plan,r=wt('plan',6),q=t>r;cam(c,1.02,540,960,0,0,()=>{ground(c,t,{dim:.34});bigscreen(c,t,{face:c=>pface(c,0,14,1.35,{t,cap:CO.cap,skin:'#b9783f',beard:1,mood:q?'shock':'smug',blink:blinkAt(t,.2)}),rows:['SECRET PLAN:','slow ball!'],k:seg(t,wt('plan',3),wt('plan',5)+.1),sz:94});dots(c,300,860,350,790,t);
    K(c,300,1490,1.6,t,q?{mood:'shock',look:[.3,-1],sweat:1}:{mood:'smug',look:[.7,0]},{L:q?[3.9,4.9]:[2.2,1.4],R:q?[-.7,-1.8]:[.5,-2.3]});P(c,800,1490,1.6,t,q?'happy':{mood:'calm',look:[.4,-1]},{flip:-1,bat:.4,R:[-.2,-1.2]})});
  bubble(c,'Thank you!',800,905,seg(t,r,r+.25),{sz:74,tx:0,dx:0})};

SC.buck=(c,t)=>{const L=LN.buck,w=wt('buck',3),bp=L.t1+.25,m=eio(seg(t,w+1,bp));cam(c,1.02,540,960,t>bp?S(t*60)*9*(1-seg(t,bp,bp+.3)):0,0,()=>{ground(c,t,{dim:.16});bigscreen(c,t,{rows:['Who switched off','the lights?'],k:seg(t,wt('buck',5),wt('buck',5)+.6),sz:96,head:'THINKING'});
    const F=[[170,1290,1.0,'#ff7d5c',1],[925,1290,1.0,'#5a8fe8',-1],[lerp(330,430,m),1450,1.5,'#ffcb5b',1],[lerp(780,665,m),1450,1.5,'#e86a9a',-1]];F.forEach(([x,y,s,col,f],i)=>{const d=seg(t,w+i*.25,w+.28+i*.25),on=d>=1,hit=t>bp&&i>1;B(c,x,y,s,t,'worry',{flip:f,walk:on&&!hit&&i>1?9:0,L:hit?[3.9,4.9]:on?[2.9+.2*S(t*6+i),2.6]:[2.2,1.3],R:hit?[-.6,-1.7]:on?[.2+.2*S(t*6+i),0]:[.9,1.8],lean:hit?-.14:0});if(t>w+i*.25-.05)bucket(c,x-(hit?f*52:0),lerp(y-900,y-318*s,ei(d)),s*.98,col,hit?-f*.16:S(t*6+i)*.05)});
    if(t>bp){stars(c,548,900,150,t,6);at(c,548,1010,back(seg(t,bp,bp+.2)),-.08,()=>txt(c,'BONK!',0,0,170,{f:G,st:'#1b1045',sw:36}))}});
  if(t<w+.2)whiskers(c,545,1400,.6,{t,open:say('W',t),look:[0,-.6],brow:.8})};

function stands(c,t){c.fillStyle=lg(c,0,0,0,H,[0,'#2a2f7a'],[.5,'#6a4a9a'],[1,'#2a1750']);c.fillRect(-60,-60,W+120,H+120);for(let r=0;r<5;r++){const y=820+r*150;rr(c,-60,y+80,W+120,80,0,r%2?'#3a2a72':'#45318a');for(let i=0;i<8;i++){const x=40+i*150+(r%2)*70;rr(c,x-52,y-10,104,110,20,['#e8704f','#4a8fd8','#ffb52e'][(i+r)%3]);if(r<3&&(i+r*3)%4!=1){const j=Math.abs(S(t*5+i+r*2))*10;ell(c,x,y+40-j,50,48,['#ffcb5b','#5fd0c0','#ff9fb0','#8fb8ff'][(i*3+r)%4]);circ(c,x,y-26-j,34,['#8a5236','#6d3f2b','#b9783f'][(i+r*2)%3]);c.beginPath();c.arc(x,y-32-j,36,PI,0);c.closePath();c.fillStyle='#22152e';c.fill()}}}}
SC.crowd=(c,t)=>{const A=LN.boss,D=LN.does,up=eo(seg(t,D.t0-.3,D.t0)),sh=t>D.t0-.05;cam(c,1.03,540,960,0,0,()=>{stands(c,t);bigscreen(c,t,{posts:0,head:t<A.t0-.1?'CROWD CAM':'THINKING',face:t>A.t0-.1?c=>pface(c,0,14,1.35,{t,cap:null,skin:'#b9783f',mood:sh?'shock':'happy',open:say('U',t),blink:0}):null,rows:t>A.t0-.1?['My boss thinks','I have a fever!']:['Who is next?'],k:t>A.t0-.1?seg(t,A.t0,A.t0+.9):seg(t,LN.look.t0+.5,LN.look.t0+.8),sz:88});
    if(up>0)cric(c,770,1500+(1-up)*700,1.85,{t,kit:'#f4f1ff',kitD:'#cfc8ea',cap:'#3a2a72',nocap:1,skn:'#9a6238',L:[2.5,.7],R:[.7,2.4],flip:-1,face:{mood:'fierce',glasses:1,hair:'#8a86a8',look:[.8,.2],open:say('Z',t)}});if(up>0)at(c,770,1500+(1-up)*700,1.85,0,()=>{c.beginPath();c.moveTo(-10,-244);c.lineTo(10,-244);c.lineTo(16,-160);c.lineTo(0,-140);c.lineTo(-16,-160);c.closePath();c.fillStyle='#c2352f';c.fill()});
    const w=sh?0:S(t*9)*.2;cric(c,330,1510,1.75,{t,kit:MG.kit,kitD:MG.kitD,cap:MG.cap,nocap:1,skn:'#b9783f',L:sh?[2.3,1.2]:[3.9+w,4.7+w],R:sh?[.8,1.9]:[-.7-w,-1.6-w],face:{mood:sh?'shock':'happy',look:sh?[1,0]:[0,-.5],sweat:sh?1:0}})});
  if(t<A.t0-.1)iffy(c,880,1300,.74,{t,stand:1,open:say('I',t),look:[-.6,-1],brow:1.3,aL:[3.6,4.3]})};

SC.broom=(c,t)=>{const A=LN.broom,Q=LN.what,O=LN.only,an=t>Q.t0-.25,r=an?1:0,nod=seg(t,Q.t0-.25,Q.t0);cam(c,1.02,540,960,an&&t<O.t0?S(t*50)*4:0,0,()=>{ground(c,t,{dim:.38});if(an&&t<O.t0)glow(c,760,950,520,'#ff4a3a',.5);bigscreen(c,t,{face:wfS(t<A.t1?t:0,'B','smug'),rows:['His moustache','looks like','a broom!'],k:seg(t,A.t0,A.t1-.2),sz:86});
    if(t<A.t1)dots(c,330,870,345,800,t);B(c,325+(t>O.t0?-20:0),1500,1.68,t,t>O.t0?{mood:'worry',sweat:1,look:[.9,0],open:say('B',t)}:an?{mood:'shock',look:[.9,0]}:{mood:'smug',look:[.9,0]},{L:t>O.t0?[3.8,4.9]:[2.3,1.2],R:t>O.t0?[-.6,-1.8]:[.9,1.9]});
    P(c,lerp(790,735,nod),1500,1.68,t,an?{mood:'fierce',look:[.9,0],open:say('P',t)}:{mood:'calm',look:[.4,-1]},{flip:-1,L:an?[2.5,.5]:[2.2,1.3],R:an?[.1,-.4]:[.9,1.8]});
    if(an)[-1,1].forEach(k=>{for(let i=0;i<4;i++){const q=(t*1.5+i/4)%1;c.globalAlpha=.85*(1-q);circ(c,735+k*(112+q*130),960-q*90,20+q*34,'#fff')}c.globalAlpha=1})});
  at(c,760,760,back(seg(t,Q.t0,Q.t0+.2))*(1-seg(t,O.t0-.1,O.t0)),.06,()=>txt(c,'WHAT?!',0,0,150,{f:'#ff8a6a',st:'#1b1045',sw:34}))};

SC.fight=(c,t)=>{const s0=ST('fight'),g=eo(seg(t,s0,s0+.6));cam(c,1.03,540,960,S(t*53)*9,S(t*47)*7,()=>{ground(c,t,{dim:.22});bigscreen(c,t,{flick:1,head:'ERROR',rows:['#@!? %&*!','!?# @$!!'],k:1,sz:118,col:'#ffb0a0'});
    wickets(c,905,1400,1.5,0);const N=18;for(let i=0;i<8;i++){const a=i*TAU/8+t*2.2,R=(330+40*S(t*9+i))*g,x=540+C(a)*R-40,y=1130+S(a)*R*.72;at(c,x,y,1,a+PI/2,()=>{if(i%4==0)cbat(c,S(t*14)*.4,1.25);else if(i%4==1){line(c,[[0,40],[0,-40]],44,i<4?MG.kit:CO.kit);circ(c,0,-62,30,i<4?'#e8704f':CO.skn)}else if(i%4==2){line(c,[[0,40],[0,-36]],46,'#fffdf6');rr(c,-26,-70,66,32,14,'#fffdf6')}else bucket(c,0,0,.62,'#5a8fe8',t*3)})}
    for(let i=0;i<N;i++){const a=i*TAU/N+S(t*3+i)*.3,R=(215+55*S(t*8+i*2))*g;circ(c,500+C(a)*R,1130+S(a)*R*.72,(104+22*S(t*10+i))*g,i%2?'#f3dfba':'#fff3d8')}circ(c,500,1130,200*g,'#fff3d8');
    [[390,1080,'B'],[610,1100,'P'],[500,1215,'K']].forEach(([x,y,k],i)=>{if(S(t*6+i*2.1)>-.25){const f={t,mood:i==2?'shock':'fierce',rot:S(t*9+i)*.35};pface(c,x+S(t*11+i)*22,y,1.0,k=='P'?{...f,tache:1,cap:MG.cap,skin:MG.skn}:k=='K'?{...f,beard:1,cap:CO.cap,skin:'#b9783f'}:{...f,cap:CO.cap,skin:CO.skn})}});
    for(let i=0;i<7;i++){const q=(t*1.3+i/7)%1;c.globalAlpha=1-q;const a=i*2.4;if(i%2)spark(c,500+C(a)*q*520,1100+S(a)*q*360,46,t*4,G);else txt(c,['#','!','@','?'][i/2|0],500+C(a)*q*500,1090+S(a)*q*380,120,{f:'#ff6f5e',st:CR,sw:18})}c.globalAlpha=1;
    cric(c,985,1395,.98,{t,coat:0,kit:'#fffaf0',kitD:'#dcd6ea',cap:'#fffaf0',skn:'#8a5236',crouch:.7,L:[3.6,4.4],R:[-.5,-1.3],face:{mood:'worry',sweat:1,look:[-1,0]}});wickets(c,960,1405,1.2,0)})};

const kids=(t)=>c=>{at(c,0,0,1,0,()=>{circ(c,0,0,130,'#8fd0f0');ell(c,0,110,150,60,'#7cc46a');const q=S(t*2.2)*.06;cric(c,-46,112,.46,{t,kit:'#fff',kitD:'#dcd6ea',cap:CO.cap,skn:CO.skn,L:[2.2,1.3],R:[.2,-.5+q],face:{mood:'happy'}});cric(c,48,112,.46,{t,kit:'#fff',kitD:'#dcd6ea',cap:MG.cap,skn:MG.skn,flip:-1,L:[2.2,1.3],R:[.2,-.5+q],face:{mood:'happy'}});at(c,2,16,.5,.1+q,()=>cbat(c,0,1))})};
SC.hush=(c,t)=>{const Q=LN.quiet,A=LN.sorry,D=LN.school,a=t>=A.t0-.1&&t<D.t0-.1,d=t>=D.t0-.1;cam(c,1.02+.04*seg(t,ST('hush'),EN('hush')),540,960,0,0,()=>{nightGround(c,t,{dim:.78,light:.6});
    bigscreen(c,t,a?{face:wfS(t,'B','sad'),rows:['I want to say','sorry.','But what if','he laughs?'],k:seg(t,A.t0,A.t1-.5),sz:76}:d?{face:kids(t),rows:['We shared one','bat in school.','I miss him.'],k:seg(t,D.t0,D.t1-.3),sz:84}:{rows:['. . .'],sz:120,k:seg(t,Q.t0+.6,Q.t0+.9)});
    if(a)dots(c,370,870,360,800,t,.9);if(d)dots(c,710,870,420,800,t,.9);const lk=d&&t>D.t1-.2;
    B(c,370,1490,1.62,t,{mood:lk?'shock':'sad',look:lk?[-1,0]:[.3,a?-.9:.6]},{flip:-1,L:[2.3,.45],R:[.85,2.7]});P(c,710,1490,1.62,t,{mood:lk?'shock':'sad',look:lk?[-1,0]:[.3,d?-.9:.6]},{L:[2.3,.45],R:[.85,2.7]})});
  if(t<A.t0-.1)whiskers(c,540,1400,.44,{t,open:say('W',t),look:[0,-.9],brow:.7})};

SC.hug=(c,t)=>{const s0=ST('hug'),k=eio(seg(t,s0,s0+.6)),b=S(t*5)*8*k;cam(c,1.03,540,960,0,0,()=>{ground(c,t,{dim:.05});bigscreen(c,t,{head:null,fn:c=>{const z=1+.09*Math.abs(S(t*5));heart(c,0,6,165*z,'#ff5d7a');heart(c,-34,-30,44*z,'#ffb0bf',-.3);[-310,310].forEach((x,i)=>heart(c,x,20,70*(1+.12*Math.abs(S(t*5+1+i))),'#ff9fb0'))}});
    B(c,lerp(300,425,k)+b,1500,1.66,t,k>.7?{mood:'happy'}:{mood:'sad',look:[1,0]},{lean:.05*k,L:[2.3,1.3],R:[.9,1.9]});P(c,lerp(790,660,k)+b,1500,1.66,t,k>.7?{mood:'happy'}:{mood:'sad',look:[1,0]},{flip:-1,lean:.05*k,L:[2.3,1.3],R:[.9,1.9]});
    if(k>.6){const q=seg(k,.6,1),Y=1130;line(c,[[418+b,Y],[lerp(430,560,q)+b,Y+36],[lerp(430,690,q)+b,Y+14]],44,CO.kit);circ(c,lerp(430,700,q)+b,Y+12,25,CO.skn);line(c,[[668+b,Y+66],[lerp(660,530,q)+b,Y+104],[lerp(650,400,q)+b,Y+84]],44,MG.kit);circ(c,lerp(650,388,q)+b,Y+82,36,'#e8704f')}
    for(let i=0;i<9;i++){const q=(t*.5+i/9)%1;c.globalAlpha=k*(1-q);heart(c,540+(rnd(i)-.5)*620,1000-q*260,20+rnd(i+3)*22,i%2?'#ff7d92':'#ffd0c0',S(t*3+i)*.3)}c.globalAlpha=1});conf(c,t,k);iffy(c,955,1310,.5,{t,stand:1,happy:1,look:[-.5,-.5],aL:[3.5,4.3+S(t*9)*.3],aR:[-.4,-1.15+S(t*9)*.3]});whiskers(c,120,1400,.5,{t,open:say('W',t),look:[.5,-.5],brow:.7,blink:blinkAt(t,.2)})};

SC.final=(c,t)=>{const A=LN.ball,F=LN.fast,Z=LN.lie,go=F.t0+.1,hit=go+.62,f=seg(t,hit,hit+.6),k=seg(t,go,hit),aft=t>hit;cam(c,1.02,540,960,aft?S(t*60)*12*(1-seg(t,hit,hit+.35)):0,0,()=>{ground(c,t,{dim:.3,pitch:0});
    bigscreen(c,t,{face:wfS(0,'B',t>Z.t0-.2?'happy':'smug'),rows:t>Z.t0-.2?['hee hee!']:['slow ball...'],k:t>Z.t0-.2?seg(t,Z.t0-.2,Z.t0+.1):seg(t,wt('ball',5),wt('ball',5)+.5),sz:t>Z.t0-.2?124:104});
    if(t>wt('ball',5)&&t<go)dots(c,215,930,340,800,t);c.beginPath();c.moveTo(-60,1290);c.lineTo(W+60,1290);c.lineTo(W+60,1420);c.lineTo(-60,1420);c.closePath();c.fillStyle='#e0c084';c.fill();
    B(c,215,1400,1.35,t,t>Z.t0-.1?{mood:'happy',open:say('B',t)}:{mood:t>go?'fierce':'smug',look:[.9,0]},t>Z.t0-.1?{L:[3.9,4.8+S(t*9)*.2],R:[-.7,-1.6-S(t*9)*.2]}:{L:[2.3,1.3],R:t>go?[.2,.9]:[-.8,-1.4],lean:t>go?.2:0});
    wickets(c,985,1400,1.35,f,t);P(c,800,1400,1.35,t,aft?{mood:'shock',look:[-1,.3]}:t>wt('ball',5)?{mood:'smug',look:[.5,-.8]}:{mood:'fierce',look:[.9,0]},{flip:-1,bat:aft?.9:2.6,L:[2.0,1.1],R:aft?[-.3,-1.3]:[1.1,1.6]});
    if(t<go)seam(c,215+1.35*(46+C(-.8)*56+C(-1.4)*56+22),1400+1.35*(-232+S(-.8)*56+S(-1.4)*56-24),32,0);else if(!aft){const x=lerp(330,960,k),y=lerp(1180,1270,k);for(let i=0;i<7;i++){c.globalAlpha=.55;line(c,[[x-60-i*36,y-36+i*12],[x-260-i*30,y-50+i*12]],9,i%2?'#fff':'#ffb060')}c.globalAlpha=1;glow(c,x,y,160,'#ff7a3a',.9);seam(c,x,y,34,t,1,.1)}else{const q=seg(t,hit,hit+.7);if(q<1)seam(c,960+q*60,1270-S(q*PI)*260,32,t)}});
  if(t>go-.05&&!aft)at(c,508,960,1+.1*S(t*40),-.05,()=>txt(c,'ZOOOM!',0,0,118,{f:G,st:'#1b1045',sw:28}));stamp(c,'OUT!',508,1000,seg(t,hit+.1,hit+.3),'#e8504f',-.1,128)};

SC.why=(c,t)=>{const L=LN.why,a=wt('why',2),b=wt('why',9),d=wt('why',18);c.fillStyle=lg(c,0,0,0,H,[0,'#14124a'],[.6,'#3b2a7a'],[1,'#1a1040']);c.fillRect(0,0,W,H);STARS.slice(0,50).forEach(([x,y,r,p])=>{c.globalAlpha=.3+.3*S(t*2+p);circ(c,x,y,r,'#fff')});c.globalAlpha=1;
  at(c,540,400,back(seg(t,L.t0,L.t0+.3)),-.03,()=>txt(c,'Why so?',0,0,150,{f:MI,st:'#1b1045',sw:32}));
  const bx=lerp(540,285,eio(seg(t,d-.3,d+.3)));glow(c,bx,830,340,'#ffb0c8',.5);const g=seg(t,a,a+.3);if(g>0)for(let i=0;i<4;i++){const q=(t*.7+i/4)%1;c.globalAlpha=g*.8*(1-q)*(1-q);c.beginPath();c.arc(bx,820,150+q*(t>b?190:90),0,TAU);c.lineWidth=7;c.strokeStyle='#8fe8ff';c.stroke()}c.globalAlpha=1;brain(c,bx,820,1.25*back(g),t);if(g>0)for(let i=0;i<5;i++){const q=(t*1.4+i*.2)%1,A=i*1.35;c.globalAlpha=S(q*PI);spark(c,bx+C(A+q)*90,820+S(A+q)*78,30,t*3+i,'#fff6a8')}c.globalAlpha=1;
  const e=seg(t,d-.1,d+.3);if(e>0)at(c,800,835,back(e),0,()=>{glow(c,0,0,330,'#ffcf5a',.8);rr(c,-78,-190,156,380,26,'#1b1440');rr(c,-70,-182,140,364,22,lg(c,-70,0,70,0,[0,'#ffd76a'],[.5,'#ffb52e'],[1,'#d97a1f']));rr(c,-70,-182,140,110,22,'#2b2a63');rr(c,-28,-218,56,40,10,'#dfe5f0');txt(c,'+',0,-126,100,{f:CR});txt(c,'1.5 V',0,40,64,{f:'#3a1d1c'});bolt(c,[[10,76],[-20,120],[14,118],[-12,162]],9,CR)});
  badge(c,'thought',bx,1060,g,{sz:62,col:'#8fe8ff'});badge(c,'torch battery',800,1090,e,{sz:58});badge(c,'over 10,000 times weaker!',540,555,seg(t,wt('why',15),wt('why',15)+.3),{sz:72,rot:-.03,col:'#ff9d78'});
  yuso(c,540,1400,1.0,{t,open:say('Y',t),blink:blinkAt(t,.4),look:[0,-.7],up:.4,brow:.6})};

SC.say=(c,t)=>{const L=LN.say,a=wt('say',5),s=wt('say',11),k=seg(t,s,s+.3);c.fillStyle=lg(c,0,0,0,H,[0,'#ff9d78'],[.55,'#ffcf8a'],[1,'#8a5aa0']);c.fillRect(0,0,W,H);
  cam(c,1,540,960,0,0,()=>{bigscreen(c,t,{posts:1,head:'NO SIGNAL',rows:t<a?['zzz...']:['say it!'],k:1,sz:t<a?120:150,y:520,h:360,col:t<a?'#8f9ad0':'#ffe9a8'});c.fillStyle='#6a4a8c';c.fillRect(-10,1290,W+20,700);
    B(c,235,1390,1.28,t,t>s-.1?{mood:'happy',look:[1,0],open:t>s-.05&&t<s+.55?.5:0}:{mood:'sad',look:[.6,.4]},{L:[2.3,1.3],R:t>s?[.1,-.4]:[.9,1.8]});P(c,845,1390,1.28,t,t>s+.35?{mood:'happy',look:[1,0]}:{mood:'sad',look:[-.3,.5]},{flip:-1,L:[2.3,1.3],R:t>s+.4?[-.5,-1.3]:[.9,1.8]});
    if(k>0)for(let i=0;i<3;i++){const q=(seg(t,s,s+1)*1.6-i*.25);if(q>0&&q<1){c.globalAlpha=1-q;c.beginPath();c.arc(330,1000,80+q*330,-.45,.45);c.lineWidth=14;c.strokeStyle=CR;c.stroke()}}c.globalAlpha=1;if(t>s+.4)heart(c,845,880,44*back(seg(t,s+.4,s+.7)),'#ff5d7a')});
  bubble(c,'Sorry!',470,802,k,{sz:96,tx:-80,dx:-50});yuso(c,540,1400,.78,{t,open:say('Y',t),blink:blinkAt(t,.4),look:[0,-.5],up:.4,brow:.5})};

SC.end=(c,t)=>{const A=LN.mind,E=LN.ate,Q=LN.ask,r=A.t1+.05,ca=t>r,q=t>Q.t0-.1;cam(c,1.02,540,960,t>E.t0&&t<E.t0+.5?S(t*60)*7:0,0,()=>{ground(c,t,{dim:.3});
    bigscreen(c,t,q?{head:null,h:470,y:560,rows:['What would it','show about','YOU?'],k:seg(t,Q.t0-.1,Q.t0+.9),sz:114,col:G}:{h:470,y:560,face:ca?c=>at(c,0,290*.48+10,.48,0,()=>whiskers(c,0,0,1,{t,scared:.5,look:[0,-.3],brow:1})):null,rows:ca?["I ate Iffy's",'last laddu!']:['. . .'],k:ca?seg(t,r,r+.4):1,sz:ca?98:120})});
  const mad=t>E.t0-.25&&!q;whiskers(c,300,1400,.95,{t,open:say('W',t),look:ca&&!q?[.7,-.9]:[.2,0],brow:ca?1.5:.4,scared:ca&&!q?.8:0,ears:ca&&!q?.6:0,blink:blinkAt(t,.4),aL:ca&&!q?[3.5,4.4]:[2.3,1.6],aR:ca&&!q?[-.5,-1.3]:q?[.85,1.55]:[.5,-.9],hold:!q&&!ca?c=>laddu(c,0,-34,34):null});
  iffy(c,790,1290,.95,{t,stand:1,open:say('I',t),look:q?[0,0]:mad?[-1,0]:[-.3,-.6],brow:mad?-1.2:1,smile:mad?-.6:1,blink:blinkAt(t,2),aL:mad?[2.7,3.4]:[2.2,1.2],aR:mad?[.9,2.4]:q?[-.4,-1.2+S(t*8)*.2]:[.95,1.95]});yuso(c,548,1400,.5,{t,look:[.2,-.6],wave:q?.3:0,up:.4,blink:blinkAt(t,1)})};
TR.vs=['cut'];TR.oops=['iris',300,1050];TR.zap=['cut'];TR.geyser=['iris',540,900];TR.dont=['fade'];TR.plan=['iris',300,950];TR.buck=['fade'];TR.crowd=['iris',540,900];TR.broom=['iris',540,960];TR.fight=['cut'];TR.hush=['fade'];TR.hug=['iris',540,1100];TR.final=['iris',540,1000];TR.why=['iris',540,760];TR.say=['fade'];TR.end=['iris',540,900];
