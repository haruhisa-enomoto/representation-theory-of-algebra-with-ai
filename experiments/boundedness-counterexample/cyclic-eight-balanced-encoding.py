"""Check a cyclic input with nonperfect left endomorphism action over GF(17)."""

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
    names = ("s", "p", "a", "b", "c", "d", "e", "f", "g", "x", "y")
    quiver = qpa.Quiver(
        ["v0", "v1", "v2"],
        [("v0", "v1", name + "0") for name in names]
        + [("v1", "v2", name + "1") for name in names],
    )
    parent = qpa.PathAlgebra(field, quiver)
    gen = parent.generator

    def product(left, right):
        return gen(left + "0") * gen(right + "1")

    def linear(name):
        return product("s", name)

    relations = [product(name, "s") - linear(name) for name in names[1:]]
    relations += [
        product("p", "p") - linear("p"),
        product("p", "a") - linear("a"),
        product("a", "p") - linear("a"),
        product("p", "x") - linear("x"),
        product("x", "p"),
        product("p", "y"),
        product("y", "p") - linear("y"),
        product("x", "y") - product("g", "d"),
        product("y", "x"),
        product("a", "x"),
        product("y", "a"),
        linear("g") - product("a", "c"),
        linear("c") - product("a", "a"),
        linear("d") - product("c", "c"),
        product("d", "d"),
        linear("e") - product("b", "b"),
        linear("f") - product("e", "e"),
        product("f", "f") - product("s", "s"),
        product("b", "p") - product("p", "b"),
        product("b", "a") - product("a", "b").scale_left(field.element(2)),
        product("b", "x") - product("x", "b"),
        product("b", "y") - product("y", "b").scale_left(field.element(9)),
    ]
    algebra = parent.quotient(relations)
    assert algebra.dimension() == "114"
    modules = []
    specifications = []
    for i in range(8):
        matrices = {
            "s": [[int(j == k) for k in range(9)] for j in range(9)],
            "p": [[int(j == k and j < 8) for k in range(9)] for j in range(9)],
            "x": [[int(j == 0 and k == 8) for k in range(9)] for j in range(9)],
            "y": [[int(j == 8 and k == 7) for k in range(9)] for j in range(9)],
        }
        for name, power in (("a", 1), ("c", 2), ("d", 4), ("g", 3)):
            matrices[name] = [
                [int(j < 8 and k < 8 and k == j + power) for k in range(9)]
                for j in range(9)
            ]
        for name, power in (("b", 1), ("e", 2), ("f", 4)):
            matrices[name] = [
                [pow(2, ((i - (j if j < 8 else 0)) * power) % 8, 17)
                 * int(j == k) for k in range(9)]
                for j in range(9)
            ]
        modules.append(algebra.module_from_integer_matrices(
            [9, 9, 9],
            [(name + str(layer), matrices[name]) for layer in (0, 1) for name in names],
        ))
        specifications.append(matrices)
    return algebra, modules, specifications


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    started = time.monotonic()
    algebra, modules, specifications = build()
    simple_pd = [module.projective_dimension(3) for module in algebra.simple_modules()]
    assert simple_pd == [2, 1, 0]
    source = modules[0]
    resolution = source.projective_resolution()
    resolution_dims = [resolution.object(i).dimension_vector for i in range(4)]
    assert resolution_dims == [[9, 99, 801], [0, 90, 990], [0, 0, 198], [0, 0, 0]]
    syzygy = source.first_syzygy()
    print(json.dumps({"stage": "constructed", "seconds": time.monotonic() - started}), flush=True)
    records = []
    for j, target in enumerate(modules):
        entry = {
            "source": 0, "target": j,
            "hom": len(source.hom_basis_to(target) or []),
            "ext1": source.ext1(target).dimension,
            "ext2": syzygy.ext1(target).dimension,
        }
        assert (entry["hom"], entry["ext1"], entry["ext2"]) == (1, 0, 1052)
        records.append(entry)
        print(json.dumps({**entry, "seconds": time.monotonic() - started}), flush=True)
    result = {
        "date": datetime.now().astimezone().isoformat(), "agent": "/root",
        "engine": "qpa-rust", "engine_version": importlib.metadata.version("qpa-rust"),
        "python_version": platform.python_version(), "field": "GF(17)",
        "conventions": "Right modules, row action, paths in traversal order",
        "scope": "Eight pairs from V_0 and its full minimal projective resolution; all-pair transfer is a separate cyclic-rotation proof",
        "algebra_dimension": 114, "number_of_simples": 3,
        "simple_projective_dimensions": simple_pd,
        "module_arrow_matrices": specifications,
        "source_resolution_dimensions": resolution_dims,
        "pair_records": records,
        "self_orthogonal": False, "boundedness_counterexample": False,
        "all_checks_passed": True, "seconds": time.monotonic() - started,
    }
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_checks_passed": True, "seconds": time.monotonic() - started}), flush=True)


if __name__ == "__main__":
    main()
