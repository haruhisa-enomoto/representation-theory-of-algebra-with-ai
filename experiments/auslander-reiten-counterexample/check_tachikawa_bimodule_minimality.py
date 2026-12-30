"""Check projective cancellation in the rational Tachikawa II construction.

The generator computes four small right E-modules representing the left tops
of I[-2]. The verifier checks their action matrices and the finite properties
used in the accompanying projective-summand argument. It does not compute F,
the final symmetric algebra, or any unrestricted Ext vanishing.
"""

import argparse
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform
import re
import time

import qpa


EXPECTED = [[66, 40, 40, 24], [48, 34, 32, 24],
            [48, 32, 34, 24], [48, 32, 32, 18]]
CARTAN = [[32, 16, 16, 8], [16, 16, 8, 8],
          [16, 8, 16, 8], [8, 8, 8, 8]]


def scalar_string(value):
    return value.numerator if value.denominator == "1" else value.numerator + "/" + value.denominator


def module_record(module):
    return {"dimension_vector": module.dimension_vector,
            "arrow_matrices": [[[scalar_string(x) for x in row] for row in matrix]
                               for matrix in module.arrow_matrices]}


def make_algebra(field, source, include_dual):
    arrows = source["arrows"] if include_dual else source["arrows"][:-1]
    paths = qpa.PathAlgebra(field, qpa.Quiver(source["vertices"], [tuple(a) for a in arrows]))

    def relation(expression):
        terms = re.findall(r"\((-?\d+)\)\*([A-Za-z0-9_*^]+)", expression)
        assert "+".join(f"({c})*{w}" for c, w in terms) == expression
        value = paths.zero()
        for coefficient, word in terms:
            term = None
            for factor in word.split("*"):
                name, separator, exponent = factor.partition("^")
                for _ in range(int(exponent) if separator else 1):
                    term = paths.generator(name) if term is None else term * paths.generator(name)
            value = value + term.scale_left(field.element(int(coefficient)))
        return value

    relations = source["relations"] if include_dual else source["relations"][:21]
    return paths.quotient([relation(s) for s in relations])


def image_in_core(poly, core):
    result = core.zero()
    for path, coefficient in poly.terms:
        term = None
        for generator in path.walk_or_vertex():
            term = core.generator(generator.name) if term is None else term * core.generator(generator.name)
        result = result + term.scale_left(coefficient)
    return result


def induce_projective_map(differential, core):
    """Use QPA's module action and HomFromProjective on the matrix entries.

    The high-level matrix converter preserves QPA's documented bug for
    coefficient-bearing tips. Acting on the distinguished generator avoids
    that converter; all module maps and their sums still use QPA.
    """
    matrix = differential.projective_matrix()
    projectives = core.indecomposable_projectives()
    source = qpa.MatrixModule.direct_sum(
        [projectives[v - 1] for v in differential.source.projective_description()])
    target = qpa.MatrixModule.direct_sum(
        [projectives[v - 1] for v in differential.range.projective_description()])
    projections = source.direct_sum_projections()
    inclusions = target.direct_sum_inclusions()
    generators = [p.minimal_generating_set()[0] for p in target.direct_sum_summands()]
    result = source.zero_map_to(target)
    for column, projection in enumerate(projections):
        element = target.zero_element()
        for row, inclusion in enumerate(inclusions):
            coefficient = image_in_core(matrix[row][column], core)
            if not coefficient.is_zero:
                element = element + inclusion.image(
                    generators[row].act_by_quotient_element(coefficient))
        if not element.is_zero:
            result = result + projection.compose(element.hom_from_projective())
    return result


def generate_rows(base, core):
    rows = []
    for vertex in range(4):
        start = time.monotonic()
        resolution = base.simple_modules()[vertex].projective_resolution()
        differential = resolution.differential(6)
        induced = induce_projective_map(differential, core)
        current = induced.cokernel()
        initial = current.dimension_vector
        cosyzygies = []
        for _ in range(3):
            envelope = current.injective_envelope()
            current = envelope.cokernel()
            cosyzygies.append([envelope.range.dimension, current.dimension,
                                current.dimension_vector])
        assert current.dimension_vector == EXPECTED[vertex]
        rows.append({"vertex": vertex, **module_record(current),
                     "cosyzygies": cosyzygies, "fifth_cokernel_dimension_vector": initial})
        print(f"generated row {vertex}: {current.dimension_vector}; {time.monotonic()-start:.1f}s", flush=True)
    return rows


def load_module(record, field, core, arrows):
    def scalar(value):
        numerator, separator, denominator = value.partition("/")
        return field.element(int(numerator), int(denominator) if separator else 1)

    return qpa.QuiverAlgebra.from_quotient_algebra(core).right_module_over_path_algebra_with_dimensions(
        record["dimension_vector"],
        [(arrow[2], [[scalar(x) for x in row] for row in matrix])
         for arrow, matrix in zip(arrows, record["arrow_matrices"], strict=True)])


def verify_rows(rows, field, core, arrows):
    checks = []
    for vertex, record in enumerate(rows):
        assert record["vertex"] == vertex and record["dimension_vector"] == EXPECTED[vertex]
        module = load_module(record, field, core, arrows)
        assert module is not None
        envelope = module.injective_envelope()
        assert envelope.is_injective and envelope.range.is_projective
        quotient = envelope.cokernel_projection()
        y = quotient.range
        # For a selfinjective algebra, this removes exactly the projective
        # summands. Equality of dimensions certifies that there were none.
        reduced = y.first_syzygy()
        assert reduced.dimension == module.dimension
        assert reduced.dimension_vector == module.dimension_vector
        socle_to_top = y.socle_inclusion().compose(y.top_projection())
        component = socle_to_top.vertex_matrices[vertex]
        assert all(x.is_zero for row in component for x in row), ("simple summand", vertex)
        simple = core.simple_modules()[vertex]
        hom = simple.hom_basis_to(y)
        assert len(hom) == [1, 2, 2, 1][vertex]
        # A universal pair of maps S_i^2 -> Y_i includes every possible
        # extension class. Its connecting map on tops is zero below.
        direct = qpa.MatrixModule.direct_sum([simple, simple, envelope.range])
        projections = direct.direct_sum_projections()
        morphism = projections[2].compose(quotient)
        for j, g in enumerate(hom):
            morphism = morphism + projections[j].compose(g)
        fiber = morphism.kernel()
        top = module.top().dimension_vector
        expected_top = [value + (2 if j == vertex else 0) for j, value in enumerate(top)]
        assert fiber.top().dimension_vector == expected_top
        assert fiber.dimension == module.dimension + 2
        checks.append({
            "vertex": vertex, "dimension_vector": module.dimension_vector,
            "top": top, "socle": module.socle().dimension_vector,
            "cosyzygy_dimension_vector": y.dimension_vector,
            "cosyzygy_socle": y.socle().dimension_vector,
            "cosyzygy_top": y.top().dimension_vector,
            "same_vertex_socle_to_top_zero": True,
            "projective_free": True, "hom_simple_to_cosyzygy_dimension": len(hom),
            "universal_fiber_dimension_vector": fiber.dimension_vector,
            "universal_fiber_top": fiber.top().dimension_vector,
        })
        print(f"verified row {vertex}: no projective summand; no S_{vertex} summand in its cosyzygy", flush=True)
    return checks


def dimensions(checks):
    p = [sum(row) for row in CARTAN]
    v = sum(p[i] * sum(EXPECTED[i]) for i in range(4))
    f = v + 400
    projective_cover = sum(p[i] * p[j] * checks[i]["universal_fiber_top"][j]
                           for i in range(4) for j in range(4))
    injective_lower = sum(
        p[i] * p[j] * (checks[i]["socle"][j] +
                       ((2 - checks[i]["hom_simple_to_cosyzygy_dimension"]) if i == j else 0))
        for i in range(4) for j in range(4))
    result = {"V3": v, "F": f, "symmetric_algebra": 800 + 2 * f,
              "syzygy_F": projective_cover - f,
              "cosyzygy_F_lower_bound": injective_lower - f}
    assert result == {"V3": 29648, "F": 30048, "symmetric_algebra": 60896,
                      "syzygy_F": 60896, "cosyzygy_F_lower_bound": 31072}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--core-certificate", type=Path,
                        default=Path("data/auslander-reiten-counterexample/tensor-first-core.json"))
    parser.add_argument("--output", type=Path, required=True)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--generate", action="store_true")
    group.add_argument("--verify", action="store_true")
    group.add_argument("--collect-rows", type=Path,
                       help="assemble previously computed row-0.json through row-3.json")
    args = parser.parse_args()
    start = time.monotonic()
    source_bytes = args.core_certificate.read_bytes()
    source = json.loads(source_bytes)
    assert source["field"] == "Q" and source["dimension"] == 200
    field = qpa.Field.rational()
    core = make_algebra(field, source, True)
    assert core.dimension() == "200"
    assert [p.dimension_vector for p in core.indecomposable_projectives()] == CARTAN
    if args.generate:
        base = make_algebra(field, source, False)
        assert base.dimension() == "100"
        rows = generate_rows(base, core)
    elif args.collect_rows:
        rows = [json.loads((args.collect_rows / f"row-{v}.json").read_text()) for v in range(4)]
        rows = [{k: row[k] for k in ("vertex", "dimension_vector", "arrow_matrices", "cosyzygies")}
                for row in rows]
    else:
        certificate = json.loads(args.output.read_text())
        assert certificate["core_sha256"] == sha256(source_bytes).hexdigest()
        rows = certificate["rows"]
    checks = verify_rows(rows, field, core, source["arrows"])
    arithmetic = dimensions(checks)
    if args.verify:
        assert certificate["checks"] == checks and certificate["dimension_consequences"] == arithmetic
    else:
        certificate = {"date": datetime.now().astimezone().isoformat(), "agent": "/root",
                       "engine": "Python QPA", "qpa_version": version("qpa-rust"),
                       "python_version": platform.python_version(), "field": "Q",
                       "core_sha256": sha256(source_bytes).hexdigest(),
                       "conventions": "QPA right modules; traversal-order paths; vertices ee, ef, fe, ff",
                       "rows": rows, "checks": checks, "dimension_consequences": arithmetic}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(json.dumps({"dimension_consequences": arithmetic, "elapsed_seconds": time.monotonic()-start}))


if __name__ == "__main__":
    main()
