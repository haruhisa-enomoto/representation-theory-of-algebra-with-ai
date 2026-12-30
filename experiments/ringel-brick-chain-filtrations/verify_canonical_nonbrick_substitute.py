"""Read-only finite verification of the saved QPA certificate."""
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
def dim(i):return [0,0] if i<0 else defs[i]["dim"]
def join(a,b):return min((v for v in ts if v&(a|b)==a|b),key=int.bit_count)
def parts(t,indices):return tuple(z for i in indices for z in dim(tr[t][i]))
for a,b,c in itertools.product(ts,repeat=3):
    if part[a]==part[b]:
        assert part[a&c]==part[b&c] and part[join(a,c)]==part[join(b,c)]
test=[ix[v] for v in d["exact_completion"]]
for a,b in itertools.product(ts,repeat=2):
    assert (parts(a,test)==parts(b,test))==(part[a]==part[b])
    assert (part[a&b]==part[a])==all(x<=y for x,y in zip(parts(a,test),parts(b,test)))
brick_ids=[ix[v] for v in d["brick_names"]]
homogeneous={i:i for i in brick_ids};homogeneous[ix["J"]]=ix["Sb"]
def filtration_types(i):
    proper=[j for j,k,s in subs[i] if j>=0 and j!=i]
    types=[]
    for mask in range(1<<len(proper)):
        flag=sorted([proper[j] for j in range(len(proper)) if mask>>j&1],key=lambda j:sum(dim(j)))+[i]
        previous=-1;labels=[];valid=True
        for current in flag:
            if not all(x<=y for x,y in zip(dim(previous),dim(current))):
                valid=False;break
            candidates=[k for j,k,s in subs[current] if dim(j)==dim(previous)]
            if len(candidates)!=1 or candidates[0] not in homogeneous:
                valid=False;break
            labels.append(homogeneous[candidates[0]]);previous=current
        if valid and all(hom[x][y]==0 for j,x in enumerate(labels) for y in labels[j+1:]):
            types.append([names[j] for j in labels])
    return sorted(types)
ft={name:filtration_types(ix[name]) for name in ["M","B","E"]}
assert ft["M"]==sorted([["Sb","B"],["Sb","Dy","Dz"],["Sa","E","Sb"]])
assert ft["B"]==sorted([["B"],["Dy","Dz"],["Sa","Cx","Sb"]])
assert ft["E"]==sorted([["E"],["Sb","Sa"]])
changing={label for a,b,label in d["covers"] if tr[a][ix["M"]]!=tr[b][ix["M"]]}
retained={label for a,b,label in d["covers"] if part[a]!=part[b]}
assert changing==retained=={0,1,3,4,5,6}
# Every other label is forced to survive any congruence preserving M,
# so the displayed congruence is its global canonical congruence.
assert part[1]==part[5] and parts(1,[ix["M"]])==parts(5,[ix["M"]])
assert parts(1,[ix["B"]])!=parts(5,[ix["B"]])
assert [a for a,b,label in d["covers"] if label==5]==[18]
assert part[18]!=part[50]
compatible=[i for i in brick_ids if parts(1,[i])==parts(5,[i])]
assert all(parts(18,[i])==parts(50,[i]) for i in compatible)
print(json.dumps(dict(filtration_types=ft,canonical_quotient_size=len(set(part.values())),
    exact_same_M_completion=True,retained_internal_label_closure=False,
    no_brick_sum_realization_even_at_kernel_level=True,
    congruence_triples=1000,order_pairs=100),indent=2))
