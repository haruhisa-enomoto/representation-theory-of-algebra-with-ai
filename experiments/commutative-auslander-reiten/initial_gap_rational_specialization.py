"""Scalar 19-adic proof identities and a native rational positive-gap input.

SymPy checks scalar recurrence identities only. QPA constructs the algebra,
module, Hom, Ext and initial resolution data at a=1/19^3. The all-degree
argument is the valuation induction in the accompanying research note.
"""

import argparse
import json
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path

import qpa
import sympy as s


def valuation(value):
    value = Fraction(value)
    if not value:
        raise ValueError("A valuation of zero needs a separate convention.")
    numerator, denominator = value.numerator, value.denominator
    result = 0
    while numerator % 19 == 0:
        numerator //= 19
        result += 1
    while denominator % 19 == 0:
        denominator //= 19
        result -= 1
    return result


def scalar_certificate():
    p, q, h, k, c = s.symbols("p q h k c")
    A = 14*h*k**2*q + 5*h*k*p*q + 36*h*k*p - 6*h*k*q - 18*h*k + 12*k - 6*p
    D = 35*h*k**2*q + 224*h*k*p - 56*h*k*q - 112*h*k + 4*k*p + 28*k - 96*p
    L = 35*h*k**2*q + 60*h*k*p - 56*h*k*q - 30*h*k + 30*k - 24*p - 36
    J = 28*h*k**2*p*q + 42*h*k**2*q + 42*h*k*p**2 - 28*h*k*p*q - 21*h*k*p + 96*k*p - 48*p**2
    E = 5*h*k**2*q + 5*h*k**2 + 5*h*k*p - 8*h*k*q - 24*h*k + 4*k - 2*p
    F = 56*h*k**2*q**2 + 84*h*k*p*q - 21*h*k*q**2 - 63*h*k*q + 48*k*q - 36*p*q - 36*p
    C = 20*h*k**2*q + 30*h*k*p - 20*h*k*q - 60*h*k - 3*k*q + 15*k - 12*p
    U = 10*h*k**2*q + 15*h*k*p - 16*h*k*q - 128*h*k + 40*h*p + 32*k - 16*p
    V = -175*h**2*k**2*q + 70*h*k**2*q + 180*h*k*p - 42*h*k*q - 240*h*k + 60*k - 72*p
    normalized = [L*J/(2*A*D), E*F/(A*C), h*C*D/(U*V), k*U*L/(2*E*D)]

    # The original cyclic chart, applied twice, with x2=y2=1.
    # Invariants k=x1*x2/y2 and h=1/(x1*y3) do not divide by q.
    def step(x, y, z):
        uu = [1-a/s.Integer(2) for a in z]
        vv = [1-a for a in z]
        ww = [1+a/s.Integer(2) for a in z]
        hh = [1+a for a in z]
        xx, yy = [], []
        for i in range(3):
            j, f = (i-1) % 3, (i+1) % 3
            denominator = uu[j]*vv[f] + x[j]*y[f]
            xx.append(s.factor((-ww[i]*x[i]*vv[f] - hh[i]*y[i]*y[f])/denominator))
            yy.append(s.factor((ww[i]*x[i]*x[j] - uu[j]*hh[i]*y[i])/denominator))
        return xx, yy, [-a for a in z]

    odd = step([k, 1, q], [p, 1, 1/(h*k)], [0, 3, 5])
    even = step(*odd)
    xx, yy, _ = even
    actual = [xx[1]*yy[0], xx[2]*yy[1], 1/(xx[0]*yy[2]), xx[0]*xx[1]/yy[1]]
    checks = {}
    for name, left, right in zip(["p", "q", "h", "k"], actual, normalized):
        assert s.cancel(left-right) == 0, name
        checks[f"two_step_{name}"] = True
    assert s.cancel(xx[1] + h*(q+3)*L/((4*h-1)*A)) == 0
    assert s.cancel(yy[1] + h*(2*p-1)*E/((4*h-1)*A)) == 0
    checks["normalization_coordinates"] = True

    base = {p: 2, k: s.Rational(12, 7), h: 0}
    limits = {name: s.factor(poly.subs(base)) for name, poly in
              [("A", A), ("D", D), ("L", L), ("J", J), ("E", E),
               ("F", F), ("C", C), ("U", U), ("V", V)]}
    for name in ["A", "J", "E", "U", "V"]:
        assert valuation(limits[name]) == 0
    for name in ["D", "L"]:
        assert valuation(limits[name]) == 1

    # The c=k/p change has an integral numerator after factoring h.
    c_numerator = s.cancel((p*U*A-E*J)/h)
    s.Poly(c_numerator, p, q, h, k, domain=s.ZZ)
    assert s.cancel(normalized[3]/normalized[0]-k/p - h*k*c_numerator/(p*E*J)) == 0
    checks["integral_c_increment"] = True

    # The finite-h error in p has two factors of valuation one below,
    # and at least one factor of 19 above throughout the chosen region.
    A0, D0, L0, J0 = [poly.subs(h, 0) for poly in [A, D, L, J]]
    error_numerator = s.cancel((L*J*A0*D0-L0*J0*A*D)/h)
    s.Poly(error_numerator, p, q, h, k, domain=s.ZZ)
    error_base = s.factor(error_numerator.subs(base))
    assert all(coefficient == 0 or valuation(coefficient) >= 1
               for coefficient in s.Poly(error_base, q).all_coeffs())
    checks["p_error_numerator_divisible_by_19"] = True
    p_limit = s.factor(normalized[0].subs(h, 0).subs(k, c*p)-2)
    assert s.cancel(p_limit-2*(7*c-6)*(2*p-1)/(c*p+7*c-24)) == 0
    checks["p_limit_defect"] = True
    assert s.cancel(normalized[1].subs(base)-(2*q-14)/(1-3*q)) == 0

    start = {p: 2, k: s.Rational(12, 7), q: 1}
    initial = {
        "p_minus_2": s.factor(normalized[0].subs(start)-2),
        "c_minus_6_over_7": s.factor((normalized[3]/normalized[0]).subs(start)-s.Rational(6, 7)),
        "h_ratio": s.factor((normalized[2]/h).subs(start)),
    }
    expected = {
        "p_minus_2": -3*h*(14858*h-3521)/(4*(82*h+5)*(85*h-19)),
        "c_minus_6_over_7": 30*h*(14858*h-3521)/(7*(102*h-35)*(119*h+40)),
        "h_ratio": 2*(50*h-7)*(85*h-19)/((2*h-1)*(25*h-4)*(527*h-140)),
    }
    for name in initial:
        assert s.cancel(initial[name]-expected[name]) == 0, name
    checks["initial_step"] = True
    # At h with valuation >=3, every nonconstant term is too small to
    # change these valuations of the constant factors.
    constant_valuations = {
        str(value): valuation(value) for value in
        [-3521, 5, -19, -35, 40, -7, -1, -4, -140]
    }
    assert constant_valuations["-19"] == 1
    assert all(v == 0 for key, v in constant_valuations.items() if key != "-19")

    orbit, residue = [], 1
    while residue not in orbit:
        orbit.append(residue)
        residue = ((2*residue-14)*pow(1-3*residue, -1, 19)) % 19
    assert residue == 1 and orbit == [1, 6, 18, 15, 10, 7, 0, 5, 3]
    assert not {16, 17, 13}.intersection(orbit)
    checks["closed_residue_orbit"] = True
    assert s.cancel(actual[0]-(normalized[0]+1)) != 0

    return {
        "sympy_version": s.__version__, "prime": 19,
        "normalized_map": dict(zip(["p", "q", "h", "k"], map(str, normalized))),
        "checks": checks, "base_factors": {name: str(value) for name, value in limits.items()},
        "p_error_base_numerator": str(error_base),
        "initial_step": {name: str(value) for name, value in initial.items()},
        "constant_factor_valuations": constant_valuations,
        "q_residue_orbit": orbit, "negative_control": "p map shifted by one rejected",
    }


def module_certificate():
    field = qpa.Field.rational()

    def scalar(value):
        value = Fraction(value)
        return field.element(value.numerator, value.denominator)

    names = ["v", "x", "y", "z"]
    path = qpa.PathAlgebra(field, qpa.Quiver(["p"], [("p", "p", n) for n in names]))
    v, x, y, z = variables = [path.generator(n) for n in names]
    relations = [v*v, z*z, x*y, v*x+(x*z).scale_left(scalar(2)),
                 v*y+y*z, v*x+y*y, v*y-x*x]
    relations += [variables[j]*variables[i]-variables[i]*variables[j]
                  for i in range(4) for j in range(i+1, 4)]
    ring = path.quotient(relations)
    assert ring.dimension() == "8"
    v, x, y, z = [ring.generator(n) for n in names]
    a = Fraction(1, 19**3)
    zero = ring.zero()
    presentation = [
        [v, -x, y.scale_left(scalar(a))],
        [-y.scale_left(scalar(2)), v+z.scale_left(scalar(3)), x],
        [-x.scale_left(scalar(Fraction(12, 7))), y, v+z.scale_left(scalar(5))],
        [v*x, zero, zero],
    ]
    regular = ring.indecomposable_projectives()[0]
    free = qpa.MatrixModule.direct_sum([regular]*4)
    generator = regular.minimal_generating_set()[0]
    generators = [inclusion.image(generator) for inclusion in free.direct_sum_inclusions()]
    images = []
    for j in range(3):
        value = free.zero_element()
        for i in range(4):
            value = value + generators[i].act_by(presentation[i][j])
        images.append(value)
    module = free.subrepresentation_inclusion(images).cokernel_projection().range
    assert module.dimension == 20 and module.radical_series() == [[4], [13], [3]], (module.dimension, module.radical_series())
    end_dimension = module.hom_dimension_to(module)
    self_ext1 = module.ext1_dimension(module)
    assert end_dimension == 60 and self_ext1 == 19
    syzygy = module
    betti, regular_ext = [], []
    for _ in range(3):
        cover = syzygy.projective_cover()
        betti.append(cover.source.dimension // 8)
        regular_ext.append(syzygy.ext1_dimension(regular))
        syzygy = cover.kernel()
    betti.append(syzygy.projective_cover().source.dimension // 8)
    assert betti == [4, 3, 3, 3] and regular_ext == [0, 0, 0]

    def sparse(matrix):
        return [[i, j, str(value)] for i, row in enumerate(matrix)
                for j, value in enumerate(row) if not value.is_zero]

    return {
        "engine": version("qpa-rust"), "field": "Q", "parameter": str(a),
        "parameter_valuation": valuation(a), "ring_dimension": 8,
        "module_dimension": module.dimension, "radical_layers": module.radical_series(),
        "End_dimension": end_dimension, "Ext1_self_dimension": self_ext1,
        "Betti_degrees_0_through_3": betti, "regular_Ext_degrees_1_through_3": regular_ext,
        "action_order": names, "action_matrices": [sparse(m) for m in module.arrow_matrices],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--generate", type=Path)
    mode.add_argument("--verify", type=Path)
    args = parser.parse_args()
    actual = {"schema": "positive-gap-rational-specialization-v1",
              "scalar_identities": scalar_certificate(), "native_module": module_certificate()}
    if args.verify:
        expected = json.loads(args.verify.read_text())
        for payload in [actual, expected]:
            payload["scalar_identities"].pop("sympy_version", None)
            payload["native_module"].pop("engine", None)
        assert actual == expected, "The reconstructed certificate differs."
        print("Verified 19-adic identities and the native Q input at a=1/6859.")
    else:
        args.generate.parent.mkdir(parents=True, exist_ok=True)
        args.generate.write_text(json.dumps(actual, indent=2)+"\n")
        print(f"Saved {args.generate}: scalar identities and native Q input passed.")


if __name__ == "__main__":
    main()
