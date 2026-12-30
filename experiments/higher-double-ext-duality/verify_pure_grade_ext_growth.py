"""Check the finite calibration certificate, not the all-iteration proof."""
from pathlib import Path
import hashlib,itertools,json
root=Path(__file__).resolve().parents[2]
raw=(root/"data/higher-double-ext-duality/pure_grade_ext_growth.json").read_bytes()
assert hashlib.sha256(raw).hexdigest()=="61fe3d99039b2fa40a0bb54d1b1ef647e8f41c4fb4ca72ed5a86e342fd166e93"
d=json.loads(raw)
assert d["dimension"]==9 and d["ordinary_dual_seed_dimension"]==2
assert d["ordinary_dual_seed_semisimple"]
expected=set(itertools.product([2,5],[False,True],[1,2]));seen=set()
for row in d["checks"]:
 key=(row["field"],row["opposite"],row["multiplicity"]);assert key in expected and key not in seen
 seen.add(key);m=row["multiplicity"]
 assert row["Hom_to_projectives"]==[0,0]
 assert row["Ext1_to_projectives"]==([2*m,0] if row["opposite"] else [0,2*m])
assert seen==expected
print("PASS: eight fixed Hom/Ext1 checks; ordinary dual seed is semisimple of length two.")
print("All iteration lengths and purity are supplied by the tensor-resolution proof.")
