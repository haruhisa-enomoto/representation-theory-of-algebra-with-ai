"""Compute the penultimate regular Ext and the first injective terms of the top Ext for the rational five-vertex core."""

import argparse
import json
import platform
from datetime import datetime, timezone
from importlib.metadata import version
from itertools import combinations
from math import comb
from pathlib import Path

import qpa
from sympy import Matrix, Symbol

SOURCE = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")


def wedge_sign(word):
    if len(set(word)) != len(word):
        return 0
    inversions = sum(a > b for i, a in enumerate(word) for b in word[i + 1 :])
    return (-1) ** inversions


def differential_terms(form, basis_index, highest_weight):
    # Chevalley–Eilenberg differential with central scalar highest_weight + 2.
    exterior_differentials = [((2, 0), -2), ((2, 1), 2), ((0, 1), -1), ((), 0)]
    for position, generator in enumerate(form):
        pair, coefficient = exterior_differentials[generator]
        if coefficient:
            yield (
                form[:position] + pair + form[position + 1 :],
                basis_index,
                (-1) ** position * coefficient,
            )
    actions = (
        (0, basis_index - 1, highest_weight - basis_index + 1 if basis_index else 0),
        (1, basis_index + 1, basis_index + 1 if basis_index < highest_weight else 0),
        (2, basis_index, highest_weight - 2 * basis_index),
        (3, basis_index, highest_weight + 2),
    )
    for generator, target, coefficient in actions:
        if coefficient:
            yield (generator,) + form, target, coefficient


def lowering_module(algebra, highest_weight):
    size = highest_weight + 1
    forms = [list(combinations(range(4), 4 - vertex)) for vertex in range(5)]
    dimensions = [size * len(space) for space in forms]
    actions = []
    for vertex in range(4):
        for letter in "EFHts":
            # QPA row-vector matrices for the dual arrows transpose the old left action.
            matrix = [[0] * dimensions[vertex + 1] for _ in range(dimensions[vertex])]
            for j, form in enumerate(forms[vertex + 1]):
                for basis_index in range(size):
                    terms = (
                        differential_terms(form, basis_index, highest_weight)
                        if letter == "s"
                        else ((("EFHt".index(letter),) + form, basis_index, 1),)
                    )
                    for word, target, coefficient in terms:
                        sign = wedge_sign(word)
                        if sign:
                            i = forms[vertex].index(tuple(sorted(word)))
                            matrix[size * i + target][size * j + basis_index] += (
                                sign * coefficient
                            )
            actions.append((f"{letter}{vertex}_op", matrix))
    return algebra.module_from_matrices(dimensions, actions)


def penultimate_regular_ext(algebra, terminal):
    lowering = lowering_module(algebra.opposite(), 1)
    assert lowering.dimension_vector == [2, 8, 12, 8, 2]
    resolution = lowering.projective_resolution()
    heads = [resolution.object(i).top().dimension_vector for i in range(8)]
    assert heads == [
        [2, 0, 0, 0, 0],
        [1, 2, 0, 0, 0],
        [1, 1, 2, 0, 0],
        [0, 1, 1, 2, 0],
        [0, 0, 1, 1, 2],
        [0, 0, 0, 1, 1],
        [0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0],
    ]
    # The Nakayama image of the resolution is the field dual of the regular Hom complex.
    fifth = resolution.differential(5).nakayama()
    sixth = resolution.differential(6).nakayama()
    assert sixth.compose(fifth).is_zero
    cycles = fifth.kernel_inclusion()
    boundaries = sixth.image_inclusion()
    inclusion = cycles.lift_inclusion(boundaries)
    extension = inclusion.cokernel().dual()
    maps = extension.hom_basis_to(terminal)
    assert len(maps) == 1 and maps[0].is_isomorphism
    return {
        "projective_heads": heads,
        "cycles": cycles.source.dimension_vector,
        "boundaries": boundaries.source.dimension_vector,
        "dimension": extension.dimension_vector,
        "hom_to_terminal": len(maps),
        "basis_map_is_isomorphism": maps[0].is_isomorphism,
    }


def quotient_lowering_syzygies(quotient, cartan):
    opposite = quotient.opposite()
    simple = opposite.simple_modules()[4]
    coordinates = Matrix(simple.dimension_vector).T * cartan.T.inv()
    assert any(c.q != 1 for c in coordinates)
    witnesses = []
    for weight, depth in ((0, 5), (1, 4)):
        syzygy = lowering_module(opposite, weight)
        for _ in range(depth):
            syzygy = syzygy.first_syzygy()
        inclusions = simple.hom_basis_to(syzygy)
        projections = syzygy.hom_basis_to(simple)
        assert any(i.compose(p).is_isomorphism for i in inclusions for p in projections)
        witnesses.append(
            {
                "highest_weight": weight,
                "syzygy_degree": depth,
                "simple_summand_vertex": 4,
                "syzygy_dimension": syzygy.dimension_vector,
                "syzygy_top": syzygy.top().dimension_vector,
            }
        )
    return witnesses


def faithful_quotient(path, relations, terminal):
    annihilator = terminal.annihilator()
    quotient = path.quotient(
        relations + [basis.quotient_element.representative for basis in annihilator]
    )
    cartan = Matrix([p.dimension_vector for p in quotient.indecomposable_projectives()])
    assert len(annihilator) == 76 and int(quotient.dimension()) == 260
    assert cartan.det() == -5
    witnesses = []
    for c, vector in ((cartan, [1, 1, 3, 1, 2]), (cartan.T, [0, 1, 1, 3, 3])):
        u = Matrix(vector)
        assert (c * u) % 5 == Matrix.zeros(5, 1)
        residue = (u.T * c) % 5
        assert residue != Matrix.zeros(1, 5)
        witnesses.append({"kernel": vector, "row_product_mod_five": list(residue)})
    old = Matrix(5, 5, lambda i, j: comb(5, i - j) if i >= j else 0)
    ideal = cartan - old
    z = Symbol("z")
    determinant = (old + z * ideal).det().expand()
    assert determinant == 1 - 2 * z + 12 * z**2 - 16 * z**3
    w = Matrix([[1, 4, 6, 4, 1]])
    assert w * old.T.inv() * ideal.T == Matrix.zeros(1, 5)
    assert w * (old.inv() * ideal) ** 5 != Matrix.zeros(1, 5)
    return {
        "annihilator_dimension": len(annihilator),
        "dimension": int(quotient.dimension()),
        "cartan": cartan.tolist(),
        "determinant": int(cartan.det()),
        "graded_determinant_ascending": [
            int(determinant.coeff(z, k)) for k in range(4)
        ],
        "left_and_right_mod_five": witnesses,
        "lowering_syzygies": quotient_lowering_syzygies(quotient, cartan),
    }


def extension_at_middle_projective(algebra, terminal, projectives):
    second_syzygy = terminal.first_syzygy().first_syzygy()
    assert second_syzygy.dimension_vector == [20, 32, 23, 10, 2]
    assert second_syzygy.ext1_dimension(terminal) == 2
    radical = projectives[2].radical()
    extension = radical.ext1(terminal)
    assert extension.dimension == 2
    samples = []
    for first, second in ((1, 0), (0, 1), (1, 1), (2, 3)):
        cocycle = (
            extension.basis[0]
            .scale(algebra.field.element(first))
            .add(extension.basis[1].scale(algebra.field.element(second)))
        )
        module = extension.syzygy_inclusion.push_out_with(cocycle)[0].range
        generator = list(projectives) + [terminal, module]
        hom = Matrix([[u.hom_dimension_to(v) for v in generator] for u in generator])
        assert sum(hom) == 642 and hom.det() == 1 and hom[-1, -1] == 31
        assert len(module.endomorphism_algebra().radical_basis_matrices) == 30
        assert terminal.ext1_dimension(module) == 0
        assert (
            module.hom_dimension_to(terminal) == 18
            and terminal.hom_dimension_to(module) == 1
        )
        samples.append(
            {
                "extension_coordinates": [first, second],
                "dimension": module.dimension_vector,
                "endomorphism_radical_dimension": 30,
                "hom_table": hom.tolist(),
            }
        )
    return {
        "second_syzygy": second_syzygy.dimension_vector,
        "third_self_extension": 2,
        "extensions_of_middle_projective_radical": samples,
    }


def check(source):
    record = json.loads(source.read_text())
    quiver = qpa.Quiver(
        [str(i) for i in record["vertices"]], [tuple(row) for row in record["arrows"]]
    )
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    relations = []
    for terms in record["relations"]:
        relation = path.zero()
        for coefficient, word in terms:
            relation += path.element(quiver.path(word)).scale_left(
                path.field.element(coefficient)
            )
        relations.append(relation)
    algebra = path.quotient(relations)
    projectives = algebra.indecomposable_projectives()
    projective = projectives[4]
    generator = projective.minimal_generating_set()[0]
    s_image = generator.act_by(algebra.path(quiver.path(["s3"])))
    t_image = generator.act_by(algebra.path(quiver.path(["t3"])))
    relation = s_image.add(t_image.scale_left(algebra.field.element(-2)))
    terminal = projective.subrepresentation_inclusion([relation]).cokernel()
    envelope = terminal.injective_envelope()
    first = terminal.socle().dimension_vector
    second = envelope.cokernel().socle().dimension_vector
    assert first == [2, 0, 0, 0, 0] and second == [0, 2, 0, 0, 0]
    w = Matrix([1, 4, 6, 4, 1])
    cartan = Matrix([m.dimension_vector for m in projectives])
    assert cartan == Matrix(record["cartan_matrix"])
    alternating = Matrix([1, -1, 1, -1, 1])
    assert cartan * alternating == cartan.T * alternating == w
    assert Matrix(
        terminal.dimension_vector
    ) == 3 * w and terminal.top().dimension_vector == [0, 0, 0, 0, 1]
    assert int(algebra.dimension()) == 336 and max(cartan[0, 4], cartan[4, 0]) == 13
    cosyzygy = envelope.cokernel()
    second_cosyzygy = cosyzygy.injective_envelope().cokernel()
    assert terminal.hom_dimension_to(cosyzygy) == 5
    assert terminal.hom_dimension_to(second_cosyzygy) == 19
    assert terminal.ext1_dimension(terminal) == 0
    assert terminal.hom_dimension_to(terminal) == 1
    return {
        "terminal_extensions": extension_at_middle_projective(
            algebra, terminal, projectives
        ),
        "faithful_quotient": faithful_quotient(path, relations, terminal),
        "endomorphism_dimension": 1,
        "degree_five_of_first_lowering_module": penultimate_regular_ext(
            algebra, terminal
        ),
        "first_self_extension": 0,
        "hom_to_first_and_second_cosyzygy": [5, 19],
        "first_cosyzygy_dimension": cosyzygy.dimension_vector,
        "second_cosyzygy_dimension": second_cosyzygy.dimension_vector,
        "cartan_source_row": cartan.tolist(),
        "top": terminal.top().dimension_vector,
        "dimension": terminal.dimension_vector,
        "socle": first,
        "hull": envelope.range.dimension_vector,
        "first_cosyzygy_socle": second,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = json.loads(json.dumps(check(args.source), default=int))
    if args.output:
        run = {
            "field": "Q",
            "date_utc": datetime.now(timezone.utc).isoformat(),
            "python": platform.python_version(),
            "qpa-rust": version("qpa-rust"),
            "sympy": version("sympy"),
            "source": str(args.source),
        }
        args.output.write_text(
            json.dumps({"run": run, "result": result}, indent=2) + "\n"
        )
    else:
        stored = json.loads(args.verify.read_text())
        if stored["run"]["field"] != "Q" or stored["result"] != result:
            raise ValueError("The stored terminal-module certificate differs.")
    print(
        "Verified the two adjacent regular Ext groups, the terminal injective terms and the Cartan identities."
    )


if __name__ == "__main__":
    main()
