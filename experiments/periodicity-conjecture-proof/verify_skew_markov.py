"""Small exact QPA certificate for the skew Markov algebra over Q, q=2.

This verifies one specialization, not the all-parameter proof. All quotient,
module, syzygy, and isomorphism calculations use the Rust QPA Python binding.
No GAP backend or projective-path-matrix conversion is used.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
from fractions import Fraction
import importlib.metadata
import json
from pathlib import Path
import platform
from time import monotonic

import qpa


DEFAULT_CERTIFICATE = Path("data/periodicity-conjecture-proof/skew-markov-q2.json")
ARROWS = [("v1", "v2", "a"), ("v1", "v2", "A"),
          ("v2", "v3", "b"), ("v2", "v3", "B"),
          ("v3", "v1", "c"), ("v3", "v1", "C")]
F = dict(zip("abcABC", "bcaBCA"))
BAR = dict(zip("abcABC", "ABCabc"))
G = {a: BAR[F[a]] for a in F}
COEFFICIENT = {a: Fraction(1) for a in F} | {"a": Fraction(2), "A": Fraction(1, 2)}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def scale(element, value, field):
    value = Fraction(value)
    return element.scale_left(field.element(value.numerator, value.denominator))


def word(algebra, letters):
    value = algebra.one()
    for letter in letters:
        value = value * algebra.generator(letter)
    return value


def gword(start, length):
    letters = [start]
    while len(letters) < length:
        letters.append(G[letters[-1]])
    return "".join(letters)


def build_algebra():
    field = qpa.Field.rational()
    parent = qpa.PathAlgebra(field, qpa.Quiver(["v1", "v2", "v3"], ARROWS))
    relations = []
    presentation = []
    for a in F:
        lhs = a + F[a]
        rhs = gword(BAR[a], 5)
        cubic = lhs + G[F[a]]
        relations.extend([
            word(parent, lhs) - scale(word(parent, rhs), COEFFICIENT[BAR[a]], field),
            word(parent, cubic),
        ])
        presentation.extend([
            {"left_path": lhs, "right_path": rhs,
             "right_coefficient": str(COEFFICIENT[BAR[a]])},
            {"zero_path": cubic},
        ])
    return field, parent.quotient(relations), presentation


def check_normal_basis(algebra):
    names = []
    elements = []
    for vertex, a in enumerate("abc", 1):
        names.append(f"e{vertex}")
        elements.append(algebra.generator(f"v{vertex}"))
        for length in range(1, 6):
            for branch in [a, BAR[a]]:
                name = gword(branch, length)
                names.append(name)
                elements.append(word(algebra, name))
        name = gword(a, 6)
        names.append(name)
        elements.append(word(algebra, name))
    nice = algebra.nice_basis(elements)
    require(len(nice.monomials) == 36, "Normal paths do not occupy 36 QPA monomials")
    pivots = []
    records = []
    for name, element in zip(names, elements):
        coordinates = nice.nice_vector(element)
        require(coordinates is not None, f"No QPA coordinates for {name}")
        support = [i for i, value in enumerate(coordinates) if not value.is_zero]
        require(len(support) == 1, f"Normal path {name} has unexpected support")
        pivot = support[0]
        pivots.append(pivot)
        value = coordinates[pivot]
        records.append({"path": name, "qpa_monomial_index": pivot,
                        "coefficient": str(Fraction(int(value.numerator), int(value.denominator)))})
    require(len(set(pivots)) == 36, "Normal paths are not independent")
    return {"independent_count": 36, "method": "Distinct nonzero QPA nice-basis monomial supports",
            "paths": records}


def check_differential_products(algebra, field):
    zero = algebra.zero()

    def product(left, right):
        return [[sum((left[i][k] * right[k][j] for k in range(len(right))), zero)
                 for j in range(len(right[0]))] for i in range(len(left))]

    result = []
    for i, a in enumerate("abc", 1):
        b, c = F[a], F[F[a]]
        A, B, C = BAR[a], BAR[b], BAR[c]
        d1 = [[word(algebra, a), word(algebra, A)]]
        d2 = [[word(algebra, b), -scale(word(algebra, B+c+A+b), COEFFICIENT[a], field)],
              [-scale(word(algebra, b+C+a+B), COEFFICIENT[A], field), word(algebra, B)]]
        d3 = [[word(algebra, c)],
              [scale(word(algebra, C), COEFFICIENT[B] / COEFFICIENT[a], field)]]
        d4 = [[word(algebra, gword(a, 6))]]
        checks = []
        for left, right in [(d1, d2), (d2, d3), (d3, d4), (d4, d1)]:
            ok = all(value.is_zero for row in product(left, right) for value in row)
            require(ok, f"Differential composite failed at vertex {i}")
            checks.append(ok)
        result.append({"vertex": i, "d1_d2_zero": checks[0], "d2_d3_zero": checks[1],
                       "d3_d4_zero": checks[2], "d4_d5_zero": checks[3]})
    return result


def check_simple_periods(algebra):
    result = []
    for i, simple in enumerate(algebra.simple_modules()):
        current = simple
        dimensions = [list(current.dimension_vector)]
        period_checks = []
        for degree in range(1, 5):
            current = current.first_syzygy()
            dimensions.append(list(current.dimension_vector))
            same = current.isomorphic_to(simple)
            require(same == (degree == 4), f"Unexpected simple period at vertex {i+1}, degree {degree}")
            period_checks.append(same)
        expected = [0, 0, 0]
        expected[i] = 1
        require(dimensions == [expected, [4-x for x in expected], [4+x for x in expected],
                               [4-x for x in expected], expected], "Unexpected simple syzygy dimensions")
        result.append({"vertex": i+1, "syzygy_dimension_vectors": dimensions,
                       "isomorphic_to_original_degrees_1_to_4": period_checks,
                       "least_period": 4})
    return {"method": "QPA first_syzygy: kernel of the projective cover", "simples": result}


def module_u(algebra, parameter):
    return algebra.module_from_integer_matrices(
        [1, 1, 0], [("a", [[parameter]]), ("A", [[1]])])


def check_module_orbit(algebra):
    current = module_u(algebra, 1)
    previous = [(1, current)]
    result = []
    for degree in range(1, 9):
        current = current.first_syzygy()
        require(list(current.dimension_vector) == ([3, 3, 4] if degree % 2 else [1, 1, 0]),
                f"Unexpected U1 syzygy dimensions at degree {degree}")
        if degree % 2:
            continue
        parameter = 2 ** (degree // 2)
        target = module_u(algebra, parameter)
        require(current.isomorphic_to(target), f"Omega^{degree} U1 is not U{parameter}")
        comparisons = []
        for old_parameter, old in previous:
            same = current.isomorphic_to(old)
            require(not same, f"Orbit returned at degree {degree} to U{old_parameter}")
            comparisons.append({"parameter": old_parameter, "isomorphic": same})
        result.append({"degree": degree, "dimension_vector": list(current.dimension_vector),
                       "target_parameter": parameter, "isomorphic_to_target": True,
                       "earlier_orbit_comparisons": comparisons})
        previous.append((parameter, target))
    return {"U_parameter_convention": "a=lambda, A=1; dimension vector (1,1,0)",
            "initial_parameter": 1, "even_syzygies": result}


def check_r_tables(algebra, field):
    paths = ["e2", "b", "B", "bC", "Bc", "bCa", "BcA", "bCaB", "BcAb",
             "bCaBc", "BcAbC", "s2"]
    domain = [algebra.generator("v2")] + [word(algebra, x) for x in paths[1:-1]] + [word(algebra, "bca")]
    s1 = word(algebra, "abc")
    result = []
    for parameter in [1, 2]:
        r = word(algebra, "a") - scale(word(algebra, "A"), parameter, field)
        images = [r,
                  scale(word(algebra, "AbCaB"), Fraction(1, 2), field)-scale(word(algebra, "Ab"), parameter, field),
                  word(algebra, "aB")-scale(word(algebra, "aBcAb"), 2*parameter, field),
                  -scale(word(algebra, "AbC"), parameter, field), word(algebra, "aBc"),
                  -scale(word(algebra, "AbCa"), parameter, field), word(algebra, "aBcA"),
                  -scale(word(algebra, "AbCaB"), parameter, field), word(algebra, "aBcAb"),
                  -scale(s1, 2*parameter, field), s1, algebra.zero()]
        labels = [f"a-{parameter}*A", f"1/2*AbCaB-{parameter}*Ab",
                  f"aB-{2*parameter}*aBcAb", f"-{parameter}*AbC", "aBc",
                  f"-{parameter}*AbCa", "aBcA", f"-{parameter}*AbCaB", "aBcAb",
                  f"-{2*parameter}*s1", "s1", "0"]
        rows = []
        for path, element, image, label in zip(paths, domain, images, labels):
            require((r * element - image).is_zero, f"r-table failed at lambda={parameter}, path={path}")
            rows.append({"domain_path": path, "image_expression": label, "identity_verified": True})
        w = word(algebra, "BC") + scale(word(algebra, "bc"), 2*parameter, field)
        s2 = word(algebra, "bca")
        require((r*w).is_zero and (r*s2).is_zero, "Second-kernel candidates not killed")
        require((w*word(algebra, "a")-scale(s2, 2*parameter, field)).is_zero, "w a identity failed")
        require((w*word(algebra, "A")-s2).is_zero, "w A identity failed")
        result.append({"lambda": parameter, "rows": rows, "second_kernel_arrow_identities": True})
    return result


def compute_certificate():
    field, algebra, presentation = build_algebra()
    dimension = int(algebra.dimension())
    require(dimension == 36, "Algebra dimension is not 36")
    require(algebra.is_admissible, "Ideal is not admissible")
    require(algebra.loewy_length == 7, "Loewy length is not 7")
    checks = {"algebra": {"dimension": dimension, "loewy_length": 7, "admissible": True},
              "normal_basis": check_normal_basis(algebra),
              "differential_products": check_differential_products(algebra, field),
              "simple_periods": check_simple_periods(algebra),
              "module_orbit": check_module_orbit(algebra),
              "left_r_multiplication_tables": check_r_tables(algebra, field)}
    return {"schema_version": 1,
            "scope": "One exact specialization over Q at q=2; not an all-parameter proof",
            "input": {"field": "Q", "q": "2", "module_side": "right",
                      "path_multiplication": "traversal order", "vertices": ["v1", "v2", "v3"],
                      "arrows": [list(x) for x in ARROWS], "relations": presentation},
            "software": {"engine": "Rust QPA via Python binding", "distribution": "qpa-rust",
                         "version": importlib.metadata.version("qpa-rust"),
                         "python_version": platform.python_version()},
            "computed_at": datetime.now(timezone.utc).isoformat(), "checks": checks}


def bimodule_diagnostic(output):
    """Regenerate the optional, much slower four-syzygy diagnostic."""
    _, algebra, presentation = build_algebra()
    regular = qpa.QuiverAlgebra.from_quotient_algebra(algebra).algebra_as_module_over_enveloping_algebra()
    require(regular is not None, "Regular bimodule construction failed")
    current = regular
    records = []
    start = monotonic()
    for degree, expected in enumerate([396, 468, 396, 36], 1):
        current = current.first_syzygy()
        require(current.dimension == expected, f"Unexpected bimodule dimension at degree {degree}")
        record = {"degree": degree, "dimension": current.dimension,
                  "dimension_vector": list(current.dimension_vector)}
        records.append(record)
        print(json.dumps({"stage": "bimodule_syzygy", **record}), flush=True)
    same = current.isomorphic_to(regular)
    require(not same, "Fourth bimodule syzygy unexpectedly regular")
    result = {"schema_version": 1, "scope": "Q,q=2; minimal bimodule syzygies one through four only",
              "software": {"engine": "Rust QPA via Python binding", "distribution": "qpa-rust",
                           "version": importlib.metadata.version("qpa-rust")},
              "input": {"field": "Q", "q": "2", "module_side": "right modules over the enveloping algebra",
                        "path_multiplication": "traversal order", "relations": presentation},
              "syzygies": records, "fourth_is_regular": same,
              "seconds": monotonic()-start, "computed_at": datetime.now(timezone.utc).isoformat()}
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--write-certificate", nargs="?", type=Path, const=DEFAULT_CERTIFICATE)
    action.add_argument("--verify", nargs="?", type=Path, const=DEFAULT_CERTIFICATE)
    action.add_argument("--bimodule-output", type=Path,
                        help="Optional expensive diagnostic; about 12 minutes in the initial run")
    args = parser.parse_args()
    if args.bimodule_output is not None:
        bimodule_diagnostic(args.bimodule_output)
    elif args.write_certificate is not None:
        certificate = compute_certificate()
        args.write_certificate.parent.mkdir(parents=True, exist_ok=True)
        args.write_certificate.write_text(json.dumps(certificate, indent=2)+"\n", encoding="utf-8")
        print(json.dumps({"status": "certificate_written", "path": str(args.write_certificate),
                          "scope": certificate["scope"]}))
    else:
        saved = json.loads(args.verify.read_text(encoding="utf-8"))
        current = compute_certificate()
        for key in ["schema_version", "scope", "input", "checks"]:
            require(saved.get(key) == current[key], f"Saved certificate mismatch: {key}")
        print(json.dumps({"status": "verified", "path": str(args.verify),
                          "scope": current["scope"], "recorded_software": saved.get("software"),
                          "verification_software": current["software"]}))


if __name__ == "__main__":
    main()
