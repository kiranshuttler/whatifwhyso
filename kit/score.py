"""Serious film score for the epics: tanpura, flute, low strings, choir and big drums. Moods: e_open e_krishna e_twist e_rise e_war e_glory e_sad e_none"""
import numpy as np
from scipy.signal import butter,sosfilt
SR=48000; tt=lambda d:np.arange(int(d*SR))/SR; hz=lambda m:440*2**((m-69)/12)
bp=lambda x,lo,hi,n=2:sosfilt(butter(n,[lo,hi],"band",fs=SR,output="sos"),x); lp=lambda x,f,n=2:sosfilt(butter(n,f,fs=SR,output="sos"),x)
def env(d,a,r): t=tt(d); return np.minimum(1,t/a)*np.minimum(1,np.maximum(0,(d-t))/r)
def saw(f,d,n=14,ph=0): t=tt(d); return sum(np.sin(2*np.pi*f*k*t+ph*k)/k for k in range(1,n+1) if f*k<9000)
def tanpura(m,d=3.2): t=tt(d);f=hz(m);return sum(np.sin(2*np.pi*f*k*t*(1+.00006*k*k))*k**-.75*np.exp(-(.9+.16*k)*t)*(.7+.3*np.sin(2*np.pi*(.5+.13*k)*t+k)) for k in range(1,15))*np.minimum(1,t/.006)*.3
def strings(ms,d,bright=900,a=.9): return lp(sum(saw(hz(m)*q,d,10,m+q) for m in ms for q in(.9965,1,1.0035)),bright)*env(d,a,min(1.1,d/3))/(len(ms)*3)
def choir(ms,d,a=1.1):
    x=sum(saw(hz(m)*q*1.0,d,18,m*q) for m in ms for q in(.995,1.0,1.006)); t=tt(d); x=x*(1+.05*np.sin(2*np.pi*4.9*t)); return (bp(x,560,820)+.6*bp(x,1000,1250)+.16*bp(x,2400,2900)+.35*lp(x,300))*env(d,a,min(1.3,d/3))/(len(ms)*3)
def horn(m,d): t=tt(d);b=np.minimum(1,t/.18);return lp(saw(hz(m),d,9)*(.35+.65*b),1500)*env(d,.12,.5)*.5
def flute(m,d,prev=None,R=None):
    t=tt(d);f=hz(m)*np.ones_like(t)
    if prev: g=np.minimum(1,t/.13); f=hz(prev)**(1-g)*hz(m)**g
    f=f*(1+.006*np.sin(2*np.pi*5.1*t)*np.minimum(1,t/.5)); p=2*np.pi*np.cumsum(f)/SR; x=np.sin(p)+.22*np.sin(2*p)+.07*np.sin(3*p); br=bp(R.standard_normal(len(t)),900,3800)*.16; return (x+br)*env(d,.09,min(.35,d/2))*.5
def drum(R,v=1,f0=105,f1=42,d=1.1): t=tt(d);f=f1+(f0-f1)*np.exp(-22*t);return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-4.2*t)+.5*lp(R.standard_normal(len(t)),420)*np.exp(-26*t)+.12*bp(R.standard_normal(len(t)),1200,4000)*np.exp(-60*t))*v
def tak(R,v=1): t=tt(.14);return (np.sin(2*np.pi*310*t)*np.exp(-38*t)+.7*bp(R.standard_normal(len(t)),700,3000)*np.exp(-50*t))*v
def bell(m,d=3): t=tt(d);f=hz(m);return sum(np.sin(2*np.pi*f*k*t)*a*np.exp(-q*t) for k,a,q in((1,1,1.1),(2.01,.5,1.7),(2.76,.35,2.6),(5.4,.15,5)))*.3
def make(T,moods,sc,add,M,R):
    S=[]
    for i,(n,s) in enumerate(sc):
        m=moods.get(n,"e_none"); s=0 if i==0 else s
        if S and S[-1][0]==m: continue
        S.append([m,s])
    for i,(m,s) in enumerate(S):
        e=S[i+1][1] if i+1<len(S) else T["total"]; L=e-s; n=int((L+1.4)*SR); B=np.zeros((n,2))
        def put(t,x,v=1,pan=0):
            a=int(t*SR)
            if a>=n or t>L: return
            x=x[:n-a]; B[a:a+len(x),0]+=x*v*np.cos((pan+1)*np.pi/4)*1.3; B[a:a+len(x),1]+=x*v*np.sin((pan+1)*np.pi/4)*1.3
        D=L+.9; b=.6; nb=int(L/b)+1
        tan=lambda v:[put(q*b*1.5,tanpura((45,50,50,38)[q%4]),v,(-.25,.1,.25,0)[q%4]) for q in range(int(L/(b*1.5))+1)]
        if m=="e_open":
            put(0,strings([38,45],D,520),.34); put(0,choir([50,57,62],D,1.6),.55); put(0,drum(R),.75); [put(q*2.4,drum(R),.6) for q in range(1,int(L/2.4)+1)]; [put(q*2.4+1.8,drum(R,1,120,55,.6),.28) for q in range(int(L/2.4)+1)]; put(1.2,horn(50,1.6),.12); put(2.4,horn(53,2.2),.12)
        elif m=="e_krishna":
            tan(.2); put(0,strings([50,57,62],D,600,1.6),.16); mel=[(0,69,1.1),(1.2,71,.5),(1.8,74,1.5),(3.6,73,.5),(4.2,71,.5),(4.8,69,1.7),(7.2,66,.9),(8.1,67,.5),(8.7,69,1.9),(11.1,74,.9),(12,76,.5),(12.6,74,2)]; p=None
            for a,k,d in mel*2 if L<15 else mel+[(x+15,k,d) for x,k,d in mel]:
                if a+d<L+.6 and (L>=15 or a<15): put(a+.15,flute(k,d,p,R),.13,.15)
                p=k
        elif m=="e_twist":
            tan(.15); put(0,strings([38,39],D,420,1.4),.22); [put(q*1.8,drum(R,1,80,38),.55) for q in range(int(L/1.8)+1)]; [put(q*1.8+.28,drum(R,1,80,38),.3) for q in range(int(L/1.8)+1)]; put(.6,choir([50,51],max(1.5,D-.6),1.8),.22)
        elif m=="e_rise":
            x=choir([50,57,62,66],D,L*.85)*np.linspace(.3,1.3,len(tt(D))); put(0,x,.7); k=0; t=0
            while t<L: put(t,drum(R,1,120,50,.5),.2+.5*t/L); t+=max(.11,.42*(1-t/L)); k+=1
        elif m=="e_war":
            put(0,strings([38,45,50],D,620),.24)
            for q in range(nb*2):
                a=q*b/2; put(a,strings([(50,50,53,50,51,50,48,50)[q%8]],.26,1500,.02),.34,(-.3,.3)[q%2])
                if q%8 in(0,3,6): put(a,drum(R),.72 if q%8==0 else .45)
                if q%2==1: put(a,tak(R),.1,(-.4,.4)[(q//2)%2])
        elif m=="e_glory":
            pr=[[50,57,62,66],[43,55,59,62],[45,57,61,64],[50,57,62,69]]
            for q in range(int(L/2.4)+1):
                d=min(3.2,L+.9-q*2.4); ch=pr[q%4]
                if d>.6: put(q*2.4,choir(ch[1:],d,.5),.55); put(q*2.4,strings(ch,d,1000,.4),.26); put(q*2.4,horn(ch[-1],min(1.9,d)),.14); put(q*2.4,drum(R),.62); put(q*2.4+1.2,drum(R,1,120,55,.6),.28); put(q*2.4,bell(ch[-1]+12),.16,.3); put(q*2.4+.6,bell(ch[2]+12),.1,-.3)
        elif m=="e_sad":
            tan(.1); pr=[[38,53,57],[46-12+12,53,58],[43,55,58],[45,52,57]]
            for q in range(int(L/3)+1):
                d=min(3.9,L+.9-q*3)
                if d>.6: put(q*3,strings(pr[q%4],d,700,.9),.27)
            p=None
            for a,k,d in [(.5,69,1.4),(2.1,67,.5),(2.7,65,1.7),(5,64,.5),(5.6,65,.5),(6.2,62,2.2),(9,69,1.2),(10.3,70,.5),(10.9,69,2),(13.4,65,1),(14.5,64,.5),(15.1,62,2.4)]:
                if a+d<L+.6: put(a,flute(k-0,d,p,R),.11,-.12)
                p=k
        f=int(.05*SR); B[:f]*=np.linspace(0,1,f)[:,None]; c=int(L*SR); q=np.ones(n); q[c:]=np.linspace(1,0,n-c)**2; B*=q[:,None]
        for ch,pan in((0,-1),(1,1)): a=int(s*SR); w=B[:max(0,len(M)-a),ch]; M[a:a+len(w),ch]+=w*.5
