"""Check the degree-two obstruction for consecutive quantum-plane modules."""

from pathlib import Path
from fractions import Fraction
from importlib.metadata import version
import hashlib
import json
import signal
import time

import qpa

signal.alarm(300)
started = time.monotonic()
folder = Path("data/auslander-reiten-counterexample/arc-quantum-plane-generators")
folder.mkdir(parents=True, exist_ok=True)
k = qpa.Field.rational()
P = qpa.PathAlgebra(k, qpa.Quiver(["e"], [("e", "e", "x"), ("e", "e", "y")]))
x, y = P.generator("x"), P.generator("y")
R = P.quotient([x*x, y*y, y*x+(x*y).scale_left(k.element(2))])
assert R.dimension() == "4"
regular = R.indecomposable_projectives()[0]
modules = []
for i in range(7):
    w = R.generator("x")+R.generator("y").scale_left(k.element(2**i))
    element = regular.minimal_generating_set()[0].act_by(w)
    M = element.hom_from_projective().cokernel_projection().range
    assert M.dimension == 2 and not M.is_projective
    modules.append(M)

records = []
for count in range(2, 8):
    construction = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic([regular]+modules[:count])
    assert not construction.relations_may_be_incomplete
    E = construction.quotient_algebra
    assert int(E.dimension()) == (count+1)*(count+4)
    record = {"indices": list(range(count)), "dimension": int(E.dimension()), "sides": []}
    for side, algebra in [("right", E), ("left", E.opposite())]:
        simples = algebra.simple_modules()
        projectives = algebra.indecomposable_projectives()
        values = []
        for i in range(1, count+1):
            value = simples[i].first_syzygy().ext1_dimensions([projectives[i]])[0]
            assert value == 1, (count, side, i, value)
            values.append(value)
        record["sides"].append({"side": side, "Ext2_to_own_projective": values})
    records.append(record)
    (folder/"certificate.json").write_text(json.dumps({"records": records, "complete": count == 7,
        "backend": "qpa-rust", "version": version("qpa-rust"), "field": "Q",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "elapsed_seconds": time.monotonic()-started})+"\n")
    print(round(time.monotonic()-started, 2), record, flush=True)
