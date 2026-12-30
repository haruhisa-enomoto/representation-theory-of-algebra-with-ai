"""Focused QPA and finite-certificate checks for canonical realization."""
from pathlib import Path
import hashlib,importlib.metadata,itertools,json
import qpa
ROOT=Path(__file__).resolve().parents[2]
def module_check(field):
    path=qpa.PathAlgebra(field,qpa.Quiver(["a","b"],[("a","b","x"),("b","a","y"),("b","a","z")]))
    x,y,z=[path.generator(s) for s in ["x","y","z"]]
    algebra=path.quotient([y*x,x*z])
    sa,sb=algebra.simple_modules()
    b=algebra.module_from_integer_matrices([2,2],
        [("x",[[0,0],[1,0]]),("y",[[1,0],[0,0]]),("z",[[0,0],[0,1]])])
    pc=b.projective_cover(); ie=b.injective_envelope()
    assert pc.range.isomorphic_to(b) and ie.source.isomorphic_to(b)
    assert pc.kernel().isomorphic_to(sa)
    assert ie.cokernel().isomorphic_to(sb)
    assert pc.source.isomorphic_to(algebra.indecomposable_projectives()[1])
    assert ie.range.isomorphic_to(algebra.indecomposable_injectives()[0])
    out=dict(hom_simple_to_B=[len(s.hom_basis_to(b) or []) for s in [sa,sb]],
        hom_B_to_simple=[len(b.hom_basis_to(s) or []) for s in [sa,sb]],
        ext_B_simple=[b.ext1(s).dimension for s in [sa,sb]],
        ext_simple_B=[s.ext1(b).dimension for s in [sa,sb]],
        ext_B_B=b.ext1(b).dimension,
        projective_cover_dimension=pc.source.dimension_vector,
        injective_envelope_dimension=ie.range.dimension_vector,
        projective_cover_kernel=pc.kernel().dimension_vector,
        injective_envelope_cokernel=ie.cokernel().dimension_vector,
        end_projective_cover=len(pc.source.hom_basis_to(pc.source) or []),
        end_injective_envelope=len(ie.range.hom_basis_to(ie.range) or []))
    assert out["hom_simple_to_B"]==[1,0] and out["hom_B_to_simple"]==[0,1]
    assert out["ext_B_simple"]==[1,0] and out["ext_simple_B"]==[0,1]
    assert out["ext_B_B"]==0 and out["end_projective_cover"]==out["end_injective_envelope"]==2
    return out
q=module_check(qpa.Field.rational())
assert q==module_check(qpa.Field.prime(5))
source=ROOT/"data/ringel-brick-chain-filtrations/nonrealizable_finite_quotient.json"
raw=source.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="f082a3418b9c12b737722391c609da0ffa7fb5d9d06875517161e454bec627a1"
d=json.loads(raw);ts=d["brick_shadow_masks"]
def join(a,b):return min((t for t in ts if t&(a|b)==a|b),key=int.bit_count)
def obs(t,ids):return tuple(d["trace_lengths"][str(t)][i] for i in ids)
old={t:obs(t,[2,3]) for t in ts}
new={t:obs(t,[0,1,2,3]) for t in ts}
assert len(set(old.values()))==len(set(new.values()))==6
assert all((old[a]==old[b])==(new[a]==new[b]) for a,b in itertools.product(ts,repeat=2))
for a,b,c in itertools.product(ts,repeat=3):
    if old[a]==old[b]:
        assert old[a&c]==old[b&c] and old[join(a,c)]==old[join(b,c)]
# The original inclusion order fails; the added simples repair it without splitting a fiber.
assert all(x<=y for x,y in zip(old[1],old[10])) and old[1&10]!=old[1]
for a,b in itertools.product(ts,repeat=2):
    assert (new[a&b]==new[a])==all(x<=y for x,y in zip(new[a],new[b]))
reps=sorted({min(t for t in ts if old[t]==v) for v in old.values()})
uppers=[t for t in reps if all(x<=y for x,y in zip(old[1],old[t]))
        and all(x<=y for x,y in zip(old[2],old[t]))]
minimal=[t for t in uppers if not any(u!=t and all(x<=y for x,y in zip(old[u],old[t])) for u in uppers)]
assert minimal==[5,10]
assert obs(0,[5])==obs(2,[5])==(0,)
assert join(0,1)==1 and join(2,1)==63
assert obs(1,[5])==(1,) and obs(63,[5])==(4,)
canonical=ROOT/"data/ringel-brick-chain-filtrations/minimal_torsion_observation.json"
raw2=canonical.read_bytes()
assert hashlib.sha256(raw2).hexdigest()=="80ccd3c51d027ed97697aec117ebdfe9be34e76c92ff0500c2dffd357cfa67f1"
c=json.loads(raw2); supports={r["mask"]:r for r in c["supports"]}
assert [len(set(supports[m]["canonical_partition"])) for m in [4,8,12]]==[5,5,6]
out=dict(backend="source-faithful qpa-rust",qpa_version=importlib.metadata.version("qpa-rust"),
    fields=["Q","GF(5)"],right_modules=True,zero_relations=["yx","xz"],
    module_check=q,source_sha256=hashlib.sha256(raw).hexdigest(),
    canonical_source_sha256=hashlib.sha256(raw2).hexdigest(),
    six_class_congruence_triples_checked=729,
    same_kernel_before_and_after_adding_simples=True,
    old_order_failure=dict(lower_shadow=1,upper_shadow=10,lower_trace=list(old[1]),upper_trace=list(old[10])),
    old_two_minimal_upper_bounds=minimal,
    completed_order_pairs_checked=81,
    component_canonical_sizes=[5,5],direct_sum_canonical_size=6,
    B_context_witness=dict(input_shadows=[0,2],equal_trace=0,join_with_shadow=1,
        resulting_shadows=[1,63],different_trace_lengths=[1,4]))
dest=ROOT/"data/ringel-brick-chain-filtrations/canonical_realization_boundary.json"
dest.write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
print("sha256",hashlib.sha256(dest.read_bytes()).hexdigest())
