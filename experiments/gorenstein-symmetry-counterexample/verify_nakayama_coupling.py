"""Check the rational cyclic factors and Cartan inputs of three nonsplit return examples."""

import argparse
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path

import qpa


HOST_PATH = Path("data/gorenstein-symmetry-counterexample/schurian-hosts.json")
ORDERS = (3, 4, 5)


def two_sheet_host():
    record = json.loads(HOST_PATH.read_text())
    base = record["constructions"]["7708"]
    half = base["cartan"]
    size = len(half)
    assert size == 41 and base["vertices"][-1] == "marked"
    rows = []
    for i in range(2 * size):
        original = i % size
        row = [
            half[original][j % size]
            if i // size == j // size
            else half[j % size][original]
            for j in range(2 * size)
        ]
        rows.append(row)
    assert all(
        rows[i][j] == rows[(j + size) % (2 * size)][i]
        for i in range(2 * size)
        for j in range(2 * size)
    )
    assert sum(map(sum, rows)) == 158948
    return rows, size - 1


def cyclic_factor(n):
    vertices = [f"v{i}" for i in range(n)]
    arrows = [(vertices[i], vertices[(i + 1) % n], f"a{i}") for i in range(n)]
    quiver = qpa.Quiver(vertices, arrows)
    paths = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    relations = [
        paths.element(quiver.path([f"a{(i + t) % n}" for t in range(n)]))
        for i in range(n)
    ]
    algebra = paths.quotient(relations)
    assert int(algebra.dimension()) == n * n
    projectives = algebra.indecomposable_projectives()
    simples = algebra.simple_modules()
    u0, u1, u2 = projectives[:3]
    simple = simples[1]
    assert all(list(module.dimension_vector) == [1] * n for module in projectives)
    assert all(
        list(module.top().dimension_vector) == list(simples[i].dimension_vector)
        and list(module.socle().dimension_vector)
        == list(simples[i - 1].dimension_vector)
        for i, module in enumerate(projectives)
    )
    assert len(u2.hom_basis_to(u2)) == 1
    (evaluation,) = u2.hom_basis_to(u1)
    (matching,) = u1.hom_basis_to(u0)
    kernel = evaluation.kernel_inclusion().source
    cokernel = evaluation.cokernel()
    image = evaluation.image_module()
    composite = evaluation.compose(matching).image_module()
    assert (
        list(kernel.dimension_vector)
        == list(cokernel.dimension_vector)
        == list(simple.dimension_vector)
    )
    assert (
        sum(image.dimension_vector) == n - 1
        and sum(composite.dimension_vector) == n - 2
    )
    assert not simple.hom_basis_to(u0)
    second = simple.first_syzygy().first_syzygy()
    assert list(second.dimension_vector) == list(simple.dimension_vector)
    return {
        "dimension": n * n,
        "projective_dimension_vectors": [
            list(module.dimension_vector) for module in projectives
        ],
        "projective_socle_labels": [(i - 1) % n for i in range(n)],
        "dimension_End_U2": 1,
        "dimension_Hom_U2_U1": 1,
        "dimension_Hom_U1_U0": 1,
        "dimension_Hom_S1_U0": 0,
        "evaluation_kernel": list(kernel.dimension_vector),
        "evaluation_cokernel": list(cokernel.dimension_vector),
        "evaluation_image": list(image.dimension_vector),
        "matched_composite_image": list(composite.dimension_vector),
        "second_syzygy_S1": list(second.dimension_vector),
    }


def full_cartan_data(host, mark, n):
    size = len(host) * n

    # Order (old label, cyclic vertex), with all n cyclic vertices consecutive.
    def entry(i, j):
        return host[i // n][j // n]

    marked = mark * n
    q = [entry(i, marked) for i in range(size)]
    w = [entry(marked, i) for i in range(size)]
    assert q[marked] == w[marked] == 1
    conjugate = (mark + len(host) // 2) * n
    assert q == [entry(conjugate, i) for i in range(size)]
    assert w == [entry(i, conjugate) for i in range(size)]
    assert sum(q) == sum(w) == 1198 * n
    # Outer rows are (C,q,w^t,2q), (2q^t,1,1,1), (q^t,1,1,1), (q^t,1,2,1).
    old_dimension = sum(sum(row) for row in host) * n * n
    dim = old_dimension + (3 * sum(q) + sum(w)) + 4 * sum(q) + 10
    assert dim == 158948 * n * n + 9584 * n + 10
    return {
        "tensor_host_vertices": size,
        "tensor_host_dimension": old_dimension,
        "marked_tensor_vertex": marked,
        "conjugate_marked_tensor_vertex": conjugate,
        "marked_row_sum": sum(w),
        "marked_column_sum": sum(q),
        "complete_dimension": dim,
        "complete_vertices": size + 3,
    }


def calculate():
    host, mark = two_sheet_host()
    return {
        "field": "Q",
        "qpa-rust": version("qpa-rust"),
        "host_source": str(HOST_PATH),
        "host_sha256": sha256(HOST_PATH.read_bytes()).hexdigest(),
        "original_two_sheet_dimension": sum(map(sum, host)),
        "original_mark": mark,
        "module_convention": "Native right modules on 0 to 1 to ... to n-1 to 0, paths in traversal order.",
        "scope": "Native cyclic factors of orders 3, 4, 5; tensor-host marked Cartan entries and complete dimensions. Infinite projective dimension and full integral lattice equality use the proofs.",
        "examples": {
            str(n): {
                "cyclic_factor": cyclic_factor(n),
                "cartan": full_cartan_data(host, mark, n),
            }
            for n in ORDERS
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    files = parser.add_mutually_exclusive_group(required=True)
    files.add_argument("--output", type=Path)
    files.add_argument("--verify", type=Path)
    args = parser.parse_args()
    actual = calculate()
    if args.output:
        args.output.write_text(json.dumps(actual, indent=2) + "\n")
    elif actual != json.loads(args.verify.read_text()):
        raise ValueError(
            "The recorded certificate differs from the rational calculation."
        )
    for n, result in actual["examples"].items():
        counts = result["cartan"]
        print(
            f"n={n}: {counts['complete_vertices']} vertices, dimension {counts['complete_dimension']}"
        )
