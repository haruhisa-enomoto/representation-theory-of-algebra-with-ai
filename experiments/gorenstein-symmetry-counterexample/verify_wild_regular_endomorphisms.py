"""Build the seven rational examples; emit or replay their exact certificates."""
import argparse
import json
import platform
from datetime import datetime, timezone
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path

import qpa


ARROWS = ("x", "y", "z")
GRAMS = {
    "identity": [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
    "upper": [[1, 1, 0], [0, 1, 1], [0, 0, 1]],
}
IDENTITY = [[1, 0], [0, 1]]
DIAGONAL = [[0, 0], [0, 1]]
MODULES = {
    "flag": [IDENTITY, DIAGONAL, [[0, 1], [0, 0]]],
    "deformed": [IDENTITY, DIAGONAL, [[0, 1], [1, 0]]],
    "plane": [[[1, 0]], [[0, 1]], [[0, 0]]],
}
for name, point in {
    "p100": (1, 0, 0), "p010": (0, 1, 0),
    "p001": (0, 0, 1), "p111": (1, 1, 1),
}.items():
    MODULES[name] = [[[entry]] for entry in point]

# The two pd lists here refer to right E and to right E^op, respectively,
# where E's multiplication is ordinary function composition.
CASES = {
    "directed_flag": (["flag"], 25, None),
    "deformed_flag": (["deformed"], 25, ([0, 3, 3], [0, 3, 3])),
    "plane_and_point": (["plane", "p001"], 31, ([0, 4, 3, 3], [0, 4, 4, 4])),
    "four_points": (
        ["p100", "p010", "p001", "p111"], 52, ([0, 3, 3, 3, 3, 3], [0, 3, 3, 3, 3, 3])
    ),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def gram_algebra(gram):
    field = qpa.Field.rational()
    path = qpa.PathAlgebra(field, qpa.Quiver(["v"], [("v", "v", a) for a in ARROWS]))
    arrows = [path.generator(a) for a in ARROWS]
    socle = arrows[0] * arrows[0]
    relations = []
    for i, a in enumerate(arrows):
        for j, b in enumerate(arrows):
            if (i, j) == (0, 0):
                continue
            relation = a * b
            if gram[i][j] == 1:
                relation = relation - socle
            relations.append(relation)
    algebra = path.quotient(relations)
    require(int(algebra.dimension()) == 5, "Gram algebra dimension")
    return algebra


def proper_module(algebra, name):
    blocks = MODULES[name]
    top, radical = len(blocks[0]), len(blocks[0][0])
    dimension = top + radical
    actions = []
    for arrow, block in zip(ARROWS, blocks):
        require(len(block) == top and all(len(row) == radical for row in block), name)
        matrix = [[0] * dimension for _ in range(dimension)]
        for i, row in enumerate(block):
            matrix[i][top:] = row
        actions.append((arrow, matrix))
    return algebra.module_from_integer_matrices([dimension], actions)


def ordered_vertices(algebra, cartan):
    projectives = list(algebra.indecomposable_projectives())
    injectives = list(algebra.indecomposable_injectives())
    units = [[int(i == j) for j in range(len(cartan))] for i in range(len(cartan))]
    require([p.top_projection().range.dimension_vector for p in projectives] == units,
            "projective top indexing")
    require([w.socle_inclusion().source.dimension_vector for w in injectives] == units,
            "injective socle indexing")
    require([p.dimension_vector for p in projectives] == cartan, "Cartan orientation")
    return projectives, injectives


def exact_pds(injectives, expected):
    dimensions = []
    for module, target in zip(injectives, expected, strict=True):
        dimension = module.projective_dimension(4)
        require(dimension == target, "incorrect finite projective dimension")
        final = module.nth_syzygy(dimension) if dimension else module
        require(final.is_projective, "terminal syzygy should be projective")
        if dimension:
            previous = module.nth_syzygy(dimension - 1) if dimension > 1 else module
            require(not previous.is_projective, "nonminimal projective dimension")
        dimensions.append(dimension)
    return dimensions


def sparse_map(morphism):
    sparse = []
    for matrix in morphism.vertex_matrices:
        entries = []
        for i, row in enumerate(matrix):
            for j, value in enumerate(row):
                rational = Fraction(str(value))
                if rational:
                    scalar = rational.numerator if rational.denominator == 1 else str(rational)
                    entries.append([i, j, scalar])
        sparse.append(entries)
    return sparse


def replay_map(source, target, sparse):
    matrices = []
    for rows, cols, entries in zip(
        source.dimension_vector, target.dimension_vector, sparse, strict=True
    ):
        matrix = [[0] * cols for _ in range(rows)]
        for i, j, value in entries:
            require(0 <= i < rows and 0 <= j < cols, "isomorphism entry outside matrix")
            require(matrix[i][j] == 0 and Fraction(value) != 0, "invalid sparse entry")
            matrix[i][j] = Fraction(value)
        matrices.append(matrix)
    # QPA checks every arrow-commutativity equation on construction.
    return source.homomorphism_to(target, matrices)


def periodic_certificate(injective, saved=None):
    syzygies = [injective]
    for _ in range(5):
        syzygies.append(syzygies[-1].nth_syzygy(1))
    fourth, fifth = syzygies[4:]
    require(fourth.dimension_vector == fifth.dimension_vector == [16, 8, 20],
            "unexpected dimensions of returning modules")
    if saved is None:
        sparse = sparse_map(fourth.isomorphism_to(fifth))
    else:
        sparse = saved["omega4_to_omega5"]
    comparison = replay_map(fourth, fifth, sparse)
    require(comparison.is_isomorphism, "saved map is not a module isomorphism")
    require(not fourth.is_projective and not fifth.is_projective, "projective return")
    end_dimension = fourth.hom_dimension_to(fourth)
    through_projectives = len(fourth.hom_factoring_through_projectives_to(fourth))
    stable_dimension = end_dimension - through_projectives
    require(stable_dimension > 0, "zero stable endomorphism object")
    return {
        "injective_vertex": "k",
        "syzygy_dimension_vectors_0_through_5": [v.dimension_vector for v in syzygies],
        "omega4_top": fourth.top_projection().range.dimension_vector,
        "omega4_nonprojective": True,
        "omega5_nonprojective": True,
        "endomorphism_dimension": end_dimension,
        "factoring_through_projectives_dimension": through_projectives,
        "stable_endomorphism_dimension": stable_dimension,
        "ordinary_isomorphism_checked": True,
        "omega4_to_omega5": sparse,
    }


def run_case(algebra, case, saved=None):
    names, expected_size, finite = CASES[case]
    modules = [algebra.indecomposable_projectives()[0], algebra.simple_modules()[0]]
    modules += [proper_module(algebra, name) for name in names]
    hom = [[source.hom_dimension_to(target) for target in modules] for source in modules]
    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(modules, 12)
    require(not converted.relations_may_be_incomplete, "endomorphism presentation incomplete")
    raw = converted.algebra.quotient_algebra
    size = int(raw.dimension())
    require(size == sum(map(sum, hom)) == expected_size, "endomorphism dimension mismatch")
    # The converted quiver reads maps in path order. Usual composition reverses it.
    end = raw.opposite()
    projectives, injectives = ordered_vertices(end, [list(col) for col in zip(*hom)])
    _, opposite_injectives = ordered_vertices(raw, hom)
    result = {"vertex_order": ["R", "k", *names], "dimension": size}
    if finite:
        left = exact_pds(injectives, finite[0])
        right = exact_pds(opposite_injectives, finite[1])
        require([p.injective_dimension(4) for p in projectives] == right, "duality check")
        result.update(
            right_E_injective_pds=left, right_E_projective_ids=right,
            left_regular_id=max(left), right_regular_id=max(right),
        )
    else:
        for label, side in [("right_E", injectives), ("right_E_op", opposite_injectives)]:
            result[label] = periodic_certificate(side[1], None if saved is None else saved[label])
        result.update(left_regular_id="infinity", right_regular_id="infinity")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--output", type=Path)
    modes.add_argument("--verify", type=Path)
    args = parser.parse_args()
    saved = json.loads(args.verify.read_text()) if args.verify else None
    inputs = {
        "grams": GRAMS, "module_blocks_in_xyz_order": MODULES, "field": "Q",
        "converted_presentation_bound": 12, "finite_pd_bound": 4,
        "sparse_isomorphism_format": "one list per vertex; zero-based [row,column,rational]",
    }
    cases = {}
    for gram_name, gram in GRAMS.items():
        algebra = gram_algebra(gram)
        for case in CASES:
            if case == "four_points" and gram_name != "identity":
                continue
            key = f"{gram_name}/{case}"
            cases[key] = run_case(algebra, case, saved and saved["cases"][key])
    if saved:
        require(saved["inputs"] == inputs and saved["cases"] == cases, "certificate mismatch")
        print(f"Verified {len(cases)} algebras and four periodic maps over Q.")
        return
    result = {
        "format_version": 1, "inputs": inputs, "cases": cases,
        "run": {
            "date_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "agent": "Codex /root/finite_side", "engine": "qpa-rust",
            "engine_version": version("qpa-rust"), "python": platform.python_version(),
            "os": platform.system(), "architecture": platform.machine(),
        },
    }
    args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    print(f"Wrote {len(cases)} algebras and four periodic maps to {args.output}.")


if __name__ == "__main__":
    main()
