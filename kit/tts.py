import sys,os,numpy as np,soundfile as sf
from fractions import Fraction
from scipy.signal import resample_poly
SR=48000; MODELS=os.environ.get("KIT_MODELS",os.path.join(os.path.dirname(os.path.abspath(__file__)),"models"))
# voice, speed, pitch shift in semitones
VO={"N":("af_heart",.93,0),"W":("am_puck",.93,1.4),"I":("af_bella",.80,3.6),"Y":("bm_george",.88,-0.6),"M":("am_fenrir",.92,-2.2),
    "P":("am_fenrir",.98,-1.0),"B":("am_michael",1.02,1.6),"U":("am_liam",1.0,1.0),"Z":("bm_daniel",.86,-2.4)}  # P batter, B bowler, U fan, Z boss
def make(lines,out):
    from kokoro_onnx import Kokoro
    k=Kokoro(f"{MODELS}/kokoro.onnx",f"{MODELS}/voices.bin"); os.makedirs(out,exist_ok=True)
    for l in lines:
        id,sp,cap,tts=l[0],l[1],l[2],l[3] or l[2]; v,spd,semi=VO[sp]; r=2**(semi/12)
        a,sr=k.create(tts,voice=v,speed=spd,lang="en-gb" if v[0]=="b" else "en-us")
        f=Fraction(SR/sr/r).limit_denominator(400); a=resample_poly(a,f.numerator,f.denominator).astype("float32")
        e=np.where(np.abs(a)>.012)[0]; a=a[max(0,e[0]-900):e[-1]+3500]; a*=.8/np.abs(a).max(); sf.write(f"{out}/{id}.wav",a,SR)
