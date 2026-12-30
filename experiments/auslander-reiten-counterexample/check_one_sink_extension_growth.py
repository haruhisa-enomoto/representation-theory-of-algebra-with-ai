"""Check the projective resolutions on the two-vertex support of the symmetric example."""
import argparse
from importlib.metadata import version
import json
from pathlib import Path

import qpa


OUTPUT = Path("data/auslander-reiten-counterexample/one-sink-extension-growth.json")


def support_algebra(arrows, characteristic):
    field = qpa.Field.prime(characteristic) if characteristic else qpa.Field.rational()
    endpoints = [("s", "s", "z")]
    endpoints.extend(("s", "v", f"a{i}") for i in range(arrows))
    endpoints.extend(("v", "s", f"b{i}") for i in range(arrows))
    paths = qpa.PathAlgebra(field, qpa.Quiver(["s", "v"], endpoints))
    z = paths.generator("z")
    forward = [paths.generator(f"a{i}") for i in range(arrows)]
    back = [paths.generator(f"b{i}") for i in range(arrows)]
    relations = [z * z, *(z * a for a in forward), *(b * z for b in back)]
    relations.extend(a * b for a in forward for b in back)
    socle = back[0] * forward[0]
    for i, b in enumerate(back):
        for j, a in enumerate(forward):
            if i != j:
                relations.append(b * a)
            elif i:
                relations.append(b * a - socle)
    return paths.quotient(relations)


def check_case(arrows, characteristic):
    algebra = support_algebra(arrows, characteristic)
    assert int(algebra.dimension()) == 2 * arrows + 4
    simple_s, simple_v = algebra.simple_modules()
    projective_s, projective_v = algebra.indecomposable_projectives()
    injective_s, injective_v = algebra.indecomposable_injectives()
    assert projective_v.isomorphic_to(injective_v)
    assert not projective_s.isomorphic_to(injective_s)
    for module in [projective_s, injective_s]:
        assert list(module.dimension_vector) == [2, arrows]
        assert module.hom_basis_with_coefficients_to(module).dimension == 2

    omega_s = simple_s.first_syzygy()
    omega_v = simple_v.first_syzygy()
    omega_u = omega_v.first_syzygy()
    assert omega_v.isomorphic_to(projective_v.radical())
    assert omega_s.isomorphic_to(qpa.MatrixModule.direct_sum([simple_s] + [simple_v] * arrows))
    expected = [simple_s] * arrows + [simple_v] * (arrows**2 - 1)
    assert omega_u.isomorphic_to(qpa.MatrixModule.direct_sum(expected))
    simple_ext = [
        list(module.ext1_dimensions([simple_s, simple_v]))
        for module in (simple_s, simple_v, omega_v)
    ]
    assert simple_ext == [[1, arrows], [arrows, 0], [arrows, arrows**2 - 1]]
    first_from_injective = injective_s.first_syzygy()
    reverse = [injective_s.ext1_dimension(projective_s),
               first_from_injective.ext1_dimension(projective_s)]
    assert projective_s.ext1_dimension(injective_s) == 0
    return {
        "characteristic": characteristic,
        "arrows": arrows,
        "algebra_dimension": int(algebra.dimension()),
        "syzygy_dimension_vectors": [list(x.dimension_vector) for x in (omega_s, omega_v, omega_u)],
        "ext1_to_simples_rows_s_v_u": simple_ext,
        "projective_s_and_injective_s_dimension_vector": list(projective_s.dimension_vector),
        "ext_degrees_1_2_from_injective_s_to_projective_s": reverse,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--arrows", type=int, nargs="+", default=[1, 2, 3])
    parser.add_argument("--characteristics", type=int, nargs="+", default=[0, 2, 3])
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if min(args.arrows) < 1:
        parser.error("each arrow count must be positive")
    result = {"qpa_rust_version": version("qpa-rust"),
              "cases": [check_case(n, p) for n in args.arrows for p in args.characteristics]}
    if args.check:
        assert result == json.loads(args.output.read_text())
    else:
        args.output.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
