# Band-word hunt over sigma-symmetric gentle covers (P58).
# Enumerate legal gentle band words, filter: gradable + class conditions
# (fixed-vertex coeff 0, free-pair anti-balance).  Pure combinatorics here;
# engine verification of Hom-vanishing happens for candidates only.
import itertools, sys

class Host:
    def __init__(self, name, vertices, arrows, rels, sigma_v, fixed):
        # arrows: dict name -> (src, tgt); rels: set of (a,b) meaning ab=0 (a then b)
        self.name = name; self.V = vertices; self.A = arrows
        self.R = set(rels); self.sigma_v = sigma_v; self.fixed = set(fixed)
        self.sigma_a = {}
        # derive sigma on arrows: unique arrow with mapped endpoints... may be ambiguous; supply explicitly if needed
    def check_gentle(self):
        errs = []
        for v in self.V:
            ins = [a for a,(s,t) in self.A.items() if t==v]
            outs = [a for a,(s,t) in self.A.items() if s==v]
            if len(ins)>2 or len(outs)>2: errs.append(f"deg {v}")
        for a in self.A:
            zs = [b for b in self.A if (a,b) in self.R]
            nz = [b for b in self.A if self.A[a][1]==self.A[b][0] and (a,b) not in self.R]
            if len(zs)>1 or len(nz)>1: errs.append(f"succ {a}: z={zs} n={nz}")
            zp = [b for b in self.A if (b,a) in self.R]
            np_ = [b for b in self.A if self.A[b][1]==self.A[a][0] and (b,a) not in self.R]
            if len(zp)>1 or len(np_)>1: errs.append(f"pred {a}: z={zp} n={np_}")
        for (a,b) in self.R:
            if self.A[a][1]!=self.A[b][0]: errs.append(f"rel not composable {a},{b}")
        return errs

def legal_next(H, cur_letter):
    # letter: (arrow, +1) direct or (arrow, -1) inverse
    a, e = cur_letter
    res = []
    if e == +1:
        v = H.A[a][1]
        for b,(s,t) in H.A.items():
            if s == v and (a,b) in H.R: res.append((b,+1))      # dir-dir via relation
            if t == v and b != a: res.append((b,-1))            # dir-inv common target
    else:
        v = H.A[a][0]
        for b,(s,t) in H.A.items():
            if s == v and b != a: res.append((b,+1))            # inv-dir common source
            if t == v and (b,a) in H.R: res.append((b,-1))      # inv-inv via relation (reverse dir-dir)
    return res

def pos_vertex(H, letter):
    a,e = letter
    return H.A[a][0] if e==+1 else H.A[a][1]   # vertex BEFORE this letter

def enumerate_bands(H, maxlen):
    # cyclic sequences of letters, legal consecutively incl. wraparound, primitive, up to rotation+reversal
    letters = [(a,s) for a in H.A for s in (+1,-1)]
    seen = set()
    out = []
    def canon(word):
        cands = []
        for w in (word, tuple((a,-e) for (a,e) in reversed(word))):
            for i in range(len(w)):
                cands.append(w[i:]+w[:i])
        return min(cands)
    def rec(word):
        if len(word) > maxlen: return
        if len(word) >= 2 and len(word) % 2 == 0:
            # check cyclic closure legality
            if word[0] in legal_next(H, word[-1]):
                c = canon(tuple(word))
                if c not in seen:
                    seen.add(c)
                    # primitivity
                    n = len(word); prim = True
                    for d in range(1, n):
                        if n % d == 0 and d < n:
                            if all(word[i] == word[(i+d) % n] for i in range(n)): prim = False; break
                    if prim: out.append(tuple(word))
        if len(word) < maxlen:
            for nl in legal_next(H, word[-1]):
                # avoid immediate backtrack handled by rules (b != a for inv junctions); still avoid (a,+1)(a,-1)
                if nl[0] == word[-1][0] and nl[1] == -word[-1][1]: continue
                rec(word + [nl])
    for l in letters:
        rec([l])
    return out

def analyze(H, word):
    n = len(word)
    degs = [0]*n
    for i in range(1, n):
        degs[i] = degs[i-1] + (1 if word[i-1][1] == +1 else -1)
    # closure balance
    tot = degs[-1] + (1 if word[-1][1] == +1 else -1)
    if tot != 0: return None
    verts = [pos_vertex(H, word[i]) for i in range(n)]
    coeff = {}
    for v,d in zip(verts, degs):
        coeff[v] = coeff.get(v, 0) + (-1)**(d % 2)
    for v in H.fixed:
        if coeff.get(v, 0) != 0: return None
    for v in H.V:
        if v in H.fixed: continue
        if coeff.get(v, 0) != -coeff.get(H.sigma_v[v], 0): return None
    return dict(verts=verts, degs=degs, coeff=coeff)

def mk_B6(cross1=True, cross2=True):
    V = ["a1","b1","c1","a2","b2","c2","w1","w2"]
    A = {}
    for s,pr in (("1","'"),("2","''")):
        A["x"+s] = ("a"+s,"b"+s); A["y"+s] = ("b"+s,"c"+s); A["z"+s] = ("c"+s,"a"+s)
        A["p"+s] = ("c"+s,"w1");  A["q"+s] = ("w1","a"+s)
        A["r"+s] = ("b"+s,"w2");  A["s"+s] = ("w2","c"+s)
    R = []
    for s in ("1","2"):
        R += [("x"+s,"y"+s),("y"+s,"z"+s),("z"+s,"x"+s)]
        R += [("s"+s,"p"+s)]
    if cross1: R += [("p1","q2"),("p2","q1")]
    else:      R += [("p1","q1"),("p2","q2")]
    if cross2: R += [("r1","s2"),("r2","s1")]
    else:      R += [("r1","s1"),("r2","s2")]
    sv = {"a1":"a2","a2":"a1","b1":"b2","b2":"b1","c1":"c2","c2":"c1","w1":"w1","w2":"w2"}
    return Host(f"B6_c{int(cross1)}{int(cross2)}", V, A, R, sv, ["w1","w2"])

if __name__ == "__main__":
  MAXLEN = int(sys.argv[1]) if len(sys.argv)>1 else 12
  for c1 in (True,False):
    for c2 in (True,False):
        H = mk_B6(c1,c2)
        errs = H.check_gentle()
        if errs:
            print(H.name, "NOT GENTLE:", errs); continue
        bands = enumerate_bands(H, MAXLEN)
        hits = []
        for w in bands:
            r = analyze(H, w)
            if r: hits.append((w, r))
        print(H.name, f"gentle OK; bands<= {MAXLEN}: {len(bands)}; class-condition hits: {len(hits)}")
        for w,r in hits[:20]:
            ws = " ".join((a if e>0 else a+"~") for a,e in w)
            print("   HIT:", ws)
            print("        verts:", r["verts"], "degs:", r["degs"], "coeff:", {k:v for k,v in r["coeff"].items() if v})
