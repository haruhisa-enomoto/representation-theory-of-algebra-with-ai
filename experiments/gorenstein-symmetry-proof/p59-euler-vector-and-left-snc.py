"""P-59: measure the Euler vector c of algebras with finite id, and check
Theorem P59-3(1) on semi-Gorenstein-projective modules.

Coordinates: QPA right modules throughout, so the note's `id(_AA)` is
`id(A_A)` here and the note's left simples are these right simples.

  c_i = sum_j (-1)^j dim Ext^j(S_i, A),  j = 0..n,  n = id(A_A)
  Theorem P59-3(1): G semi-GP  ==>  dim Hom(G,A) = <c, dim G>.

Reuses the module loaded from the P-56 script for quivers, ideals and
the ext_tower / bounded_pd helpers.
"""

import argparse
import importlib.util
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

_spec = importlib.util.spec_from_file_location(
    "p56", ROOT / "experiments/gorenstein-symmetry-proof/p56-ext-concentrated-perfect-duality.py")
p56 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(p56)

import qpa  # noqa: E402


def total_dimension(module):
    if module is None or module.is_zero:
        return 0
    return sum(int(v) for v in module.dimension_vector)


def euler_vector(algebra, n):
    """c_i = sum_{j=0}^{n} (-1)^j dim Ext^j(S_i, A)."""
    vector = []
    for simple in algebra.simple_modules():
        tower = p56.ext_tower(simple, n)
        total = 0
        for j, module in enumerate(tower):
            total += (-1) ** j * total_dimension(module)
        vector.append(total)
    return vector


def analyse(algebra, bound, dimension_cap):
    n = p56.bounded_pd_by_syzygy_termination(
        p56.dual_regular_module(algebra.opposite()), bound,
        dimension_cap=dimension_cap).value
    if n is None:
        return {"status": "right_id_not_finite"}

    c = euler_vector(algebra, n)
    record = {
        "status": "tested",
        "right_selfinjective_dimension": n,
        "euler_vector": c,
        "euler_positive": all(x > 0 for x in c),
        "checks": [],
    }

    # Theorem P59-3(1) on G = Omega^{e(S)} S, which is semi-GP by definition
    # of e(S).  Compare dim Hom(G,A) with <c, dim G>.
    for index, simple in enumerate(algebra.simple_modules(), start=1):
        tower = p56.ext_tower(simple, n)
        nonzero = [j for j, m in enumerate(tower) if m is not None and not m.is_zero]
        if not nonzero:
            record["checks"].append({"simple": index, "verdict": "totally_orthogonal_simple"})
            continue
        e = max(nonzero)
        current = simple
        for _ in range(e):
            current = current.projective_cover().kernel_inclusion().source
        if current.is_zero:
            continue
        dual_dim = total_dimension(current.star())
        predicted = sum(a * int(b) for a, b in zip(c, current.dimension_vector))
        record["checks"].append({
            "simple": index,
            "e": e,
            "dim_vector": [int(v) for v in current.dimension_vector],
            "dim_dual": dual_dim,
            "predicted": predicted,
            "verdict": "euler_confirmed" if dual_dim == predicted else "EULER_FAILURE",
        })
    return record


def run(loewy, quiver_names, bound, dimension_cap, out_path):
    started = time.time()
    counts = {}
    findings = []
    scope = {}
    tested = 0
    for name in quiver_names:
        vertices, arrows = p56.QUIVERS[name]
        quiver = qpa.Quiver.indexed(vertices, arrows)
        parent = qpa.PathAlgebra(p56.FIELD, quiver)
        gens = {label: parent.generator(label) for _s, _t, label in arrows}
        degree2 = p56.paths_of_degree(arrows, 2)
        top = [p56.product(gens, path) for path in p56.paths_of_degree(arrows, loewy)]
        scope[name] = {"degree2_paths": len(degree2), "presentations": 2 ** len(degree2)}
        for mask in range(2 ** len(degree2)):
            chosen = [degree2[i] for i in range(len(degree2)) if mask >> i & 1]
            algebra = parent.quotient([p56.product(gens, path) for path in chosen] + top)
            record = analyse(algebra, bound, dimension_cap)
            tested += 1
            counts[record["status"]] = counts.get(record["status"], 0) + 1
            if record["status"] != "tested":
                print(f"[{name} L{loewy} mask={mask}] {record['status']} "
                      f"{time.time() - started:.1f}s", flush=True)
                continue
            for check in record["checks"]:
                counts[check["verdict"]] = counts.get(check["verdict"], 0) + 1
            counts["euler_positive" if record["euler_positive"] else "euler_not_positive"] = \
                counts.get("euler_positive" if record["euler_positive"] else "euler_not_positive", 0) + 1
            findings.append({
                "quiver": name, "relations": chosen,
                "right_selfinjective_dimension": record["right_selfinjective_dimension"],
                "euler_vector": record["euler_vector"],
                "euler_positive": record["euler_positive"],
                "checks": record["checks"],
            })
            print(f"[{name} L{loewy} mask={mask}] n={record['right_selfinjective_dimension']} "
                  f"c={record['euler_vector']} {time.time() - started:.1f}s", flush=True)

    payload = {
        "loewy_length": loewy, "bound": bound, "dimension_cap": dimension_cap,
        "presentations_tested": tested, "scope": scope, "counts": counts,
        "findings": findings, "seconds": round(time.time() - started, 2),
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    if out_path:
        Path(out_path).write_text(json.dumps(payload, indent=2, sort_keys=True))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--loewy", type=int, default=3)
    parser.add_argument("--bound", type=int, default=10)
    parser.add_argument("--dimension-cap", type=int, default=400)
    parser.add_argument("--quivers", default=",".join(p56.QUIVERS))
    parser.add_argument("--out", default=None)
    args = parser.parse_args()
    run(args.loewy, args.quivers.split(","), args.bound, args.dimension_cap, args.out)


if __name__ == "__main__":
    main()
