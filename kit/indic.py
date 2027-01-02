"""Indian language voices (AI4Bharat Indic-TTS, MIT). Runs inside the voice environment made by kit/setup_indic.sh:
   python kit/indic.py JOB.json   job = {lang, out, lines:[[id, speaker, text]]}. Writes ID.wav and words.json (start of every word, in seconds)."""
import sys,json,os,glob,re,warnings; warnings.filterwarnings("ignore")
import numpy as np,torch,soundfile as sf
from fractions import Fraction
from scipy.signal import resample_poly,butter,sosfilt
_l=torch.load; torch.load=lambda *a,**k:_l(*a,**{**k,"weights_only":False})
import TTS.utils.synthesizer as M
R=os.environ.get("KIT_INDIC",os.path.join(os.path.dirname(os.path.abspath(__file__)),"models","indic")); SR=48000
# speaker: (voice, slowness, pitch shift in semitones). E storyteller, KR Krishna, KA Karna, KU woman, YU Yudhishthira, DU Duryodhana, SH Shakuni, DR Draupadi, VY Vyasa, AB young man (Abhimanyu)
VO={"ta":dict(E=("male",.86,-1.2),KR=("male",.9,1.4),KA=("male",.9,.2),KU=("female",1.0,-1.0),YU=("male",.92,.6),DU=("male",.84,-2.4),SH=("male",.86,2.4),DR=("female",.92,-.6),VY=("male",1.0,-2.6),AB=("male",.92,2.0)),
    "te":dict(E=("male",.84,-4.2),KR=("male",.92,-1.0),KA=("male",.9,-2.8),KU=("female",1.0,-1.6),YU=("male",.92,-2.2),DU=("male",.82,-5.2),SH=("male",.88,-.2),DR=("female",.92,-1.2),VY=("male",.96,-5.4),AB=("male",.92,-.4)),
    "kn":dict(E=("male",.84,-.4),KR=("male",.9,2.0),KA=("male",.9,.9),KU=("female",1.0,-1.8),YU=("male",.92,1.3),DU=("male",.84,-1.8),SH=("male",.86,3.0),DR=("female",.92,-1.2),VY=("male",1.0,-2.0),AB=("male",.92,2.6)),
    "hi":dict(E=("male",.94,-.5),KR=("male",1.0,2.0),KA=("male",1.0,.9),KU=("female",1.04,-.6),YU=("male",1.0,1.3),DU=("male",.94,-1.9),SH=("male",.94,3.0),DR=("female",.96,0),VY=("male",1.06,-2.0),AB=("male",1.0,2.6))}
def fix(o,b):
    if isinstance(o,dict): return {k:fix(v,b) for k,v in o.items()}
    if isinstance(o,list): return [fix(v,b) for v in o]
    return b+"/speakers.pth" if isinstance(o,str) and o.endswith("speakers.pth") else o
class V:
    def __init__(s,l):
        b=glob.glob(f"{R}/{l}/**/fastpitch",recursive=True)[0]; h=b.replace("fastpitch","hifigan"); c=b+"/config_here.json"; json.dump(fix(json.load(open(b+"/config.json")),b),open(c,"w"))
        s.s=M.Synthesizer(tts_checkpoint=b+"/best_model.pth",tts_config_path=c,tts_speakers_file=b+"/speakers.pth",vocoder_checkpoint=h+"/best_model.pth",vocoder_config=h+"/config.json",use_cuda=False)
        s.m=s.s.tts_model; s.tk=s.m.tokenizer
    def say(s,text,who,slow):
        s.m.length_scale=slow
        with torch.no_grad(): o=s.m.synthesize(text=text,speaker=who,use_griffin_lim=False); w=s.s._run_vocoder(o["outputs"]["model_outputs"][0],"cpu")
        w=np.asarray(w.detach().cpu() if hasattr(w,"detach") else w,dtype="float32").squeeze(); al=np.asarray(o["alignments"].detach().cpu()).squeeze(); ids=[int(x) for x in np.asarray(o["text_inputs"].cpu()).reshape(-1)]; n=len(ids)
        d=(al.sum(0) if al.shape[1]==n else al.sum(1)).astype(float); c=np.concatenate([[0],np.cumsum(d)]); c=c/c[-1]*len(w)/s.s.output_sample_rate
        sp=s.tk.characters.char_to_id(" "); st=[0]+[i+1 for i,x in enumerate(ids) if x==sp]; return w,[float(c[i]) for i in st],len(d)==n
def main(j):
    v=V(j["lang"]); sr=v.s.output_sample_rate; os.makedirs(j["out"],exist_ok=True); W={}; sh=butter(1,2600,"high",fs=SR,output="sos")
    for id,sp,text in j["lines"]:
        who,slow,semi=VO[j["lang"]][sp]; r=2**(semi/12); parts=[p.strip() for p in re.findall(r"[^.?!।…]+[.?!।…]*",text) if p.strip()]; A=[];T=[];off=0.
        for p in parts:
            q=p.replace("।",".").replace("…","."); w,st,ok=v.say(q,who,slow/r if r>1 else slow); nw=len(p.split()); assert ok and len(st)==nw,(id,p,len(st),nw,ok)
            f=Fraction(SR/sr/r).limit_denominator(400); w=resample_poly(w,f.numerator,f.denominator); e=np.where(np.abs(w)>.012*np.abs(w).max()/.8)[0]; a0=max(0,e[0]-700); w=w[a0:e[-1]+1800]; w=w/np.abs(w).max()
            T+=[max(0,x/r-a0/SR)+off for x in st]; A+=[w,np.zeros(int(.24*SR))]; off+=(len(w)+int(.24*SR))/SR
        a=np.concatenate(A[:-1]); a=a+.55*sosfilt(sh,a); a=(.8*a/np.abs(a).max()).astype("float32"); sf.write(f"{j['out']}/{id}.wav",a,SR); W[id]=[round(x,3) for x in T]
    json.dump(W,open(j["out"]+"/words.json","w"))
if __name__=="__main__": main(json.load(open(sys.argv[1])))
