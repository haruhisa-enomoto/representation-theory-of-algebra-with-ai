"""Exact lattice arithmetic on the saved QPA certificate; no module reimplementation."""
from pathlib import Path
import hashlib,itertools,json
from collections import Counter
ROOT=Path(__file__).resolve().parents[2]
source=ROOT/"data/ringel-brick-chain-filtrations/nonrealizable_finite_quotient.json"
raw=source.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="f082a3418b9c12b737722391c609da0ffa7fb5d9d06875517161e454bec627a1"
d=json.loads(raw); ts=d["brick_shadow_masks"]; n=len(ts); ix={v:i for i,v in enumerate(ts)}
def norm(values):
    seen={}; return tuple(seen.setdefault(v,len(seen)) for v in values)
def join(a,b): return min((v for v in ts if v&(a|b)==a|b),key=int.bit_count)
joins=[[ix[join(a,b)] for b in ts] for a in ts]
meets=[[ix[a&b] for b in ts] for a in ts]
def refine(p,q):
    return all(p[i]!=p[j] or q[i]==q[j] for i in range(n) for j in range(i))
def generated(mask):
    parent=list(range(n))
    def root(a):
        while parent[a]!=a: parent[a]=parent[parent[a]]; a=parent[a]
        return a
    def merge(a,b):
        a,b=root(a),root(b)
        if a==b:return False
        parent[b]=a; return True
    for a,b,label in d["covers"]:
        if mask>>label&1:merge(ix[a],ix[b])
    changed=True
    while changed:
        changed=False
        for a in range(n):
            for b in range(a):
                if root(a)!=root(b):continue
                for c in range(n):
                    changed=merge(joins[a][c],joins[b][c]) or changed
                    changed=merge(meets[a][c],meets[b][c]) or changed
    return norm(root(i) for i in range(n))
congs=sorted({generated(mask) for mask in range(64)})
assert len(congs)==13
retained={p:{label for a,b,label in d["covers"] if p[ix[a]]!=p[ix[b]]} for p in congs}
# B forces C iff every enumerated congruence contracting B contracts C.
forces=[[all(b in retained[p] or c not in retained[p] for p in congs)
         for c in range(6)] for b in range(6)]
values={mask:[tuple(d["trace_lengths"][str(t)][i] for i in range(8) if mask>>i&1)
              for t in ts] for mask in range(256)}
parts={mask:norm(values[mask]) for mask in range(256)}
brick_labels={i:{label for a,b,label in d["covers"]
                 if values[1<<i][ix[a]]!=values[1<<i][ix[b]]} for i in range(6)}
canonical={}
for mask in range(256):
    candidates=[p for p in congs if refine(p,parts[mask])]
    greatest=[p for p in candidates if all(refine(q,p) for q in candidates)]
    assert len(greatest)==1
    canonical[mask]=greatest[0]
    changing={label for a,b,label in d["covers"] if values[mask][ix[a]]!=values[mask][ix[b]]}
    forcing_closure={b for b in range(6) if any(forces[b][c] for c in changing)}
    assert retained[greatest[0]]==forcing_closure
    closure=set(changing)
    while True:
        larger=closure.union(*(brick_labels[b] for b in closure))
        if larger==closure:break
        closure=larger
    assert closure==forcing_closure
def order_correct(mask,p):
    return all((p[meets[i][j]]==p[i])==all(a<=b for a,b in zip(values[mask][i],values[mask][j]))
               for i in range(n) for j in range(n))
completions={}
for mask in range(256):
    candidates=[g for g in range(64) if parts[mask|g]==canonical[mask] and order_correct(mask|g,canonical[mask])]
    assert candidates
    retained_mask=sum(1<<b for b in retained[canonical[mask]])
    assert parts[mask|retained_mask]==canonical[mask]
    assert order_correct(mask|retained_mask,canonical[mask])
    # Minimum added brick count, then numeric support; copies have no effect.
    g=min(candidates,key=lambda g:((g&~mask).bit_count(),g))
    completions[mask]=g&~mask
for a in range(256):
    for b in range(256):
        intersection=norm(zip(canonical[a],canonical[b]))
        assert canonical[a|b]==intersection
bad=norm(d["quotient_partition"][str(t)] for t in ts)
assert bad not in canonical.values()
realized={parts[m] for m in range(256) if parts[m] in congs and order_correct(m,parts[m])}
assert set(canonical.values())==realized and len(realized)==12
singletons=[]
for i,name in enumerate(d["names"]):
    m=1<<i
    singletons.append(dict(module=name,raw_parts=len(set(parts[m])),
        canonical_size=len(set(canonical[m])),
        retained_bricks=[d["names"][j] for j in sorted(retained[canonical[m]])],
        minimal_added_bricks=[d["names"][j] for j in range(6) if completions[m]>>j&1]))
out=dict(source_sha256=hashlib.sha256(raw).hexdigest(),ambient_shadow_size=9,
    congruences=13,module_supports=256,direct_sum_pairs_checked=65536,
    all_canonical_partitions_equal_forcing_closure=True,
    all_canonical_quotients_realized_by_adding_bricks=True,
    all_recursive_brick_closures_equal_canonical_retained_sets=True,
    distinct_canonical_quotients=12,nonrealizable_eight_element_quotient_never_canonical=True,
    canonical_size_counts=dict(sorted(Counter(len(set(p)) for p in canonical.values()).items())),
    singleton_modules=singletons,
    supports=[dict(mask=m,canonical_partition=list(canonical[m]),added_brick_mask=completions[m])
              for m in range(256)])
dest=ROOT/"data/ringel-brick-chain-filtrations/minimal_torsion_observation.json"
dest.write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({k:v for k,v in out.items() if k!="supports"},indent=2))
print("sha256",hashlib.sha256(dest.read_bytes()).hexdigest())
