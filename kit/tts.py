import sys,os,re,numpy as np,soundfile as sf
from fractions import Fraction
from scipy.signal import resample_poly
SR=48000; MODELS=os.environ.get("KIT_MODELS",os.path.join(os.path.dirname(os.path.abspath(__file__)),"models"))
# voice, speed, pitch shift in semitones
VO={"N":("af_heart",.93,0),"W":("am_puck",.93,1.4),"I":("af_bella",.80,3.6),"Y":("bm_george",.88,-0.6),"M":("am_fenrir",.92,-2.2),
    "P":("am_fenrir",.98,-1.0),"B":("am_michael",1.02,1.6),"U":("am_liam",1.0,1.0),"Z":("bm_daniel",.86,-2.4),
    "E":("am_fenrir",.95,-2.4),"KR":("bm_george",.84,-0.8),"KA":("am_onyx",.88,-1.0),"KU":("af_heart",.78,-0.6),
    "AB":("am_michael",.90,0.9),"DU":("am_onyx",.84,-2.0),"YU":("am_michael",.84,-0.8),"SH":("bm_lewis",.84,1.0)}  # P batter, B bowler, U fan, Z boss, AB young man, DU proud king
NAMES={"Shakuni":"ʃˈʌkʊni","Draupadi":"dɹˈaʊpədi","Indraprastha":"ˌɪndɹəpɹˈʌstə","Bhima":"bˈiːmə","Arjuna's":"ˈɑːɹdʒʊnəz","Himalayas":"hˌɪməlˈeɪəz","Karna":"kˈɑːɹnə","Krishna":"kɹˈɪʃnə","Kunti's":"kˈʊntiz","Kunti":"kˈʊnti","Pandavas":"pˈɑːndəvəz","Pandava":"pˈɑːndəvə","Arjuna":"ˈɑːɹdʒʊnə","Duryodhana":"dˌʊɹjˈoʊdənə",
    "Mahabharata":"məhˌɑːbˈɑːɹətə","Bhishma":"bˈiːʃmə","Drona":"dɹˈoʊnə","Abhimanyu":"ˌʌbɪmˈʌnjuː","Ramayana":"ɹˌɑːmˈɑːjənə","Hanuman":"hˈʌnʊmˌɑːn","Ravana":"ɹˈɑːvənə","Sita":"sˈiːtɑː","Rama":"ɹˈɑːmə","Lakshmana":"lˈʌkʃmənə","Lanka":"lˈʌŋkɑː",
    "Subhadra":"sʊbˈʌdɹɑː","Chakravyuha":"tʃˌʌkɹəvjˈuːhə","Yudhishthira":"jʊdˈɪʃtɪɹə","Drona's":"dɹˈoʊnəz","Vyasa's":"vjˈɑːsəz","Vyasa":"vjˈɑːsə"}
def make(lines,out):
    from kokoro_onnx import Kokoro
    k=Kokoro(f"{MODELS}/kokoro.onnx",f"{MODELS}/voices.bin"); os.makedirs(out,exist_ok=True)
    for l in lines:
        id,sp,cap,tts=l[0],l[1],l[2],l[3] or l[2]; v,spd,semi=VO[sp]; r=2**(semi/12)
        lang="en-gb" if v[0]=="b" else "en-us"
        if "{" in tts:   # {name} = Indian names said properly, from NAMES
            ph=" ".join(x for x in (NAMES[q[1:-1]] if q[0]=="{" else k.tokenizer.phonemize(q,lang) if re.search(r"\w",q) else q.strip() for q in re.findall(r"\{[^}]+\}|[^{]+",tts) if q.strip()) if x)
            a,sr=k.create(re.sub(r"\s+([,.!?])",r"\1",ph),voice=v,speed=spd,lang=lang,is_phonemes=True)
        else: a,sr=k.create(tts,voice=v,speed=spd,lang=lang)
        f=Fraction(SR/sr/r).limit_denominator(400); a=resample_poly(a,f.numerator,f.denominator).astype("float32")
        e=np.where(np.abs(a)>.012)[0]; a=a[max(0,e[0]-900):e[-1]+3500]; a*=.8/np.abs(a).max(); sf.write(f"{out}/{id}.wav",a,SR)
