// ---------- helpers ----------
const W=1080,H=1920,PI=Math.PI,TAU=PI*2;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lerp=(a,b,k)=>a+(b-a)*k;
const seg=(t,a,b)=>cl((t-a)/(b-a)), eio=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2, eo=k=>1-Math.pow(1-k,3), ei=k=>k*k*k;
const back=k=>{const s=1.9;return 1+(s+1)*Math.pow(k-1,3)+s*Math.pow(k-1,2)};
const rnd=n=>{const x=Math.sin(n*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const S=Math.sin,C=Math.cos;
function lg(c,x0,y0,x1,y1,...st){const g=c.createLinearGradient(x0,y0,x1,y1);st.forEach(([o,k])=>g.addColorStop(o,k));return g}
function rg(c,x,y,r0,x1,y1,r1,...st){const g=c.createRadialGradient(x,y,r0,x1,y1,r1);st.forEach(([o,k])=>g.addColorStop(o,k));return g}
function circ(c,x,y,r,f){c.beginPath();c.arc(x,y,Math.max(0,r),0,TAU);if(f){c.fillStyle=f;c.fill()}}
function ell(c,x,y,a,b,f,rot=0){c.beginPath();c.ellipse(x,y,Math.max(0,a),Math.max(0,b),rot,0,TAU);if(f){c.fillStyle=f;c.fill()}}
function rr(c,x,y,w,h,r,f){c.beginPath();c.roundRect(x,y,w,h,r);if(f){c.fillStyle=f;c.fill()}}
function line(c,pts,w,s){c.beginPath();c.moveTo(...pts[0]);pts.slice(1).forEach(p=>p.length==2?c.lineTo(...p):p.length==4?c.quadraticCurveTo(...p):c.bezierCurveTo(...p));c.lineWidth=w;c.strokeStyle=s;c.lineCap='round';c.lineJoin='round';c.stroke()}
function glow(c,x,y,r,col,a=1){c.save();c.globalCompositeOperation='screen';c.globalAlpha*=a;c.fillStyle=rg(c,x,y,0,x,y,r,[0,col],[.35,col+'77'],[1,col+'00']);c.fillRect(x-r,y-r,2*r,2*r);c.restore()}
function at(c,x,y,s,rot,fn){c.save();c.translate(x,y);c.rotate(rot||0);c.scale(...(Array.isArray(s)?s:[s,s]));fn();c.restore()}
const blinkAt=(t,o=0)=>{const p=(t+o)%3.7;const q=(t+o)%8.3;const f=x=>x<.16?1-Math.abs(x-.08)/.08:0;return Math.max(f(p),f(q-2.1>0?q-2.1:9))};

// ---------- sky ----------
const STARS=[...Array(150)].map((_,i)=>[rnd(i)*W,Math.pow(rnd(i+500),1.3)*1150,1+rnd(i+900)*2.6,rnd(i+77)*6]);
function sky(c,t,o={}){
  c.fillStyle=lg(c,0,0,0,1250,[0,'#0c1244'],[.34,'#27266f'],[.62,'#62418c'],[.84,'#c0668c'],[1,'#ffb184']);c.fillRect(-200,-200,W+400,H+400);
  STARS.forEach(([x,y,r,p],i)=>{c.globalAlpha=(1-y/1250)*(.45+.55*S(t*1.6+p));if(c.globalAlpha>0){if(i%13==0){at(c,x,y,r*1.6,p,()=>{c.beginPath();for(let k=0;k<8;k++){const q=k%2?.9:3.4;c.lineTo(C(k*PI/4)*q,S(k*PI/4)*q)}c.fillStyle='#fff3cf';c.fill()})}else circ(c,x,y,r,'#fff3dc')}});c.globalAlpha=1;
  if(o.clouds!==0)[[150,300,1.1,9],[820,610,1.4,-7],[330,880,1.6,6]].forEach(([x,y,s,v],i)=>cloud(c,x+((t*v)%200),y,s,'#8a5fae',.22+.05*i));
}
function cloud(c,x,y,s,col,a){c.save();c.globalAlpha*=a;at(c,x,y,s,0,()=>{c.fillStyle=col;c.beginPath();c.roundRect(-190,-22,380,44,22);c.arc(-80,-24,52,0,TAU);c.closePath();c.moveTo(70,-34);c.arc(10,-44,70,0,TAU);c.closePath();c.moveTo(150,-18);c.arc(95,-22,48,0,TAU);c.fill()});c.restore()}

// ---------- moon ----------
function moon(c,x,y,r,o={}){
  const {open=0,lid=0,happy=0,look=[0,0],smile=1,blush=1,brow=0,wink=0,cap=0,t=0,g=1,tear=0,cheek=0,rot=0}=o;
  glow(c,x,y,r*2.5,'#e8749a',.55*g);glow(c,x,y,r*1.5,'#ffcf8a',.5*g);
  at(c,x,y,r,rot,()=>{
    circ(c,0,0,1,rg(c,-.35,-.4,.1,0,0,1.02,[0,'#fffbe6'],[.55,'#ffeebb'],[.86,'#fbd596'],[1,'#eab37c']));
    c.save();circ(c,0,0,1);c.clip();
    [[-.62,-.42,.2],[.5,-.66,.15],[.74,.1,.12],[-.8,.18,.1],[.3,.76,.17],[-.38,.74,.11],[-.1,-.78,.08],[.62,.5,.07]].forEach(([a,b,q])=>{circ(c,a,b,q,'#efc98a');circ(c,a+q*.13,b+q*.16,q*.86,'#f8dda5')});
    c.fillStyle=rg(c,-.3,-.35,.7,-.1,-.1,1.4,[0,'#c7689000'],[1,'#b2558f77']);c.fillRect(-1,-1,2,2);c.restore();
    if(blush)[-1,1].forEach(s=>ell(c,s*.53,.2+cheek,.16,.1,rg(c,s*.53,.2+cheek,0,s*.53,.2+cheek,.16,[0,'#ff8f86cc'],[1,'#ff8f8600'])));
    const lx=look[0]*.05,ly=look[1]*.05;
    [-1,1].forEach(s=>{const ex=s*.31,w=(wink&&s>0)?1:0,h=Math.max(happy,w);
      if(h>.5)line(c,[[ex-.11,.03],[ex,-.12,ex+.11,.03]],.042,'#4a2a4e');
      else{const k=1-lid; if(k<.15)line(c,[[ex-.1,-.01],[ex,.075,ex+.1,-.01]],.036,'#4a2a4e');
        else{ell(c,ex+lx,-.03+ly,.088,.125*k,'#3a2145');if(k>.5){circ(c,ex+lx-.03,-.08+ly,.034,'#fff');circ(c,ex+lx+.028,.01+ly,.016,'#ffffffbb')}}}
      if(brow)line(c,[[ex-.1,-.25-brow*.05-s*.0],[ex,-.31-brow*.07,ex+.1,-.25-brow*.05]],.026,'#c98d62');});
    if(tear){ell(c,.36,.12+tear*.16,.028,.045,'#9fe0ff')}
    mouth(c,lx*.5,.24+ly*.4,.15,open,smile,'#7a2f4b');
  });
  if(cap)at(c,x-r*.12,y-r*.9,r,-.16+S(t*1.3)*.02,()=>{
    c.beginPath();c.moveTo(-.58,.17);c.bezierCurveTo(-.4,-.5,.1,-.72,.62,-.5);c.bezierCurveTo(.98,-.36,1.02,-.02,.98,.22+S(t*1.6)*.03);c.bezierCurveTo(.86,-.12,.7,-.2,.5,-.16);c.bezierCurveTo(.56,0,.58,.06,.6,.17);c.closePath();c.fillStyle=lg(c,-.5,-.5,.7,.3,[0,'#35b7ae'],[1,'#1d6f8f']);c.fill();
    c.save();c.clip();for(let i=0;i<6;i++)line(c,[[-.62+i*.3,.3],[-.35+i*.3,-.3,.1+i*.28,-.75]],.05,'#bff1df55');c.restore();
    line(c,[[-.6,.17],[0,.02,.62,.17]],.13,'#fff4dc');circ(c,.95,.23+S(t*1.6)*.03,.1,'#fff4dc')});
}
function mouth(c,x,y,w,open,smile,col){
  if(open<.1){line(c,[[x-w,y-(smile>0?.02*w/.15:0)],[x,y+w*.72*smile,x+w,y-(smile>0?.02*w/.15:0)]],w*.24,col);return}
  const h=w*(.35+1.15*open),ww=w*(1.02-.22*open);c.beginPath();c.moveTo(x-ww,y-w*.1);c.quadraticCurveTo(x,y+w*.1*smile,x+ww,y-w*.1);c.bezierCurveTo(x+ww*.95,y+h*1.05,x-ww*.95,y+h*1.05,x-ww,y-w*.1);c.closePath();c.fillStyle=col;c.fill();
  c.save();c.clip();ell(c,x,y+h*.92,ww*.72,h*.42,'#ff8a80');c.restore();
}

// ---------- Iffy ----------
const SK='#b9713f',SK2='#9a5733',HAIR='#1f1029',HAIR2='#4a2a63',RIM='#a981d6';
function arm(c,x,y,a1,a2,l1,l2,sl='#ff7d5c',hand=1){const ex=x+C(a1)*l1,ey=y+S(a1)*l1,hx=ex+C(a2)*l2,hy=ey+S(a2)*l2;
  line(c,[[x,y],[ex,ey],[hx,hy]],32,SK);circ(c,hx+C(a2)*8,hy+S(a2)*8,21,SK);if(hand)line(c,[[hx,hy],[hx+C(a2-1.1)*24,hy+S(a2-1.1)*24]],13,SK);
  line(c,[[hx-C(a2)*12-S(a2)*15,hy-S(a2)*12+C(a2)*15],[hx-C(a2)*12+S(a2)*15,hy-S(a2)*12-C(a2)*15]],7,'#ffcb5b');
  line(c,[[x,y],[lerp(x,ex,.42),lerp(y,ey,.42)]],48,sl);return [hx+C(a2)*14,hy+S(a2)*14]}
function hairBack(c,t,lift){const N=13;for(let p=0;p<2;p++)for(let i=0;i<N;i++){const a=PI*.86+i/(N-1)*PI*1.28,wb=S(t*1.7+i*.9)*4,R=126+(i%2)*14+lift*26*Math.max(0,-S(a)),x=C(a)*R*1.06,y=-292+S(a)*R-lift*46*Math.max(0,-S(a))+wb;circ(c,x+(p?0:3),y-(p?0:4),p?56:60,p?HAIR:HAIR2)}
  ell(c,0,-300,140,132,HAIR)}
function curl(c,t,lift){const w=S(t*2.1)*5,y=-lift*60;c.save();c.translate(w*.6,y);
  const q=(W_,s)=>{c.beginPath();c.moveTo(-40,-512);c.bezierCurveTo(-36,-580,52,-578,50,-516);c.bezierCurveTo(48,-478,2,-482,3,-440+lift*40);c.lineWidth=W_;c.strokeStyle=s;c.lineCap='round';c.stroke()};
  q(37,HAIR2);q(30,HAIR);c.beginPath();c.moveTo(-34,-528);c.bezierCurveTo(-24,-562,24,-564,38,-536);c.lineWidth=6;c.strokeStyle=RIM+'aa';c.stroke();c.restore();circ(c,4,-428-lift*20,17,'#ff6f5e');circ(c,-1,-434-lift*20,5.5,'#ffd0c0')}
function iffy(c,x,y,s,o={}){
  const {t=0,open=0,blink=0,look=[0,0],smile=1,tilt=0,aL=[2.2,1.2],aR=[.95,1.95],lift=0,happy=0,brow=0,stand=0,legs=1,squash=0,hold=0,sad=0}=o;
  const br=S(t*2.2)*.008;at(c,x,y,[s*(1+squash*.08),s*(1-squash*.1+br)],0,()=>{
    if(legs)[-1,1].forEach(k=>{if(stand){line(c,[[k*30,0],[k*31,118]],34,SK);line(c,[[k*18,92],[k*44,92]],8,'#ffcb5b');rr(c,k*31-(k>0?22:40),112,62,24,12,'#e8504f')}
      else{const w=S(t*2.4+(k>0?1.5:0))*.16,kx=k*42,ky=36;at(c,kx,ky,1,w,()=>{line(c,[[-k*6,-26],[0,6],[0,108]],34,SK);line(c,[[-14,84],[14,84]],8,'#ffcb5b');rr(c,k>0?-20:-36,104,56,24,12,'#e8504f')})}});
    at(c,0,0,1,tilt*.25,()=>{
      hb(c,()=>{at(c,0,-175,1,tilt,()=>{c.translate(0,175);hairBack(c,t,lift)})});
      const upL=S(aL[1])<-.2,upR=S(aR[1])<-.2;if(!upL)arm(c,-54,-146,aL[0],aL[1],72,66);
      c.beginPath();c.moveTo(-54,-168);c.quadraticCurveTo(0,-186,54,-168);c.bezierCurveTo(74,-100,88,-40,104,16);c.quadraticCurveTo(0,52,-104,16);c.bezierCurveTo(-88,-40,-74,-100,-54,-168);c.closePath();c.fillStyle=lg(c,-90,-160,90,40,[0,'#ff9166'],[.55,'#ff7355'],[1,'#d84a5d']);c.fill();
      c.save();c.clip();for(let r=0;r<6;r++)for(let q=-4;q<5;q++){const px=q*31+(r%2)*15,py=-140+r*31;at(c,px,py,1,0,()=>{for(let k=0;k<4;k++)circ(c,C(k*PI/2)*4.4,S(k*PI/2)*4.4,3,'#ffd9a8bb')})}
      line(c,[[-120,8],[0,44,120,8]],20,'#ffc34d');line(c,[[-120,-10],[0,26,120,-10]],5,'#fff0cf');c.restore();
      line(c,[[0,-190],[0,-160]],38,SK2);if(o.scarf){line(c,[[-46,-172],[0,-150,46,-172]],34,'#2fb7a6');line(c,[[34,-160],[46,-120,38,-84]],26,'#229488')}else line(c,[[-34,-170],[0,-146,34,-170]],14,'#ffc34d');
      if(!upR)arm(c,54,-146,aR[0],aR[1],72,66);
      at(c,0,-175,1,tilt,()=>{c.translate(0,175);
        [-1,1].forEach(k=>{circ(c,k*117,-248,22,SK);circ(c,k*117,-248,12,SK2);c.beginPath();c.arc(k*121,-214,13,0,TAU);c.lineWidth=5;c.strokeStyle='#ffcb5b';c.stroke()});
        c.beginPath();c.ellipse(0,-262,118,108,0,0,TAU);c.fillStyle=rg(c,-30,-300,20,0,-255,135,[0,'#cf8650'],[.6,SK],[1,'#93512f']);c.fill();
        [-1,1].forEach(k=>ell(c,k*74,-214,27,18,rg(c,k*74,-214,0,k*74,-214,27,[0,'#ff6f5ecc'],[1,'#ff6f5e00'])));
        const lx=look[0]*11,ly=look[1]*11;
        [-1,1].forEach(k=>{const ex=k*47;if(happy>.5){line(c,[[ex-25,-242],[ex,-276,ex+25,-242]],9,'#2a1423');return}
          const K=1-blink;if(K<.2){line(c,[[ex-25,-250],[ex,-236,ex+25,-250]],9,'#2a1423');return}
          c.save();ell(c,ex,-254,29,35*K,'#fffaf0');c.clip();circ(c,ex+lx,-252+ly,21,'#3a1d1c');circ(c,ex+lx,-252+ly,12,'#140a12');circ(c,ex+lx-7,-261+ly,7.5,'#fff');circ(c,ex+lx+8,-244+ly,3.6,'#ffffffcc');c.restore();
          c.beginPath();c.ellipse(ex,-254,30,36*K,0,PI*1.06,PI*1.94);c.lineWidth=8;c.strokeStyle='#2a1423';c.stroke();line(c,[[ex+k*27,-268],[ex+k*38,-280]],6,'#2a1423')});
        [-1,1].forEach(k=>line(c,[[k*70,-306-brow*12+sad*6],[k*47,-318-brow*15-sad*2,k*26,-308-brow*12-sad*14]],9,'#2a1423'));
        line(c,[[-7,-222],[0,-215,8,-222]],6,SK2);
        mouth(c,0,-191,24,open,smile,'#6d1f33');
        // fringe
        c.save();c.beginPath();c.ellipse(0,-270,128,122,0,PI*1.04,PI*1.96);c.lineTo(150,-460);c.lineTo(-150,-460);c.closePath();c.clip();
        [[-104,-318,40],[-72,-352,44],[-30,-366,42],[18,-364,44],[62,-354,44],[102,-322,40]].forEach(([a,b,r],i)=>circ(c,a,b+S(t*1.9+i)*2,r,HAIR));c.restore();
        [[-58,-398],[8,-412],[70,-392]].forEach(([a,b],i)=>{c.beginPath();c.arc(a,b-lift*30,30,PI*1.15,PI*1.75);c.lineWidth=6;c.strokeStyle=RIM+'77';c.lineCap='round';c.stroke()});
        curl(c,t,lift);
      });
      if(upL)arm(c,-54,-146,aL[0],aL[1],88,80);if(upR){const h2=arm(c,54,-146,aR[0],aR[1],88,80);if(hold)laddu(c,h2[0]+6,h2[1]-18,34)}
    });
  });
}
const hb=(c,f)=>f();
function iffyBack(c,x,y,s,o={}){const {t=0,tilt=0,aL=[2.2,1.3],aR=[.95,1.85]}=o;const br=S(t*2.2)*.008;at(c,x,y,[s,s*(1+br)],0,()=>{
  const upR=S(aR[1])<-.2;arm(c,-54,-146,aL[0],aL[1],72,66);if(!upR)arm(c,54,-146,aR[0],aR[1],72,66);
  c.beginPath();c.moveTo(-54,-168);c.quadraticCurveTo(0,-186,54,-168);c.bezierCurveTo(74,-100,88,-40,108,20);c.quadraticCurveTo(0,40,-108,20);c.bezierCurveTo(-88,-40,-74,-100,-54,-168);c.closePath();c.fillStyle=lg(c,0,-170,0,40,[0,'#ff8a62'],[1,'#c8415a']);c.fill();
  c.save();c.clip();for(let r=0;r<6;r++)for(let q=-4;q<5;q++){const px=q*31+(r%2)*15,py=-140+r*31;for(let k=0;k<4;k++)circ(c,px+C(k*PI/2)*4.4,py+S(k*PI/2)*4.4,3,'#ffd9a8aa')}line(c,[[-120,8],[0,34,120,8]],20,'#ffc34d');c.restore();
  at(c,0,-175,1,tilt,()=>{c.translate(0,175);hairBack(c,t,0);[[0,-290,112],[-70,-240,62],[70,-240,62],[0,-216,66]].forEach(([a,b,r])=>circ(c,a,b,r,HAIR));
    for(let i=0;i<9;i++){const a=PI*1.08+i/8*PI*.84,R=146+(i%2)*14;c.beginPath();c.arc(C(a)*R*1.05,-292+S(a)*R,46,a-.55,a+.55);c.lineWidth=7;c.strokeStyle='#ffdfa8aa';c.lineCap='round';c.stroke()}
    [[-50,-300],[40,-320],[0,-250],[64,-252],[-70,-240]].forEach(([a,b],i)=>{c.beginPath();c.arc(a,b,26,PI*1.1+i,PI*1.8+i);c.lineWidth=6;c.strokeStyle='#5a357588';c.stroke()});curl(c,t,0)});if(upR)arm(c,54,-146,aR[0],aR[1],96,88)})}
function laddu(c,x,y,r,bite=0){circ(c,x,y,r,rg(c,x-r*.3,y-r*.4,r*.1,x,y,r,[0,'#ffe08a'],[.6,'#fbab3c'],[1,'#d9741f']));for(let i=0;i<14;i++){const a=rnd(i+3)*TAU,q=Math.sqrt(rnd(i+40))*r*.8;circ(c,x+C(a)*q,y+S(a)*q,r*.1,i%3?'#ffd26a':'#c9641c')}}

// ---------- Yuso ----------
function yuso(c,x,y,s,o={}){const {t=0,open=0,blink=0,look=[0,0],flip=1,wide=0,brow=0,back:bk=0,wave=0,up=0}=o;const w=S(t*1.8)*4;
  at(c,x,y,[s*flip,s],0,()=>{
    const hx=-104,hy=-118+w-up*20;
    ell(c,0,4,150,14,'#1a103855');
    c.beginPath();c.moveTo(-150,-8);c.bezierCurveTo(-158,-60,-146,-110,hx-34,hy+4);c.bezierCurveTo(hx-34,hy-46,hx+34,hy-46,hx+38,hy+4);c.bezierCurveTo(-60,-60,-30,-52,40,-50);c.bezierCurveTo(110,-46,150,-24,176,-4);c.quadraticCurveTo(176,4,160,4);c.lineTo(-136,4);c.quadraticCurveTo(-150,4,-150,-8);c.closePath();c.fillStyle=lg(c,0,-150,0,6,[0,'#c3f0cf'],[.6,'#8bd3b4'],[1,'#4f9c98']);c.fill();
    c.save();c.clip();for(let i=0;i<9;i++)ell(c,-126+i*34,2+S(t*4+i)*2,15,12,'#e3fbe2aa');c.restore();
    // shell
    glow(c,34,-104,170,'#ffb34d',.4);
    circ(c,34,-104,92,rg(c,4,-140,8,34,-104,96,[0,'#ffe19a'],[.5,'#ffae45'],[1,'#d8602f']));
    c.save();circ(c,34,-104,92);c.clip();c.beginPath();for(let a=0;a<TAU*2.05;a+=.12){const r=9+a*5.7,px=34+C(a+1.2)*r,py=-108+S(a+1.2)*r;a?c.lineTo(px,py):c.moveTo(px,py)}c.lineWidth=13;c.lineCap='round';c.strokeStyle='#fff1c8';c.stroke();c.restore();
    c.beginPath();c.arc(34,-104,86,PI*1.1,PI*1.7);c.lineWidth=6;c.strokeStyle='#fff7da99';c.stroke();
    // stalks + eyes
    const sw=wave*S(t*9)*14;[[-34,-92,0],[28,-98,1]].forEach(([dx,dy,k])=>{line(c,[[hx+dx*.4,hy-24],[hx+dx*.8,hy+dy*.6,hx+dx+sw,hy+dy-up*18]],17,'#a6e2c2')});
    [[-34,-92],[28,-98]].forEach(([dx,dy],k)=>{const ex=hx+dx+sw,ey=hy+dy-up*18,R=27+wide*7;if(bk){circ(c,ex,ey,R-2,'#c9f2d4');c.beginPath();c.arc(ex,ey,R-4,PI*1.1,PI*1.8);c.lineWidth=5;c.strokeStyle='#fff1c8aa';c.stroke();return}
      circ(c,ex,ey,R,'#fffdf4');const K=1-blink;if(K>.25){const px=ex+look[0]*9,py=ey+look[1]*9;circ(c,px,py,13-wide*2,'#2b1a3c');circ(c,px-4,py-5,4.5,'#fff')}
      c.save();circ(c,ex,ey,R+.5);c.clip();c.fillStyle='#a6e2c2';c.fillRect(ex-R,ey-R-2,R*2,R*2*(blink>.1?blink:Math.max(0,.24-wide*.24-brow*.1))+2);c.restore();
      c.beginPath();c.arc(ex,ey,R+6,0,TAU);c.lineWidth=6;c.strokeStyle='#ffcb5b';c.stroke()});
    if(!bk){line(c,[[hx-34+sw+33+wide*5,hy-92-up*18],[hx-4+sw,hy-104-up*18,hx+28+sw-34-wide*5,hy-98-up*18]],6,'#ffcb5b');
      ell(c,hx-26,hy+4,13,9,'#ff8f8688');ell(c,hx+28,hy+4,13,9,'#ff8f8688');
      mouth(c,hx,hy+16,13,open,.7,'#5b2340');
      [-1,1].forEach(k=>{c.beginPath();c.moveTo(hx,hy+5);c.bezierCurveTo(hx+k*12,hy-8,hx+k*30,hy-2,hx+k*37,hy+13+S(t*3)*1);c.bezierCurveTo(hx+k*24,hy+17,hx+k*8,hy+16,hx,hy+7);c.fillStyle='#fffaf0';c.fill()})}
  })}

// ---------- fish, plants, props ----------
function fish(c,x,y,s,rot,t,col=['#ffb04d','#f2603d']){at(c,x,y,s,rot,()=>{const w=S(t*16)*.3;at(c,46,0,1,w,()=>{c.beginPath();c.moveTo(0,0);c.quadraticCurveTo(40,-44,58,-34);c.quadraticCurveTo(44,0,58,34);c.quadraticCurveTo(40,44,0,0);c.fillStyle=col[1];c.fill()});
  c.beginPath();c.moveTo(-6,-32);c.quadraticCurveTo(14,-62,34,-44);c.lineTo(22,-20);c.fillStyle=col[1];c.fill();
  c.beginPath();c.moveTo(-66,0);c.bezierCurveTo(-46,-48,28,-46,54,0);c.bezierCurveTo(28,46,-46,48,-66,0);c.closePath();c.fillStyle=lg(c,0,-40,0,40,[0,col[0]],[1,col[1]]);c.fill();
  c.save();c.clip();[-14,8,30].forEach(q=>line(c,[[q,-40],[q+14,0,q,40]],7,'#fff1c877'));c.restore();
  circ(c,-38,-8,11,'#fff');circ(c,-40,-8,6,'#22122f');ell(c,-4,8,14,8,col[1],.5+w);line(c,[[-62,8],[-54,13]],4,'#7a2436')})}
function palm(c,x,y,h,t,col){const tx=x+h*.12+S(t*.8+x)*5;line(c,[[x,y],[x-h*.05,y-h*.5,tx,y-h]],h*.055,col);for(let i=0;i<7;i++){const a=PI*1.02+i/6*PI*.96,l=h*.42,ex=tx+C(a)*l,ey=y-h+S(a)*l*.55+l*.32;c.beginPath();c.moveTo(tx,y-h);c.quadraticCurveTo(tx+C(a)*l*.6,y-h+S(a)*l*.9-6,ex,ey+S(t*1.4+i)*4);c.quadraticCurveTo(tx+C(a)*l*.45,y-h+S(a)*l*.4+4,tx,y-h);c.fillStyle=col;c.fill()}}
function house(c,x,y,w,h,col,t,i){rr(c,x,y-h,w,h+40,4,col);rr(c,x-6,y-h-10,w+12,14,5,col);if(i%3==0){rr(c,x+w*.6,y-h-46,34,38,8,col)}
  for(let a=0;a<Math.floor(w/44);a++)for(let b=0;b<Math.floor(h/56);b++){const on=rnd(i*31+a*7+b*13)>.42;c.fillStyle=on?'#ffcf73':'#38235f';c.globalAlpha=on?.75+.2*S(t*.7+a+b+i):.7;c.beginPath();c.roundRect(x+14+a*42,y-h+16+b*54,20,28,[10,10,2,2]);c.fill();c.globalAlpha=1}}
function town(c,t,o={}){const y0=1190;
  c.fillStyle=lg(c,0,1040,0,1300,[0,'#e98e8b'],[.3,'#8d5a9a'],[1,'#3b2f77']);c.fillRect(-100,1046,W+200,400);
  const mx=o.mx??790;for(let i=0;i<26;i++){const y=1054+i*6,w=(30+i*7)*(.6+.4*S(t*2+i*1.7));c.globalAlpha=.5*(o.gl??1);rr(c,mx-w/2+S(i*2.3+t)*10,y,w,3,2,'#fff0c4')}c.globalAlpha=1;
  // lighthouse
  const lx=96;c.beginPath();c.moveTo(lx-22,1120);c.lineTo(lx-14,930);c.lineTo(lx+14,930);c.lineTo(lx+22,1120);c.closePath();c.fillStyle='#5b3d86';c.fill();rr(c,lx-20,918,40,12,4,'#4b2f74');rr(c,lx-12,892,24,28,4,'#ffdf8e');c.beginPath();c.moveTo(lx-20,894);c.lineTo(lx,872);c.lineTo(lx+20,894);c.fillStyle='#4b2f74';c.fill();
  const b=S(t*.7);c.save();c.globalCompositeOperation='screen';c.globalAlpha=.22;c.beginPath();c.moveTo(lx,904);c.lineTo(lx+900*b,820);c.lineTo(lx+900*b,960);c.closePath();c.fillStyle=lg(c,lx,0,lx+900*b,0,[0,'#ffe9a8'],[1,'#ffe9a800']);c.fill();c.restore();glow(c,lx,904,70,'#ffe08a',.8);
  [[-40,120,110],[130,96,150],[222,130,90],[880,120,120],[984,150,170]].forEach(([x,w,h],i)=>house(c,x,y0-20,w,h,['#4d3480','#573a88','#432c74','#573a88','#432c74'][i],t,i));
  palm(c,352,1180,190,t,'#38255f');palm(c,868,1185,240,t+2,'#33215a');}
function wall(c,t,y=1180){
  c.fillStyle=lg(c,0,y,0,H,[0,'#8a5c9c'],[.25,'#6a4589'],[1,'#33245f']);c.fillRect(-200,y+30,W+400,H-y+300);
  rr(c,-200,y,W+400,42,8,lg(c,0,y,0,y+42,[0,'#ffd9b8'],[.3,'#d59bb0'],[1,'#8a5c9c']));c.fillStyle='#2a1c5055';c.fillRect(-200,y+42,W+400,12);
  c.save();c.globalAlpha=.38;c.translate(540,1750);const F='#ffe7c8';for(const [n,r0,r1,w] of [[8,30,92,30],[16,104,168,24]])for(let i=0;i<n;i++){c.save();c.rotate(i/n*TAU);c.beginPath();c.moveTo(0,-r0);c.bezierCurveTo(w,-r0-20,w,-r1+22,0,-r1);c.bezierCurveTo(-w,-r1+22,-w,-r0-20,0,-r0);c.lineWidth=5;c.strokeStyle=F;c.stroke();circ(c,0,-(r0+r1)/2,5,F);circ(c,0,-r1-18,6,F);c.restore()}
  circ(c,0,0,14,F);[-1,1].forEach(k=>{for(let i=0;i<4;i++){const x=k*(236+i*66);c.save();c.translate(x,0);c.rotate(PI/4);const q=20-i*3;c.lineWidth=5;c.strokeStyle=F;c.strokeRect(-q,-q,2*q,2*q);c.restore();circ(c,x,0,5,F)}});c.restore();}
function pot(c,x,y,s,t,k=0){at(c,x,y,s,0,()=>{for(let i=0;i<9;i++){const a=PI*1.1+i/8*PI*.8,l=74+(i%3)*18,ex=C(a)*l+S(t*1.5+i+k)*4,ey=-62+S(a)*l;line(c,[[0,-60],[C(a)*l*.3,-62+S(a)*l*.8,ex,ey]],7,'#3f8d74');if(i%2==0){for(let q=0;q<7;q++)circ(c,ex+C(q*TAU/7)*11,ey+S(q*TAU/7)*11,9,'#ff9a3d');circ(c,ex,ey,9,'#ffd45e')}else ell(c,ex,ey,16,9,'#58ad84',a)}
  c.beginPath();c.moveTo(-52,-62);c.lineTo(52,-62);c.lineTo(38,4);c.lineTo(-38,4);c.closePath();c.fillStyle=lg(c,-50,0,50,0,[0,'#e2825a'],[1,'#a5484e']);c.fill();rr(c,-58,-76,116,22,8,'#ef9a6c')})}
function water(c,t,y,o={}){const L=[['#4a6fc4',.9,20,0,.0062,1.1],['#3b56ad',.82,17,34,.0085,-1.5],['#2b3f93',.86,14,84,.0071,1.9]];(o.layers||[0,1,2]).forEach(i=>{const [col,a,amp,dy,f,v]=L[i];c.save();c.globalAlpha=a*(o.a??1);c.beginPath();c.moveTo(-60,H+60);for(let x=-60;x<=W+60;x+=20)c.lineTo(x,y+dy+S(x*f+t*v)*amp+S(x*f*2.3-t*v*1.4)*amp*.35);c.lineTo(W+60,H+60);c.closePath();c.fillStyle=lg(c,0,y,0,y+700,[0,col],[1,'#1a2268']);c.fill();c.globalAlpha=.75*(o.a??1);c.beginPath();for(let x=-60;x<=W+60;x+=20){const Y=y+dy+S(x*f+t*v)*amp+S(x*f*2.3-t*v*1.4)*amp*.35;x>-60?c.lineTo(x,Y):c.moveTo(x,Y)}c.lineWidth=i==0?9:5;c.strokeStyle=i==0?'#fff3d8':'#a9d4ff';c.stroke();c.restore()})}
function drops(c,x,y,k,n=9,s=1){if(k<=0||k>=1)return;for(let i=0;i<n;i++){const a=PI*1.1+i/(n-1)*PI*.8,v=(130+rnd(i+x)*150)*s,px=x+C(a)*v*k,py=y+S(a)*v*k*1.6+420*s*k*k;circ(c,px,py,(9-5*k)*s,'#d8f0ff')}}
function spark(c,x,y,r,rot,col='#fff3c4'){at(c,x,y,r,rot,()=>{c.beginPath();for(let k=0;k<8;k++){const q=k%2?.28:1;c.lineTo(C(k*PI/4)*q,S(k*PI/4)*q)}c.fillStyle=col;c.fill()})}
function heart(c,x,y,s,col,rot=0){at(c,x,y,s,rot,()=>{c.beginPath();c.moveTo(0,.9);c.bezierCurveTo(-1.5,-.1,-.8,-1.1,0,-.35);c.bezierCurveTo(.8,-1.1,1.5,-.1,0,.9);c.fillStyle=col;c.fill()})}
function txt(c,s,x,y,sz,o={}){c.save();c.font=`${o.w||800} ${sz}px "Baloo 2"`;c.textAlign=o.al||'center';c.textBaseline='middle';c.lineJoin='round';if(o.st){c.lineWidth=o.sw||sz*.24;c.strokeStyle=o.st;c.strokeText(s,x,y)}c.fillStyle=o.f||'#fff';c.fillText(s,x,y);c.restore()}
