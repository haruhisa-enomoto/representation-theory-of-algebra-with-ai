"""Reconstruct the module presentations for the elliptic Hom-order obstruction.

All algebra, projective-map, quotient, and Hom computations use Python QPA.
The accompanying proof supplies the universal Hom inequality and the
obstruction over C; these finite checks do not replace that proof.
"""

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa


VERTICES = ["*", "B", "O", "Tp", "To", "Sp", "So"]
OLD_ARROWS = [
    ("B", "O", "f"), ("B", "O", "g"),
    ("O", "Tp", "qp"), ("O", "To", "qo"),
    ("Sp", "Tp", "jp"), ("Tp", "Sp", "pp"),
    ("So", "To", "jo"), ("To", "So", "po"),
]
RELATIONS = [("f", "qp"), ("g", "qo"), ("jp", "pp"), ("jo", "po")]


def add_vectors(vectors):
    return [sum(column) for column in zip(*vectors)]


def check():
    field = qpa.Field.rational()
    arrows = OLD_ARROWS + [("*", i, "b" + i) for i in VERTICES[1:]]
    path = qpa.PathAlgebra(field, qpa.Quiver(VERTICES, arrows))
    algebra = path.quotient([path.generator(a) * path.generator(b)
                             for a, b in RELATIONS])
    assert int(algebra.dimension()) == 53
    projectives = dict(zip(VERTICES, algebra.indecomposable_projectives()))
    basis = algebra.canonical_basis()
    star = algebra.generator("*")
    # QPA supplies the reduced path basis, including the quotient computation.
    incoming = {i: [b for b in basis if star * b * algebra.generator(i) == b]
                for i in VERTICES[1:]}
    counts = {i: len(bs) for i, bs in incoming.items()}
    assert counts == dict(B=1, O=3, Tp=7, To=7, Sp=4, So=4)
    assert sum(p.dimension for i, p in projectives.items() if i != "*") == 26

    modules = {"P_" + i: p for i, p in projectives.items()}
    presentations = {}

    def quotient(name, target, entries, range_vertices):
        # Projective matrices have one row per range summand, one column
        # per source summand; QPA vertex numbers are one-based.
        morphism = algebra.homomorphism_of_projectives_from_matrix(
            [[x] for x in entries], [VERTICES.index(target) + 1],
            [VERTICES.index(i) + 1 for i in range_vertices])
        assert morphism.kernel().is_zero, name
        module = morphism.cokernel()
        expected = [a - b for a, b in zip(
            morphism.range.dimension_vector, morphism.source.dimension_vector)]
        assert module.dimension_vector == expected
        modules[name] = module
        presentations[name] = dict(
            source="P_" + target,
            range=["P_" + i for i in range_vertices],
            column=[str(x) for x in entries],
            injective=True, dimension_vector=module.dimension_vector,
            dimension=module.dimension)

    for i in VERTICES[1:]:
        quotient("D_" + i, i, incoming[i], ["*"] * counts[i])
    for i, j, a in OLD_ARROWS:
        quotient("D_" + a, j, [algebra.generator(a)] + incoming[j],
                 [i] + ["*"] * counts[j])

    left = ["P_B", "P_O"] + ["P_*"] * 26 + ["D_O", "D_Tp", "D_To"]
    right = ["D_" + a for _, _, a in OLD_ARROWS] + ["D_B"]
    dim_left = add_vectors([modules[n].dimension_vector for n in left])
    dim_right = add_vectors([modules[n].dimension_vector for n in right])
    assert dim_left == dim_right and sum(dim_left) == 1164

    tests = []
    # Injective tests check equality at every vertex; simples independently
    # check the orientation and signs of the Hom comparison.
    for kind, targets in [("simple", algebra.simple_modules()),
                          ("injective", algebra.indecomposable_injectives())]:
        for vertex, target in zip(VERTICES, targets):
            hom = {name: len(module.hom_basis_to(target) or [])
                   for name, module in modules.items()}
            h_left = sum(hom[name] for name in left)
            h_right = sum(hom[name] for name in right)
            assert h_left <= h_right
            if kind == "injective":
                assert h_left == h_right == dim_left[VERTICES.index(vertex)]
            tests.append(dict(kind=kind, vertex=vertex,
                              dimension_vector=target.dimension_vector,
                              hom_M=h_left, hom_N=h_right, summand_hom=hom))

    return dict(
        status="complete", field="Q", engine="qpa-rust Python binding",
        engine_version=version("qpa-rust"), python=platform.python_version(),
        conventions="Right modules; row actions; path products in traversal order. "
                    "The Atlas left algebra is the opposite after base change to C.",
        scope="Exact reconstruction of 14 injective projective presentations, "
              "endpoint dimensions, and 14 simple/injective Hom tests. "
              "Universal comparison and nondegeneration are proved in the note.",
        algebra=dict(vertices=VERTICES, arrows=arrows, relations=RELATIONS,
                     dimension=53, old_algebra_dimension=26,
                     cartan=[p.dimension_vector for p in projectives.values()],
                     framing_path_counts=counts),
        presentations=presentations,
        M=dict(summands=left, dimension_vector=dim_left, dimension=sum(dim_left)),
        N=dict(summands=right, dimension_vector=dim_right, dimension=sum(dim_right)),
        tests=tests,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = check()
    if args.verify:
        expected = json.loads(args.verify.read_text())
        for key in ["algebra", "presentations", "M", "N", "tests"]:
            # JSON normalizes tuples to lists.
            assert json.loads(json.dumps(result[key])) == expected[key], key
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(dict(
            created=datetime.now().astimezone().isoformat(), **result), indent=2) + "\n")
    print(json.dumps({"status": result["status"], "algebra_dimension": 53,
                      "module_dimension_vector": result["M"]["dimension_vector"],
                      "module_dimension": result["M"]["dimension"],
                      "injective_presentations": len(result["presentations"]),
                      "Hom_tests": len(result["tests"])}))


if __name__ == "__main__":
    main()
