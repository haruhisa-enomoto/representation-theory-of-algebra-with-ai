"""Check the general torsion-shadow join assertion against the QPA A3 data."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
source = ROOT / "data/ringel-brick-chain-filtrations/finite_torsion_completion.json"
raw = source.read_bytes()
digest = hashlib.sha256(raw).hexdigest()
assert digest == "59c6982f0ea17aaaf4f6134962756d586e9b7cdd477dbf30b962537f7f64d012"
data = json.loads(raw)
tors = data["torsion_classes"]
dims = data["dimensions"]
s1 = 1 << dims.index([1, 0, 0])
s2 = 1 << dims.index([0, 1, 0])
c = 1 << dims.index([1, 1, 0])
assert s1 in tors and s2 in tors
upper = [t for t in tors if t & s1 == s1 and t & s2 == s2]
join = (1 << len(dims)) - 1
for t in upper:
    join &= t
assert join in tors
shadows = sorted({t & c for t in tors})
assert shadows == [0, c]
assert s1 & c == s2 & c == 0 and join & c == c
out = dict(source_sha256=digest, algebra="A3 right modules over GF(5)",
           category="add([1,2])", first_class=s1, second_class=s2,
           global_join=join, shadows=shadows,
           join_of_shadows=0, shadow_of_join=join & c,
           join_preserved=False)
dest = ROOT / "data/ringel-brick-chain-filtrations/torsion_shadow_comparison.json"
dest.write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out))
