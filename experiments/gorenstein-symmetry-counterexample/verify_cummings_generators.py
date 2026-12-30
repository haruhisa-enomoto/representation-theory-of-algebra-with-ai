"""Verify Cartan obstructions for Cummings generators over both rational 336-dimensional cores."""

import argparse
from datetime import datetime, timezone
from hashlib import sha256
from importlib.metadata import version
from itertools import combinations
import json
from pathlib import Path
import platform

import qpa
import sympy as sp
from sympy.polys.matrices import DomainMatrix


SOURCE = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")
TYPES = ("C", "I", "s", "P", "H", "Y")


def enlargement(source, opposite):
    """Use QPA's travel-order presentation and right modules throughout."""
    vertices = [str(v) for v in source["vertices"]]
    old = [
        (str(b), str(a), name) if opposite else (str(a), str(b), name)
        for a, b, name in source["arrows"]
    ]
    leaves = [f"leaf{i}" for i in vertices]
    arrows = old + [
        (leaf, leaf, f"z{i}") for i, leaf in zip(vertices, leaves, strict=True)
    ]
    arrows += [(leaf, i, f"g{i}") for i, leaf in zip(vertices, leaves, strict=True)]
    quiver = qpa.Quiver(vertices + leaves, arrows)
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)

    relations = []
    for terms in source["relations"]:
        element = path.zero()
        for coefficient, word in terms:
            word = word[::-1] if opposite else word
            element += path.element(quiver.path(word)).scale_left(
                path.field.element(coefficient)
            )
        relations.append(element)
    for i in vertices:
        words = [[f"z{i}", f"z{i}"], [f"z{i}", f"g{i}"]]
        words += [[f"g{i}", name] for a, _, name in old if a == i]
        relations += [path.element(quiver.path(word)) for word in words]
    algebra = path.quotient(relations)
    assert len(vertices) == 5 and int(algebra.dimension()) == 351
    return algebra, vertices


def hom_data(algebra, vertices):
    n = len(vertices)
    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    simples = algebra.simple_modules()
    inflated = []
    for coinduced, leaf_simple in zip(injectives[:n], simples[n:], strict=True):
        (quotient,) = coinduced.hom_basis_to(leaf_simple)
        assert quotient.is_surjective
        module = quotient.kernel()
        assert module.dimension_vector == coinduced.dimension_vector[:n] + [0] * n
        inflated.append(module)
    modules = [
        *projectives[:n],
        *injectives[:n],
        *simples[:n],
        *projectives[n:],
        *injectives[n:],
        *inflated,
    ]
    names = [f"{family}{i}" for family in TYPES for i in vertices]
    vectors = [module.dimension_vector for module in modules]
    # Each is projective, injective, simple, or the inflation of an indecomposable injective.
    assert len(set(map(tuple, vectors))) == len(modules)
    hom = sp.Matrix([[a.hom_dimension_to(b) for b in modules] for a in modules])
    return names, vectors, hom


def cartan_test(hom, names, selected, *, record_columns=False):
    c = hom.extract(selected, selected)
    exact = DomainMatrix.from_Matrix(c).to_field()
    determinant = int(exact.det())
    assert determinant != 0
    product = (exact.inv() * exact.transpose()).to_Matrix()
    witness = next(
        (
            {
                "row": names[selected[i]],
                "column": names[selected[j]],
                "entry": str(product[i, j]),
            }
            for i in range(c.rows)
            for j in range(c.cols)
            if product[i, j].q != 1
        ),
        None,
    )
    assert witness is not None, f"Integral Cartan comparison for {selected}"
    result = {
        "dimension": int(sum(c)),
        "determinant": determinant,
        "nonintegral_entry": witness,
    }
    if record_columns:
        result["nonintegral_columns"] = [
            names[selected[j]]
            for j in range(c.cols)
            if any(x.q != 1 for x in product.col(j))
        ]
    return result


def subsets(values):
    for size in range(len(values) + 1):
        yield from combinations(values, size)


def examine(source, opposite):
    algebra, vertices = enlargement(source, opposite)
    names, vectors, hom = hom_data(algebra, vertices)
    groups = {
        family: [names.index(f"{family}{vertex}") for vertex in vertices]
        for family in TYPES
    }
    old = groups["C"]
    s = groups["s"]
    y = groups["Y"]
    original = old + groups["I"] + s + groups["P"]
    base = old + groups["I"] + groups["P"] + groups["H"]
    mixed = cartan_test(hom, names, original, record_columns=True)
    assert (mixed["dimension"], mixed["determinant"]) == (1233, 57695)

    # The non-old rows of B+DB+infl(DC) have no maps to the old projective generator.
    assert not any(hom.extract([i for i in base + y if i not in old], old))
    invisible = [i for i in s if not any(hom.extract([i], old))]
    assert len(invisible) == 4

    by_injective = []
    for chosen in subsets(y):
        result = cartan_test(
            hom, names, base + list(chosen), record_columns=len(chosen) == len(y)
        )
        result["inflated_injectives"] = [names[i] for i in chosen]
        by_injective.append(result)
    assert len(by_injective) == 32
    assert (by_injective[0]["dimension"], by_injective[0]["determinant"]) == (
        1123,
        5245,
    )
    full = by_injective[-1]
    assert (full["dimension"], full["determinant"]) == (2522, 21)
    expected_columns = ["I1", "I2", "I4"] if opposite else ["I0", "I2", "I3"]
    assert full["nonintegral_columns"] == expected_columns + [names[i] for i in y]

    by_simple = []
    for chosen in subsets(invisible):
        result = cartan_test(hom, names, base + y + list(chosen))
        result["additional_old_simples"] = [names[i] for i in chosen]
        by_simple.append(result)
    assert len(by_simple) == 16
    return {
        "enlargement_dimension": int(algebra.dimension()),
        "matrix_order": names,
        "dimension_vectors": vectors,
        "hom_matrix": [[int(x) for x in row] for row in hom.tolist()],
        "original_mixed_generator": mixed,
        "invisible_old_simples": [names[i] for i in invisible],
        "subsets_of_inflated_injectives": by_injective,
        "full_inflated_injectives_with_simple_subsets": by_simple,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--output", type=Path)
    choice.add_argument("--verify", type=Path)
    args = parser.parse_args()
    raw = args.source.read_bytes()
    source = json.loads(raw)
    certificate = {
        "source_sha256": sha256(raw).hexdigest(),
        "field": "Q",
        "conventions": {
            "orientation": "Travel order is the canonical source quiver. Opposite reverses old arrows and relation words before attaching leaves.",
            "modules": "QPA right modules. The two orientations use the same order of original vertices.",
            "blocks": {
                "C": "old projective",
                "I": "coinduced old injective",
                "s": "inflated old simple",
                "P": "leaf projective",
                "H": "pure leaf injective",
                "Y": "inflated old injective",
            },
            "cartan": "Source of Hom in the row, target in the column. Witnesses are entries of C^(-1) C^T.",
        },
        "travel_order": examine(source, False),
        "opposite_travel_order": examine(source, True),
    }
    if args.verify:
        if json.loads(args.verify.read_text())["certificate"] != certificate:
            raise SystemExit(f"Certificate mismatch for {args.verify}")
        print(
            "Verified both orientations, each with the original mixed generator, 32 injective subsets and 16 simple subsets."
        )
        return
    metadata = {
        "source": str(args.source),
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "qpa_rust": version("qpa-rust"),
        "sympy": sp.__version__,
        "python": platform.python_version(),
    }
    args.output.write_text(
        json.dumps({"metadata": metadata, "certificate": certificate}, indent=2) + "\n"
    )


if __name__ == "__main__":
    main()
