"""Check one F_5 obstruction to an ordinary module tensor bound, using QPA."""

import argparse
from datetime import datetime
from importlib.metadata import version
import itertools
import json
from pathlib import Path

import qpa


def stable_second_syzygy_candidate(module):
    """Omega^2 Sigma^2 M, where Sigma=Tr Omega Tr in the stable category."""
    transpose = module.transpose()
    middle = transpose.nth_syzygy(2)
    endpoint = middle.transpose()
    candidate = endpoint.nth_syzygy(2)
    return candidate, {
        "module": module.dimension_vector,
        "transpose": transpose.dimension_vector,
        "omega2_transpose": middle.dimension_vector,
        "sigma2": endpoint.dimension_vector,
        "omega2_sigma2": candidate.dimension_vector,
    }


def calculate():
    field = qpa.Field.prime(5)
    first = qpa.QuotientAlgebra.truncated(
        field, qpa.Quiver(["a"], [("a", "a", "u"), ("a", "a", "v")]), 2
    )
    path = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["s", "o"],
            [("s", "o", "p"), ("o", "o", "x"),
             ("o", "o", "y"), ("o", "o", "z")],
        ),
    )
    p, x, y, z = [path.generator(name) for name in ("p", "x", "y", "z")]
    relations = [
        x*x, y*y, z*z, z*y, y*x+(x*y).scale_left(field.element(2)),
        z*x-x*z, y*z-x*z, p*x-(p*y).scale_left(field.element(2)),
    ]
    relations += [p*a*b for a, b in itertools.product([x, y, z], repeat=2)]
    second = path.quotient(relations)
    assert second.indecomposable_projectives()[0].dimension_vector == [1, 3]
    product = qpa.QuiverAlgebra.from_quotient_algebra(first).tensor_product(
        qpa.QuiverAlgebra.from_quotient_algebra(second)
    )
    algebra = product.quotient
    u = first.module_from_integer_matrices([1], [])
    n = second.module_from_integer_matrices([1, 1], [("p", [[1]])])
    tensor_n = algebra.module_from_integer_matrices([1, 1], [("a_p", [[1]])])
    assert u.first_syzygy().isomorphic_to(qpa.MatrixModule.direct_sum([u, u]))

    omega_n = n.first_syzygy()
    positive, positive_dimensions = stable_second_syzygy_candidate(omega_n)
    positive_ambient = qpa.MatrixModule.direct_sum(
        [positive, omega_n.projective_cover().source]
    )
    assert omega_n.is_in_additive_closure_of(positive_ambient)
    print("Verified Omega N is a stable second-syzygy summand.", flush=True)

    kernel = tensor_n.first_syzygy()
    candidate, negative_dimensions = stable_second_syzygy_candidate(kernel)
    ambient = qpa.MatrixModule.direct_sum([candidate, kernel.projective_cover().source])
    assert not kernel.is_in_additive_closure_of(ambient)
    forward = kernel.hom_basis_to(ambient)
    backward = ambient.hom_basis_to(kernel)
    zero = field.element(0)
    for f in forward:
        for g in backward:
            source_block = f.compose(g).vertex_matrices[0]
            assert all(entry == zero for row in source_block for entry in row)
    # The identity has a nonzero source block. Thus no sum of these products
    # can be the identity, even after allowing arbitrary finite multiplicities.
    assert kernel.dimension_vector[0] == 2
    return {
        "field": "GF(5)",
        "module_side": "right",
        "algebra_dimensions": [int(first.dimension()), int(second.dimension()), int(algebra.dimension())],
        "positive_dimensions": positive_dimensions,
        "negative_dimensions": negative_dimensions,
        "ambient_dimension_vector": ambient.dimension_vector,
        "endomorphism_dimension": len(kernel.hom_basis_to(kernel)),
        "hom_to_ambient_dimension": len(forward),
        "hom_from_ambient_dimension": len(backward),
        "all_basis_products_zero_at_source": True,
        "source_identity_dimension": 2,
        "omega_u_is_u_squared": True,
        "omega_n_in_stable_second_syzygies": True,
        "omega_tensor_n_in_stable_second_syzygies": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path(
        "data/homological-implications/tensor-module-delooping-obstruction/certificate.json"
    ))
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    invariants = calculate()
    if args.verify:
        recorded = json.loads(args.verify.read_text())
        assert recorded["invariants"] == invariants, "Certificate invariants changed"
    else:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps({
            "date": datetime.now().astimezone().isoformat(),
            "agent": "/root",
            "engine": "qpa-rust Python bindings",
            "engine_version": version("qpa-rust"),
            "invariants": invariants,
        }, indent=2)+"\n")
    print(json.dumps(invariants, indent=2))


if __name__ == "__main__":
    main()
