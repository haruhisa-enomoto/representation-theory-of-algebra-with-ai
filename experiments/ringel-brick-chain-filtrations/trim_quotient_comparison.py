"""Compare trimness using the existing exact finite quotient certificate."""
from pathlib import Path
import hashlib,itertools,json
ROOT=Path(__file__).resolve().parents[2]
src=ROOT/"data/ringel-brick-chain-filtrations/nonrealizable_finite_quotient.json"
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="f082a3418b9c12b737722391c609da0ffa7fb5d9d06875517161e454bec627a1"
d=json.loads(raw);ts=d["brick_shadow_masks"]
def source_join(a,b):
    return min((t for t in ts if t&(a|b)==a|b),key=int.bit_count)
records=[]
for name,collapse in [("realizable_nine",False),("nonrealizable_eight",True)]:
    def image(t):return 1 if collapse and t==5 else t
    vals=sorted({image(t) for t in ts});rep={image(t):t for t in ts}
    def meet(a,b):return image(rep[a]&rep[b])
    def join(a,b):return image(source_join(rep[a],rep[b]))
    def leq(a,b):return meet(a,b)==a
    covers=[(a,b) for a,b in itertools.product(vals,repeat=2) if a!=b and leq(a,b) and not any(a!=c!=b and leq(a,c) and leq(c,b) for c in vals)]
    ji=[b for b in vals if sum(y==b for x,y in covers)==1]
    mi=[a for a in vals if sum(x==a for x,y in covers)==1]
    def height(x):return max([0]+[1+height(y) for y,z in covers if z==x])
    lm=[x for x in vals if all(meet(join(y,x),z)==join(y,meet(x,z)) for y,z in itertools.product(vals,repeat=2) if leq(y,z))]
    chain=[0,2,18,50,58,63]
    assert all((a,b) in covers for a,b in zip(chain,chain[1:]))
    if collapse:
        assert len(ji)==len(mi)==height(63)==5
        assert all(x in lm for x in chain)
    else:
        assert len(ji)==len(mi)==6 and height(63)==5
        assert lm==[0,63]
    records.append(dict(name=name,elements=vals,join_irreducibles=ji,
                        meet_irreducibles=mi,longest_chain_length=height(63),
                        left_modular_elements=lm,witness_chain=chain,
                        trim=collapse))
out=dict(source_sha256=hashlib.sha256(raw).hexdigest(),records=records)
dest=ROOT/"data/ringel-brick-chain-filtrations/trim_quotient_comparison.json"
dest.write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out))
print("sha256",hashlib.sha256(dest.read_bytes()).hexdigest())
