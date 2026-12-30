"""One fixed symmetric witness; QPA module operations, finite host lattice arithmetic."""
from pathlib import Path
import hashlib,importlib.metadata,itertools,json
import qpa
ROOT=Path(__file__).resolve().parents[2]
ARROWS=[("x",0,1),("y",1,0),("z",1,0),("s",0,0),("t",1,1)]
DEFS=[{'name': 'M',
  'dim': [3, 3],
  'matrices': [[[0, 0, 0], [1, 0, 0], [0, 0, 0]],
               [[1, 0, 0], [0, 0, 0], [0, 0, 0]],
               [[0, 0, 0], [0, 1, 0], [0, 0, 0]],
               [[0, 0, 0], [0, 0, 0], [0, 1, 0]],
               [[0, 0, 1], [0, 0, 0], [0, 0, 0]]]},
 {'name': 'Sb', 'dim': [0, 1], 'matrices': [[[0]], [[0]], [[0]], [[0]], [[0]]]},
 {'name': 'M_Sb',
  'dim': [3, 2],
  'matrices': [[[0, 0], [1, 0], [0, 0]],
               [[1, 0, 0], [0, 0, 0]],
               [[0, 0, 0], [0, 1, 0]],
               [[0, 0, 0], [0, 0, 0], [0, 1, 0]],
               [[0, 0], [0, 0]]]},
 {'name': 'Sa', 'dim': [1, 0], 'matrices': [[[0]], [[0]], [[0]], [[0]], [[0]]]},
 {'name': 'M_Sa',
  'dim': [2, 3],
  'matrices': [[[1, 0, 0], [0, 0, 0]],
               [[0, 0], [0, 0], [0, 0]],
               [[0, 0], [1, 0], [0, 0]],
               [[0, 0], [1, 0]],
               [[0, 0, 1], [0, 0, 0], [0, 0, 0]]]},
 {'name': 'SaSb', 'dim': [1, 1], 'matrices': [[[0]], [[0]], [[0]], [[0]], [[0]]]},
 {'name': 'M_SaSb',
  'dim': [2, 2],
  'matrices': [[[1, 0], [0, 0]],
               [[0, 0], [0, 0]],
               [[0, 0], [1, 0]],
               [[0, 0], [1, 0]],
               [[0, 0], [0, 0]]]},
 {'name': 'R',
  'dim': [1, 2],
  'matrices': [[[0, 0]], [[0], [1]], [[0], [0]], [[0]], [[0, 0], [1, 0]]]},
 {'name': 'M_R',
  'dim': [2, 1],
  'matrices': [[[0], [0]], [[0, 0]], [[1, 0]], [[0, 0], [1, 0]], [[0]]]},
 {'name': 'P',
  'dim': [2, 2],
  'matrices': [[[0, 0], [1, 0]],
               [[1, 0], [0, 0]],
               [[0, 0], [0, 0]],
               [[0, 0], [0, 0]],
               [[0, 1], [0, 0]]]},
 {'name': 'L',
  'dim': [2, 3],
  'matrices': [[[0, 0, 0], [1, 0, 0]],
               [[1, 0], [0, 0], [0, 0]],
               [[0, 0], [0, 0], [0, 1]],
               [[0, 0], [0, 0]],
               [[0, 1, 0], [0, 0, 0], [0, 0, 0]]]},
 {'name': 'K',
  'dim': [3, 2],
  'matrices': [[[0, 0], [1, 0], [0, 0]],
               [[1, 0, 0], [0, 0, 0]],
               [[0, 0, 0], [0, 0, 0]],
               [[0, 0, 0], [0, 0, 0], [0, 1, 0]],
               [[0, 1], [0, 0]]]},
 {'name': 'Dy', 'dim': [1, 1], 'matrices': [[[0]], [[1]], [[0]], [[0]], [[0]]]},
 {'name': 'P_Sb',
  'dim': [2, 1],
  'matrices': [[[0], [1]], [[1, 0]], [[0, 0]], [[0, 0], [0, 0]], [[0]]]},
 {'name': 'B',
  'dim': [2, 2],
  'matrices': [[[0, 0], [1, 0]],
               [[1, 0], [0, 0]],
               [[0, 0], [0, 1]],
               [[0, 0], [0, 0]],
               [[0, 0], [0, 0]]]},
 {'name': 'K_Sb',
  'dim': [3, 1],
  'matrices': [[[0], [1], [0]],
               [[1, 0, 0]],
               [[0, 0, 0]],
               [[0, 0, 0], [0, 0, 0], [0, 1, 0]],
               [[0]]]},
 {'name': 'Jt',
  'dim': [0, 2],
  'matrices': [[[0, 0]], [[0], [0]], [[0], [0]], [[0]], [[0, 0], [1, 0]]]},
 {'name': 'E',
  'dim': [1, 2],
  'matrices': [[[1, 0]], [[0], [0]], [[0], [0]], [[0]], [[0, 1], [0, 0]]]},
 {'name': 'L_Sa',
  'dim': [1, 3],
  'matrices': [[[1, 0, 0]],
               [[0], [0], [0]],
               [[0], [0], [1]],
               [[0]],
               [[0, 1, 0], [0, 0, 0], [0, 0, 0]]]},
 {'name': 'G',
  'dim': [2, 2],
  'matrices': [[[1, 0], [0, 0]],
               [[0, 0], [0, 0]],
               [[0, 0], [0, 0]],
               [[0, 0], [1, 0]],
               [[0, 1], [0, 0]]]},
 {'name': 'Cx', 'dim': [1, 1], 'matrices': [[[1]], [[0]], [[0]], [[0]], [[0]]]},
 {'name': 'L_SaSb',
  'dim': [1, 2],
  'matrices': [[[1, 0]], [[0], [0]], [[0], [1]], [[0]], [[0, 0], [0, 0]]]},
 {'name': 'F',
  'dim': [2, 1],
  'matrices': [[[1], [0]], [[0, 0]], [[0, 0]], [[0, 0], [1, 0]], [[0]]]},
 {'name': 'Dz', 'dim': [1, 1], 'matrices': [[[0]], [[0]], [[1]], [[0]], [[0]]]},
 {'name': 'Js',
  'dim': [2, 0],
  'matrices': [[[0], [0]], [[0, 0]], [[0, 0]], [[0, 0], [1, 0]], [[0]]]}]

NAMES=[d["name"] for d in DEFS];INDEX={v:i for i,v in enumerate(NAMES)}
def construct(field):
    path=qpa.PathAlgebra(field,qpa.Quiver(["a","b"],
        [("a","b","x"),("b","a","y"),("b","a","z"),("a","a","s"),("b","b","t")]))
    x,y,z,s,t=[path.generator(v) for v in ["x","y","z","s","t"]]
    algebra=path.quotient([y*x,x*z,t*y,t*z,t*t,y*s,z*s,s*s])
    assert algebra.dimension()=="15"
    mods=[algebra.module_from_integer_matrices(d["dim"],
        [(name,mat) for (name,u,v),mat in zip(ARROWS,d["matrices"])
         if d["dim"][u] and d["dim"][v]]) for d in DEFS]
    assert not mods[0].annihilator()
    eps=[]
    for vertex in [0,1]:
        matrices=[[[0]*3 for _ in range(3)] for _ in range(2)]
        matrices[vertex][2 if vertex==0 else 1][0 if vertex==0 else 2]=1
        eps.append(mods[0].homomorphism_to(mods[0],
            [[[field.element(v) for v in row] for row in mat] for mat in matrices]))
    assert all(not f.image_module().is_zero for f in eps)
    assert all(f.compose(g).image_module().is_zero for f,g in itertools.product(eps,repeat=2))
    # D followed by vertex swap and y/z, s/t swap.
    def transpose(mat):return [list(v) for v in zip(*mat)]
    for i in [0,14,20]:
        d=DEFS[i];dual_dim=d["dim"][::-1]
        mats=[transpose(d["matrices"][j]) for j in [0,2,1,4,3]]
        dual=algebra.module_from_integer_matrices(dual_dim,
            [(name,mat) for (name,u,v),mat in zip(ARROWS,mats) if dual_dim[u] and dual_dim[v]])
        assert dual.isomorphic_to(mods[i])
    return mods
def homs(mods):return [[len(m.hom_basis_to(n) or []) for n in mods] for m in mods]
def submodule_data(mods):
    def identify(v):
        if v.is_zero:return -1
        found=[i for i,m in enumerate(mods) if v.isomorphic_to(m)]
        assert len(found)==1
        return found[0]
    result=[];pairs=0
    for m in mods:
        incs=m.all_submodules().flattened
        row=[[identify(inc.source),identify(inc.cokernel()),
              not inc.source.hom_basis_to(inc.cokernel())] for inc in incs]
        ds=[tuple(inc.source.dimension_vector) for inc in incs]
        assert len(ds)==len(set(ds))
        for v,w in itertools.product(incs,repeat=2):
            inter=v.intersection(w)[2].source.dimension_vector
            assert (inter==v.source.dimension_vector)==all(a<=b for a,b in zip(v.source.dimension_vector,w.source.dimension_vector))
            pairs+=1
        result.append(sorted(row))
    return result,pairs
mods=construct(qpa.Field.prime(2));hom=homs(mods);subs,subpairs=submodule_data(mods)
mods5=construct(qpa.Field.prime(5))
assert hom==homs(mods5) and (subs,subpairs)==submodule_data(mods5)
assert hom==homs(construct(qpa.Field.rational()))
assert hom[0][0]==3
for d in DEFS:
    for mat in d["matrices"]:
        assert all(sum(row)<=1 for row in mat)
        assert all(sum(row[j] for row in mat)<=1 for j in range(len(mat[0])))
n=len(DEFS);full=(1<<n)-1
rm=[sum(1<<j for j in range(n) if hom[i][j]==0) for i in range(n)]
lm=[sum(1<<i for i in range(n) if hom[i][j]==0) for j in range(n)]
def orth(s,masks):
    r=full
    while s:
        b=s&-s;s-=b;r&=masks[b.bit_length()-1]
    return r
def close(s):return orth(orth(s,rm),lm)
concepts={close(0)};pending=list(concepts)
while pending:
    u=pending.pop()
    for i in range(n):
        v=close(u|(1<<i))
        if v not in concepts:concepts.add(v);pending.append(v)
    assert len(concepts)<200
assert len(concepts)==13
brick_names=["Sa","Sb","Cx","Dy","Dz","B","E","F","G"]
brick_ids=[INDEX[v] for v in brick_names]
assert set(brick_ids)=={i for i in range(n) if hom[i][i]==1}
def encode(t):return sum(1<<j for j,i in enumerate(brick_ids) if t>>i&1)
extended={encode(t):t for t in concepts};ts=sorted(extended)
assert len(ts)==13
def join(a,b):return encode(close(extended[a]|extended[b]))
def trace(t,i):
    ids=[j for j,k,solid in subs[i] if j>=0 and extended[t]>>j&1]
    if not ids:return -1
    j=max(ids,key=lambda j:sum(DEFS[j]["dim"]))
    assert all(all(a<=b for a,b in zip(DEFS[k]["dim"],DEFS[j]["dim"])) for k in ids)
    return j
tr={t:[trace(t,i) for i in range(n)] for t in ts}
covers=[]
for a,b in itertools.product(ts,repeat=2):
    if a!=b and a&b==a and not any(a!=c!=b and a&c==a and c&b==c for c in ts):
        lab=[j for j,i in enumerate(brick_ids) if extended[b]>>i&1 and orth(extended[a],rm)>>i&1]
        assert len(lab)==1
        covers.append([a,b,lab[0]])
part={t:(1 if t in [1,129,133] else 385 if t in [385,389,453] else t) for t in ts}
for a,b,c in itertools.product(ts,repeat=3):
    if part[a]==part[b]:
        assert part[a&c]==part[b&c] and part[join(a,c)]==part[join(b,c)]
        assert tr[a][0]==tr[b][0]
retained={j for a,b,j in covers if part[a]!=part[b]}
changing={j for a,b,j in covers if tr[a][0]!=tr[b][0]}
assert retained==changing=={0,1,3,4,5,8}
test_names=["M","Sa","Sb","Dy","Dz","G"];test=[INDEX[v] for v in test_names]
def dim(i):return [0,0] if i<0 else DEFS[i]["dim"]
def obs(t):return tuple(v for i in test for v in dim(tr[t][i]))
for a,b in itertools.product(ts,repeat=2):
    assert (obs(a)==obs(b))==(part[a]==part[b])
    assert (part[a&b]==part[a])==all(x<=y for x,y in zip(obs(a),obs(b)))
compatible=[i for i in brick_ids if all(tr[a][i]==tr[b][i] for a,b in itertools.product(ts,repeat=2) if part[a]==part[b])]
assert [NAMES[i] for i in compatible]==["Sa","Sb","Dy","Dz","G"]
assert all(tr[18][i]==tr[50][i] for i in compatible)
assert hom[INDEX["Sb"]][INDEX["B"]]==hom[INDEX["Dz"]][INDEX["B"]]==0
out=dict(backend="source-faithful qpa-rust",qpa_version=importlib.metadata.version("qpa-rust"),
    fields=["GF(2)","GF(5)","Q"],algebra_dimension=15,right_modules=True,
    quiver=[["a","b","x"],["b","a","y"],["b","a","z"],["a","a","s"],["b","b","t"]],
    zero_relations=["yx","xz","ty","tz","tt","ys","zs","ss"],
    definitions=DEFS,hom=hom,submodules_and_quotients=subs,submodule_order_pairs_per_field=subpairs,
    brick_names=brick_names,shadow_masks=ts,extended_masks=extended,covers=covers,
    trace_ids=tr,quotient_partition=part,quotient_size=9,
    M_faithful=True,M_end_dimension=3,M_radical_square_zero=True,
    self_dual_modules=["M","B","Cx"],exact_completion=test_names,
    retained_bricks=[brick_names[j] for j in sorted(retained)],
    compatible_bricks=[NAMES[i] for i in compatible],
    congruence_triples_checked=13**3,exact_completion_order_pairs_checked=13**2)
dest=ROOT/"data/ringel-brick-chain-filtrations/two_sided_substitute_obstruction.json"
dest.write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({k:out[k] for k in ["algebra_dimension","shadow_masks","quotient_size","submodule_order_pairs_per_field","retained_bricks","exact_completion"]},indent=2))
print("sha256",hashlib.sha256(dest.read_bytes()).hexdigest())
