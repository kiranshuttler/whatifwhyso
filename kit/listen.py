"""python3 kit/listen.py EPISODE_DIR : writes down what each voice line sounds like, to catch misread words"""
import sherpa_onnx,soundfile as sf,sys,os,importlib.util
from scipy.signal import resample_poly
E=sys.argv[1]; sp=importlib.util.spec_from_file_location("s",E+"/story.py"); S=importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
d=os.path.join(os.path.dirname(os.path.abspath(__file__)),"models/whisper/base.en-"); r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+"encoder.int8.onnx",decoder=d+"decoder.int8.onnx",tokens=d+"tokens.txt")
for p in S.PARTS:
    for l in S.PARTS[p]["lines"]:
        a,_=sf.read(f"{E}/build/p{p}/wav/{l[0]}.wav",dtype="float32"); s=r.create_stream(); s.accept_waveform(16000,resample_poly(a,1,3)); r.decode_stream(s); print(p,l[0],"|",l[2],"|",s.result.text)
