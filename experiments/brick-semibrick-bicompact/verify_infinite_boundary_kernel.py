"""Verify a fixed characteristic-zero boundary kernel over the rationals."""

import argparse
import importlib.metadata
import json
from pathlib import Path
import platform

import qpa


DEFAULT = Path("data/brick-semibrick-bicompact/infinite-boundary-kernel.json")
ARROWS = [("1", "0", "a"), ("1", "2", "b"),
          ("1", "2", "z"), ("3", "2", "c")]


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def underlying(f):
    out = [[0] * f.range.dimension for _ in range(f.source.dimension)]
    a = b = 0
    for s, t, block in zip(f.source.dimension_vector, f.range.dimension_vector,
                           f.vertex_matrices):
        for i in range(s):
            for j in range(t):
                out[a+i][b+j] = block[i][j]
        a += s
        b += t
    return out


def boundary_regular_module(A, labels):
    """Construct the right A-module End_End_A(G)(G) using QPA Hom spaces."""
    arrows, maps = [], []
    for i, x in enumerate(labels):
        for j, y in enumerate(labels):
            if i != j:
                for z, f in enumerate(x.hom_basis_to(y)):
                    arrows.append((str(i), str(j), f"h{i}_{j}_{z}"))
                    maps.append(f)
    R = qpa.PathAlgebra(A.field, qpa.Quiver([str(i) for i in range(4)], arrows))
    natural = R.module_from_matrices([x.dimension for x in labels],
                                    [(a[2], underlying(f)) for a, f in zip(arrows, maps)])
    fibers, homs, projections = [], [], []
    for v in range(4):
        dims = [x.dimension_vector[v] for x in labels]
        fiber = R.module_from_matrices(dims, [
            (a[2], f.vertex_matrices[v]) for a, f in zip(arrows, maps)
            if dims[int(a[0])] and dims[int(a[1])]])
        h = natural.hom_basis_with_coefficients_to(fiber)
        blocks = []
        for x in labels:
            d = x.dimension_vector[v]
            offset = sum(x.dimension_vector[:v])
            blocks.append([[int(d > 0 and i == offset+j) for j in range(max(1, d))]
                           for i in range(x.dimension)])
        projection = natural.homomorphism_to(fiber, blocks)
        projections.append(h.coefficients(projection))
        fibers.append(fiber)
        homs.append(h)
    acts = []
    for ai, (s, t, name) in enumerate(ARROWS):
        s, t = int(s), int(t)
        f = fibers[s].homomorphism_to(fibers[t], [x.arrow_matrices[ai] for x in labels])
        acts.append((name, [homs[t].coefficients(h.compose(f)) for h in homs[s].basis]))
    B = A.module_from_matrices([h.dimension for h in homs], acts)
    image = B.subrepresentation_inclusion([B.element(projections)])
    require(image.source.dimension == 8, "The A-action is not faithful")
    require(B.dimension == natural.hom_dimension_to(natural), "Commutant dimension differs")
    return B, natural, acts


def encode(module):
    return {"dimension_vector": module.dimension_vector,
            "arrow_matrices": [[[str(v) for v in row] for row in matrix]
                               for matrix in module.arrow_matrices]}


def compute():
    A = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(list("0123"), ARROWS))
    P, I, S = (A.indecomposable_projectives(), A.indecomposable_injectives(),
               A.simple_modules())
    E = A.module_from_integer_matrices([1, 4, 2, 2], [
        ("a", [[-1], [0], [0], [-1]]),
        ("b", [[1, 0], [0, 0], [0, 1], [0, 0]]),
        ("z", [[0, 0], [1, 0], [0, 0], [0, 1]]),
        ("c", [[1, 0], [0, 1]])])
    approximation = qpa.MatrixModule.right_approximation_by_add_list([I[0], I[2]], S[1])
    require(approximation.cokernel().is_zero, "Injective approximation is not epic")
    require(approximation.source.isomorphic_to(qpa.MatrixModule.direct_sum([I[0], I[2], I[2]])),
            "Injective approximation source differs")
    require(approximation.kernel().isomorphic_to(E), "The kernel is not E")
    e_to_i0 = qpa.MatrixModule.right_approximation_by_add_list([E], I[0])
    e_to_i2 = qpa.MatrixModule.right_approximation_by_add_list([E], I[2])
    require(e_to_i0.source.isomorphic_to(E) and e_to_i0.cokernel().is_zero,
            "The E -> I0 sequence differs")
    require(e_to_i2.source.isomorphic_to(qpa.MatrixModule.direct_sum([E, E]))
            and e_to_i2.cokernel().is_zero, "The E^2 -> I2 sequence differs")
    i2_to_s3 = I[2].hom_basis_to(S[3])
    require(len(i2_to_s3) == 1 and i2_to_s3[0].cokernel().is_zero,
            "The I2 -> S3 sequence differs")
    U, V, J = e_to_i0.kernel(), e_to_i2.kernel(), i2_to_s3[0].kernel()
    labels = [E, U, V, J]
    require([x.dimension_vector for x in labels]
            == [[1, 4, 2, 2], [0, 3, 2, 2], [2, 6, 3, 3], [0, 2, 1, 0]],
            "Label dimensions differ")
    hom = [[x.hom_dimension_to(y) for y in labels] for x in labels]
    require(hom == [[1, 0, 0, 0], [1, 1, 0, 0], [2, 0, 1, 0], [0, 0, 0, 1]],
            "Label Hom matrix differs")
    ext = [[x.ext1_dimension(y) for y in labels] for x in labels]
    require(all(ext[i][i] == 0 for i in range(4)) and ext[0] == [0, 0, 0, 0],
            "Rigidity or lower-to-upper Ext vanishing failed")
    require(not E.annihilator(), "E is not faithful")
    require(all(E.hom_dimension_to(p) == 0 for p in P), "A is not in F")
    require(all(i.hom_dimension_to(u) == 0 for i in I for u in [U, V, J]),
            "DA is not in T")
    B, natural, b_acts = boundary_regular_module(A, labels)
    W = A.module_from_integer_matrices([1, 1, 2, 2], [
        ("a", [[1]]), ("b", [[1, 0]]), ("z", [[0, 1]]),
        ("c", [[1, 0], [0, 1]])])
    b0 = qpa.MatrixModule.direct_sum([P[0], P[3], P[3], W])
    require(B.isomorphic_to(qpa.MatrixModule.direct_sum([b0, J, J, J])),
            "B_A is not P0 + P3^2 + W + J^3")
    require(B.dimension == 20 and b0.dimension == 11, "Block dimensions differ")
    require(B.dimension_vector == [2, 7, 7, 4], "B dimension vector differs")
    family = [A.module_from_integer_matrices([0, 1, 1, 0],
              [("b", [[1]]), ("z", [[value]])]) for value in [0, 1]]
    family_hom = [[x.hom_dimension_to(y) for y in family] for x in family]
    require(family_hom == [[1, 0], [0, 1]], "The two sample bricks are not orthogonal")
    for x in family:
        require(E.hom_dimension_to(x) == 0 and B.hom_dimension_to(x) == 0,
                "A family sample is not in the coinduction kernel")
        require([z.ext1_dimension(x) for z in [W, J, b0, B]] == [1, 1, 1, 4],
                "A derived coinduction block dimension differs")
    identity = [-4*E.dimension_vector[i] + U.dimension_vector[i]
                + 2*V.dimension_vector[i] + J.dimension_vector[i] for i in range(4)]
    require(identity == [0, 1, 1, 0], "The heart multiplicity identity differs")
    return {
        "field": "Q", "module_side": "right; row action; traversal path products",
        "vertices": list("0123"), "arrows": ARROWS, "relations": [],
        "label_order": ["E", "U", "V", "J"], "labels": [encode(x) for x in labels],
        "hom_matrix": hom, "ext1_matrix": ext,
        "E_faithful": True, "A_in_F": True, "DA_in_T": True,
        "dimensions_A_R_B_C": [8, sum(map(sum, hom)), B.dimension, B.dimension-8],
        "natural_R_dimension_vector": natural.dimension_vector,
        "B_dimension_vector": B.dimension_vector,
        "B_arrow_matrices": [(name, [[str(v) for v in row] for row in matrix])
                             for name, matrix in b_acts],
        "B_summands": ["P0", "P3", "P3", "W", "J", "J", "J"],
        "W": encode(W), "central_block_dimensions": [11, 9],
        "family_dimension_vector": [0, 1, 1, 0], "sample_parameters": [0, 1],
        "sample_hom_matrix": family_hom,
        "derived_coinduction_block_dimensions": [1, 3],
        "family_heart_multiplicities": {"E[-1]": 4, "U": 1, "V": 2, "J": 1},
        "family_heart_length": 8,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--certificate", type=Path, default=DEFAULT)
    args = parser.parse_args()
    witness = json.loads(json.dumps(compute()))
    if args.write:
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps({
            "backend": "qpa-rust", "backend_version": importlib.metadata.version("qpa-rust"),
            "python_version": platform.python_version(), "witness": witness,
        }, indent=2)+"\n")
    else:
        require(json.loads(args.certificate.read_text())["witness"] == witness,
                "Certificate differs from exact recomputation")
    print(json.dumps({"verified": True, "field": "Q",
                      "dimensions_A_R_B_C": witness["dimensions_A_R_B_C"],
                      "certificate": str(args.certificate)}))


if __name__ == "__main__":
    main()
