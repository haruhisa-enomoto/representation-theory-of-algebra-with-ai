"""Numeric validation of the all-degree hom ladder (claim 23).

For any non-projective M with Ext^i(M, M) = 0 for all i >= 1 over a
split local J^3 = 0 host, applying Hom(-, M) to the syzygy sequences
0 -> Omega^{n+1} M -> P(t_n) -> Omega^n M -> 0 gives the EXACT ladder

    h_{n+1} + h_n = t_n * dim M          (star)

with h_n = dim Hom(Omega^n M, M), t_n = dim top Omega^n M, plus the
free socle floor h_n >= t_n * dim soc M and the unconditional top
comparison t_{n+1} >= 3 t_n - b t_{n-1}.

The one known all-degree self-orthogonal non-projective module over
the open hosts is D(Lambda); this script checks all three facts on
D(Lambda) over two codim-1 hosts and one codim-2 host for six
syzygy steps each.
"""
import importlib.util
import json
import time
from pathlib import Path

_here = Path(__file__).parent
_spec = importlib.util.spec_from_file_location(
    "hunt", _here / "three-loop-subspace-local-hunt-python-qpa.py")
_hunt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_hunt)

classes = [(tuple(c), s) for c, s in json.loads(
    Path("data/boundedness-counterexample-claude/"
         "three-loop-codim2-classes.json").read_text())]


def prop(x):
    return x() if callable(x) else x


def forms_of(span):
    rows, forms = [], []
    for v in sorted(span):
        cand = rows + [[(v >> (8 - 3*i - j)) & 1
                        for i in range(3) for j in range(3)]]
        if len(_hunt.kernel_basis_gf2([r[:] for r in cand], 9)) \
                == 9 - len(cand):
            rows, forms = cand, forms + [v]
    return forms


def main():
    started = time.perf_counter()
    jobs = [("codim1-001", [0x001], 1), ("codim1-00b", [0x00b], 1),
            ("codim2-#98", forms_of(classes[98][0]), 2)]
    records = []
    for label, forms, b in jobs:
        t0 = time.perf_counter()
        field, alg = _hunt.build_host(forms)
        M = alg.indecomposable_injectives()[0]
        d = int(prop(M.dimension))
        s = int(prop(prop(M.socle).dimension))
        X, hs, ts = M, [], []
        for n in range(6):
            hs.append(len(X.hom_basis_to(M)))
            ts.append(int(prop(prop(X.top).dimension)))
            X = prop(X.first_syzygy)
        ok_star = all(hs[n+1] + hs[n] == ts[n] * d for n in range(5))
        ok_free = all(hs[n] >= ts[n] * s for n in range(6))
        ok_rec = all(ts[n+1] >= 3*ts[n] - b*ts[n-1]
                     for n in range(1, 5))
        print(f"{label}: d={d} soc={s} t={ts} h={hs} "
              f"star={ok_star} free={ok_free} rec={ok_rec} "
              f"[{time.perf_counter()-t0:.1f}s]", flush=True)
        assert ok_star and ok_free and ok_rec, label
        records.append({"host": label, "b": b, "dim": d, "soc": s,
                        "tops": ts, "homs": hs})
    out = Path("data/boundedness-counterexample-claude/"
               "three-loop-hom-ladder-validation.json")
    out.write_text(json.dumps({
        "scan": "hom ladder (claim 23) on D(Lambda), 6 syzygy steps",
        "records": records,
        "seconds": round(time.perf_counter() - started, 1)},
        indent=1))
    print(f"LADDER VALIDATION PASSED; wrote {out}", flush=True)


if __name__ == "__main__":
    main()
