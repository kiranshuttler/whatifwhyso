"""python3 kit/listen_indic.py EPISODE_DIR PART LANG : writes down what each line sounds like in Tamil, Telugu, Kannada or Hindi, with a match score, to catch misread words"""
import sherpa_onnx,soundfile as sf,sys,os,json,re,difflib,numpy as np
from scipy.signal import resample_poly
K=os.path.dirname(os.path.abspath(__file__)); E,p,l=sys.argv[1:4]; B=f"{E}/build/p{p}-{l}"; d=K+"/models/indic/asr/"
r=sherpa_onnx.OfflineRecognizer.from_omnilingual_asr_ctc(model=d+"model.int8.onnx",tokens=d+"tokens.txt",num_threads=2)
n=lambda x:re.sub(r"[\W_]","",x.replace("\u200c","").replace("\u200d",""))if 0 else "".join(c for c in x if c.isalpha() or '\u0900'<=c<='\u0cff')
tot=[]
for id,sp,t in json.load(open(B+"/job.json"))["lines"]:
    a,sr=sf.read(f"{B}/wav/{id}.wav",dtype="float32"); s=r.create_stream(); s.accept_waveform(16000,np.concatenate([np.zeros(3200,"float32"),resample_poly(a,1,3).astype("float32"),np.zeros(4800,"float32")])); r.decode_stream(s); h=s.result.text; q=difflib.SequenceMatcher(None,n(t),n(h)).ratio(); tot.append(q); print(f"{q:.2f}",id,"|",t,"|",h)
print("average",round(float(np.mean(tot)),3))
