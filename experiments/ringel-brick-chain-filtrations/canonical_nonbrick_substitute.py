"""A canonical observation quotient requiring a non-brick test module.
QPA owns all algebra, module, Hom and submodule calculations.
Host Python performs finite formal-context/lattice arithmetic only.
"""
from pathlib import Path
import hashlib,importlib.metadata,itertools,json
import qpa
ROOT=Path(__file__).resolve().parents[2]
ARROWS=[("x",0,1),("y",1,0),("z",1,0),("t",1,1)]
DEFS=[{'name': 'M',
  'dim': [2, 3],
  'matrices': [[[0, 0, 0], [1, 0, 0]],
               [[1, 0], [0, 0], [0, 0]],
               [[0, 0], [0, 1], [0, 0]],
               [[0, 0, 1], [0, 0, 0], [0, 0, 0]]]},
 {'name': 'Sb', 'dim': [0, 1], 'matrices': [[[0]], [[0]], [[0]], [[0]]]},
 {'name': 'B',
  'dim': [2, 2],
  'matrices': [[[0, 0], [1, 0]], [[1, 0], [0, 0]], [[0, 0], [0, 1]], [[0, 0], [0, 0]]]},
 {'name': 'Sa', 'dim': [1, 0], 'matrices': [[[0]], [[0]], [[0]], [[0]]]},
 {'name': 'U',
  'dim': [1, 3],
  'matrices': [[[1, 0, 0]],
               [[0], [0], [0]],
               [[0], [1], [0]],
               [[0, 0, 1], [0, 0, 0], [0, 0, 0]]]},
 {'name': 'SaSb', 'dim': [1, 1], 'matrices': [[[0]], [[0]], [[0]], [[0]]]},
 {'name': 'Z',
  'dim': [1, 2],
  'matrices': [[[1, 0]], [[0], [0]], [[0], [1]], [[0, 0], [0, 0]]]},
 {'name': 'R',
  'dim': [1, 2],
  'matrices': [[[0, 0]], [[0], [1]], [[0], [0]], [[0, 0], [1, 0]]]},
 {'name': 'Dz', 'dim': [1, 1], 'matrices': [[[0]], [[0]], [[1]], [[0]]]},
 {'name': 'Pa',
  'dim': [2, 2],
  'matrices': [[[0, 0], [1, 0]], [[1, 0], [0, 0]], [[0, 0], [0, 0]], [[0, 1], [0, 0]]]},
 {'name': 'Dy', 'dim': [1, 1], 'matrices': [[[0]], [[1]], [[0]], [[0]]]},
 {'name': 'P', 'dim': [2, 1], 'matrices': [[[0], [1]], [[1, 0]], [[0, 0]], [[0]]]},
 {'name': 'J',
  'dim': [0, 2],
  'matrices': [[[0, 0]], [[0], [0]], [[0], [0]], [[0, 0], [1, 0]]]},
 {'name': 'E',
  'dim': [1, 2],
  'matrices': [[[1, 0]], [[0], [0]], [[0], [0]], [[0, 1], [0, 0]]]},
 {'name': 'Cx', 'dim': [1, 1], 'matrices': [[[1]], [[0]], [[0]], [[0]]]}]
NAMES=[d["name"] for d in DEFS]
INDEX={v:i for i,v in enumerate(NAMES)}
def construct(field):
    path=qpa.PathAlgebra(field,qpa.Quiver(["a","b"],
        [("a","b","x"),("b","a","y"),("b","a","z"),("b","b","t")]))
    x,y,z,t=[path.generator(s) for s in ["x","y","z","t"]]
    algebra=path.quotient([y*x,x*z,t*y,t*z,t*t])
    assert algebra.dimension()=="11"
    modules=[algebra.module_from_integer_matrices(d["dim"],
        [(name,mat) for (name,u,v),mat in zip(ARROWS,d["matrices"])
         if d["dim"][u] and d["dim"][v]]) for d in DEFS]
    assert not modules[0].annihilator()
    epsilon=modules[0].homomorphism_to(modules[0],
        [[[field.element(v) for v in row] for row in mat] for mat in
         [[[0,0],[0,0]],[[0,0,0],[0,0,1],[0,0,0]]]])
    assert not epsilon.image_module().is_zero
    assert epsilon.compose(epsilon).image_module().is_zero
    assert modules[INDEX["Pa"]].isomorphic_to(algebra.indecomposable_projectives()[0])
    return algebra,modules
def homs(mods):return [[len(m.hom_basis_to(n) or []) for n in mods] for m in mods]
def submodule_data(mods):
    def identify(v):
        if v.is_zero:return -1
        found=[i for i,m in enumerate(mods) if v.isomorphic_to(m)]
        assert len(found)==1
        return found[0]
    result=[]
    for i,m in enumerate(mods):
        incs=m.all_submodules().flattened
        row=[]
        for inc in incs:
            j=identify(inc.source);k=identify(inc.cokernel())
            row.append([j,k,not inc.source.hom_basis_to(inc.cokernel())])
        # Every actual submodule in this family has a distinct dimension vector.
        ds=[tuple([0,0] if j<0 else DEFS[j]["dim"]) for j,k,solid in row]
        assert len(ds)==len(set(ds))
        # Verify dimension-vector comparison really is actual submodule inclusion.
        bydim={tuple(inc.source.dimension_vector):inc for inc in incs}
        for v,w in itertools.product(ds,repeat=2):
            intersection=bydim[v].intersection(bydim[w])[2]
            assert (intersection.source.dimension_vector==list(v))==all(a<=b for a,b in zip(v,w))
        result.append(sorted(row))
    return result
a,mods=construct(qpa.Field.prime(2)); hom=homs(mods); subs=submodule_data(mods)
a5,mods5=construct(qpa.Field.prime(5))
assert hom==homs(mods5) and subs==submodule_data(mods5)
aq,modsq=construct(qpa.Field.rational())
assert hom==homs(modsq)
for d in DEFS:
    for mat in d["matrices"]:
        assert all(sum(row)<=1 for row in mat)
        assert all(sum(row[j] for row in mat)<=1 for j in range(len(mat[0]) if mat else 0))
assert hom[0][0]==2
assert [j for j,k,s in subs[0] if j>=0 and s]==[0,1,3,7,9]
assert [row for row in subs[0] if row[0]==INDEX["Sb"]]==[[1,2,True]]
n=len(mods);full=(1<<n)-1
rm=[sum(1<<j for j in range(n) if hom[i][j]==0) for i in range(n)]
lm=[sum(1<<i for i in range(n) if hom[i][j]==0) for j in range(n)]
def orth(s,masks):
    result=full
    while s:
        bit=s&-s;s-=bit;result&=masks[bit.bit_length()-1]
    return result
def close(s):return orth(orth(s,rm),lm)
concepts=[s for s in range(1<<n) if close(s)==s]
assert len(concepts)==10
brick_names=["Sa","Sb","Cx","Dy","Dz","B","E"]
brick_ids=[INDEX[v] for v in brick_names]
assert set(brick_ids)=={i for i in range(n) if hom[i][i]==1}
encode=lambda s:sum(1<<j for j,i in enumerate(brick_ids) if s>>i&1)
extended={encode(s):s for s in concepts}
assert len(extended)==10
ts=sorted(extended)
assert ts==[0,1,2,5,10,18,50,58,69,127]
def join(a,b):return encode(close(extended[a]|extended[b]))
def trace_id(t,i):
    available=[j for j,k,solid in subs[i] if j>=0 and extended[t]>>j&1]
    if not available:return -1
    j=max(available,key=lambda j:sum(DEFS[j]["dim"]))
    assert all(all(x<=y for x,y in zip(DEFS[k]["dim"],DEFS[j]["dim"])) for k in available)
    return j
trace_ids={t:[trace_id(t,i) for i in range(n)] for t in ts}
def trace(t,i):
    j=trace_ids[t][i];return [0,0] if j<0 else DEFS[j]["dim"]
covers=[]
for a,b in itertools.product(ts,repeat=2):
    if a!=b and a&b==a and not any(a!=c!=b and a&c==a and c&b==c for c in ts):
        labels=[j for j,i in enumerate(brick_ids) if extended[b]>>i&1 and orth(extended[a],rm)>>i&1]
        assert len(labels)==1
        covers.append([a,b,labels[0]])
bM=sorted({label for a,b,label in covers if trace_ids[a][0]!=trace_ids[b][0]})
assert bM==[0,1,3,4,5,6]
part={t:1 if t==5 else t for t in ts}
for a,b,c in itertools.product(ts,repeat=3):
    if part[a]==part[b]:
        assert part[a&c]==part[b&c] and part[join(a,c)]==part[join(b,c)]
assert trace(1,0)==trace(5,0)==[1,0]
assert trace(1,INDEX["B"])==[1,0] and trace(5,INDEX["B"])==[2,1]
retained=sorted({label for a,b,label in covers if part[a]!=part[b]})
assert retained==bM
test_names=["M","Sa","Sb","Dy","Dz","E"]
test_ids=[INDEX[v] for v in test_names]
def observation(t):return tuple(x for i in test_ids for x in trace(t,i))
for a,b in itertools.product(ts,repeat=2):
    assert (observation(a)==observation(b))==(part[a]==part[b])
    assert (part[a&b]==part[a])==all(x<=y for x,y in zip(observation(a),observation(b)))
assert all(bool(extended[t]>>INDEX["M"]&1)==bool(extended[t]>>INDEX["B"]&1) for t in ts)
compatible=[j for j,i in enumerate(brick_ids) if trace(1,i)==trace(5,i)]
assert compatible==[0,1,3,4,6]
assert all(j==5 or sum(DEFS[brick_ids[j]]["dim"])<=3 for j in retained)
# Every compatible retained brick is constant on the retained B cover.
assert all(trace(18,brick_ids[j])==trace(50,brick_ids[j]) for j in compatible)
out=dict(backend="source-faithful qpa-rust",qpa_version=importlib.metadata.version("qpa-rust"),
    fields=["GF(2)","GF(5)","Q"],algebra_dimension=11,
    quiver=[["a","b","x"],["b","a","y"],["b","a","z"],["b","b","t"]],
    zero_relations=["yx","xz","ty","tz","tt"],right_modules=True,
    definitions=DEFS,hom=hom,submodules_and_quotients=subs,
    all_partial_permutation_matrices=True,brick_names=brick_names,
    shadow_masks=ts,extended_masks=extended,covers=covers,
    trace_ids=trace_ids,quotient_partition=part,quotient_size=9,
    M_is_faithful=True,M_endomorphism_algebra_dual_numbers=True,
    module_M_raw_parts=len({tuple(trace(t,0)) for t in ts}),
    M_filtration_labels=[brick_names[j] for j in bM],
    retained_bricks=[brick_names[j] for j in retained],
    incompatible_retained_brick="B",contracted_internal_label="Cx",
    exact_completion=test_names,congruence_triples_checked=1000,
    exact_completion_order_pairs_checked=100,
    compatible_retained_bricks=[brick_names[j] for j in compatible],
    all_compatible_bricks_fail_retained_B_cover=True,
    torsion_classes_of_M_and_B_equal_on_shadow=True)
dest=ROOT/"data/ringel-brick-chain-filtrations/canonical_nonbrick_substitute.json"
dest.write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({k:out[k] for k in ["algebra_dimension","shadow_masks","quotient_size","module_M_raw_parts","M_filtration_labels","retained_bricks","exact_completion"]},indent=2))
print("sha256",hashlib.sha256(dest.read_bytes()).hexdigest())

