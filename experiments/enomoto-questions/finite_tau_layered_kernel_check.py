"""Check the layered weak-kernel algorithm on three finite tau quivers over GF(2)."""

import argparse
import importlib.metadata
import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import qpa

from lib.finite_tau_mesh_qpa import SplitTauQuiver, TauProjectiveModel


def explicit_mesh_model(quiver):
    """The oracle is this explicitly specified mesh category, also when cyclic.

    This does not assume that an arbitrary category with this quiver is standard.
    The layered algorithm is separately run on its acyclic cover.
    """
    n = len(quiver.tau)
    pa = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(
        list(map(str, range(n))),
        [(str(v), str(u), f"a{i}") for i, (u, v) in enumerate(quiver.arrows)],
    ))
    relations = []
    for mesh in quiver.mesh_relations():
        terms = [pa.generator(f"a{j}") * pa.generator(f"a{i}") for i, j in mesh]
        relation = terms[0]
        for term in terms[1:]:
            relation = relation + term
        relations.append(relation)
    algebra = pa.quotient(relations)
    return TauProjectiveModel(quiver, algebra, tuple(algebra.indecomposable_projectives()))


def calculate():
    cases = {
        "A2_window_d1": SplitTauQuiver(
            tuple((i, i + 1) for i in range(5)), (None, None, 0, 1, 2, 3)
        ),
        "seven_object_correction": SplitTauQuiver(
            ((0, 1), (1, 3), (3, 4), (3, 5), (3, 6), (4, 2), (5, 2), (6, 2)),
            (None, None, 3, 0, None, None, 1),
        ),
        "cyclic_D4_mesh_quotient": SplitTauQuiver(
            ((0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (3, 5), (3, 6),
             (4, 0), (5, 0), (6, 0)), (3, 4, 5, 0, 1, 2, None),
        ),
    }
    results = {}
    for name, quiver in cases.items():
        model = explicit_mesh_model(quiver)
        layered = quiver.cover_model(qpa.Field.prime(2))
        n = len(quiver.tau)
        rows = []
        nonzero_corrections = 0
        for mask in range(1 << n):
            kept = frozenset(i for i in range(n) if mask & (1 << i))
            numerical = quiver.graph().approximations(kept)
            for target in range(n):
                source, kernel = model.approximation(kept, target)
                assert layered.approximation(kept, target) == (source, kernel)
                assert source == numerical[target].source
                naive = numerical[target].kernel
                assert all(a >= b for a, b in zip(naive, kernel))
                if name == "A2_window_d1":
                    if target in kept:
                        expected_source = tuple(int(i == target) for i in range(n))
                        expected_kernel = (0,) * n
                    elif target > 0 and target - 1 in kept:
                        expected_source = tuple(int(i == target - 1) for i in range(n))
                        expected_kernel = tuple(int(i == target - 2) for i in range(n))
                    else:
                        expected_source = expected_kernel = (0,) * n
                    assert (source, kernel) == (expected_source, expected_kernel)
                    if any(source) and target not in kept:
                        assert naive == kernel
                if any(source) and target not in kept and naive != kernel:
                    nonzero_corrections += 1
                rows.append({"support_mask": mask, "target": target,
                             "source": source, "weak_kernel": kernel, "naive": naive})
        results[name] = {
            "arrows": quiver.arrows, "tau": quiver.tau,
            "max_radical_degree": quiver.max_radical_degree(), "meshes": quiver.mesh_relations(),
            "cover_vertices": len(layered.model.quiver.tau),
            "opposite_algebra_dimension": int(model.algebra.dimension()),
            "scope_count": len(rows), "nonzero_approximation_corrections": nonzero_corrections,
            "rows": rows,
        }
        print(f"{name}: {len(rows)} support/target pairs; {nonzero_corrections} nonzero corrections",
              flush=True)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--out", type=Path)
    choice.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = calculate()
    if args.verify:
        saved = json.loads(args.verify.read_text())
        assert json.loads(json.dumps(result)) == saved["certificate"]
        print("certificate verified")
    else:
        payload = {
            "date": datetime.now().astimezone().isoformat(),
            "engine": "QPA Rust port, Python bindings",
            "engine_version": importlib.metadata.version("qpa-rust"),
            "field": "GF(2)", "module_side": "right over the opposite category algebra",
            "command": "uv run python " + " ".join(sys.argv), "certificate": result,
        }
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(payload, indent=2) + "\n")
        print(args.out)


if __name__ == "__main__":
    main()
