import itertools, json, subprocess, sys, os, time
OPTS=["x2","x2+ab","x2+atb","x2+awb","xa","bx","x3","xat","xaw","tbx","wbx","bxa","bxa+tw","atwb"]
out=sys.argv[1] if len(sys.argv)>1 else "results-klein.jsonl"
maxk=int(sys.argv[2]) if len(sys.argv)>2 else 3
cases=[]
for k in range(0,maxk+1):
    for sub in itertools.combinations(OPTS,k):
        if sum(1 for o in sub if o.startswith("x2"))>1: continue
        for ba in (True,False):
            cases.append(list(sub)+([] if ba else ["noba"]))
print(len(cases),"cases",flush=True)
done=set()
if os.path.exists(out):
    for line in open(out):
        try:
            d=json.loads(line); done.add((tuple(d["opts"]),d["ba"]))
        except Exception: pass
here=os.path.dirname(os.path.abspath(__file__))
with open(out,"a") as fh:
    for c in cases:
        key=(tuple(o for o in c if o!="noba"), "noba" not in c)
        if key in done: continue
        t0=time.time()
        try:
            r=subprocess.run(["uv","run","python",os.path.join(here,"klein3_worker.py"),",".join(c),"6"],capture_output=True,text=True,timeout=150)
            line=r.stdout.strip().splitlines()[-1] if r.stdout.strip() else json.dumps({"opts":c,"error":"no output","stderr":r.stderr[-200:]})
        except subprocess.TimeoutExpired:
            line=json.dumps({"opts":[o for o in c if o!="noba"],"ba":"noba" not in c,"error":"timeout"})
        d=json.loads(line); d["secs"]=round(time.time()-t0,1)
        fh.write(json.dumps(d)+"\n"); fh.flush()
print("done",flush=True)
