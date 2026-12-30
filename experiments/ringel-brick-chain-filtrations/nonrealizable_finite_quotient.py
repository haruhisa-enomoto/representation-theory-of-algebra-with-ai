"""Exact eight-element quotient that no finite-module evaluation realizes.
Module calculations use source-faithful QPA; lattice calculations use finite sets.
The general non-realizability proof is in the accompanying research note.
"""
from pathlib import Path
import hashlib, importlib.metadata, itertools, json, platform
import qpa
ROOT=Path(__file__).resolve().parents[2]
NAMES=["Sa","Sb","Cx","Dy","Dz","B","P","Z"]
# For each uniserial, the nonzero submodules in increasing order.
PREFIX=[[0],[1],[1,2],[0,3],[0,4],[0,3,6,5],[0,3,6],[1,2,7]]
def module_data(field):
    path=qpa.PathAlgebra(field,qpa.Quiver(["a","b"],[("a","b","x"),("b","a","y"),("b","a","z")]))
    x,y,z=[path.generator(s) for s in ["x","y","z"]]
    algebra=path.quotient([y*x,x*z])
    assert algebra.dimension()=="8"
    sa,sb=algebra.simple_modules()
    def mod(d,x,y,z):
        return algebra.module_from_integer_matrices(d,[("x",x),("y",y),("z",z)])
    cx=mod([1,1],[[1]],[[0]],[[0]])
    dy=mod([1,1],[[0]],[[1]],[[0]])
    dz=mod([1,1],[[0]],[[0]],[[1]])
    b=mod([2,2],[[0,0],[1,0]],[[1,0],[0,0]],[[0,0],[0,1]])
    p=mod([2,1],[[0],[1]],[[1,0]],[[0,0]])
    z=mod([1,2],[[1,0]],[[0],[0]],[[0],[1]])
    mods=[sa,sb,cx,dy,dz,b,p,z]
    hom=[[len(m.hom_basis_to(n) or []) for n in mods] for m in mods]
    assert [hom[i][i] for i in range(8)]==[1,1,1,1,1,1,2,2]
    # Every radical layer is simple, hence each listed module is uniserial.
    series=[m.radical_series() for m in mods]
    assert all(all(sum(layer)==1 for layer in chain) for chain in series)
    cuts=[]
    for i,m in enumerate(mods):
        inc=m.identity(); observed=[]
        while not inc.source.is_zero:
            u=inc.source
            candidates=[j for j,n in enumerate(mods) if u.isomorphic_to(n)]
            assert len(candidates)==1,(i,candidates)
            j=candidates[0]; observed.append(j)
            quotient=inc.cokernel()
            if quotient.is_zero: quotient_id=None
            else:
                candidates=[j for j,n in enumerate(mods) if quotient.isomorphic_to(n)]
                assert len(candidates)==1,(i,candidates)
                quotient_id=candidates[0]
            assert not u.hom_basis_to(quotient)
            cuts.append([i,j,quotient_id])
            inc=u.radical_inclusion().compose(inc)
        assert observed==list(reversed(PREFIX[i])),(i,observed)
    assert p.isomorphic_to(algebra.indecomposable_projectives()[0])
    return dict(hom=hom,radical_series=series,solid_cuts=cuts,dimensions=[m.dimension_vector for m in mods])
data=module_data(qpa.Field.rational())
check5=module_data(qpa.Field.prime(5))
assert data==check5
hom=data["hom"]
def ids(s,n=8):return [i for i in range(n) if s>>i&1]
def right(s):return sum(1<<j for j in range(8) if all(hom[i][j]==0 for i in ids(s)))
def left(s):return sum(1<<i for i in range(8) if all(hom[i][j]==0 for j in ids(s)))
def close(s):return left(right(s))
concepts=[s for s in range(256) if close(s)==s]
assert len(concepts)==9
# P belongs to T iff Cx does; Z belongs iff Dz does.
for t in concepts:
    assert bool(t&64)==bool(t&4)
    assert bool(t&128)==bool(t&16)
ts=[t&63 for t in concepts]
assert len(set(ts))==9
ts=sorted(ts); ext={t&63:t for t in concepts}; ix={t:i for i,t in enumerate(ts)}
def join(a,b):return close(ext[a]|ext[b])&63
def trace(t,i):
    active=[j for j in PREFIX[i] if ext[t]>>j&1]
    return 0 if not active else sum(data["dimensions"][active[-1]])
traces={t:[trace(t,i) for i in range(8)] for t in ts}
# Inclusion of submodules is exactly length comparison for these uniserials.
for a,b in itertools.product(ts,repeat=2):
    assert (a&b==a)==all(x<=y for x,y in zip(traces[a],traces[b]))
covers=[]
for a,b in itertools.product(ts,repeat=2):
    if a!=b and a&b==a and not any(a!=c!=b and a&c==a and c&b==c for c in ts):
        label=ids(ext[b]&right(ext[a]))
        assert len(label)==1 and label[0]<6
        covers.append([a,b,label[0]])
# Collapse the single interior cover 1<5 of the separate chain.
partition={t:(1 if t==5 else t) for t in ts}
for a,b,c in itertools.product(ts,repeat=3):
    if partition[a]==partition[b]:
        assert partition[a&c]==partition[b&c]
        assert partition[join(a,c)]==partition[join(b,c)]
retained=sorted({label for a,b,label in covers if partition[a]!=partition[b]})
assert retained==[0,1,3,4,5] and len(set(partition.values()))==8
assert traces[1][5]==1 and traces[5][5]==3
assert partition[18]!=partition[50] and traces[18][5]==0 and traces[50][5]==4
# All 2^5 sums of retained bricks fail even to give the eight-class kernel.
realizing=[]
for mask in range(64):
    if mask&4:continue
    keys={t:tuple(traces[t][i] for i in ids(mask,6)) for t in ts}
    if all((keys[a]==keys[b])==(partition[a]==partition[b]) for a,b in itertools.product(ts,repeat=2)):
        realizing.append(mask)
assert realizing==[]
out=dict(field="Q",cross_check_field="GF(5)",backend="source-faithful qpa-rust",
         qpa_version=importlib.metadata.version("qpa-rust"),python=platform.python_version(),
         algebra_dimension=8,quiver=[["a","b","x"],["b","a","y"],["b","a","z"]],
         zero_relations=[["y","x"],["x","z"]],names=NAMES,prefixes=PREFIX,
         **data,concepts_on_eight_modules=concepts,brick_shadow_masks=ts,covers=covers,
         trace_lengths={str(t):v for t,v in traces.items()},
         quotient_partition={str(t):v for t,v in partition.items()},
         retained_bricks=retained,quotient_size=8,all_729_congruence_triples_pass=True,
         retained_brick_sums_tested=32,realizing_brick_sums=realizing,
         incompatible_pair=[1,5],retained_B_cover=[18,50])
dest=ROOT/"data/ringel-brick-chain-filtrations/nonrealizable_finite_quotient.json"
dest.write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({k:out[k] for k in ["algebra_dimension","brick_shadow_masks","quotient_size","retained_bricks","incompatible_pair","retained_B_cover","qpa_version"]}))
print("sha256",hashlib.sha256(dest.read_bytes()).hexdigest())
