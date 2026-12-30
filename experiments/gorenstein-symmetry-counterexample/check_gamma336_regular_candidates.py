"""Check regular-dimension obstructions for the Appendix A algebra and specified variants."""

import argparse
from collections import defaultdict
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
from itertools import combinations, product
import json
from pathlib import Path
import platform

import qpa
import sympy as sp
from sympy.polys.matrices import DomainMatrix


Z = sp.Symbol("z")
SOURCE = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")
SITE_SETS = [(1,), (2,), (3,), (4,), (1, 2), (3, 4), (1, 4), (2, 3), (1, 2, 3, 4)]
# Tuples give the row w in the s,w relation, a downward arrow, a return
# arrow, and the coefficient of their traversal product at the preceding edge.
EDITS = {
    "ut": [("u", "t", "u", 1)],
    "vt": [("u", "t", "v", 1)],
    "ut-vt": [("u", "t", "u", 1), ("v", "t", "v", -1)],
    "tu+tv": [("u", "t", "u", 1), ("v", "t", "v", 1)],
    "vH": [("u", "H", "v", 1)],
    "uE": [("v", "E", "u", 1)],
    "vE": [("u", "E", "v", 1)],
}


def modified_relations(source, sites, edits):
    relations = [list(terms) for terms in source["relations"]]
    for site in sites:
        for row, down, up, coefficient in edits:
            index = 45 + 8 * site + 2 + "uv".index(row)
            edge = str(site - 1)
            assert any(word == ["s" + edge, row + edge] for _, word in relations[index])
            relations[index].append((coefficient, [down + edge, up + edge]))
    return relations


def evaluate(algebra, terms):
    value = algebra.zero()
    for coefficient, (first, second) in terms:
        word = algebra.generator(first) * algebra.generator(second)
        value += word.scale_left(algebra.field.element(coefficient))
    return value


def reflect(terms, shift):
    result = []
    for coefficient, word in terms:
        options = []
        for name in reversed(word):
            arrow, edge = name[0], str(3 - int(name[1:]))
            options.append([(-1, "s" + edge), (shift, "t" + edge)]
                           if arrow == "s" else [(1, arrow + edge)])
        for (a, first), (b, second) in product(*options):
            result.append((coefficient * a * b, [first, second]))
    return result


def cartan_by_returns(algebra):
    matrix = sp.zeros(5)
    for element in algebra.canonical_basis():
        path = element.leading_monomial
        returns = sum(str(arrow)[0] in "uv" for arrow in path.walk)
        assert path.length == int(path.source) - int(path.target) + 2 * returns
        matrix[int(path.source), int(path.target)] += Z ** returns
    assert matrix.subs(Z, 1).tolist() == algebra.cartan_matrix()
    assert sum(matrix.subs(Z, 1)) == int(algebra.dimension())
    return matrix


def coefficients(expression):
    return [int(c) for c in reversed(sp.Poly(expression, Z, domain=sp.ZZ).all_coeffs())]


def inspect(path_algebra, relations, shift):
    algebra = path_algebra.quotient([evaluate(path_algebra, terms) for terms in relations])
    cartan = cartan_by_returns(algebra)
    determinant = coefficients(cartan.det(method="domain-ge"))
    assert determinant[0] == 1
    record = {
        "dimension": int(algebra.dimension()),
        "cartan_by_returns": [[coefficients(entry) for entry in row] for row in cartan.tolist()],
        "determinant_ascending": determinant,
    }
    if abs(determinant[-1]) != 1:
        record["obstruction"] = "nonunit leading coefficient"
    else:
        assert shift is not None
        assert all(evaluate(algebra, reflect(terms, shift)).is_zero for terms in relations)
        record.update(obstruction="anti-involution", reflection_shift=shift,
                      verified_reflected_relations=len(relations))
    return record, cartan


def constant_terms(source):
    """Test simultaneous idempotent constants in the quadratic relations."""
    arrows = {label: (int(i), int(j)) for i, j, label in source["arrows"]}
    relations = source["relations"]
    ends = [(arrows[terms[0][1][0]][0], arrows[terms[0][1][1]][1])
            for terms in relations]
    loops = [r for r, (i, j) in enumerate(ends) if i == j]
    variable = {r: i for i, r in enumerate(loops)}
    multiples = defaultdict(list)
    for r, ((i, j), terms) in enumerate(zip(ends, relations, strict=True)):
        for a, (start, end) in arrows.items():
            if start == j:
                paths = {tuple(word) + (a,): c for c, word in terms}
                multiples[i, end].append((r, a, paths))
            if end == i:
                paths = {(a,) + tuple(word): c for c, word in terms}
                multiples[start, j].append((r, a, paths))

    equations = []
    overlaps = {}
    for (i, j), columns in sorted(multiples.items()):
        if abs(i - j) != 1:
            continue
        words = sorted(set().union(*(paths for _, _, paths in columns)))
        positions = {word: k for k, word in enumerate(words)}
        matrix = sp.MutableSparseMatrix(len(words), len(columns), {})
        for k, (_, _, paths) in enumerate(columns):
            for word, c in paths.items():
                matrix[positions[word], k] = c
        kernel = DomainMatrix.from_Matrix(matrix).nullspace().to_Matrix()
        overlaps[f"{i},{j}"] = kernel.rows
        for row in range(kernel.rows):
            by_arrow = defaultdict(lambda: [0] * len(loops))
            for k, (r, a, _) in enumerate(columns):
                if r in variable and kernel[row, k]:
                    by_arrow[a][variable[r]] += kernel[row, k]
            equations.extend(v for v in by_arrow.values() if any(v))

    constraints = sp.Matrix(equations)
    _, independent = DomainMatrix.from_Matrix(constraints.T).rref()
    minor = constraints.extract(independent, range(len(loops)))
    assert len(loops) == minor.rows == minor.cols == 40
    determinant = int(minor.det(method="domain-ge"))
    assert determinant
    return {"constant_relations_zero_based": loops, "cubic_kernel_dimensions": overlaps,
            "number_of_equations": constraints.rows,
            "independent_rows": list(independent),
            "independent_equations": minor.tolist(), "minor_determinant": determinant}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--pbw-constants", action="store_true",
                        help="Test all lower-degree relation terms by cubic overlaps")
    args = parser.parse_args()
    source = json.loads(args.input.read_text())
    assert source["field"] == "Q" and source["dimension"] == 336 and len(source["relations"]) == 97
    if args.pbw_constants:
        result = constant_terms(source)
        record = {"date": datetime.now().astimezone().isoformat(), "agent": "Codex /root",
                  "field": "Q", "python": platform.python_version(), "sympy": sp.__version__,
                  "input_sha256": sha256(args.input.read_bytes()).hexdigest(),
                  "program_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
                  **result}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(record, indent=2, default=int) + "\n")
        print("All 40 possible constants vanish in a path-length PBW deformation over Q.")
        return
    quiver = qpa.Quiver(list(map(str, source["vertices"])), [tuple(a) for a in source["arrows"]])
    path_algebra = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    original, cartan = inspect(path_algebra, source["relations"], shift=2)
    assert original["dimension"] == 336 and original["determinant_ascending"] == [1]

    corners = []
    for size in range(1, 5):
        for vertices in combinations(range(5), size):
            determinant = coefficients(cartan.extract(vertices, vertices).det(method="domain-ge"))
            assert determinant[0] == 1 and abs(determinant[-1]) > 1
            corners.append({"vertices": vertices, "determinant_ascending": determinant})

    variants = []
    for sites in SITE_SETS:
        for name, edits in EDITS.items():
            relations = modified_relations(source, sites, edits)
            shift = 1 if sites == (1, 2, 3, 4) and name == "tu+tv" else 2
            record, _ = inspect(path_algebra, relations, shift)
            variants.append({"sites": sites, "edit": name, **record})
    assert len(corners) == 30 and len(variants) == 63
    assert [(v["sites"], v["edit"], v["reflection_shift"]) for v in variants
            if v["obstruction"] == "anti-involution"] == [((4,), "uE", 2), ((1, 2, 3, 4), "tu+tv", 1)]

    certificate = {
        "date": datetime.now().astimezone().isoformat(),
        "agent": "Codex /root",
        "field": "Q",
        "qpa_rust": version("qpa-rust"),
        "sympy": sp.__version__,
        "python": platform.python_version(),
        "input_sha256": sha256(args.input.read_bytes()).hexdigest(),
        "program_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "edits": EDITS,
        "original": original,
        "proper_vertex_corners": corners,
        "variants": variants,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, indent=2) + "\n")
    print("Verified the reflection, all 30 proper vertex corners and all 63 specified variants.")


if __name__ == "__main__":
    main()
