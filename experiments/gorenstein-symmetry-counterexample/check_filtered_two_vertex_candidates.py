"""Test nonlinear two-vertex algebras with a sincere right regular socle."""

import argparse
from collections import Counter
from datetime import datetime
from functools import lru_cache
from hashlib import sha256
from importlib.metadata import version
from itertools import product
import json
from pathlib import Path
import platform

import qpa
import sympy as sp


def presentation(prime, q, h, j, beta, theta, *, length=4):
    field = qpa.Field.prime(prime) if prime else qpa.Field.rational()
    quiver = qpa.Quiver(["e", "f"], [("e", "f", "x"), ("f", "e", "y"),
                                    ("f", "f", "u"), ("f", "f", "v")])
    path = qpa.PathAlgebra(field, quiver)
    x, y, u, v = [path.generator(name) for name in ("x", "y", "u", "v")]
    v2, v3 = v * v, v * v * v
    last = v3 if length == 4 else v3 * v
    z = u * (v if length == 4 else v2) + last.scale_left(field.element(beta * q * q))
    phi = (v.scale_left(field.element(q)) + v2.scale_left(field.element(h))
           + v3.scale_left(field.element(j)))
    relations = [
        last * v, u * u - (u * last).scale_left(field.element(theta)), v * u - u * phi,
        y * x - z, x * z, u * y - (v2 * y).scale_left(field.element(beta)),
        v3 * y, x * y, x * v * y,
    ]
    return path.quotient(relations)


def normalized_inputs():
    """Count the raw tuples represented after eliminating the tail and scaling v,u."""
    counts = Counter()
    for q, h, j, beta, theta in product(range(1, 7), *[range(7)] * 4):
        scale_v = h or (theta * pow(beta, -1, 7) % 7 if beta and theta else 1)
        if beta:
            scale_u = scale_v**2 * pow(beta, -1, 7)
        elif theta:
            scale_u = scale_v**3 * pow(theta, -1, 7)
        else:
            scale_u = 1
        inv_v = pow(scale_v, -1, 7)
        key = (q, h * inv_v % 7, j * inv_v**2 % 7,
               beta * scale_u * inv_v**2 % 7, theta * scale_u * inv_v**3 % 7)
        counts[key] += 7  # The seven coefficients of uv² in yx have been absorbed into u.
    assert len(counts) == 546 and counts.total() == 6 * 7**5
    return counts


@lru_cache(maxsize=None)
def graded_determinant(prime, q, beta):
    a = presentation(prime, q, 0, 0, beta, 0)
    z = sp.Symbol("z")
    weights = {"v": 1, "x": 1, "u": 2, "y": 2}
    vertices = {"e": 0, "f": 1}
    cartan = sp.zeros(2)
    for element in a.canonical_basis():
        path = element.leading_monomial
        degree = sum(weights[str(arrow)] for arrow in path.walk)
        cartan[vertices[path.source], vertices[path.target]] += z**degree
    assert cartan.subs(z, 1).tolist() == [[2, 5], [3, 8]]
    polynomial = sp.Poly(cartan.det(), z, domain=sp.ZZ)
    coefficients = [int(c) for c in reversed(polynomial.all_coeffs())]
    assert coefficients[0] == coefficients[-1] == 1 and coefficients != coefficients[::-1]
    return coefficients


def homogeneous_generators(algebra, prime, parameters):
    q, h, j, beta, theta = parameters
    field = algebra.field
    Q, H, J, B, T = [field.element(n) for n in parameters]
    one, zero = field.element(1), field.element(0)
    if not T.is_zero and (one + Q * Q * Q).is_zero:
        return None
    if (not H.is_zero or not J.is_zero) and (Q * Q - one).is_zero:
        return None
    x, y, u, v, e_f = [algebra.generator(name) for name in ("x", "y", "u", "v", "f")]
    v2, v3 = v * v, v * v * v
    c = zero if T.is_zero else T / (one + Q * Q * Q)
    u0 = u - v3.scale_left(c)
    alpha = zero if H.is_zero else -H / (Q * (Q - one))
    gamma = (zero if H.is_zero and J.is_zero else
             -(J + field.element(2) * alpha * Q * H) / (Q * (Q * Q - one)))
    V = v + v2.scale_left(alpha) + v3.scale_left(gamma)
    V2, V3 = V * V, V * V * V
    G = e_f - V.scale_left(alpha) + V2.scale_left(alpha * alpha)
    Gq = e_f - V.scale_left(alpha * Q) + V2.scale_left(alpha * alpha * Q * Q)
    inverse_factor = e_f - V.scale_left(alpha) + V2.scale_left(field.element(2) * alpha * alpha - gamma)
    U, Y = u0 * Gq * inverse_factor, G * y
    z = U * V + V3.scale_left(B * Q * Q)
    relations = [V3 * V, U * U, V * U - (U * V).scale_left(Q), Y * x - z,
                 x * z, U * Y - (V2 * Y).scale_left(B), V3 * Y, x * Y, x * V * Y]
    assert all(relation.is_zero for relation in relations)
    return {"method": "graded determinant", "c": str(c), "alpha": str(alpha), "gamma": str(gamma),
            "determinant_ascending": graded_determinant(prime, q, beta)}


def syzygy(module, degree):
    for _ in range(degree):
        module = module.first_syzygy()
    return module


def simple_f_multiplicity(module):
    image = module.socle_inclusion().compose(module.top_projection()).image_module()
    return image.dimension_vector[1]


def supported_quotient(module):
    generators = [element for element in module.basis_elements() if 1 in element.support_vertices]
    return module.subrepresentation_inclusion(generators).cokernel_projection()


def splitting_maps(summand, module):
    projection = supported_quotient(module)
    dual_inclusion = supported_quotient(module.dual()).dual()
    inclusion = dual_inclusion.source.homomorphism_to(module, dual_inclusion.vertex_matrices)
    comparison = inclusion.compose(projection)
    left_basis = summand.hom_basis_to(inclusion.source)
    right_basis = projection.range.hom_basis_to(summand)
    for left_index, left in enumerate(left_basis):
        middle = left.compose(comparison)
        for right_index, right in enumerate(right_basis):
            composite = middle.compose(right)
            if composite.is_isomorphism:
                section = left.compose(inclusion)
                retraction = projection.compose(right).compose(composite.inverse())
                assert section.compose(retraction) == summand.identity()
                return [left_index, right_index]
    return None


def recurrence(algebra):
    i_e, i_f = algebra.indecomposable_injectives()
    k = i_e.first_syzygy()
    sf4 = syzygy(algebra.simple_modules()[1], 4)
    k4, if3 = syzygy(k, 4), syzygy(i_f, 3)
    modules = {"K": k, "Omega4K": k4, "Omega3If": if3, "Omega4Sf": sf4}
    multiplicities = {name: simple_f_multiplicity(module) for name, module in modules.items()}
    record = {
        "dimensions": {name: module.dimension_vector for name, module in modules.items()},
        "simple_f_multiplicities": multiplicities,
    }
    if multiplicities["Omega4Sf"] and any(multiplicities[n] for n in ("K", "Omega4K", "Omega3If")):
        return {**record, "method": "recurring simple"}
    maps = splitting_maps(k, k4)
    assert maps is not None and not k.is_zero
    return {**record, "method": "recurring first syzygy", "hom_basis_indices": maps}


def check(prime, parameters, count):
    algebra = presentation(prime, *parameters)
    assert int(algebra.dimension()) == 18 and algebra.cartan_matrix() == [[2, 5], [3, 8]]
    socles = [module.socle().dimension_vector for module in algebra.indecomposable_projectives()]
    assert all(sum(row[i] for row in socles) > 0 for i in range(2))
    certificate = homogeneous_generators(algebra, prime, parameters)
    if certificate is None:
        certificate = recurrence(algebra)
    return {"parameters_q_h_j_beta_theta": parameters, "parameter_count": count,
            "projective_socles": socles, **certificate}


def check_length_five(prime, parameters):
    algebra = presentation(prime, *parameters, length=5)
    assert int(algebra.dimension()) == 22 and algebra.cartan_matrix() == [[2, 7], [3, 10]]
    projectives = algebra.indecomposable_projectives()
    socles = [module.socle().dimension_vector for module in projectives]
    assert all(sum(row[i] for row in socles) > 0 for i in range(2)) and all(socles[0])
    sf = algebra.simple_modules()[1]
    assert sf.ext1_dimension(sf) == 2
    ie, if_ = algebra.indecomposable_injectives()
    k = ie.first_syzygy()
    record = {"field": prime or "Q", "parameters_q_h_j_beta_theta": parameters,
              "projective_socles": socles, "Ext1_Sf_Sf": 2, "K_dimension": k.dimension_vector}
    for name, module in [("K", k), ("Omega3If", syzygy(if_, 3))]:
        multiplicity = simple_f_multiplicity(module)
        if multiplicity:
            return {**record, "method": "loop simple", "source": name,
                    "source_dimension": module.dimension_vector, "simple_multiplicity": multiplicity}

    k4 = syzygy(k, 4)
    maps = splitting_maps(k, k4)
    if maps:
        return {**record, "method": "recurring first syzygy",
                "Omega4K_dimension": k4.dimension_vector, "hom_basis_indices": maps}
    u2 = algebra.module_from_matrices([0, 2], [("v", [[0, 1], [0, 0]])])
    inclusion_maps = splitting_maps(u2, k)
    recurrence_maps = splitting_maps(u2, syzygy(u2, 4))
    assert inclusion_maps is not None and recurrence_maps is not None
    return {**record, "method": "recurring length-two summand",
            "maps_into_K": inclusion_maps, "maps_into_Omega4U2": recurrence_maps}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    finite = [check(7, key, count) for key, count in sorted(normalized_inputs().items())]
    rational = [check(0, (q, 1, 0, 1, 1), 1) for q in (1, -1, 2)]
    methods = dict(Counter(case["method"] for case in finite))
    assert methods == {"graded determinant": 244, "recurring simple": 241, "recurring first syzygy": 61}
    length_five = [check_length_five(2, (1, h, j, beta, theta))
                   for h, j, beta, theta in product(range(2), repeat=4)]
    length_five += [check_length_five(prime, (q, 1, j, 1, theta))
                    for prime, q in [(0, 1), (0, -1), (5, 2), (7, 3), (17, 2)]
                    for j, theta in [(0, 0), (1, 1), (0, 1)]]
    result = {
        "date": datetime.now().astimezone().isoformat(), "agent": "Codex /root",
        "qpa_rust": version("qpa-rust"), "sympy": sp.__version__, "python": platform.python_version(),
        "program_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "GF7": finite, "GF7_method_counts": methods, "Q": rational, "length_five": length_five,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Verified {6 * 7**5} inputs over GF(7), three rational inputs and 31 dimension-22 inputs.")


if __name__ == "__main__":
    main()
