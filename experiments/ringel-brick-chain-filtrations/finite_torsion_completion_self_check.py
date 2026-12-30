"""Check the finite Hom-context against the existing hashed QPA certificate.
No module operation is performed here; all Hom and trace data come from QPA.
"""
from pathlib import Path
import hashlib
import itertools
import json

ROOT = Path(__file__).resolve().parents[2]
source = ROOT / "data/ringel-brick-chain-filtrations/finite_torsion_completion.json"
raw = source.read_bytes()
source_hash = hashlib.sha256(raw).hexdigest()
assert source_hash == "59c6982f0ea17aaaf4f6134962756d586e9b7cdd477dbf30b962537f7f64d012"
d = json.loads(raw)
h = d["hom"]
selected = d["completed_summands"]
mask = sum(1 << i for i in selected)
tors = d["torsion_classes"]
full = (1 << len(h)) - 1

def members(s):
    return [i for i in range(len(h)) if s >> i & 1]

def right(s, domain=full):
    return sum(1 << j for j in members(domain) if all(h[i][j] == 0 for i in members(s)))

def left(s, domain=full):
    return sum(1 << i for i in members(domain) if all(h[i][j] == 0 for j in members(s)))

def close(s, domain=full):
    return left(right(s, domain), domain)

subsets = [s for s in range(full + 1) if s & mask == s]
concepts = [s for s in subsets if close(s, mask) == s]
restrictions = sorted({t & mask for t in tors})
assert len(subsets) == 32 and concepts == restrictions and len(concepts) == 12
keys = {t: tuple(tuple(d["trace_dimensions"][str(t)][i]) for i in selected) for t in tors}
for t, u in itertools.product(tors, repeat=2):
    assert (keys[t] == keys[u]) == (t & mask == u & mask)
    inclusion = all(all(a <= b for a, b in zip(x, y)) for x, y in zip(keys[t], keys[u]))
    assert inclusion == ((t & mask) & (u & mask) == t & mask)
    assert ((t & u) & mask) == ((t & mask) & (u & mask))
    assert (close(t | u) & mask) == close((t | u) & mask, mask)
for family in range(1 << len(tors)):
    meet, union = full, 0
    restricted_meet, restricted_union = mask, 0
    for j, t in enumerate(tors):
        if family >> j & 1:
            meet &= t
            union |= t
            restricted_meet &= t & mask
            restricted_union |= t & mask
    assert (meet & mask) == restricted_meet
    assert (close(union) & mask) == close(restricted_union, mask)
out = dict(source_sha256=source_hash, selected=selected,
           concept_masks=concepts, global_classes=len(tors), finite_concepts=len(concepts),
           tested_subsets=len(subsets), tested_binary_pairs=len(tors)**2,
           tested_families=1 << len(tors), all_checks_passed=True)
dest = ROOT / "data/ringel-brick-chain-filtrations/finite_torsion_completion_self_check.json"
dest.write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out))
