"""Verify the finite ingredients of the derived-delooping counterexample.

The accompanying proof excludes every value-one certificate and controls
arbitrary left modules. This program checks the presentations, Hom-space
obstruction, syzygy identities, and a left projective-dimension-one witness.
"""

import argparse
import importlib.metadata
import json
import platform
from datetime import datetime
from functools import reduce
from itertools import product
from pathlib import Path

import qpa


LOOPS = ["x", "y"]
WORDS = [(), ("x",), ("y",), *product(LOOPS, repeat=2)]
ARROWS = [("o", "o", x) for x in LOOPS]
ARROWS += [("v", "o", f"a{i}{j}") for i, j in product(range(2), repeat=2)]
RELATIONS = [[(1, list(w))] for w in product(LOOPS, repeat=3)]
RELATIONS += [[(1, [f"a{i}{j}", LOOPS[1-i]])] for i, j in product(range(2), repeat=2)]
RELATIONS += [[(1, [f"a0{j}", "x"]), (-1, [f"a1{j}", "y"])] for j in range(2)]
RELATIONS += [[(1, ["a00", "x", "y"])], [(1, ["a01", "x", "x"])]]
RELATIONS += [[(1, ["a00", "x", "x"]), (-1, ["a01", "x", "y"])]]


def algebra(field, opposite=False):
    arrows = [(t, s, a) for s, t, a in ARROWS] if opposite else ARROWS
    path = qpa.PathAlgebra(field, qpa.Quiver(["v", "o"], arrows))
    relations = []
    for terms in RELATIONS:
        value = path.zero()
        for coefficient, word in terms:
            ordered = list(reversed(word)) if opposite else word
            term = reduce(lambda a, b: a * b, [path.generator(a) for a in ordered])
            value = value + term if coefficient == 1 else value - term
        relations.append(value)
    return path.quotient(relations)


def word_actions(dual=False):
    actions = []
    for arrow in LOOPS:
        matrix = [[0] * len(WORDS) for _ in WORDS]
        for i, word in enumerate(WORDS):
            if dual:
                if word and word[0] == arrow:
                    matrix[i][WORDS.index(word[1:])] = 1
            elif len(word) < 2:
                matrix[i][WORDS.index((*word, arrow))] = 1
        actions.append((arrow, matrix))
    return actions


def direct_sum(modules):
    result = qpa.MatrixModule.direct_sum(modules)
    assert result is not None
    return result


def verify(field, field_name):
    base = qpa.QuotientAlgebra.truncated(
        field, qpa.Quiver(["o"], [("o", "o", a) for a in LOOPS]), 3
    )
    simple = base.simple_modules()[0]
    projective = base.indecomposable_projectives()[0]
    injective = base.module_from_integer_matrices([7], word_actions(dual=True))
    assert injective.isomorphic_to(base.indecomposable_injectives()[0])
    length_two_actions = [
        ("x", [[0, 1, 0], [0, 0, 0], [0, 0, 0]]),
        ("y", [[0, 0, 1], [0, 0, 0], [0, 0, 0]]),
    ]
    length_two = base.module_from_integer_matrices([3], length_two_actions)
    radical = injective.radical()
    assert radical.dimension == 3
    assert radical.socle().dimension == 1
    hom_injective = injective.hom_basis_to(projective)
    hom_radical = radical.hom_basis_to(projective)
    assert len(hom_injective) == 16
    assert len(hom_radical) == 8
    assert all(injective.radical_inclusion().compose(h).is_zero for h in hom_injective)
    assert all(radical.socle_inclusion().compose(h).is_zero for h in hom_radical)
    assert not radical.is_nth_syzygy(1)
    assert simple.first_syzygy().isomorphic_to(direct_sum([length_two] * 2))
    assert length_two.first_syzygy().isomorphic_to(direct_sum([simple] * 4))
    omega_injective = injective.first_syzygy()
    expected = direct_sum([length_two] * 6 + [simple] * 3)
    assert omega_injective.isomorphic_to(expected)
    print(f"PASS {field_name}: local Hom obstruction and syzygy identities", flush=True)

    extension = algebra(field)
    assert extension.dimension() == "15"
    assert extension.is_admissible
    source_simple, old_simple = extension.simple_modules()
    source_projective, old_projective = extension.indecomposable_projectives()
    assert source_projective.dimension_vector == [1, 7]
    assert old_projective.dimension_vector == [0, 7]
    inflated_injective = extension.module_from_integer_matrices([0, 7], word_actions(dual=True))
    inflated_length_two = extension.module_from_integer_matrices([0, 3], length_two_actions)
    assert source_simple.first_syzygy().isomorphic_to(inflated_injective)
    assert old_simple.first_syzygy().isomorphic_to(direct_sum([inflated_length_two] * 2))
    assert inflated_length_two.first_syzygy().isomorphic_to(direct_sum([old_simple] * 4))
    assert source_simple.nth_syzygy(2).isomorphic_to(
        direct_sum([inflated_length_two] * 6 + [old_simple] * 3)
    )
    resolution = source_simple.projective_resolution()
    terms = [resolution.object(i).dimension_vector for i in range(3)]
    assert terms == [[1, 7], [0, 28], [0, 63]]

    opposite = algebra(field, opposite=True)
    assert opposite.dimension() == "15"
    left_witness = opposite.module_from_integer_matrices([0, 7], word_actions())
    assert left_witness.projective_dimension(2) == 1
    left_syzygy = left_witness.first_syzygy()
    assert left_syzygy.dimension_vector == [7, 0]
    assert left_syzygy.is_projective
    print(f"PASS {field_name}: 15-dimensional extension and left pd-one witness", flush=True)
    return {
        "field": field_name,
        "base_dimension": 7,
        "extension_dimension": 15,
        "hom_injective_to_regular_dimension": 16,
        "hom_radical_to_regular_dimension": 8,
        "all_maps_injective_to_regular_kill_radical": True,
        "all_maps_radical_to_regular_kill_socle": True,
        "radical_of_injective_is_torsionless": False,
        "omega_simple": {"L": 2},
        "omega_L": {"S": 4},
        "omega_injective": {"L": 6, "S": 3},
        "source_simple_resolution_first_terms": terms,
        "left_witness_dimension_vector": [0, 7],
        "left_witness_projective_dimension": 1,
        "left_witness_syzygy_dimension_vector": [7, 0],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    rows = [verify(field, name) for name, field in [
        ("Q", qpa.Field.rational()), ("F_2", qpa.Field.prime(2))
    ]]
    result = {
        "generated_at": datetime.now().astimezone().isoformat(),
        "engine": "QPA Rust port through Python bindings",
        "engine_version": importlib.metadata.version("qpa-rust"),
        "python_version": platform.python_version(),
        "module_side": "right; left witness is computed over the explicit opposite presentation",
        "path_products": "traversal order",
        "scope": "finite proof ingredients over Q and F_2; all-field lower bound and big finitistic dimension are proved in the note",
        "vertices": ["v", "o"],
        "arrows": ARROWS,
        "relations_as_signed_path_sums": RELATIONS,
        "dual_word_basis": [list(w) for w in WORDS],
        "dual_word_actions": word_actions(dual=True),
        "checks": rows,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(args.out)


if __name__ == "__main__":
    main()
