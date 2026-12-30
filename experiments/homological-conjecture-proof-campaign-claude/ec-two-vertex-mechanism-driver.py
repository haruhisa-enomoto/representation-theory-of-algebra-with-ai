"""Driver: enumerate relation subsets, prefilter finite-dimensional graded
quotients in pure Python, run worker.py per finite case with a timeout."""
import itertools, json, subprocess, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
spec = importlib.util.spec_from_file_location("wk", os.path.join(os.path.dirname(os.path.abspath(__file__)), "worker.py"))
# avoid importing qpa here: re-implement needed pieces
SRC = {"x": 1, "a": 1, "b": 2}; TGT = {"x": 1, "a": 2, "b": 1}
REL = {"x2": {"xx"}, "x2+ab": {"xx","ab"}, "xa": {"xa"}, "bx": {"bx"}, "ba": {"ba"}, "ab": {"ab"},
       "x3": {"xxx"}, "xab": {"xab"}, "abx": {"abx"}, "x3+xab": {"xxx","xab"}, "x3+abx": {"xxx","abx"},
       "aba": {"aba"}, "bab": {"bab"}, "x2a": {"xxa"}, "bx2": {"bxx"}, "bxa": {"bxa"}}
def paths_up_to(L):
    out={1:["x","a","b"]}; cur=[("x",),("a",),("b",)]
    for l in range(2,L+1):
        nxt=[p+(arr,) for p in cur for arr in "xab" if SRC[arr]==TGT[p[-1]]]
        cur=nxt; out[l]=["".join(p) for p in cur]
    return out
def concat(u,p,v):
    if u and TGT[u[-1]]!=SRC[p[0]]: return None
    if v and TGT[p[-1]]!=SRC[v[0]]: return None
    return u+p+v
def finite_loewy(relnames, L=9):
    P=paths_up_to(L)
    gens=[REL[r] for r in relnames]
    for l in range(2,L+1):
        # I_l = span of u g v with total length l
        idx={p:i for i,p in enumerate(P[l])}
        vecs=[]
        words={0:[""]}
        for d in range(1,l): words[d]=P[d]
        for g in gens:
            glen=len(next(iter(g)))
            if glen>l: continue
            for du in range(0,l-glen+1):
                dv=l-glen-du
                for u in words[du]:
                    for v in words[dv]:
                        vec=set()
                        ok=True
                        for p in g:
                            q=concat(u,p,v)
                            if q is None: ok=False; break
                            vec^={q}
                        if ok and vec: vecs.append(vec)
        # rank
        piv={}
        for vec in vecs:
            v=set(vec)
            while v:
                pv=max(v,key=lambda s:idx[s])
                if pv in piv: v^=piv[pv]
                else: piv[pv]=v; break
        if len(piv)==len(P[l]):
            return l
    return None
menu_q=["x2","x2+ab","xa","bx","ba","ab"]
menu_c=[None,"x3","xab","abx","x3+xab","x3+abx","aba","bab","x2a","bx2","bxa"]
mode=sys.argv[1] if len(sys.argv)>1 else "quad"
out=sys.argv[2] if len(sys.argv)>2 else "results-quad.jsonl"
cases=[]
for r in range(0,len(menu_q)+1):
    for sub in itertools.combinations(menu_q,r):
        if "x2" in sub and "x2+ab" in sub: continue  # redundant with x2,ab
        if "ab" in sub and "x2+ab" in sub: continue
        cubs=[None] if mode=="quad" else menu_c
        for c in cubs:
            rels=list(sub)+([c] if c else [])
            if not rels: continue
            cases.append(rels)
print(f"{len(cases)} candidate relation sets", flush=True)
done=set()
if os.path.exists(out):
    for line in open(out):
        try: done.add(tuple(json.loads(line)["rels"]))
        except Exception: pass
with open(out,"a") as fh:
    nfin=0
    for rels in cases:
        if tuple(rels) in done: continue
        ll=finite_loewy(rels)
        if ll is None:
            fh.write(json.dumps({"rels":rels,"finite":False})+"\n"); fh.flush(); continue
        nfin+=1
        t0=time.time()
        try:
            r=subprocess.run(["uv","run","python",os.path.join(os.path.dirname(os.path.abspath(__file__)),"worker.py"),",".join(rels),"8"],capture_output=True,text=True,timeout=240)
            line=r.stdout.strip().splitlines()[-1] if r.stdout.strip() else json.dumps({"rels":rels,"error":"no output","stderr":r.stderr[-300:]})
        except subprocess.TimeoutExpired:
            line=json.dumps({"rels":rels,"error":"timeout"})
        d=json.loads(line); d["finite"]=True; d["loewy"]=ll; d["secs"]=round(time.time()-t0,1)
        fh.write(json.dumps(d)+"\n"); fh.flush()
        print(json.dumps(d), flush=True)
print("done; finite cases run:", nfin)
