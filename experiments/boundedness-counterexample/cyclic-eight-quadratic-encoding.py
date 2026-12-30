"""Verify the eight-module quadratic encoding over GF(17), not a refutation."""
import argparse
import importlib.metadata
import json
import platform
import time
from datetime import datetime
from pathlib import Path

import qpa


def build():
    field = qpa.Field.prime(17)
    names = ("s", "a", "b", "c", "d", "e", "f")
    quiver = qpa.Quiver(
        ["v0", "v1", "v2"],
        [("v0", "v1", name + "0") for name in names]
        + [("v1", "v2", name + "1") for name in names],
    )
    parent = qpa.PathAlgebra(field, quiver)
    g = parent.generator
    relations = [g(x + "0") * g("s1") - g("s0") * g(x + "1") for x in names[1:]]
    relations += [
        g("s0") * g("c1") - g("a0") * g("a1"),
        g("s0") * g("d1") - g("c0") * g("c1"),
        g("d0") * g("d1"),
        g("s0") * g("e1") - g("b0") * g("b1"),
        g("s0") * g("f1") - g("e0") * g("e1"),
        g("f0") * g("f1") - g("s0") * g("s1"),
        g("b0") * g("a1") - (g("a0") * g("b1")).scale_left(field.element(2)),
    ]
    algebra = parent.quotient(relations)
    assert algebra.dimension() == "53"
    modules = []
    specifications = []
    for i in range(8):
        matrices = {
            "s": [[int(j == k) for k in range(8)] for j in range(8)],
            "a": [[int(k == j + 1) for k in range(8)] for j in range(8)],
            "c": [[int(k == j + 2) for k in range(8)] for j in range(8)],
            "d": [[int(k == j + 4) for k in range(8)] for j in range(8)],
        }
        for name, power in (("b", 1), ("e", 2), ("f", 4)):
            matrices[name] = [
                [pow(2, ((i - j) * power) % 8, 17) * int(j == k) for k in range(8)]
                for j in range(8)
            ]
        module = algebra.module_from_integer_matrices(
            [8, 8, 8], [(name + str(layer), matrices[name]) for layer in (0, 1) for name in names]
        )
        modules.append(module)
        specifications.append(matrices)
    return algebra, modules, specifications


def check_replacement_left_action(field):
    """Check the nonprojective part of N as a left End_R(N)-module."""
    vertices = ["v" + str(i) for i in range(8)]
    # This is S^op, so the displayed right module is a left S-module.
    arrows = [("v" + str(i), "v" + str(i + 1), "c" + str(i)) for i in range(1, 7)]
    arrows += [("v7", "v1", "c7"), ("v0", "v7", "w")]
    parent = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    g = parent.generator
    relations = []
    for start in range(1, 8):
        path = g("c" + str(start))
        for offset in range(1, 7):
            path = path * g("c" + str((start - 1 + offset) % 7 + 1))
        relations.append(path)
    relations.append(g("w") * g("c7"))
    opposite = parent.quotient(relations)
    assert opposite.dimension() == "51"
    extra = opposite.module_from_integer_matrices(
        [1] * 8,
        [("c" + str(i), [[1]]) for i in range(1, 7)] + [("c7", [[0]]), ("w", [[1]])],
    )
    simple = opposite.simple_modules()[7]
    first = extra.first_syzygy()
    second_return = simple.first_syzygy().first_syzygy()
    assert first.isomorphic_to(simple)
    assert second_return.isomorphic_to(simple)
    assert not simple.is_projective
    return {
        "opposite_endomorphism_algebra_dimension": 51,
        "extra_module_dimension_vector": extra.dimension_vector,
        "first_syzygy_dimension_vector": first.dimension_vector,
        "periodic_simple_vertex": 7,
        "periodic_simple_dimension_vector": simple.dimension_vector,
        "second_syzygy_dimension_vector": second_return.dimension_vector,
        "first_syzygy_is_simple": True,
        "simple_second_syzygy_isomorphic": True,
        "simple_is_not_projective": True,
    }


def check_simple_replacement(algebra, old_modules, started):
    scalar_actions = {name: [[int(name in ("s", "b", "e", "f"))]]
                      for name in ("s", "a", "b", "c", "d", "e", "f")}
    simple_image = algebra.module_from_integer_matrices(
        [1, 1, 1],
        [(name + str(layer), matrix) for layer in (0, 1) for name, matrix in scalar_actions.items()],
    )
    modules = [simple_image] + old_modules[1:]
    resolution = simple_image.projective_resolution()
    resolution_dims = [resolution.object(i).dimension_vector for i in range(4)]
    assert resolution_dims == [[1, 7, 36], [0, 6, 42], [0, 0, 7], [0, 0, 0]]
    syzygies = [module.first_syzygy() for module in modules]
    pairs = [(0, j) for j in range(8)] + [(i, 0) for i in range(1, 8)]
    records = []
    for i, j in pairs:
        expected_hom = int(i == 0 and j in (0, 7))
        expected_ext2 = 2 * (1 if i == 0 else 8) * (1 if j == 0 else 8) - expected_hom
        entry = {"source": i, "target": j,
                 "hom": len(modules[i].hom_basis_to(modules[j]) or []),
                 "ext1": modules[i].ext1(modules[j]).dimension,
                 "ext2": syzygies[i].ext1(modules[j]).dimension}
        assert (entry["hom"], entry["ext1"], entry["ext2"]) == (expected_hom, 0, expected_ext2)
        records.append(entry)
        print(json.dumps({**entry, "seconds": time.monotonic() - started}), flush=True)
    projective_records = []
    for i, target in enumerate(algebra.indecomposable_projectives()):
        entry = {"target_vertex": i, "hom": len(simple_image.hom_basis_to(target) or []),
                 "ext1": simple_image.ext1(target).dimension,
                 "ext2": syzygies[0].ext1(target).dimension}
        assert (entry["hom"], entry["ext1"], entry["ext2"]) == (0, 0, (211, 43, 7)[i])
        projective_records.append(entry)
    left_action = check_replacement_left_action(qpa.Field.prime(17))
    return {
        "date": datetime.now().astimezone().isoformat(), "agent": "/root",
        "engine": "qpa-rust", "engine_version": importlib.metadata.version("qpa-rust"),
        "python_version": platform.python_version(), "field": "GF(17)",
        "conventions": "Right modules, row action, paths in traversal order",
        "scope": "Replace V_0 by M(S_0); check the 15 changed pairs, its grade, and its left endomorphism-module obstruction",
        "algebra_dimension": 53, "number_of_simples": 3,
        "replacement_arrow_matrices": scalar_actions,
        "replacement_resolution_dimensions": resolution_dims,
        "new_pair_records": records, "replacement_projective_target_records": projective_records,
        "left_action_check": left_action,
        "unchanged_49_pairs": "cyclic-eight-quadratic-encoding.json, indices 1 through 7",
        "self_orthogonal": False, "boundedness_counterexample": False,
        "all_checks_passed": True, "seconds": time.monotonic() - started,
    }


def main():
    parser = argparse.ArgumentParser()
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--all-pairs", action="store_true")
    scope.add_argument("--projective-targets", action="store_true",
                       help="Check Hom and Ext from V_0 to the three projectives only.")
    scope.add_argument("--simple-replacement", action="store_true",
                       help="Replace V_0 by the encoded simple S_0 and check the changed pairs.")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    started = time.monotonic()
    algebra, modules, specifications = build()
    simple_pd = [module.projective_dimension(3) for module in algebra.simple_modules()]
    assert simple_pd == [2, 1, 0]
    print(json.dumps({"stage": "constructed", "seconds": time.monotonic() - started}), flush=True)
    if args.simple_replacement:
        result = check_simple_replacement(algebra, modules, started)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps({"all_checks_passed": True, "seconds": time.monotonic() - started}), flush=True)
        return
    if args.projective_targets:
        source = modules[0]
        syzygy = source.first_syzygy()
        records = []
        expected_dimensions = ([1, 7, 36], [0, 1, 7], [0, 0, 1])
        expected_ext2 = (1688, 344, 56)
        for j, target in enumerate(algebra.indecomposable_projectives()):
            entry = {"target_vertex": j, "target_dimension_vector": target.dimension_vector,
                     "hom": len(source.hom_basis_to(target) or []),
                     "ext1": source.ext1(target).dimension,
                     "ext2": syzygy.ext1(target).dimension}
            assert entry["target_dimension_vector"] == expected_dimensions[j]
            assert (entry["hom"], entry["ext1"], entry["ext2"]) == (0, 0, expected_ext2[j])
            records.append(entry)
            print(json.dumps({**entry, "seconds": time.monotonic() - started}), flush=True)
        result = {"date": datetime.now().astimezone().isoformat(), "agent": "/root",
                  "engine": "qpa-rust", "engine_version": importlib.metadata.version("qpa-rust"),
                  "python_version": platform.python_version(),
                  "field": "GF(17)", "scope": "V_0 against three indecomposable right projectives",
                  "conventions": "Right modules, row action, paths in traversal order",
                  "projective_target_records": records, "all_checks_passed": True,
                  "seconds": time.monotonic() - started}
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(result, indent=2) + "\n")
        return
    indices = range(8) if args.all_pairs else range(1)
    resolutions = []
    syzygies = []
    for i in indices:
        resolution = modules[i].projective_resolution()
        dims = [resolution.object(j).dimension_vector for j in range(4)]
        assert dims == [[8, 56, 288], [0, 48, 336], [0, 0, 56], [0, 0, 0]]
        syzygies.append(modules[i].first_syzygy())
        resolutions.append(dims)
        print(json.dumps({"stage": "resolution", "module": i, "dimensions": dims,
                          "seconds": time.monotonic() - started}), flush=True)
    rows = []
    for i in indices:
        row = []
        targets = range(8) if args.all_pairs else range(2)
        for j in targets:
            hom_basis = modules[i].hom_basis_to(modules[j]) or []
            assert len(hom_basis) == 1
            entry = {
                "source": i, "target": j,
                "hom": len(hom_basis),
                "nonzero_hom_is_isomorphism": hom_basis[0].is_isomorphism,
                "ext1": modules[i].ext1(modules[j]).dimension,
                "ext2": syzygies[i].ext1(modules[j]).dimension,
            }
            assert (entry["hom"], entry["ext1"], entry["ext2"]) == (1, 0, 127)
            assert entry["nonzero_hom_is_isomorphism"] == (i == j)
            row.append(entry)
            print(json.dumps({**entry, "seconds": time.monotonic() - started}), flush=True)
        rows.append(row)
    result = {
        "date": datetime.now().astimezone().isoformat(), "agent": "/root",
        "engine": "qpa-rust", "engine_version": importlib.metadata.version("qpa-rust"),
        "python_version": platform.python_version(),
        "command": "uv run python experiments/boundedness-counterexample/cyclic-eight-quadratic-encoding.py --all-pairs --output data/boundedness-counterexample/cyclic-eight-quadratic-encoding.json",
        "field": "GF(17)", "conventions": "Right modules, row action, paths in traversal order",
        "algebra_dimension": 53, "number_of_simples": 3,
        "simple_projective_dimensions": simple_pd,
        "module_matrices": specifications, "resolution_dimensions": resolutions,
        "pair_data": rows, "all_64_pairs_checked": args.all_pairs,
        "self_orthogonal": False, "boundedness_counterexample": False,
        "all_checks_passed": True, "seconds": time.monotonic() - started,
    }
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_checks_passed": True, "seconds": time.monotonic() - started}), flush=True)


if __name__ == "__main__":
    main()
