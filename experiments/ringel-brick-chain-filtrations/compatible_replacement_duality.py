"""Focused self-check and duality checks on the existing exact certificate."""
from pathlib import Path
import hashlib,itertools,json
ROOT=Path(__file__).resolve().parents[2]
source=ROOT/"data/ringel-brick-chain-filtrations/canonical_nonbrick_substitute.json"
raw=source.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="7a95765ab8fb8dda4930b0cd71932e4fe2a0daa915c9ad843523c18d6206e377"
d=json.loads(raw);defs=d["definitions"];names=[v["name"] for v in defs];ix={v:i for i,v in enumerate(names)}
hom=d["hom"];subs=d["submodules_and_quotients"];ts=d["shadow_masks"]
tr={int(t):v for t,v in d["trace_ids"].items()}
part={int(t):v for t,v in d["quotient_partition"].items()}
test=[ix[v] for v in d["exact_completion"]]
brick_ids=[ix[v] for v in d["brick_names"]]
retained=[j for j,v in enumerate(d["brick_names"]) if v in d["retained_bricks"]]
def dim(i):return [0,0] if i<0 else defs[i]["dim"]
def observation(t,dual=False):
    if dual:return tuple(a-b for i in test for a,b in zip(dim(i),dim(tr[t][i])))
    return tuple(v for i in test for v in dim(tr[t][i]))
for a,b in itertools.product(ts,repeat=2):
    assert (observation(a)==observation(b))==(part[a]==part[b])
    assert (part[a&b]==part[a])==all(x<=y for x,y in zip(observation(a),observation(b)))
    assert (observation(a,True)==observation(b,True))==(part[a]==part[b])
    assert (part[a&b]==part[b])==all(x<=y for x,y in zip(observation(a,True),observation(b,True)))
compatible=[i for i in brick_ids if tr[1][i]==tr[5][i]]
assert [names[i] for i in compatible]==["Sa","Sb","Dy","Dz","E"]
# This coordinatewise identity applies to every finite multiplicity, not just bounded supports.
assert all(tr[18][i]==tr[50][i] for i in compatible)
assert part[18]!=part[50]
# Retained full/zero separation, and all 2^6 choices of side.
for a,b in itertools.product(ts,repeat=2):
    if part[a&b]!=part[a]:
        assert any(a>>j&1 and tr[b][brick_ids[j]]<0 for j in retained)
for choice in range(1<<len(retained)):
    def thresholds(t):
        return tuple(int(tr[t][brick_ids[j]]>=0) if choice>>r&1 else int(bool(t>>j&1))
                     for r,j in enumerate(retained))
    for a,b in itertools.product(ts,repeat=2):
        assert (thresholds(a)==thresholds(b))==(part[a]==part[b])
        assert (part[a&b]==part[a])==all(x<=y for x,y in zip(thresholds(a),thresholds(b)))
B=ix["B"];Sa=ix["Sa"];Sb=ix["Sb"];Dz=ix["Dz"]
assert hom[Sb][B]==hom[Dz][B]==0
left=[i for i in range(len(defs)) if hom[i][B]==0]
free_B=[j for j in range(len(defs)) if all(hom[i][j]==0 for i in left)]
assert {names[j] for j in free_B}=={"Sa","Dy","P","B"}
compatible_free=[j for j in free_B if tr[1][j]==tr[5][j]]
assert {names[j] for j in compatible_free}=={"Sa","Dy"}
# The maximum zero-class of B is m_B={}perp B, with shadow 18.
assert max((t for t in ts if tr[t][B]<0),key=int.bit_count)==18
quotient_ids=[]
for i in test:
    row=[k for j,k,solid in subs[i] if j==tr[18][i]]
    assert len(row)==1
    if row[0]>=0:quotient_ids.append(row[0])
assert sorted(names[j] for j in quotient_ids)==["B","Dy","Sa","Sa"]
def quotient_observation(t):return tuple(v for i in quotient_ids for v in dim(tr[t][i]))
assert quotient_observation(1)!=quotient_observation(5)
out=dict(source_sha256=hashlib.sha256(raw).hexdigest(),
    original_kernel_and_order_pairs=100,dual_kernel_and_order_pairs=100,
    compatible_brick_components_constant_on_B_cover=True,
    arbitrary_finite_multiplicities_excluded_by_componentwise_identity=True,
    mixed_side_choices=64,mixed_side_order_pairs=6400,
    finite_family_in_F_B=[names[j] for j in free_B],
    compatible_finite_family_in_F_B=[names[j] for j in compatible_free],
    torsion_free_quotient_of_realization_at_m_B=[names[j] for j in quotient_ids],
    this_quotient_is_incompatible=True)
dest=ROOT/"data/ringel-brick-chain-filtrations/compatible_replacement_duality.json"
dest.write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
print("sha256",hashlib.sha256(dest.read_bytes()).hexdigest())
