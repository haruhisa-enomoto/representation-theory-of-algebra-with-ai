"""Codim-2 dim-5 (1,3,1) stratum (claim-23 shape collapse).

By claim 23, the only possible growth-branch all-degree
self-orthogonal LL-3 shape at dimension 5 over a codim-2 host is
(1,3,1): a cyclic module M = Lambda/K with K a line inside J^2
(3 lines per host over GF(2)), 3 x 322 = 966 modules in all.
This script tests ext^1(M, M) for every one; any rigid survivor is
profiled further (ext^2, ext^3 via syzygy shift).
"""
import importlib.util
import json
import time
from pathlib import Path

import qpa

_here = Path(__file__).parent
_spec = importlib.util.spec_from_file_location(
    "hunt", _here / "three-loop-subspace-local-hunt-python-qpa.py")
_hunt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_hunt)

GENS = ["x", "y", "z"]

classes = [(tuple(c), s) for c, s in json.loads(
    Path("data/boundedness-counterexample-claude/"
         "three-loop-codim2-classes.json").read_text())]


def forms_of(span):
    rows, forms = [], []
    for v in sorted(span):
        cand = rows + [[(v >> (8 - 3*i - j)) & 1
                        for i in range(3) for j in range(3)]]
        if len(_hunt.kernel_basis_gf2([r[:] for r in cand], 9)) \
                == 9 - len(cand):
            rows, forms = cand, forms + [v]
    return forms


def prop(x):
    return x() if callable(x) else x


def main():
    started = time.perf_counter()
    results, rigid = [], []
    for idx, (span, _size) in enumerate(classes):
        forms = forms_of(span)
        if len(forms) != 2:
            continue                       # codim-2 only
        field, alg = _hunt.build_host(forms)
        QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
        zero, one = field.element(0), field.element(1)
        fm = [[[(f >> (8 - 3*i - j)) & 1 for j in range(3)]
               for i in range(3)] for f in forms]
        # K = line spanned by c = (c1, c2) in W = k^2; lam = the
        # complementary functional (ker lam = K): lam(w) = w.c'
        for c1, c2, l1, l2 in ((1, 0, 0, 1), (0, 1, 1, 0),
                               (1, 1, 1, 0)):
            # basis of M = Lambda/K: e, x, y, z, wbar
            acts = []
            for g in range(3):
                Mg = [[zero] * 5 for _ in range(5)]
                Mg[0][1 + g] = one                    # e.g = g
                for i in range(3):                    # v_i.g in W -> lam
                    val = (l1 * fm[0][i][g] + l2 * fm[1][i][g]) & 1
                    if val:
                        Mg[1 + i][4] = one
                acts.append((GENS[g], Mg))
            m = QA.right_module_over_path_algebra_with_dimensions(
                [5], acts)
            assert m is not None, (idx, c1, c2)
            assert int(prop(prop(m.top).dimension)) == 1
            e1 = int(m.ext1(m).dimension)
            results.append({"class": idx, "line": [c1, c2],
                            "ext1": e1})
            if e1 == 0:
                prof = [e1]
                X = m
                for _ in range(3):
                    X = prop(X.first_syzygy)
                    prof.append(len(X.ext1(m)))
                rigid.append({"class": idx, "line": [c1, c2],
                              "ext_profile": prof})
                print(f"#{idx} line ({c1},{c2}): RIGID, "
                      f"ext profile {prof} <<< ALARM", flush=True)
        if idx % 80 == 0:
            print(f"#{idx} done [{time.perf_counter()-started:.1f}s]",
                  flush=True)
    n0 = sum(1 for r in results if r["ext1"] == 0)
    print(f"STRATUM TOTALS: {len(results)} modules, {n0} rigid "
          f"[{round(time.perf_counter()-started, 1)}s]", flush=True)
    out = Path("data/boundedness-counterexample-claude/"
               "three-loop-dim5-cyclic-stratum.json")
    out.write_text(json.dumps({
        "scan": "codim-2 dim-5 (1,3,1) cyclic stratum, all K-lines "
                "in J^2, all 322 codim-2 classes",
        "totals": {"modules": len(results), "rigid": n0},
        "rigid": rigid, "results": results,
        "seconds": round(time.perf_counter() - started, 1)},
        indent=1))
    print(f"wrote {out}", flush=True)


if __name__ == "__main__":
    main()
