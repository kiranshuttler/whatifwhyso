"""python3 kit/build.py EPISODE_DIR PART [voice|look|render|all] [times...]   (run from the folder that holds kit/)
voice: narration + timeline   look: sheet of test frames at the given times (or automatic)   render: finished MP4"""
import sys,os,json,base64,io,subprocess,threading,http.server,functools,importlib.util,multiprocessing as mp,time,glob
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.join(ROOT,"kit"))
LANG="en"
if "--lang" in sys.argv: i=sys.argv.index("--lang"); LANG=sys.argv[i+1]; del sys.argv[i:i+2]
ep=os.path.relpath(os.path.abspath(sys.argv[1]),ROOT); part=int(sys.argv[2]); mode=sys.argv[3] if len(sys.argv)>3 else "all"; F=30
EP=os.path.join(ROOT,ep); B=f"{EP}/build/p{part}"+("" if LANG=="en" else "-"+LANG); os.makedirs(B+"/seg",exist_ok=True); CH=os.environ.get("KIT_CHROME","/usr/bin/google-chrome"); PORT=8200+part+(os.getpid()%500)
sp=importlib.util.spec_from_file_location("story",EP+"/story.py"); S=importlib.util.module_from_spec(sp); sp.loader.exec_module(S); LG=None
if LANG!="en": sp=importlib.util.spec_from_file_location("langs",EP+"/langs.py"); q=importlib.util.module_from_spec(sp); sp.loader.exec_module(q); LG=q.LANGS[LANG]
def serve():
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(s,*a): pass
        def end_headers(s): s.send_header("Cache-Control","no-store"); super().end_headers()
    h=http.server.ThreadingHTTPServer(("127.0.0.1",PORT),functools.partial(H,directory=ROOT)); threading.Thread(target=h.serve_forever,daemon=True).start()
def page(p):
    b=p.chromium.launch(executable_path=CH,args=["--no-sandbox","--disable-background-networking"]); g=b.new_page(); g.on("pageerror",lambda e:print("PAGE ERROR",e)); g.goto(f"http://127.0.0.1:{PORT}/kit/page.html?ep={ep}&p={part}{'' if LANG=='en' else '-'+LANG}"); g.evaluate("boot()"); return b,g
def voice():
    import tts,timeline,music
    P=S.PARTS[part]; meta=dict(series=S.SERIES,part=part,single=bool(getattr(S,'SINGLE',False)))
    if LG:   # other language: same story, own text, voice and word timing
        import re; lines=[];cue={};job=[]
        for l in P["lines"]:
            raw=LG["lines"][l[0]]; cue[l[0]]={int(m[1]):i for i,w in enumerate(raw.split()) for m in [re.match(r"\[(\d+)\]",w)] if m}; cap=re.sub(r"\[\d+\]","",raw); lines.append((l[0],l[1],cap,None,l[4]*LG.get("gap",1),*l[5:])); job.append([l[0],l[1],LG.get("say",{}).get(l[0],cap)])
        json.dump(dict(lang=LANG,out=B+"/wav",lines=job),open(B+"/job.json","w")); r=subprocess.run([os.path.join(ROOT,"kit/models/indic_env/bin/python"),os.path.join(ROOT,"kit/indic.py"),B+"/job.json"],capture_output=True,text=True); assert r.returncode==0,r.stderr[-1500:]
        T=timeline.make(lines,P["scenes"],B+"/wav",dict(meta,series=LG["series"],lang=LANG,text=LG["text"]),exact=json.load(open(B+"/wav/words.json")),cue=cue,en={l[0]:len(l[2].split()) for l in P["lines"]})
    else: tts.make(P["lines"],B+"/wav"); T=timeline.make(P["lines"],P["scenes"],B+"/wav",meta,align=getattr(S,'ALIGN','long'))
    json.dump(T,open(B+"/timeline.json","w")); music.mix(T,B+"/wav",P["moods"],P["cues"],B+"/mix.wav")
    print(f"part {part}: {T['total']} s",[(a,round(b,1)) for a,b in T["scenes"]])
def look(ts):
    from playwright.sync_api import sync_playwright
    from PIL import Image
    T=json.load(open(B+"/timeline.json")); sc=T["scenes"]+[["",T["total"]]]
    ts=ts or [x for i in range(len(sc)-1) for x in (sc[i][1]+.35*(sc[i+1][1]-sc[i][1]),sc[i][1]+.88*(sc[i+1][1]-sc[i][1]))]
    with sync_playwright() as p:
        b,g=page(p); ims=[Image.open(io.BytesIO(base64.b64decode(g.evaluate("t=>frame(t)",t)))).resize((432,768)) for t in ts]; b.close()
    n=len(ims);c=min(6,n);r=-(-n//c); s=Image.new("RGB",(c*440-8,r*776-8)); [s.paste(m,((i%c)*440,(i//c)*776)) for i,m in enumerate(ims)]; s.save(f"{B}/look.jpg",quality=86); print("frames at",[round(t,1) for t in ts],"->",f"{B}/look.jpg")
def work(a):
    w,jobs=a
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b,g=page(p)
        for i,f0,f1 in jobs:
            tmp=f"{B}/seg/{i:02d}.tmp.mp4"
            ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-c:v","mjpeg","-framerate","30","-i","-","-vf","scale=in_range=pc:out_range=tv,format=yuv420p","-c:v","libx264","-preset","medium","-crf","18","-maxrate","4600k","-bufsize","9200k","-g","60","-x264-params","open-gop=0","-r","30","-video_track_timescale","15360","-color_range","tv","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",tmp],stdin=subprocess.PIPE)
            for f in range(f0,f1): ff.stdin.write(base64.b64decode(g.evaluate("t=>frame(t,.95)",f/F)))
            ff.stdin.close(); assert ff.wait()==0; os.rename(tmp,f"{B}/seg/{i:02d}.mp4")
        b.close()
def render():
    T=json.load(open(B+"/timeline.json")); only=[int(x) for x in os.environ.get("ONLY","").split(",") if x]   # ONLY=0,1 draws just those scenes again
    if not only: [os.remove(f) for f in glob.glob(B+"/seg/*")]
    cuts=[round(s[1]*F) for s in T["scenes"]]+[round(T["total"]*F)]; n=2; load=[0]*n; J=[[] for _ in range(n)]
    for i in sorted(only or range(len(cuts)-1),key=lambda i:cuts[i]-cuts[i+1]): k=load.index(min(load)); load[k]+=cuts[i+1]-cuts[i]; J[k].append((i,cuts[i],cuts[i+1]))
    with mp.get_context("fork").Pool(n) as P: P.map(work,list(enumerate(J)),1)
    open(B+"/list.txt","w").write("".join(f"file 'seg/{i:02d}.mp4'\n" for i in range(len(cuts)-1)))
    j=subprocess.run(["ffmpeg","-hide_banner","-i",B+"/mix.wav","-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr; m=json.loads(j[j.rindex("{"):j.rindex("}")+1])
    out=f"{EP}/{S.FILE}{'' if not LG else ' - '+LG['name']}.mp4" if getattr(S,"SINGLE",False) else f"{EP}/{S.FILE} - Part {part}.mp4"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",B+"/list.txt","-i",B+"/mix.wav","-map","0:v","-map","1:a","-c:v","copy","-af",f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}","-ar","48000","-c:a","aac","-b:a","128k","-movflags","+faststart",out],check=True)
    subprocess.run(["ffmpeg","-v","error","-i",out,"-f","null","-"],check=True); print(subprocess.run(["ffprobe","-v","error","-show_entries","stream=codec_name,width,height,duration","-show_entries","format=size","-of","csv=p=0",out],capture_output=True,text=True).stdout.replace("\n"," "),out)
if __name__=="__main__":
    t0=time.time()
    if mode in("voice","all"): voice()
    if mode in("look","render","all"): serve()
    if mode=="look": look([float(x) for x in sys.argv[4:]])
    if mode in("render","all"): render()
    print(f"{mode} part {part} took {time.time()-t0:.0f} s")
