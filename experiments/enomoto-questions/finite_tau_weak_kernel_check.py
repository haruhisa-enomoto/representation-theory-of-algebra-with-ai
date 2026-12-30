"""Verify the seven-object obstruction to the uncorrected weak-kernel formula.

The mathematical category is the finite mesh category described in the note.
QPA right projectives over its opposite path algebra represent C(-,X).
This is one fixed GF(2) certificate, not a search or a general algorithm.
"""
import argparse
import importlib.metadata
import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import qpa
from lib.finite_ar_reconstruction import FiniteARGraph, _ladder_sum, _unit


def calculate():
    arrows = [("1", "0", "a"), ("3", "1", "b")]
    arrows += [(str(i), "3", f"c{i}") for i in (4, 5, 6)]
    arrows += [("2", str(i), f"d{i}") for i in (4, 5, 6)]
    pa = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(list(map(str, range(7))), arrows))
    a, b = pa.generator("a"), pa.generator("b")
    mesh = sum((pa.generator(f"d{i}") * pa.generator(f"c{i}") for i in (5, 6)),
               pa.generator("d4") * pa.generator("c4"))
    algebra = pa.quotient([b * a, pa.generator("c6") * b, mesh])
    projectives = algebra.indecomposable_projectives()
    right = [[0] * 7 for _ in range(7)]
    for source, target, _ in arrows:
        right[int(target)][int(source)] = 1
    tau = [[0] * 7 for _ in range(7)]
    for end, start in ((3, 0), (6, 1), (2, 3)):
        tau[start][end] = 1
    right, tau = tuple(map(tuple, right)), tuple(map(tuple, tau))
    graph = FiniteARGraph(right, tuple(zip(*right)), tau, tuple(zip(*tau)))
    for x, p in enumerate(projectives):
        assert tuple(p.dimension_vector) == _ladder_sum(right, tau, _unit(7, x))
    f = projectives[1].minimal_right_add_approximation(projectives[2])
    kernel = f.kernel()
    weak = kernel.projective_cover().source
    quotient = f.cokernel()
    source = f.source.top().dimension_vector
    weak_vector = weak.top().dimension_vector
    naive = list(graph.approximations(frozenset({1}))[2].kernel)
    result = {
        "field": "GF(2)",
        "module_side": "right over the opposite category algebra",
        "path_convention": "products in traversal order",
        "opposite_quiver": arrows,
        "opposite_relations": ["b*a", "c6*b", "d4*c4+d5*c5+d6*c6"],
        "algebra_dimension": int(algebra.dimension()),
        "tau_pairs_end_start": [[3, 0], [6, 1], [2, 3]],
        "approximation_support": [1], "target": 2,
        "source_multiplicities": source,
        "minimal_weak_kernel_multiplicities": weak_vector,
        "uncorrected_socle_candidate": naive,
        "target_representable_dimension": projectives[2].dimension_vector,
        "target_representable_socle": projectives[2].socle().dimension_vector,
        "trace_dimension": f.image_module().dimension_vector,
        "trace_socle": f.image_module().socle().dimension_vector,
        "quotient_socle": quotient.socle().dimension_vector,
        "kernel_dimension": kernel.dimension_vector,
    }
    assert source == [0, 1, 0, 0, 0, 0, 0]
    assert weak_vector == [1, 0, 0, 0, 0, 0, 0]
    assert naive == [2, 0, 0, 0, 0, 0, 0]
    assert result["target_representable_socle"] == [0, 1, 0, 1, 0, 0, 0]
    assert result["trace_socle"] == [0, 1, 0, 0, 0, 0, 0]
    assert result["quotient_socle"] == [0, 0, 0, 2, 0, 0, 0]
    assert result["kernel_dimension"] == [1, 0, 0, 0, 0, 0, 0]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--out", type=Path)
    group.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = calculate()
    if args.verify:
        stored = json.loads(args.verify.read_text())
        # JSON turns tuple entries in the quiver into lists.
        assert json.loads(json.dumps(result)) == stored["certificate"]
        print("certificate verified: source U1; weak kernel U0; uncorrected candidate 2 U0")
    else:
        payload = {"date": datetime.now().astimezone().isoformat(),
                   "engine": "QPA Rust port, Python bindings",
                   "engine_version": importlib.metadata.version("qpa-rust"),
                   "command": "uv run python " + " ".join(sys.argv),
                   "certificate": result}
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(payload, indent=2) + "\n")
        print(args.out)


if __name__ == "__main__":
    main()
