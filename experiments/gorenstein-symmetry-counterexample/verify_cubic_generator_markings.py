"""QPA Hom tables for the generator and flag markings of the rational cubic coefficient."""

import argparse
import itertools
import json
from importlib.metadata import version
from pathlib import Path

import qpa


LETTERS = {"e": (0, 0), "x": (1, 0), "t": (0, 1), "u": (1, 1)}
RELATIONS = (("ex", "xe"), ("et", "te"), ("eu", "ue"), ("eu", "xt"), ("tx", "xu"))


def multiply(left, right):
    """Product of the normal forms x^a t^b for tx=x²t."""
    a, b = left
    c, d = right
    return a + 2**b * c, b + d


def coefficient_algebra():
    arrows = [(str(i), str(i + 1), f"{i}{key}") for i in range(2) for key in LETTERS]
    path = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(["0", "1", "2"], arrows))

    def word(monomial):
        # QPA acts on rows; informal words are written in composition order.
        return path.generator("0" + monomial[1]) * path.generator("1" + monomial[0])

    return path.quotient([word(x) - word(y) for x, y in RELATIONS])


def module(algebra, dimensions, matrices):
    arrows = [
        (f"{i}{letter}", matrix)
        for (i, letter), matrix in matrices.items()
        if dimensions[i] and dimensions[i + 1] and any(any(row) for row in matrix)
    ]
    return algebra.module_from_integer_matrices(dimensions, arrows)


def monomial_module(algebra, layers):
    arrows = {
        (i, letter): [
            [int(multiply(element, src) == dst) for dst in layers[i + 1]]
            for src in layers[i]
        ]
        for i in range(2)
        for letter, element in LETTERS.items()
    }
    return module(algebra, [len(s) for s in layers], arrows)


def models(algebra):
    terms = {0: {(0, 0)}, -1: set()}
    for i in (1, 2):
        terms[i] = {multiply(x, y) for x in LETTERS.values() for y in terms[i - 1]}
    old = list(algebra.indecomposable_projectives())
    assert int(algebra.dimension()) == 22
    images, extras = [], {}
    for vertex in range(3):
        base = [
            terms.get(j - vertex, set()) if j >= vertex else set() for j in range(3)
        ]
        assert monomial_module(algebra, [sorted(v) for v in base]).isomorphic_to(
            old[vertex]
        )
        if vertex < 2:
            quotient = [
                sorted(v - terms.get(j - vertex - 1, set())) for j, v in enumerate(base)
            ]
            extras[f"U{vertex}"] = monomial_module(algebra, quotient)
        triple = [
            sorted((3 * g + b, h) for g, h in atoms for b in range(3)) for atoms in base
        ]
        image = monomial_module(algebra, triple)
        if vertex < 2:
            # Isolated terminal basis vectors split as copies of P2.
            reachable = {multiply(x, y) for x in LETTERS.values() for y in triple[1]}
            active = monomial_module(algebra, [triple[0], triple[1], sorted(reachable)])
            assert image.isomorphic_to(
                qpa.MatrixModule.direct_sum([active, old[2], old[2]])
            )
            extras[f"X{vertex}"] = active
        else:
            assert image.isomorphic_to(qpa.MatrixModule.direct_sum([old[2]] * 3))
        images.append(image)

    for name, action in (
        ("W+", (1, 1, 1, 1)),
        ("W-", (1, 1, -1, -1)),
        ("J", (0, 1, 0, 0)),
    ):
        extras[name] = module(
            algebra,
            [1] * 3,
            {(i, a): [[v]] for i in range(2) for a, v in zip(LETTERS, action)},
        )
    for n in (1, 2):
        order = 3**n
        size = 2 * order // 3

        def coefficients(power):
            power %= order
            if power < size:
                return [int(j == power) for j in range(size)]
            return [-int(j in (power - size, power - size // 2)) for j in range(size)]

        arrows = {
            (i, key): [coefficients(a + 2**b * j) for j in range(size)]
            for i in range(2)
            for key, (a, b) in LETTERS.items()
        }
        extras[f"V{n}"] = module(algebra, [size] * 3, arrows)
    return old, images, extras


def verify():
    old, images, extras = models(coefficient_algebra())
    labels = {**{f"P{i}": x for i, x in enumerate(old)}, **extras}
    # This order makes all inter-block morphisms go in one direction.
    groups = (
        ("P2",),
        ("P1", "X1"),
        ("P0", "X0"),
        ("U1",),
        ("U0",),
        ("J",),
        ("W+",),
        ("W-",),
        ("V1",),
        ("V2",),
    )
    names = [name for group in groups for name in group]
    hom = [[int(labels[a].hom_dimension_to(labels[b])) for b in names] for a in names]
    into_images = [[int(labels[a].hom_dimension_to(y)) for y in images] for a in names]
    dims = [list(labels[a].dimension_vector) for a in names]
    group_id = {x: i for i, group in enumerate(groups) for x in group}
    for i, a in enumerate(names):
        assert hom[i][i] == 1
        for j, b in enumerate(names):
            if group_id[a] > group_id[b]:
                assert hom[i][j] == 0
        for j in range(3):
            if group_id[a] > group_id[f"P{j}"]:
                assert into_images[i][j] == 0
            if group_id[a] < group_id[f"P{j}"]:
                assert dims[i][j] == 0
    for vertex in range(3):
        i = names.index(f"P{vertex}")
        assert dims[i][vertex] == 1 and into_images[i][vertex] == 3
        if vertex < 2:
            j = names.index(f"X{vertex}")
            assert (hom[i][j], hom[j][i], dims[j][vertex], into_images[j][vertex]) == (
                3,
                0,
                3,
                1,
            )

    finite = sum(
        "P2" in chosen and bool({"P0", "X0"} & chosen) and bool({"P1", "X1"} & chosen)
        for length in range(len(names) + 1)
        for subset in itertools.combinations(names, length)
        for chosen in [set(subset)]
    )
    assert finite == 1152
    return dict(
        field="Q",
        qpa_rust=version("qpa-rust"),
        labels=names,
        groups=groups,
        dimension_vectors=dims,
        hom=hom,
        hom_to_cubic_projectives=into_images,
        finite_global_dimension=finite,
        both_regular_dimensions_infinite=2 ** len(names) - finite,
    )


def verify_flag_profiles():
    algebra = coefficient_algebra()
    _, images, _ = models(algebra)
    profiles = []
    for i in (0, 1):
        for size in range(1, 5 if i == 0 else 2):
            for generators in itertools.combinations(LETTERS, size):
                if generators == ("x", "t"):
                    continue
                top = sorted(LETTERS[a] for a in generators)
                if i == 0:
                    products = {multiply(x, y) for x in LETTERS.values() for y in top}
                    layers = [[], top, sorted(products)]
                else:
                    layers = [[], [], top]
                flag = monomial_module(algebra, layers)
                row = [int(flag.hom_dimension_to(fp)) for fp in images]
                if i == 1:
                    expected = [33, 12, 3]
                elif len(top) == 1:
                    expected = [12, 3, 0]
                elif generators in (("e", "x"), ("t", "u")):
                    expected = [10, 2, 0]
                else:
                    expected = [3, 0, 0]
                assert row == expected, (i, generators, row)
                profiles.append(
                    dict(projective=i, generators=generators, dimensions=flag.dimension_vector, hom=row)
                )

    # The single relation of N is t m1 - x m2 + e m3. Thus e m3
    # is eliminated from the twelve freely generated degree-two words.
    words = [(j, a) for j in range(3) for a in LETTERS if (j, a) != (2, "e")]
    actions = {}
    for a in LETTERS:
        rows = []
        for j in range(3):
            if (j, a) == (2, "e"):
                rows.append([int(w == (1, "x")) - int(w == (0, "t")) for w in words])
            else:
                rows.append([int(w == (j, a)) for w in words])
        actions[1, a] = rows
    relation_module = module(algebra, [0, 3, 11], actions)
    relation_hom = [int(relation_module.hom_dimension_to(fp)) for fp in images]
    assert relation_hom == [14, 2, 0] and relation_module.hom_dimension_to(relation_module) == 1
    assert len(profiles) == 18
    return dict(
        field="Q",
        qpa_rust=version("qpa-rust"),
        monomial_flags=profiles,
        relation_module_hom=relation_hom,
        number_of_flag_packets=2 ** len(profiles),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    parser.add_argument("--flag-profiles", action="store_true")
    args = parser.parse_args()
    result = verify_flag_profiles() if args.flag_profiles else verify()
    data = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(data)
    else:
        print(data, end="")
