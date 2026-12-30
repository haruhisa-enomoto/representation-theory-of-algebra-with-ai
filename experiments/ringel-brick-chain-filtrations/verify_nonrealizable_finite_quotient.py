"""Verify the saved finite certificate; no new algebra/module calculation."""
from pathlib import Path
import hashlib,itertools,json
ROOT=Path(__file__).resolve().parents[2]
src=ROOT/"data/ringel-brick-chain-filtrations/nonrealizable_finite_quotient.json"
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="f082a3418b9c12b737722391c609da0ffa7fb5d9d06875517161e454bec627a1"
d=json.loads(raw);ts=d["brick_shadow_masks"];n=len(ts);ix={t:i for i,t in enumerate(ts)}
def norm(values):
    seen={};return tuple(seen.setdefault(x,len(seen)) for x in values)
def join(a,b):return min((t for t in ts if t&(a|b)==a|b),key=int.bit_count)
joins=[[ix[join(a,b)] for b in ts] for a in ts]
meets=[[ix[a&b] for b in ts] for a in ts]
def congruence(mask):
    p=list(range(n))
    def root(a):
        while p[a]!=a:p[a]=p[p[a]];a=p[a]
        return a
    def merge(a,b):
        a,b=root(a),root(b)
        if a==b:return False
        p[b]=a;return True
    for a,b,label in d["covers"]:
        if mask>>label&1:merge(ix[a],ix[b])
    change=True
    while change:
        change=False
        for a in range(n):
            for b in range(a):
                if root(a)!=root(b):continue
                for c in range(n):
                    change=merge(joins[a][c],joins[b][c]) or change
                    change=merge(meets[a][c],meets[b][c]) or change
    return norm([root(i) for i in range(n)])
congs={congruence(m) for m in range(64)}
assert len(congs)==13
supports={}
for mask in range(256):
    vals={t:tuple(d["trace_lengths"][str(t)][i] for i in range(8) if mask>>i&1) for t in ts}
    part=norm([vals[t] for t in ts])
    if part not in congs:continue
    # An equality of partitions alone is not treated as an order check.
    if all((part[meets[i][j]]==part[i])==all(a<=b for a,b in zip(vals[x],vals[y]))
           for i,x in enumerate(ts) for j,y in enumerate(ts)):
        supports.setdefault(part,[]).append(mask)
bad=norm([d["quotient_partition"][str(t)] for t in ts])
assert bad==congruence(1<<2)
assert [p for p in congs if p not in supports]==[bad]
assert len(set(bad))==8
out=dict(source_sha256=hashlib.sha256(raw).hexdigest(),label_sets=64,
         congruences=13,module_supports=256,quotient_sizes=sorted(len(set(p)) for p in congs),
         exactly_one_quotient_fails_all_E_supports=True,failing_quotient_size=8,
         other_twelve_quotients_realized_with_order=True,
         realizations=[dict(partition=list(p),size=len(set(p)),support=min(supports[p]))
                       for p in sorted(supports)])
dest=ROOT/"data/ringel-brick-chain-filtrations/nonrealizable_finite_quotient_verification.json"
dest.write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({k:v for k,v in out.items() if k!="realizations"}))
print("sha256",hashlib.sha256(dest.read_bytes()).hexdigest())
