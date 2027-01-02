# Music + sound effects + voice mix. mood per scene: mystery | tension | wonder | calm | silent
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000
def mix(T,wav,moods,cues,out):
    N=int(T["total"]*SR); g={l["id"]:l for l in T["lines"]}; sc=T["scenes"]; R=np.random.default_rng(4)
    M,X,V,RV=(np.zeros((N,2)) for _ in range(4))
    def add(b,t,x,v=1,pan=0):
        i=int(t*SR)
        if i<0 or i>=N: return
        x=x[:N-i]; b[i:i+len(x),0]+=x*v*np.cos((pan+1)*np.pi/4)*1.2; b[i:i+len(x),1]+=x*v*np.sin((pan+1)*np.pi/4)*1.2
    tt=lambda d:np.arange(int(d*SR))/SR; hz=lambda m:440*2**((m-69)/12)
    def kal(m,d=1.8): t=tt(d);f=hz(m);return (np.sin(2*np.pi*f*t)*np.exp(-3.2*t)+.28*np.sin(4*np.pi*f*t)*np.exp(-6*t)+.16*np.sin(2*np.pi*f*5.4*t)*np.exp(-22*t))*np.minimum(1,t/.003)
    def pad(ms,d,br=.22): t=tt(d);x=sum(np.sin(2*np.pi*hz(m)*k*t+R.uniform(0,6))*a for m in ms for k,a in((1.003,1),(.997,1),(2.001,br)));e=np.minimum(1,t/.8)*np.minimum(1,(d-t)/.9);return x*e/len(ms)
    def bass(m,d=.9): t=tt(d);return np.sin(2*np.pi*hz(m)*t)*np.exp(-2.6*t)*np.minimum(1,t/.01)
    def pizz(m): t=tt(.35);f=hz(m);return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-13*t)*np.minimum(1,t/.002)
    def noise(d,lo,hi): return sosfilt(butter(2,[lo,hi],"band",fs=SR,output="sos"),R.standard_normal(int(d*SR)))
    def sweep(f0,f1,d,k=6): t=tt(d);f=f0*(f1/f0)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-k*t)*np.minimum(1,t/.004)
    Am,F,Dm,E,C_,G=[45,57,60,64],[41,57,60,65],[38,57,62,65],[40,56,59,64],[48,60,64,67],[43,59,62,67]
    PR=dict(mystery=[Am,F,Dm,E],tension=[Am,E],wonder=[C_,G,Am,F],calm=[F,C_,Dm,Am])
    mood=lambda t:next(moods.get(n,"mystery") for n,s in reversed(sc) if t>=s-.01 or s==0)
    beat=.6;bar=4*beat;i=0;t=0;P=[0,2,1,3,2,3,1,2]
    if any(str(m).startswith("e_") for m in moods.values()):
        import score; score.make(T,moods,sc,add,M,R); t=T["total"]
    while t<T["total"]-1.2:
        m=mood(t)
        if m!="silent":
            ch=PR[m][i%len(PR[m])]; add(M,t,pad(ch[1:],bar+.8,.35 if m=="tension" else .2),.05)
            if m in("mystery","tension"): add(M,t,pad([ch[0]-12,ch[0]],bar+.6,.5),.05)
            for q in range(8):
                tq=t+q*beat/2; n=ch[1+P[q]%3]+12
                if m=="tension": add(M,tq,pizz(ch[1+q%3]),.10 if q%2 else .15,(-.3,.3)[q%2])
                elif m=="mystery":
                    if q in(0,3,6): add(M,tq,kal(n,2.4),.11,(-.4,.4)[q%2])
                elif q in(0,2,3,5,6): add(M,tq,kal(n,2),.11,(-.4,.4)[q%2])
            add(M,t,bass(ch[0]),.17); add(M,t+2*beat,bass(ch[0]),.1)
            if m=="tension":
                for q in range(4): add(M,t+q*beat,sweep(75,42,.22,14),.3 if q%2==0 else .17)
        t+=bar;i+=1
    def fx(kind,t,v=1.,p=0,d=None):
        if kind=="pop": add(X,t,sweep(420,1100,.16,18),.2*v,p)
        elif kind=="boom": add(X,t,sweep(95,34,1.3,3.2),.55*v); add(X,t,noise(.5,60,300)*np.exp(-9*tt(.5)),.4*v)
        elif kind=="sting": add(X,t,sweep(95,36,1.6,2.4),.5*v); [add(X,t,pad([a,a+1],1.9,.6)*np.exp(-1.6*tt(1.9)),.09*v) for a in(57,63)]; add(X,t+.02,kal(81,2.4),.1*v)
        elif kind=="whoosh": d=d or .7;u=tt(d);add(X,t,noise(d,250,2600)*np.sin(np.pi*u/d)**2,.3*v,p)
        elif kind=="wind": d=d or 4;u=tt(d);add(X,t,noise(d,180,700)*(.55+.45*np.sin(2*np.pi*.23*u+1))*np.minimum(1,u/.8)*np.minimum(1,(d-u)/.9),.3*v,p)
        elif kind=="ding": [add(X,t+k*.06,kal(m,1.6),.12*v,k*.2-.2) for k,m in enumerate((79,84,88))]
        elif kind=="low": [add(X,t+k*.22,kal(m,1.6),.14*v) for k,m in enumerate((64,60,57))]
        elif kind=="stamp": add(X,t,sweep(170,55,.3,12),.55*v); add(X,t,noise(.12,200,2500)*np.exp(-40*tt(.12)),.5*v)
        elif kind=="step": add(X,t,noise(.16,300,2200)*np.exp(-26*tt(.16)),.2*v,p)
        elif kind=="crack": [add(X,t+q,noise(.12,900,6500)*np.exp(-45*tt(.12)),.35*v*w,p) for q,w in((0,1),(.07,.6),(.19,.8),(.3,.4))]
        elif kind=="hail":
            d=d or 3
            for q in range(int(d*16)): add(X,t+R.uniform(0,d),noise(.06,700,5000)*np.exp(-60*tt(.06)),R.uniform(.12,.4)*v,R.uniform(-.8,.8))
            add(X,t,noise(d,400,3000)*np.minimum(1,tt(d)/.4)*np.minimum(1,(d-tt(d))/.5),.1*v)
        elif kind=="heart":
            d=d or 3;q=0
            while q<d: add(X,t+q,sweep(70,40,.2,16),.5*v); add(X,t+q+.2,sweep(62,38,.2,18),.36*v); q+=.92
        elif kind=="tick":
            d=d or 2
            for q in range(int(d/.12)): add(X,t+q*.12,noise(.02,2000,6000)*np.exp(-200*tt(.02)),.2*v,p)
        elif kind=="zap": d=d or .6;u=tt(d);add(X,t,noise(d,900,7000)*(np.sin(2*np.pi*31*u)>0)*np.exp(-2.2*u),.3*v,p);add(X,t,sweep(1800,90,d,5),.16*v,p)
        elif kind=="bonk": add(X,t,sweep(620,190,.3,11),.34*v,p);add(X,t,noise(.05,400,2500)*np.exp(-60*tt(.05)),.3*v,p)
        elif kind=="cheer": d=d or 2;u=tt(d);add(X,t,noise(d,450,2600)*(.7+.3*np.sin(2*np.pi*5.3*u))*np.minimum(1,u/.25)*np.minimum(1,(d-u)/.8),.26*v,p)
        elif kind=="ha": [add(X,t+q*.15,noise(.11,500,1900)*np.sin(np.pi*tt(.11)/.11),.3*v*(1-q*.09),(-.4,.4)[q%2]) for q in range(7)]
        elif kind=="bells": [add(X,t+k*.3,kal(m,1.2),.12*v,(-.3,.3)[k%2]) for k,m in enumerate((76,79,76,81,76,79,83,81))]
    def W(id,n):   # time of the n-th English word, in any language
        q=g[id]; w=[x[1] for ch in q["chunks"] for x in ch]
        return q["cue"].get(n,q["t0"]+(q["t1"]-q["t0"])*min(1,n/q["en"])) if "cue" in q else w[n] if n<len(w) else q["t1"]
    for c in (cues(g,dict((a,b) for a,b in sc),T,W) if cues.__code__.co_argcount>3 else cues(g,dict((a,b) for a,b in sc),T)): fx(*c)
    pan=dict(N=0,W=0,I=-.12,Y=.12,M=.05)
    for l in T["lines"]:
        a,_=sf.read(f"{wav}/{l['id']}.wav",dtype="float64"); a=sosfilt(butter(2,75,"high",fs=SR,output="sos"),a); a*=.115/np.sqrt((a[np.abs(a)>.02]**2).mean()); a=np.tanh(a*1.6)/1.6
        add(V,l["t0"],a,1,pan.get(l["sp"],0)); add(RV,l["t0"],a,.08)
    ir=R.standard_normal((int(1.9*SR),2))*np.exp(-3.8*tt(1.9))[:,None]; ir=sosfilt(butter(1,[250,5200],"band",fs=SR,output="sos"),ir,axis=0); ir/=np.sqrt((ir**2).sum(0))
    rev=lambda b:np.stack([fftconvolve(b[:,c],ir[:,c])[:N] for c in(0,1)],1)
    e=sosfilt(butter(1,3.2,fs=SR,output="sos"),np.abs(V).max(1)); k=np.clip(e/.06,0,1)
    mus=(M+.5*rev(M))*.66*(1-.5*k)[:,None]; sfx=(X+.25*rev(X))*.7*(1-.3*k)[:,None]; o=V+rev(RV)+mus+sfx; n=int(.6*SR); o[-n:]*=np.linspace(1,0,n)[:,None]
    db=lambda b:20*np.log10(np.sqrt((b[e>.03]**2).mean())+1e-9); print("  speech %.1f dB, music %.1f, effects %.1f"%(db(V),db(mus),db(sfx))); sf.write(out,o/max(1,np.abs(o).max()/.98),SR)
