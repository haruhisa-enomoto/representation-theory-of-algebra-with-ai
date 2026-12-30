"""Ladder test on the hard Klein example: is Omega^{i+4} S1 an extension of
Omega^i S1 by a module with no S1 in its top (and no marked Ext)?"""
import itertools, sys
import qpa
sys.path.insert(0, __file__.rsplit("/",1)[0])
from klein_worker import OPTIONS, BASE

def as_int(v):
    v = v() if callable(v) else v
    return int(str(v))
def dim_vec(m):
    dv = m.dimension_vector; dv = dv() if callable(dv) else dv
    return [int(str(t)) for t in dv]
def call(f):
    return f() if callable(f) else f

opts = [o for o in sys.argv[1].split(",") if o]
shift = int(sys.argv[2]) if len(sys.argv) > 2 else 4
ba = "noba" not in opts; opts=[o for o in opts if o!="noba"]
field = qpa.Field.prime(2)
quiver = qpa.Quiver.indexed(2, [(1,1,"x"),(2,2,"s"),(2,2,"t"),(1,2,"a"),(2,1,"b")])
parent = qpa.PathAlgebra(field, quiver)
x,s,t,a,b = (parent.generator(n) for n in "xstab")
rels = [r(x,s,t,a,b) for r in BASE] + ([b*a] if ba else []) + [OPTIONS[o](x,s,t,a,b) for o in opts]
A = parent.quotient(rels)
S1 = list(A.simple_modules())[0]
syz=[S1]; M=S1
for i in range(shift+5):
    M=M.first_syzygy(); syz.append(M)
for i in range(1, 5):
    src, tgt = syz[i+shift], syz[i]
    hb = src.hom_basis_to(tgt); hb = call(hb)
    basis = list(call(hb.basis)) if hasattr(hb,'basis') else list(hb)
    print(f"i={i}: dim N_{i+shift}={dim_vec(src)}, dim N_{i}={dim_vec(tgt)}, dim Hom={len(basis)}")
    found=False
    for r in range(1, len(basis)+1):
        for combo in itertools.combinations(basis, r):
            f = combo[0]
            for g in combo[1:]:
                f = f.add(g) if callable(getattr(f,'add',None)) else f + g
            if bool(call(f.is_surjective)):
                K = call(f.kernel)
                tp = call(K.top)
                tv = dim_vec(tp)
                # marked Ext of K up to degree 6
                marked=[]
                KK=K
                for j in range(6):
                    tt=call(KK.top); marked.append(dim_vec(tt)[0]); KK=KK.first_syzygy()
                print(f"   surjection found (rank {r}): kernel dimvec {dim_vec(K)}, top {tv}, Ext^j(K,S1) j<6: {marked}, K projective: {bool(call(K.is_projective))}")
                found=True
                break
        if found: break
    if not found:
        print("   no surjection N_{i+shift} -> N_i")
