import re,json,numpy as np,soundfile as sf
SR=48000;FPS=30
def make(lines,scenes,wav,meta,tail=1.6):
    t=.12;L=[]
    for l in lines:
        id,sp,cap,tts,gap=l[:5]; a,_=sf.read(f"{wav}/{id}.wav",dtype="float32"); d=len(a)/SR; hop=SR//FPS; n=int(np.ceil(len(a)/hop))
        env=np.array([np.sqrt((a[i*hop:(i+1)*hop]**2).mean()+1e-9) for i in range(n)]); env=np.clip((env-.02)/(np.percentile(env,92)-.02),0,1)
        segs=[s for s in re.findall(r"(?:[^,.…!?:]|(?<=\d),(?=\d))+[,.…!?:]*\s*",cap) if s.strip()]
        f=SR//100; e=np.array([np.abs(a[i:i+f]).max() for i in range(0,len(a),f)])<.035; sil=[];i=0
        while i<len(e):
            if e[i]:
                j=i
                while j<len(e) and e[j]: j+=1
                if i>3 and j<len(e)-6 and j-i>=6: sil.append((j-i,i/100,j/100))
                i=j
            else: i+=1
        cuts=sorted(sorted(sil,reverse=True)[:len(segs)-1],key=lambda s:s[1])
        if len(cuts)<len(segs)-1: segs=[cap];cuts=[]
        b=[0]+[x for c in cuts for x in (c[1],c[2])]+[d-.05]; words=[]
        for k,s in enumerate(segs):
            ws=s.split(); w=np.array([len(re.sub(r"\W","",x))+1.6 for x in ws]); c=np.concatenate([[0],np.cumsum(w)/w.sum()])
            for q,x in enumerate(ws): words.append([x,round(t+b[2*k]+c[q]*(b[2*k+1]-b[2*k]),3)])
        ln=lambda c:sum(len(y[0])+1 for y in c)-1; ph=[[]]
        for x in words:
            ph[-1].append(x)
            if re.search(r"[.,…!?:]$",x[0]): ph.append([])
        ph=[c for c in ph if c];ch=[]
        for c in ph:
            if ch and ln(ch[-1])+1+ln(c)<=27 and not (ch[-1][-1][0][-1] in "." and (ln(c)>16 or c[-1][0][-1]=="…")): ch[-1]=ch[-1]+c; continue
            k=int(np.ceil(ln(c)/31));tgt=ln(c)/k;cur=[]
            for x in c:
                if cur and k>1 and ln(cur)+len(x[0])/2>=tgt: ch.append(cur);cur=[];k-=1
                cur.append(x)
            ch.append(cur)
        L.append(dict(id=id,sp=sp,t0=round(t,3),t1=round(t+d,3),env=[round(float(v),3) for v in env],chunks=ch,nocap=bool(len(l)>5 and l[5]))); t+=d+gap
    total=round(t+tail,2); g={l["id"]:l for l in L}
    sc=[[s[0],0 if i==0 else round(g[s[1]]["t0"]-.35,3)] for i,s in enumerate(scenes)]
    return dict(total=total,lines=L,scenes=sc,**meta)
