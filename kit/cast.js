// ---------- Whiskers the rabbit (host). Origin: ground between the feet. ----------
function whiskers(c,x,y,s,o={}){const {t=0,open=0,blink=0,look=[0,0],smile=1,tilt=0,aL=[2.3,1.6],aR=[.85,1.55],brow=0,ears=0,scared=0,hold=null,flip=1,scarf=0,hop=0}=o;
  const br=S(t*2.3)*.008,sh=scared?S(t*42)*3*scared:0;at(c,x+sh,y-hop,[s*flip,s*(1+br)],0,()=>{
    ell(c,0,2+hop/s,112,15,'#1a103855');[-1,1].forEach(k=>{ell(c,k*54,-12,52,25,'#f4eefa');ell(c,k*66,-10,26,12,'#ffd3dc')});
    const W1='#ffffff',W2='#d9cdec';
    const wa=(x0,a1,a2)=>{const ex=x0+C(a1)*66,ey=-160+S(a1)*66,hx=ex+C(a2)*62,hy=ey+S(a2)*62;line(c,[[x0,-160],[ex,ey],[hx,hy]],43,W2);line(c,[[x0,-162],[ex,ey-2],[hx,hy-2]],37,W1);circ(c,hx,hy,25,W1);return[hx,hy]};
    const upL=S(aL[1])<-.2,upR=S(aR[1])<-.2;let hR;if(!upL)wa(-66,aL[0],aL[1]);
    ell(c,0,-108,102,112,rg(c,-30,-150,20,0,-105,125,[0,W1],[.7,'#f7f2fc'],[1,W2]));ell(c,0,-84,62,70,'#fff');
    if(!upR)hR=wa(66,aR[0],aR[1]);
    if(scarf){line(c,[[-60,-196],[0,-172,60,-196]],36,'#e8504f');line(c,[[44,-184],[58,-140,48,-100]],28,'#c23c46')}
    else{c.beginPath();c.moveTo(0,-190);c.lineTo(-42,-214);c.lineTo(-42,-166);c.closePath();c.moveTo(0,-190);c.lineTo(42,-214);c.lineTo(42,-166);c.closePath();c.fillStyle='#f0a13a';c.fill();circ(c,0,-190,12,'#c97a20')}
    at(c,0,-195,1,tilt,()=>{c.translate(0,195);
      [-1,1].forEach(k=>{const w=S(t*1.9+k)*.04+ears*k*.35+k*.16;at(c,k*46,-360,1,w,()=>{c.beginPath();c.moveTo(-34,20);c.bezierCurveTo(-52,-90,-36,-196,0,-206);c.bezierCurveTo(36,-196,52,-90,34,20);c.closePath();c.fillStyle=lg(c,-40,0,40,0,[0,W1],[1,W2]);c.fill();c.beginPath();c.moveTo(-17,8);c.bezierCurveTo(-28,-80,-18,-160,0,-170);c.bezierCurveTo(18,-160,28,-80,17,8);c.closePath();c.fillStyle='#ffb3c2';c.fill()})});
      ell(c,0,-288,122,106,rg(c,-34,-330,20,0,-285,140,[0,W1],[.72,'#f8f3fd'],[1,W2]));
      [-1,1].forEach(k=>ell(c,k*84,-248,25,17,rg(c,k*84,-248,0,k*84,-248,26,[0,'#ff8fa5cc'],[1,'#ff8fa500'])));
      const lx=look[0]*10,ly=look[1]*10;
      [-1,1].forEach(k=>{const ex=k*48;circ(c,ex,-294,41,'#eaf6ff');if(blink>.7)line(c,[[ex-18,-292],[ex,-280,ex+18,-292]],8,'#2a1a3a');else{ell(c,ex+lx,-294+ly,15-scared*4,(18-scared*4)*(1-blink),'#2a1a3a');circ(c,ex+lx-5,-301+ly,5.5,'#fff')}
        c.beginPath();c.arc(ex,-294,41,0,TAU);c.lineWidth=10;c.strokeStyle='#2a1a3a';c.stroke();c.beginPath();c.arc(ex,-294,31,PI*1.1,PI*1.45);c.lineWidth=5;c.strokeStyle='#ffffffcc';c.stroke();
        line(c,[[ex-26,-348-brow*14-(k<0?scared*-4:scared*10)],[ex,-358-brow*17,ex+26,-348-brow*14-(k>0?scared*-4:scared*10)]],8,'#b9a8cf')});
      line(c,[[-9,-298],[0,-304,9,-298]],9,'#2a1a3a');
      [-1,1].forEach(k=>[-8,8].forEach((d,i)=>line(c,[[k*46,-240+d],[k*88,-244+d*1.6,k*136,-246+d*3.2+S(t*3+i)*3]],4,'#b9a8cf')));
      c.beginPath();c.moveTo(-15,-256);c.quadraticCurveTo(0,-264,15,-256);c.quadraticCurveTo(8,-240,0,-238);c.quadraticCurveTo(-8,-240,-15,-256);c.fillStyle='#ff8fa5';c.fill();
      if(open<.1){line(c,[[-24,-228],[-10,-216,0,-230]],6,'#7a4a68');line(c,[[0,-230],[10,-216,24,-228]],6,'#7a4a68')}
      else{const h=14+34*open;c.beginPath();c.moveTo(-26,-230);c.quadraticCurveTo(0,-224,26,-230);c.bezierCurveTo(24,-230+h*1.15,-24,-230+h*1.15,-26,-230);c.closePath();c.fillStyle='#7a2f4b';c.fill();c.save();c.clip();ell(c,0,-228+h,16,h*.36,'#ff8a80');c.restore()}
      rr(c,-11,-230,10,14,3,'#fff');rr(c,1,-230,10,14,3,'#fff');
    });
    if(upL)wa(-66,aL[0],aL[1]);if(upR)hR=wa(66,aR[0],aR[1]);
    if(hold)at(c,hR[0],hR[1],1,0,()=>hold(c,t));
  })}
const lantern=(c,t)=>{glow(c,0,60,230,'#ffb84d',.75+.1*S(t*7));line(c,[[-18,16],[0,-14,18,16]],6,'#5b3a2a');rr(c,-26,14,52,12,5,'#7a4a34');rr(c,-22,26,44,58,8,'#ffdf8e');ell(c,0,58,9,17,'#ff8a3c');ell(c,0,63,5,9,'#fff3c4');rr(c,-28,82,56,13,5,'#7a4a34')};
const magnifier=(c,t)=>{line(c,[[0,0],[34,-40]],17,'#8a4b2c');circ(c,72,-84,56,'#cfeeffaa');c.beginPath();c.arc(72,-84,56,0,TAU);c.lineWidth=14;c.strokeStyle='#ffcb5b';c.stroke();c.beginPath();c.arc(72,-84,40,PI*1.05,PI*1.5);c.lineWidth=7;c.strokeStyle='#ffffffcc';c.stroke()};
const umbrella=(c,t)=>{line(c,[[0,20],[0,-190]],11,'#6b4a3a');c.beginPath();c.moveTo(-190,-180);c.quadraticCurveTo(-150,-350,0,-356);c.quadraticCurveTo(150,-350,190,-180);for(let i=0;i<4;i++)c.quadraticCurveTo(190-47-i*95,-218,95-i*95,-180);c.closePath();c.fillStyle='#ff7355';c.fill();c.save();c.clip();[-1,1].forEach(k=>{c.beginPath();c.moveTo(0,-360);c.quadraticCurveTo(k*60,-290,k*95,-176);c.lineTo(k*190,-176);c.quadraticCurveTo(k*150,-340,0,-360);c.fillStyle=k<0?'#ffcb5b':'#d84a5d';c.fill()});c.restore();circ(c,0,-360,9,'#6b4a3a')};

// ---------- bones and people (friendly, never gory) ----------
function skull(c,x,y,s,rot=0,o={}){at(c,x,y,s,rot,()=>{const b='#f6eedb',d='#cdbf9f';
  c.beginPath();c.moveTo(-62,18);c.bezierCurveTo(-96,-40,-70,-104,0,-106);c.bezierCurveTo(70,-104,96,-40,62,18);c.quadraticCurveTo(56,40,40,42);c.lineTo(38,74);c.quadraticCurveTo(0,88,-38,74);c.lineTo(-40,42);c.quadraticCurveTo(-56,40,-62,18);c.closePath();c.fillStyle=rg(c,-24,-60,10,0,-20,110,[0,'#fffaf0'],[.6,b],[1,d]);c.fill();
  [-1,1].forEach(k=>{ell(c,k*29,-10,20,23,'#3b2a4d');if(o.eyes){circ(c,k*29+(o.look||0)*7,-10,8,'#ffcb5b')}});c.beginPath();c.moveTo(0,12);c.lineTo(-9,30);c.lineTo(9,30);c.closePath();c.fillStyle='#3b2a4d';c.fill();[-20,0,20].forEach(q=>line(c,[[q,52],[q,72]],4,d));
  if(o.dent){ell(c,14,-78,22,13,'#a8977a',.25);ell(c,16,-75,15,8,'#7c6b58',.25);line(c,[[34,-70],[46,-56],[42,-44]],4,'#a8977a');line(c,[[-6,-74],[-18,-62]],4,'#a8977a')}})}
function bone(c,x,y,s,rot=0){at(c,x,y,s,rot,()=>{line(c,[[-46,0],[46,0]],19,'#efe5cf');[-1,1].forEach(k=>[-1,1].forEach(j=>circ(c,k*50,j*11,14,'#efe5cf')));line(c,[[-40,-5],[40,-5]],5,'#fffaf0')})}
function rangerBack(c,x,y,s,t,walk=1){const w=S(t*5)*walk;at(c,x,y-Math.abs(S(t*5))*7*walk,s,0,()=>{[-1,1].forEach(k=>line(c,[[k*22,-120],[k*24+w*k*9,-60],[k*26+w*k*18,-6]],34,k<0?'#4d4a3a':'#5a5644'));[-1,1].forEach(k=>rr(c,k*26-19+w*k*18,-16,38,20,8,'#2e2320'));
  c.beginPath();c.moveTo(-62,-300);c.quadraticCurveTo(0,-326,62,-300);c.lineTo(76,-104);c.quadraticCurveTo(0,-88,-76,-104);c.closePath();c.fillStyle=lg(c,-70,0,70,0,[0,'#a08a56'],[1,'#776440']);c.fill();line(c,[[-60,-280],[-94,-210],[-84,-150]],36,'#94804f');line(c,[[60,-280],[104,-236],[96,-190]],36,'#6d5c3b');line(c,[[100,-330],[92,4]],11,'#6b4a3a');circ(c,97,-192,17,'#9a5733');
  rr(c,-52,-286,104,128,22,'#6f4a34');rr(c,-52,-286,104,40,18,'#84593f');rr(c,-58,-318,116,34,16,'#8e9a5e');line(c,[[0,-318],[0,-342]],32,'#9a5733');circ(c,0,-372,46,'#1f1029');c.beginPath();c.arc(0,-380,52,PI,0);c.closePath();c.fillStyle='#8a7647';c.fill();rr(c,-62,-388,124,16,8,'#6d5c3b')})}

// ---------- Himalaya ----------
function peak(c,x,y,w,h,A,B,sn,j=0){const p=[[x-w/2,y],[x-w*.27,y-h*.46],[x-w*.18,y-h*.5],[x-w*.04,y-h],[x+w*.08,y-h*.8],[x+w*.2,y-h*.52],[x+w*.3,y-h*.42],[x+w/2,y]];c.beginPath();p.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));c.closePath();c.fillStyle=A;c.fill();
  c.beginPath();c.moveTo(...p[3]);c.lineTo(...p[4]);c.lineTo(...p[5]);c.lineTo(...p[6]);c.lineTo(...p[7]);c.lineTo(x+w*.06,y);c.lineTo(x+w*.02,y-h*.45);c.closePath();c.fillStyle=B;c.fill();
  c.beginPath();c.moveTo(...p[3]);c.lineTo(x-w*.13,y-h*.68);c.lineTo(x-w*.085,y-h*.6);c.lineTo(x-w*.04,y-h*.7);c.lineTo(x+w*.01,y-h*.56);c.lineTo(x+w*.055,y-h*.68);c.lineTo(x+w*.11,y-h*.6);c.lineTo(x+w*.135,y-h*.68);c.lineTo(...p[4]);c.closePath();c.fillStyle=sn;c.fill()}
const HM={night:{sky:['#0a1138','#1d2a6b','#4f5fa8'],pk:[['#3b4b8f','#2c3876','#c9d6ff'],['#2f3c7c','#232c63','#dfe8ff']],sn:['#cfdcff','#7d8fd0','#3d4a92'],w:['#123a7a','#0b2354'],st:1},
 day:{sky:['#3f9fe0','#9bd8f4','#fdeed2'],pk:[['#8fa9d6','#6f8bc0','#ffffff'],['#7391c4','#5876ae','#ffffff']],sn:['#ffffff','#d3e5f7','#8fb1dc'],w:['#2f9fc4','#1c6e9c'],st:0},
 storm:{sky:['#1b1a3f','#4a3568','#9a5a72'],pk:[['#4b4377','#383160','#cbbfe6'],['#3c3465','#2c254f','#d9cff0']],sn:['#d6cdec','#8f82b8','#463d78'],w:['#2c3a78','#1b2352'],st:0},
 old:{sky:['#8a5a3a','#d59a58','#f8d9a0'],pk:[['#a3683f','#83502f','#fff0cf'],['#8a5434','#6d3f27','#fff0cf']],sn:['#ffeec8','#e2b678','#9a6238'],w:['#4f7f86','#2f5a66'],st:0}};
const BN=[[-300,-26,.42,-.3,1],[-236,46,.5,.5,0],[-150,-52,.36,.2,1],[-96,24,.46,-1.0,0],[-30,58,.5,-.12,1],[40,-40,.4,.9,0],[92,20,.44,.3,1],[176,56,.5,-.5,0],[214,-34,.36,-.2,1],[300,12,.46,.15,1],[-350,30,.4,1.2,0],[350,-10,.4,-.9,0]];
function himal(c,t,mode='night',o={}){const m=HM[mode],{ice=1,bones=0,lake=1,ly=1090,flash=0,ls=1}=o;c.fillStyle=lg(c,0,0,0,1000,[0,m.sky[0]],[.55,m.sky[1]],[1,m.sky[2]]);c.fillRect(-200,-200,W+400,H+400);
  if(m.st)STARS.forEach(([x,y,r,p])=>{c.globalAlpha=(1-y/1000)*(.45+.55*S(t*1.6+p));if(c.globalAlpha>0)circ(c,x,y*.75,r,'#fff3dc')});c.globalAlpha=1;
  peak(c,150,960,760,520,...m.pk[0]);peak(c,930,960,820,600,...m.pk[0]);peak(c,520,980,760,700,...m.pk[1]);peak(c,-40,1000,560,330,...m.pk[1]);peak(c,1120,1000,520,360,...m.pk[1]);
  if(flash>0){c.globalAlpha=flash;c.fillStyle='#ffe9ff';c.fillRect(-200,-200,W+400,1300);c.globalAlpha=1}
  c.beginPath();c.moveTo(-200,1000);c.bezierCurveTo(140,900,330,1000,540,985);c.bezierCurveTo(780,965,900,905,1280,985);c.lineTo(1280,2200);c.lineTo(-200,2200);c.closePath();c.fillStyle=lg(c,0,920,0,1920,[0,m.sn[0]],[.42,m.sn[1]],[1,m.sn[2]]);c.fill();
  [[90,1010,90],[985,1020,110],[860,1290,60],[170,1300,70]].forEach(([x,y,r],i)=>{ell(c,x,y,r,r*.42,m.pk[1][1]);ell(c,x-6,y-r*.16,r*.8,r*.24,m.sn[0])});
  if(lake)at(c,540,ly,ls,0,()=>{ell(c,0,8,408,122,m.sn[2]+'88');ell(c,0,0,392,112,lg(c,0,-110,0,110,[0,m.w[0]],[1,m.w[1]]));c.save();c.beginPath();c.ellipse(0,0,392,112,0,0,TAU);c.clip();
    for(let i=0;i<9;i++){c.globalAlpha=.28;const y=-90+i*22;rr(c,-240+S(t*.8+i)*30+(i%3)*110,y,150+(i%2)*90,4,2,'#d8f2ff')}c.globalAlpha=1;
    if(ice>0){c.globalAlpha=cl(ice)*.96;ell(c,0,0,392,112,lg(c,-300,-90,300,90,[0,'#f2fbff'],[1,'#b7d8f3']));[[[-390,-10],[-180,-34],[-60,10],[120,-20],[390,24]],[[-180,-34],[-120,-110]],[[-60,10],[-90,112]],[[120,-20],[190,-112]],[[120,-20],[230,112]]].forEach(l=>line(c,l,5+9*(1-ice),m.w[0]+'cc'));c.globalAlpha=1}
    c.restore();
    if(bones>0)BN.forEach(([x,y,s,r,k],i)=>{const q=back(cl(bones*1.6-i*.05));if(q<=0)return;const yy=y+S(t*1.3+i)*3;ell(c,x,yy+30*s,60*s*q,10*s*q,'#0b235455');k?skull(c,x,yy-20*s,s*q,r):bone(c,x,yy,s*q*1.1,r)})});
}
function snow(c,t,n=60,v=90,a=.9){for(let i=0;i<n;i++){const y=(rnd(i)*2100+t*v*(.6+rnd(i+9)))%2100-90,x=rnd(i+50)*1180-50+S(t*.9+i)*28;c.globalAlpha=a*(.4+.6*rnd(i+5));circ(c,x,y,2.5+rnd(i+80)*5.5,'#fff')}c.globalAlpha=1}
function hail(c,t,n=26,v=1500,s=1){for(let i=0;i<n;i++){const k=(t*(.75+rnd(i)*.5)*v/1900+rnd(i+33))%1,x=rnd(i+12)*1240-60-k*110,y=-120+k*1560,r=(16+rnd(i+3)*20)*s;c.globalAlpha=.4;line(c,[[x+12,y-r*5],[x,y]],r*1.1,'#cfe6ff');c.globalAlpha=1;circ(c,x,y,r,rg(c,x-r*.3,y-r*.4,r*.1,x,y,r,[0,'#ffffff'],[.6,'#d5eafd'],[1,'#8db6de']))}}
function iceball(c,x,y,r){circ(c,x,y,r,rg(c,x-r*.35,y-r*.4,r*.1,x,y,r,[0,'#ffffff'],[.55,'#d5eafd'],[1,'#7fabd9']));c.save();circ(c,x,y,r);c.clip();line(c,[[x-r*.6,y+r*.1],[x-r*.1,y+r*.35,x+r*.5,y+r*.05]],r*.07,'#ffffffaa');line(c,[[x-r*.2,y-r*.5],[x+r*.1,y-r*.1]],r*.06,'#ffffffaa');c.restore()}
function cricket(c,x,y,r,rot=0){circ(c,x,y,r,rg(c,x-r*.35,y-r*.4,r*.1,x,y,r,[0,'#f0645a'],[.6,'#c62f36'],[1,'#7d1a27']));at(c,x,y,r,rot,()=>{[-.09,.09].forEach(q=>line(c,[[q*1.2-.02,-.98],[q-.16,0,q*1.2-.02,.98]],.03,'#ffe9d0'));for(let i=-6;i<7;i++)line(c,[[-.2,i*.13],[.04,i*.13]],.028,'#ffe9d0')})}

// ---------- story props ----------
function badge(c,s,x,y,k,o={}){if(k<=0)return;at(c,x,y,back(cl(k)),o.rot||0,()=>{const sz=o.sz||64;c.font=`800 ${sz}px "Baloo 2"`;const w=c.measureText(s).width+sz*.95,h=sz*1.4;rr(c,-w/2+5,-h/2+8,w,h,o.r??h/2,'#1a103877');rr(c,-w/2,-h/2,w,h,o.r??h/2,o.col||'#ffcb5b');txt(c,s,0,sz*.07,sz,{f:o.f||'#22113d'})})}
function stamp(c,s,x,y,k,col='#e8504f',rot=-.12,sz=110){if(k<=0)return;const z=lerp(2.2,1,eo(cl(k)));c.save();c.globalAlpha=cl(k*2);at(c,x,y,z,rot,()=>{c.font=`800 ${sz}px "Baloo 2"`;const w=c.measureText(s).width+sz*.7;rr(c,-w/2,-sz*.68,w,sz*1.36,16,'#fff8e8');c.lineWidth=sz*.09;c.strokeStyle=col;c.beginPath();c.roundRect(-w/2+8,-sz*.68+8,w-16,sz*1.36-16,11);c.stroke();txt(c,s,0,sz*.07,sz,{f:col})});c.restore()}
function cross(c,x,y,s,k,col='#e8504f'){if(k<=0)return;const a=cl(k*2),b=cl(k*2-1);line(c,[[x-s,y-s],[x-s+2*s*a,y-s+2*s*a]],s*.3,col);if(b>0)line(c,[[x+s,y-s],[x+s-2*s*b,y-s+2*s*b]],s*.3,col)}
function card(c,x,y,w,h,rot,k,fn,col='#fff8e8'){if(k<=0)return;at(c,x,y,back(cl(k)),rot,()=>{rr(c,-w/2+7,-h/2+10,w,h,14,'#1a103866');rr(c,-w/2,-h/2,w,h,14,col);fn();circ(c,0,-h/2+4,13,'#e8504f');circ(c,-4,-h/2,4.5,'#ffb0a8')})}
function board(c,t){c.fillStyle=lg(c,0,0,0,H,[0,'#2a1c46'],[1,'#17102f']);c.fillRect(-100,-100,W+200,H+200);rr(c,50,190,980,1140,30,'#7a4a34');rr(c,78,218,924,1084,18,lg(c,0,218,0,1300,[0,'#d79a5e'],[1,'#b5763f']));for(let i=0;i<150;i++){c.globalAlpha=.2;circ(c,90+rnd(i)*900,230+rnd(i+300)*1060,3+rnd(i+7)*5,i%2?'#8f5a30':'#f0c48a')}c.globalAlpha=1;glow(c,540,520,700,'#ffcf8a',.28)}
function helix(c,x,y,h,w,t,A='#ff9166',B='#5fd0c0',n=16){const ga=c.globalAlpha,P=[];for(let i=0;i<=n;i++){const a=i*.62+t*1.6;P.push([x+C(a)*w,y-h/2+i*h/n,x-C(a)*w,S(a)])}P.forEach(p=>{c.globalAlpha=ga*(.55+.35*Math.abs(p[3]));line(c,[[p[0],p[1]],[(p[0]+p[2])/2,p[1]]],9,A);line(c,[[(p[0]+p[2])/2,p[1]],[p[2],p[1]]],9,B)});c.globalAlpha=ga;
  const cv=k=>P.map(p=>[p[k],p[1]]);[[0,A],[2,B]].forEach(([k,col])=>{const q=cv(k);c.beginPath();q.forEach((p,i)=>{if(!i)c.moveTo(...p);else{const m=[(q[i-1][0]+p[0])/2,(q[i-1][1]+p[1])/2];c.quadraticCurveTo(...q[i-1],...m)}});c.lineTo(...q[q.length-1]);c.lineWidth=17;c.lineCap='round';c.strokeStyle=col;c.stroke();q.forEach((p,i)=>{if(i%2==0)circ(c,p[0],p[1],13+4*(k?-P[i][3]:P[i][3]),col)})})}
function endcard(c,t,k){c.fillStyle='#0b0a2a';c.globalAlpha=.55*k;c.fillRect(-100,-100,W+200,H+200);c.globalAlpha=1}
