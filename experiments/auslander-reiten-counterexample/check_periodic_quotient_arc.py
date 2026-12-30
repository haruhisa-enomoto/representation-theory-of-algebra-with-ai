"""Certify four finite modules used in the dimension-9688 ARC construction.

The verifier checks finite projective prefixes and five minimal injective
cosyzygies from saved maps. It does not materialize the final algebra or
claim that a finite Ext calculation proves the ARC assertion.
With --finite-only, it checks the same finite rows for a supplied core
without attaching the original equivariant corner dimension formulas.
"""

import argparse
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform
import re
import time

import qpa


EXPECTED = [[2, 2, 2, 2], [16, 14, 16, 14],
            [16, 16, 14, 14], [48, 32, 32, 18]]
CARTAN = [[32, 16, 16, 8], [16, 16, 8, 8],
          [16, 8, 16, 8], [8, 8, 8, 8]]


def scalar_string(value):
    return value.numerator if value.denominator == "1" else value.numerator + "/" + value.denominator


def scalar(field, value):
    fraction = Fraction(value)
    return field.element(fraction.numerator, fraction.denominator)


def sparse_matrices(matrices):
    return [[[i, j, scalar_string(value)]
             for i, row in enumerate(matrix) for j, value in enumerate(row)
             if not value.is_zero] for matrix in matrices]


def load_map(source, target, entries, field):
    matrices = []
    for rows, columns, nonzero in zip(source.dimension_vector, target.dimension_vector,
                                       entries, strict=True):
        # QPA retains a physical zero row/column at a zero-dimensional vertex.
        matrix = [[field.element(0) for _ in range(max(1, columns))]
                  for _ in range(max(1, rows))]
        for i, j, value in nonzero:
            matrix[i][j] = scalar(field, value)
        matrices.append(matrix)
    return source.homomorphism_to(target, matrices)


def make_algebra(field, record, dual):
    arrows = record["arrows"] if dual else record["arrows"][:-1]
    paths = qpa.PathAlgebra(field, qpa.Quiver(record["vertices"], [tuple(a) for a in arrows]))
    relations = []
    for expression in record["relations"] if dual else record["relations"][:21]:
        terms = re.findall(r"\((-?\d+)\)\*([A-Za-z0-9_*^]+)", expression)
        assert "+".join(f"({c})*{w}" for c, w in terms) == expression
        value = paths.zero()
        for coefficient, word in terms:
            term = None
            for factor in word.split("*"):
                name, _, exponent = factor.partition("^")
                for _ in range(int(exponent or "1")):
                    term = paths.generator(name) if term is None else term * paths.generator(name)
            value += term.scale_left(field.element(int(coefficient)))
        relations.append(value)
    return paths.quotient(relations)


def projective(algebra, description):
    indecomposables = algebra.indecomposable_projectives()
    return qpa.MatrixModule.direct_sum([indecomposables[i - 1] for i in description])


def polynomial_record(poly):
    return [[scalar_string(coefficient), [g.name for g in path.walk_or_vertex()]]
            for path, coefficient in poly.terms]


def load_polynomial(algebra, field, record):
    value = algebra.zero()
    for coefficient, names in record:
        term = None
        for name in names:
            term = algebra.generator(name) if term is None else term * algebra.generator(name)
        value += term.scale_left(scalar(field, coefficient))
    return value


def projective_map_record(differential):
    return {"source": differential.source.projective_description(),
            "range": differential.range.projective_description(),
            "matrix": [[polynomial_record(p) for p in row]
                       for row in differential.projective_matrix()]}


def load_projective_map(record, algebra, field):
    source = projective(algebra, record["source"])
    target = projective(algebra, record["range"])
    generators = [p.minimal_generating_set()[0] for p in target.direct_sum_summands()]
    inclusions = target.direct_sum_inclusions()
    answer = source.zero_map_to(target)
    for column, projection in enumerate(source.direct_sum_projections()):
        value = target.zero_element()
        for row, inclusion in enumerate(inclusions):
            coefficient = load_polynomial(algebra, field, record["matrix"][row][column])
            if not coefficient.is_zero:
                value += inclusion.image(generators[row].act_by_quotient_element(coefficient))
        if not value.is_zero:
            answer += projection.compose(value.hom_from_projective())
    return answer


def seed_module(base, vertex):
    choices = [("M", "M"), ("M", "s"), ("s", "M"), ("s", "s")][vertex]
    target = base.indecomposable_projectives()[3]
    generator = target.minimal_generating_set()[0]
    maps = []
    for factor, choice in enumerate(choices, 1):
        word = base.generator(f"t{factor}_f")
        if choice == "M":
            word = word * base.generator(f"u{factor}_f")
        maps.append(generator.act_by_quotient_element(word).hom_from_projective())
    source = qpa.MatrixModule.direct_sum([m.source for m in maps])
    differential = source.zero_map_to(target)
    for projection, morphism in zip(source.direct_sum_projections(), maps, strict=True):
        differential += projection.compose(morphism)
    return differential.cokernel(), choices.count("M")


def generate_row(base, core, field, vertex):
    start = time.monotonic()
    seed, shift = seed_module(base, vertex)
    resolution = seed.projective_resolution()
    augmentation = resolution.differential(0)
    prefix = [projective_map_record(resolution.differential(n)) for n in range(1, 9 - shift)]
    last = load_projective_map(prefix[-1], core, field)
    current = last.cokernel()
    initial = current.dimension_vector
    print(f"row {vertex}: degree {8-shift} induced, cokernel {initial}", flush=True)
    cosyzygies = []
    for degree in range(5):
        if degree < 2:
            # The existing exact tail supplies these injective envelopes.
            # Their essentiality is checked below and again by the verifier.
            following = load_projective_map(prefix[-2-degree], core, field)
            following = last.range.homomorphism_to(following.range, following.vertex_matrices)
            zero = core.zero_module()
            inclusion = last.morphism_on_cokernel(
                zero.zero_map_to(following.range), last.source.zero_map_to(zero), following)
            assert inclusion is not None and inclusion.source == current
            assert inclusion.is_injective
            assert current.socle().dimension_vector == inclusion.range.socle().dimension_vector
            # Cokernel-of-zero reconstructs the target without its projective
            # metadata. The preceding projective map supplies its basis description.
            range_record = {"range_projectives": prefix[-2-degree]["range"]}
            last = following
        else:
            inclusion = current.injective_envelope()
            # Keep QPA's natural injective basis; its dual is a canonical projective.
            range_record = {"range_dual_projectives": inclusion.range.dual().projective_description()}
        cosyzygies.append({**range_record, "map": sparse_matrices(inclusion.vertex_matrices)})
        current = inclusion.cokernel()
        print(f"row {vertex}: cosyzygy {degree+1}, {current.dimension_vector}", flush=True)
    assert current.dimension_vector == EXPECTED[vertex]
    return {"vertex": vertex, "shift": shift, "seed_dimension_vector": seed.dimension_vector,
            "augmentation": {"source": augmentation.source.projective_description(),
                             "map": sparse_matrices(augmentation.vertex_matrices)},
            "projective_prefix": prefix, "initial_cokernel": initial,
            "cosyzygies": cosyzygies, "dimension_vector": current.dimension_vector,
            "arrow_actions": sparse_matrices(current.arrow_matrices),
            "elapsed_seconds": time.monotonic() - start}


def verify_row(row, base, core, field):
    vertex = row["vertex"]
    seed, shift = seed_module(base, vertex)
    assert shift == row["shift"] and seed.dimension_vector == row["seed_dimension_vector"]
    augmentation = row["augmentation"]
    previous = load_map(projective(base, augmentation["source"]), seed,
                        augmentation["map"], field)
    assert previous.is_surjective and previous.top().is_injective
    checks = []
    assert len(row["projective_prefix"]) == 8 - shift
    for degree, record in enumerate(row["projective_prefix"], 1):
        differential = load_projective_map(record, base, field)
        assert differential.range == previous.source
        assert differential.compose(previous).is_zero
        assert differential.image_module().dimension_vector == previous.kernel().dimension_vector
        assert differential.top().is_zero
        checks.append({"degree": degree, "projective_dimension": differential.source.dimension,
                       "kernel_dimension_vector": differential.kernel().dimension_vector})
        previous = differential
    current = load_projective_map(row["projective_prefix"][-1], core, field).cokernel()
    assert current.dimension_vector == row["initial_cokernel"]
    steps = []
    assert len(row["cosyzygies"]) == 5
    for record in row["cosyzygies"]:
        target = (projective(core, record["range_projectives"]) if "range_projectives" in record
                  else projective(core.opposite(), record["range_dual_projectives"]).dual())
        inclusion = load_map(current, target, record["map"], field)
        assert inclusion.is_injective
        # E is weakly symmetric. Equality of socles certifies essentiality
        # of this injection into the displayed injective-projective module.
        assert current.socle().dimension_vector == target.socle().dimension_vector
        current = inclusion.cokernel()
        steps.append({"injective_dimension": target.dimension,
                      "cokernel_dimension_vector": current.dimension_vector})
    assert current.dimension_vector == EXPECTED[vertex] == row["dimension_vector"]
    assert sparse_matrices(current.arrow_matrices) == row["arrow_actions"]
    return {"vertex": vertex, "projective_prefix": checks, "cosyzygies": steps,
            "dimension_vector": current.dimension_vector, "dimension": current.dimension,
            "top": current.top().dimension_vector, "socle": current.socle().dimension_vector,
            "projective_free": True}


def dimensions():
    def multiply(a, b):
        return [[sum(x * y for x, y in zip(row, column, strict=True))
                 for column in zip(*b)] for row in a]
    v = multiply(CARTAN, EXPECTED)
    f = [[v[i][j] + 2 * CARTAN[i][j] for j in range(4)] for i in range(4)]
    # The proof supplies these two equivariant multiplicity traces. They
    # are not inferred from the ungraded finite module computation.
    trace_core = [[8, 4], [4, 4]]
    trace_top_f = [[0, -2], [-8, -4]]
    trace_f = multiply(trace_core, trace_top_f)
    assert trace_f == [[-32, -32], [-32, -24]]
    fixed = {0: 0, 3: 1}
    types = [(0, 1), (0, -1), (1, 0), (3, 1)]
    def corner(matrix, traces):
        result = []
        for i, sign_i in types:
            row = []
            for j, sign_j in types:
                if sign_i and sign_j:
                    numerator = matrix[i][j] + sign_i * sign_j * traces[fixed[i]][fixed[j]]
                    assert numerator % 2 == 0
                    value = numerator // 2
                elif not sign_i and not sign_j:
                    value = matrix[1][1] + matrix[1][2]
                else:
                    value = matrix[i][j]
                row.append(value)
            result.append(row)
        return result
    reduced_core = corner(CARTAN, trace_core)
    reduced_f = corner(f, trace_f)
    result = {"V_dimension": sum(map(sum, v)), "F_dimension": sum(map(sum, f)),
              "V_corners": v, "F_corners": f,
              "unreduced_arc_dimension": 400 + sum(map(sum, f)),
              "proof_supplied_trace_top_F": trace_top_f, "trace_F": trace_f,
              "reduced_core_corners": reduced_core, "reduced_F_corners": reduced_f,
              "reduced_core_dimension": sum(map(sum, reduced_core)),
              "reduced_F_dimension": sum(map(sum, reduced_f)),
              "arc_dimension": 2 * sum(map(sum, reduced_core)) + sum(map(sum, reduced_f)),
              "trace_independent_arc_upper_bound": 9900}
    assert result["V_dimension"] == 10496 and result["F_dimension"] == 10896
    assert result["reduced_core_dimension"] == 190 and result["reduced_F_dimension"] == 9308
    assert result["arc_dimension"] == 9688
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--core-certificate", type=Path,
                        default=Path("data/auslander-reiten-counterexample/tensor-first-core.json"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--finite-only", action="store_true",
                        help="Check the four modules without asserting the old equivariant corner formulas")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--generate", action="store_true")
    group.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    start = time.monotonic()
    source_bytes = args.core_certificate.read_bytes()
    source = json.loads(source_bytes)
    field = qpa.Field.rational()
    base, core = make_algebra(field, source, False), make_algebra(field, source, True)
    assert base.dimension() == "100" and core.dimension() == "200"
    assert [p.dimension_vector for p in core.indecomposable_projectives()] == CARTAN
    if args.generate:
        rows = [generate_row(base, core, field, vertex) for vertex in range(4)]
        certificate = {"date": datetime.now().astimezone().isoformat(), "agent": "/root",
                       "engine": "Python QPA", "qpa_version": version("qpa-rust"),
                       "python_version": platform.python_version(), "field": "Q",
                       "core_sha256": sha256(source_bytes).hexdigest(),
                       "conventions": "right modules; traversal-order paths; vertices ee,ef,fe,ff",
                       "scope": "four projective prefixes in degrees 0 through 6,7,7,8; five minimal cosyzygies each",
                       "rows": rows, "verification_status": "pending",
                       "large_algebra_materialized": False}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(certificate, indent=2) + "\n")
    else:
        certificate = json.loads(args.output.read_bytes())
        assert certificate["core_sha256"] == sha256(source_bytes).hexdigest()
        rows = certificate["rows"]
    assert len(rows) == 4
    checks = []
    for vertex, row in enumerate(rows):
        assert vertex == row["vertex"]
        checks.append(verify_row(row, base, core, field))
        print(f"verified row {vertex}: {checks[-1]['dimension_vector']}", flush=True)
    if args.finite_only:
        # Row dimensions determine the side-projective bimodule dimension.
        # They do not by themselves determine interchange traces or quotients.
        kernel_dimension = sum(sum(CARTAN[i]) * sum(EXPECTED[i]) for i in range(4))
        arithmetic = {"kernel_dimension": kernel_dimension,
                      "two_branch_extension_dimension": kernel_dimension + 400,
                      "equivariant_corner_not_asserted": True}
    else:
        arithmetic = dimensions()
    if args.verify and certificate["verification_status"] == "passed":
        assert certificate["checks"] == checks and certificate["dimension_consequences"] == arithmetic
    else:
        certificate.update({"checks": checks, "dimension_consequences": arithmetic,
                            "verification_status": "passed"})
        args.output.write_text(json.dumps(certificate, indent=2) + "\n")
    summary = {"passed": True, "elapsed_seconds": time.monotonic() - start}
    if args.finite_only:
        summary["dimension_consequences"] = arithmetic
    else:
        summary["arc_dimension"] = arithmetic["arc_dimension"]
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
