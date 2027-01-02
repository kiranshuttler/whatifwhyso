// Timeline, captions, transitions and finishing. An episode file defines SC (scenes), TR (transitions) and META.
let T;const LN={};const SC={},TR={};
function init(tl){T=tl;T.lines.forEach(l=>LN[l.id]=l)}
const ST=n=>T.scenes.find(s=>s[0]==n)[1];                    // start time of a scene
const EN=n=>{const i=T.scenes.findIndex(s=>s[0]==n);return i+1<T.scenes.length?T.scenes[i+1][1]:T.total};
const wt=(id,n)=>{let k=0;const q=LN[id];if(q.cue)return q.cue[n]??q.t0+(q.t1-q.t0)*Math.min(1,n/q.en);/* other languages: marked word, or the same share of the line */for(const ch of LN[id].chunks)for(const w of ch){if(k++==n)return w[1]}return LN[id].t1}; // time of the n-th word
function say(sp,t){for(const l of T.lines)if(l.sp==sp&&t>=l.t0&&t<=l.t1+.05){const f=(t-l.t0)*30,i=Math.floor(f);return cl(lerp(l.env[i]||0,l.env[i+1]||0,f-i))}return 0}
const talking=(sp,t)=>T.lines.some(l=>l.sp==sp&&t>=l.t0-.1&&t<=l.t1+.1);
const cam=(c,s,cx,cy,dx,dy,fn,rot=0)=>{c.save();c.translate(540+dx,960+dy);c.scale(s,s);c.rotate(rot);c.translate(-cx,-cy);fn();c.restore()};
const COL={N:'#ffcb5b',W:'#ffcb5b',I:'#ff9d78',Y:'#a6e2c2',M:'#ffe9a8',P:'#ffc062',B:'#8fe8d6',U:'#ffc4a0',Z:'#cfd8ff'};
function captions(c,t){for(const l of T.lines){if(l.nocap)continue;l.chunks.forEach((ch,i)=>{const nx=l.chunks[i+1],a=ch[0][1]-.06,b=nx?nx[0][1]-.06:l.t1+.22;if(t<a||t>=b)return;
  const sz=76;c.save();c.font=`800 ${sz}px "Baloo 2"`;const sp=c.measureText(' ').width,ws=ch.map(w=>c.measureText(w[0]).width),tot=ws.reduce((x,y)=>x+y,0)+sp*(ws.length-1);
  let rows=[ws.map((_,q)=>q)];if(tot>820){let best=1e9,cut=1;for(let q=1;q<ws.length;q++){const A=ws.slice(0,q).reduce((x,y)=>x+y,0)+sp*(q-1),B=ws.slice(q).reduce((x,y)=>x+y,0)+sp*(ws.length-q-1);if(Math.max(A,B)<best){best=Math.max(A,B);cut=q}}rows=[ws.map((_,q)=>q).slice(0,cut),ws.map((_,q)=>q).slice(cut)]}
  const k=.86+.14*back(seg(t,a,a+.16));at(c,540,1478,k,0,()=>{rows.forEach((r,ri)=>{const w=r.reduce((x,q)=>x+ws[q],0)+sp*(r.length-1);let x=-w/2;const y=(ri-(rows.length-1)/2)*84;r.forEach(q=>{const act=t>=ch[q][1]-.03&&(q==ch.length-1||t<ch[q+1][1]-.03);txt(c,ch[q][0],x,y,sz,{al:'left',f:act?COL[l.sp]:'#fffaf0',st:'#1b1045',sw:20});x+=ws[q]+sp})})});c.restore()})}}
let GR;function grain(c){if(!GR){GR=new OffscreenCanvas(540,960);const g=GR.getContext('2d'),d=g.createImageData(540,960);let s=7;for(let i=0;i<d.data.length;i+=4){s=(s*16807)%2147483647;const v=118+(s%1000)/1000*20;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}g.putImageData(d,0,0)}
  c.save();c.globalCompositeOperation='overlay';c.globalAlpha=.55;c.drawImage(GR,0,0,W,H);c.restore();c.fillStyle=rg(c,540,900,700,540,960,1250,[0,'#0c0a3000'],[1,'#0c0a3088']);c.fillRect(0,0,W,H)}
function partTag(c,t){const k=seg(t,3.2,3.6)*(1-seg(t,T.total-3.6,T.total-3.3));if(k<=0)return;c.save();c.globalAlpha=k*.95;c.font='800 40px "Baloo 2"';const s=T.single?T.series:`${T.series}  ·  Part ${T.part} of 3`,w=c.measureText(s).width+56;rr(c,540-w/2,236,w,64,32,'#1b1045cc');txt(c,s,540,271,40,{f:'#ffe9a8'});c.restore()}
let OFF;function draw(c,t){const sc=T.scenes;let i=0;while(i+1<sc.length&&t>=sc[i+1][1])i++;const D=.42;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;const nm=sc[i][0];SC[nm](c,t);
  const tr=TR[nm]||['fade'],u=t-sc[i][1];
  if(i>0&&u<D&&tr[0]!='cut'){const p=sc[i-1][0];if(tr[0]=='iris'){c.save();SC[p](c,t);const r=1750*eio(u/D)+2;c.beginPath();c.arc(tr[1],tr[2],r,0,TAU);c.save();c.clip();SC[nm](c,t);c.restore();c.beginPath();c.arc(tr[1],tr[2],r,0,TAU);c.lineWidth=16;c.strokeStyle='#fff0c4';c.stroke();c.restore()}
    else{OFF=OFF||new OffscreenCanvas(W,H);const o=OFF.getContext('2d');o.setTransform(1,0,0,1,0,0);o.globalAlpha=1;SC[p](o,t);c.globalAlpha=1-u/D;c.drawImage(OFF,0,0);c.globalAlpha=1}}
  grain(c);partTag(c,t);captions(c,t)}
// Big opening title. rows: [text, size, colour]; keep it between y=320 and y=760 so the profile grid does not crop it.
function title(c,t,rows,y0=360,out=99){const k=1-seg(t,out,out+.3);if(k<=0)return;c.save();c.globalAlpha=k;let y=y0;rows.forEach(([s,sz,f],i)=>{const q=i?back(seg(t,.15+i*.3,.4+i*.3)):1;y+=sz*.5;if(q>0)at(c,540,y,q,-.025,()=>txt(c,s,0,0,sz,{f,st:'#1b1045',sw:sz*.2}));y+=sz*.56});c.restore()}
// "To be continued" card used at the end of Parts 1 and 2
function nextPart(c,t,t0,n,line){const k=seg(t,t0,t0+.3);if(k<=0)return;c.save();c.globalAlpha=.62*k;c.fillStyle='#0b0a2a';c.fillRect(-50,-50,W+100,H+100);c.restore();at(c,540,640,back(k),-.04,()=>txt(c,'PART '+n,0,0,230,{f:'#ffcb5b',st:'#1b1045',sw:44}));at(c,540,820,back(seg(t,t0+.25,t0+.55)),.02,()=>txt(c,line,0,0,92,{f:'#fffaf0',st:'#1b1045',sw:22}))}
