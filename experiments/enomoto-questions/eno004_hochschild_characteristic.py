"""Check the sl2 seed's HH^3 characteristic maps for n=0,1,2 over Q.

QPA owns quotient, module, syzygy, Hom, Ext, composition and coordinate
calculations. Python specifies the algebra and the action representation.
This does not materialize or test the nonsplit 3249-dimensional algebra.
"""

import argparse
import importlib.metadata
import json
from pathlib import Path

import qpa


def check():
    field = qpa.Field.rational()
    letters = "tefh"
    quiver = qpa.Quiver(
        [str(i) for i in range(4)],
        [(str(i), str(i + 1), f"{x}{i}") for i in range(3) for x in letters],
    )
    path = qpa.PathAlgebra(field, quiver)
    generators = {(x, i): path.generator(f"{x}{i}")
                  for i in range(3) for x in letters}
    relations = []
    for i in range(2):
        for x in "efh":
            relations.append(generators["t", i] * generators[x, i + 1]
                             - generators[x, i] * generators["t", i + 1])
        for x, y, z, coefficient in [
            ("e", "f", "h", 1), ("h", "e", "e", 2), ("h", "f", "f", -2)
        ]:
            relations.append(
                generators[x, i] * generators[y, i + 1]
                - generators[y, i] * generators[x, i + 1]
                + (generators[z, i] * generators["t", i + 1]).scale_left(
                    field.element(coefficient)
                )
            )
    algebra = path.quotient(relations)
    assert algebra.dimension() == "56"
    enveloping = algebra.enveloping_algebra()
    eq = enveloping.product_quiver.quiver
    basis = algebra.canonical_basis()
    coordinate_basis = algebra.canonical_basis_object()
    corners = {f"{i}_op_{j}": [] for i in range(4) for j in range(4)}
    for index, element in enumerate(basis):
        monomial = element.leading_monomial
        corners[f"{monomial.source}_op_{monomial.target}"].append(index)
    assert list(corners) == eq.vertices

    # Diagonal right module over B^op tensor B: a^op acts on the left.
    actions = []
    for source, target, name in eq.arrows:
        if not corners[source] or not corners[target]:
            continue
        right_action = name[0].isdigit()
        original = name.split("_op_")[1 if right_action else 0]
        arrow = algebra.generator(original)
        images = [(basis[i] * arrow if right_action else arrow * basis[i])
                  for i in corners[source]]
        rows = []
        for image in images:
            coefficients = coordinate_basis.coefficients(image)
            assert all(c.is_zero for j, c in enumerate(coefficients)
                       if j not in corners[target])
            rows.append([coefficients[j] for j in corners[target]])
        actions.append((name, rows))
    diagonal = enveloping.algebra.module_from_matrices(
        [len(corners[v]) for v in eq.vertices], actions
    )
    assert diagonal.dimension == 56
    syzygies = [diagonal]
    for _ in range(3):
        syzygies.append(syzygies[-1].first_syzygy())
    assert [s.dimension for s in syzygies] == [56, 164, 56, 4]
    assert syzygies[3].is_projective
    hh = [diagonal.hom_dimension_to(diagonal)]
    hh.extend(syzygies[d - 1].ext1_dimension(diagonal) for d in range(1, 4))
    assert hh == [1, 3, 15, 17]
    hochschild = syzygies[2].ext1(diagonal)

    records = []
    for n in range(3):
        size = n + 1
        matrices = {x: [[0] * size for _ in range(size)] for x in letters}
        for j in range(size):
            matrices["t"][j][j] = 1
            matrices["h"][j][j] = n - 2 * j
            if j:
                matrices["e"][j][j - 1] = j
            if j < n:
                matrices["f"][j][j + 1] = n - j
        module = algebra.module_from_integer_matrices(
            [size] * 4,
            [(f"{x}{i}", matrices[x]) for i in range(3) for x in letters],
        )

        # End_k(M) has (i,j) block Hom_k(M_i,M_j). Matrix-unit actions
        # encode R_a T and T R_b; the checked constructor verifies relations.
        units = [(i, j) for i in range(size) for j in range(size)]
        end_actions = []
        for _, _, name in eq.arrows:
            right_action = name[0].isdigit()
            original = name.split("_op_")[1 if right_action else 0]
            matrix = matrices[original[0]]
            rows = []
            for i, j in units:
                if right_action:
                    rows.append([matrix[j][b] if a == i else 0 for a, b in units])
                else:
                    rows.append([matrix[a][i] if b == j else 0 for a, b in units])
            end_actions.append((name, rows))
        endomorphisms = enveloping.algebra.module_from_integer_matrices(
            [size * size] * 16, end_actions
        )

        # The characteristic map is induced by B -> End_k(M), b -> R_b.
        module_basis = module.basis_elements()
        vertex_maps = []
        for vertex, indices in corners.items():
            i, j = map(int, vertex.split("_op_"))
            rows = []
            for index in indices:
                row = []
                for a in range(size):
                    coefficients = module_basis[i * size + a].act_by(
                        basis[index]
                    ).basis_coefficients
                    row.extend(coefficients[j * size:(j + 1) * size])
                rows.append(row)
            vertex_maps.append(rows if indices else [[0] * (size * size)])
        action_map = diagonal.homomorphism_to(endomorphisms, vertex_maps)
        target = syzygies[2].ext1(endomorphisms)
        assert target.dimension == 1
        images = [target.coefficients(f.compose(action_map))
                  for f in hochschild.basis]
        assert all(row is not None and len(row) == 1 for row in images)
        assert any(not row[0].is_zero for row in images)
        records.append({
            "highest_weight": n,
            "module_dimension": module.dimension,
            "target_ext3_dimension": target.dimension,
            "characteristic_rank": 1,
            "images_of_ordered_hh3_basis": [[str(c) for c in row] for row in images],
        })

    return {
        "status": "PASS",
        "backend": "qpa-rust",
        "version": importlib.metadata.version("qpa-rust"),
        "field": "Q",
        "conventions": "right row modules, traversal products; opposite of paper-left B",
        "algebra_dimension": 56,
        "diagonal_syzygy_dimensions": [s.dimension for s in syzygies],
        "hochschild_dimensions_degrees_0_to_3": hh,
        "characteristic_maps": records,
        "scope": "n=0,1,2 only; the nonsplit 3249-dimensional algebra is not computed",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = check()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"PASS: HH dimensions (1,3,15,17); characteristic rank one for n=0,1,2; {args.output}")
