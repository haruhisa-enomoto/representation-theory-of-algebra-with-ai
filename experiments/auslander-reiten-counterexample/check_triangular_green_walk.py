"""Check the delayed Ext return of an endpoint of a doubled line after triangular extension."""
import argparse
from importlib.metadata import version
import json
from pathlib import Path

import qpa


OUTPUT = Path("data/auslander-reiten-counterexample/triangular-green-walk.json")


def doubled_line_extension(size, characteristic):
    field = qpa.Field.prime(characteristic) if characteristic else qpa.Field.rational()
    vertices = [f"{layer}{i}" for layer in ("t", "b") for i in range(size)]
    arrows = []
    names = {}
    for layer in ("t", "b"):
        for i in range(size - 1):
            for tail, head in ((i, i + 1), (i + 1, i)):
                name = f"{layer}a{tail}_{head}"
                arrows.append((f"{layer}{tail}", f"{layer}{head}", name))
                names[layer, tail, head] = name
    arrows += [(f"t{i}", f"b{i}", f"v{i}") for i in range(size)]
    paths = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    horizontal = {edge: paths.generator(name) for edge, name in names.items()}
    vertical = [paths.generator(f"v{i}") for i in range(size)]
    neighbours = [[j for j in (i - 1, i + 1) if 0 <= j < size] for i in range(size)]
    relations = []
    for layer in ("t", "b"):
        for i, adjacent in enumerate(neighbours):
            backtracks = []
            for j in adjacent:
                first = horizontal[layer, i, j]
                for k in neighbours[j]:
                    pair = first * horizontal[layer, j, k]
                    if i != k:
                        relations.append(pair)
                    else:
                        backtracks.append(pair)
                        relations.extend(pair * horizontal[layer, k, ell] for ell in neighbours[k])
            if len(backtracks) == 2:
                relations.append(backtracks[0] - backtracks[1])
            if layer == "b" and i == 0:
                relations.append(backtracks[0])
    for _, i, j in (key for key in horizontal if key[0] == "t"):
        relations.append(horizontal["t", i, j] * vertical[j] - vertical[i] * horizontal["b", i, j])
    return paths.quotient(relations)


def endpoint_ext(size, characteristic):
    algebra = doubled_line_extension(size, characteristic)
    dimension = int(algebra.dimension())
    assert dimension == 12 * size - 8
    simple = algebra.simple_modules()[0]
    projectives = algebra.indecomposable_projectives()
    targets = [simple, *projectives]
    rows = [[simple.hom_basis_with_coefficients_to(module).dimension for module in targets]]
    syzygy = simple
    for degree in range(1, 4 * size + 1):
        rows.append(list(syzygy.ext1_dimensions(targets)))
        syzygy = syzygy.first_syzygy()
    for degree, row in enumerate(rows):
        occurrence = int(degree % (2 * size) in (0, 2 * size - 1))
        assert row[0] == occurrence, (degree, row)
        totals = (sum(row[1:size + 1]), sum(row[size + 1:]))
        assert totals == (occurrence, occurrence if degree else 0), (degree, totals)
    return {"vertices_in_line": size, "characteristic": characteristic,
            "dimension": dimension, "hom_and_ext_rows_to_endpoint_then_projectives": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", type=int, nargs="+", default=[2, 3, 4, 5])
    parser.add_argument("--characteristics", type=int, nargs="+", default=[0, 2, 3])
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if min(args.sizes) < 2:
        parser.error("each line must have at least two vertices")
    result = {"qpa_rust_version": version("qpa-rust"),
              "cases": [endpoint_ext(n, p) for n in args.sizes for p in args.characteristics]}
    if args.check:
        assert result == json.loads(args.output.read_text())
    else:
        args.output.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
