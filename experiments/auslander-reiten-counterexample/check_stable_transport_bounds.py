"""Certify finite inputs to two stable-transport dimension bounds.

This checks the two core mutations and small coefficient modules, not a
final ARC algebra or an unrestricted Ext-vanishing assertion.
"""

import argparse
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
from itertools import product
import json
from pathlib import Path
import platform
import re
import time

import qpa
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.module_linear_algebra_qpa import module_span_rank


def scalar(field, value):
    value = Fraction(value)
    return field.element(value.numerator, value.denominator)


def scalar_text(value):
    return value.numerator if value.denominator == "1" else value.numerator + "/" + value.denominator


def sparse(matrices):
    return [[[i, j, scalar_text(v)] for i, row in enumerate(matrix)
             for j, v in enumerate(row) if not v.is_zero] for matrix in matrices]


def make_core(field, record):
    path = qpa.PathAlgebra(field, qpa.Quiver(record["vertices"], [tuple(a) for a in record["arrows"]]))
    relations = []
    for expression in record["relations"]:
        terms = re.findall(r"\((-?\d+)\)\*([A-Za-z0-9_*^]+)", expression)
        assert "+".join(f"({c})*{w}" for c, w in terms) == expression
        value = path.zero()
        for coefficient, word in terms:
            term = None
            for factor in word.split("*"):
                name, _, exponent = factor.partition("^")
                for _ in range(int(exponent or "1")):
                    a = path.generator(name)
                    term = a if term is None else term*a
            value += term.scale_left(field.element(int(coefficient)))
        relations.append(value)
    core = path.quotient(relations)
    assert int(core.dimension()) == 200
    return core


def load_module(core, field, presentation, row):
    dims = row["dimension_vector"]
    actions = []
    for (s, t, name), entries in zip(presentation["arrows"], row["arrow_actions"], strict=True):
        nr, nc = dims[presentation["vertices"].index(s)], dims[presentation["vertices"].index(t)]
        if not nr or not nc:
            assert not entries
            continue
        matrix = [[field.element(0) for _ in range(nc)] for _ in range(nr)]
        for i, j, value in entries:
            matrix[i][j] = scalar(field, value)
        actions.append((name, matrix))
    result = qpa.QuiverAlgebra.from_quotient_algebra(core).right_module_over_path_algebra_with_dimensions(dims, actions)
    assert result is not None
    return result


def module_record(module):
    return {"dimension_vector": module.dimension_vector, "arrow_actions": sparse(module.arrow_matrices)}


def map_record(morphism):
    return {"source": morphism.source.projective_description(),
            "range": morphism.range.projective_description(),
            "matrix": [[[[scalar_text(c), [a.name for a in path.walk_or_vertex()]]
                          for path, c in poly.terms] for poly in row]
                       for row in morphism.projective_matrix()]}


def load_projective_map(core, field, record):
    ps = core.indecomposable_projectives()
    source = qpa.MatrixModule.direct_sum([ps[i-1] for i in record["source"]])
    target = qpa.MatrixModule.direct_sum([ps[i-1] for i in record["range"]])
    answer = source.zero_map_to(target)
    generators = [p.minimal_generating_set()[0] for p in target.direct_sum_summands()]
    inclusions = target.direct_sum_inclusions()
    for column, projection in enumerate(source.direct_sum_projections()):
        value = target.zero_element()
        for row, inclusion in enumerate(inclusions):
            coefficient = core.zero()
            for number, names in record["matrix"][row][column]:
                term = None
                for name in names:
                    a = core.generator(name)
                    term = a if term is None else term*a
                coefficient += term.scale_left(scalar(field, number))
            if not coefficient.is_zero:
                value += inclusion.image(generators[row].act_by_quotient_element(coefficient))
        if not value.is_zero:
            answer += projection.compose(value.hom_from_projective())
    return answer


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col, strict=True)) for col in zip(*b)] for row in a]


def mutation_cartan(cartan, complement, multiplicity):
    change = [[int(i == j) for j in range(4)] for i in range(4)]
    change[complement][complement] = -1
    for i in range(4):
        if i != complement:
            change[complement][i] = -multiplicity
    return multiply(multiply(list(map(list, zip(*change))), cartan), change)


def possible_remainders(vector, cartan, socle_lower):
    dimensions = [sum(row) for row in cartan]
    bounds = [sum(vector)//d for d in dimensions]
    answers = []
    for counts in product(*(range(bound+1) for bound in bounds)):
        remainder = [vector[j]-sum(counts[i]*cartan[i][j] for i in range(4)) for j in range(4)]
        if all(remainder[j] >= socle_lower[j] for j in range(4)):
            answers.append({"projectives_removed": list(counts), "dimension_vector": remainder})
    assert answers
    return answers


def calculate(core, field, presentation, modules, saved_mutations=None):
    ps = core.indecomposable_projectives()
    cartan = [p.dimension_vector for p in ps]
    results = []
    for complement, multiplicity, selected in [(3, 2, [0, 1, 2]), (0, 1, [1, 2, 3])]:
        start = time.monotonic()
        radical = ps[complement].radical_inclusion()
        generators = [radical.image(v) for v in radical.source.basis_elements()
                      if v.support_vertices == [complement+1]]
        inclusion = ps[complement].subrepresentation_inclusion(generators)
        image, quotient = inclusion.source, inclusion.cokernel()
        assert image.top().dimension_vector == ([0, 0, 0, 3] if complement == 3 else [5, 0, 0, 0])
        assert quotient.dimension_vector == ([2, 2, 2, 1] if complement == 3 else [1, 1, 1, 1])
        approximations = []
        old = None if saved_mutations is None else next(r for r in saved_mutations if r["complement"] == complement)
        for i in selected:
            if old is None:
                rejected = ps[i].reject_of(ps[complement])
                projection = rejected.cokernel_projection()
                envelope = projection.range.injective_envelope()
                standard = envelope.range.projective_cover()
                assert standard.is_isomorphism
                approximation = projection.compose(envelope).compose(standard.inverse())
                record = map_record(approximation)
            else:
                record = next(a["map"] for a in old["approximations"] if a["vertex"] == i)
                approximation = load_projective_map(core, field, record)
            assert approximation.source.projective_description() == [i+1]
            assert approximation.range.projective_description() == [complement+1]*multiplicity
            assert approximation.kernel().dimension_vector[complement] == 0
            assert approximation.image_module().socle().dimension_vector == approximation.range.socle().dimension_vector
            # Hom(approximation,Q) is checked by evaluating the Hom basis
            # on the canonical generator of its indecomposable source.
            generator = approximation.source.minimal_generating_set()[0]
            images = [approximation.compose(f).image(generator)
                      for f in approximation.range.hom_basis_to(quotient)]
            rank = module_span_rank(quotient, images)
            assert rank == quotient.dimension_vector[i] == multiplicity
            assert len(approximation.range.hom_basis_to(quotient)) == rank
            approximations.append({"vertex": i, "map": record, "Hom_to_Q_rank": rank})
        changed = mutation_cartan(cartan, complement, multiplicity)
        projective_dims = list(map(sum, changed))
        rows = []
        lower = 2*sum(projective_dims)
        for i in selected:
            g = modules[i]
            hom = len(quotient.hom_basis_to(g))
            dims = g.dimension_vector
            chi = [(-dims[complement] if j == complement else dims[j]-multiplicity*dims[complement])
                   for j in range(4)]
            representative = [chi[j]+hom*changed[complement][j] for j in range(4)]
            socle_lower = g.socle().dimension_vector
            assert socle_lower[i] == 0
            extra = None
            if complement == 3:
                ordinary = len(image.hom_basis_to(g))
                factoring = len(image.hom_factoring_through_projectives_to(g))
                extra = {"Hom_dimension": ordinary, "projective_factoring_dimension": factoring}
                socle_lower[complement] = ordinary-factoring
            else:
                socle_lower[complement] = 0
            candidates = possible_remainders(representative, changed, socle_lower)
            minimum = min(sum(c["dimension_vector"]) for c in candidates)
            lower += projective_dims[i]*(minimum+2)
            rows.append({"vertex": i, "Hom_Q_G": hom, "stable_representative_vector": representative,
                         "socle_lower": socle_lower, "changed_simple_Hom": extra,
                         "possible_projective_remainders": candidates,
                         "kernel_row_dimension_lower_bound": minimum,
                         "connecting_row_dimension_lower_bound": minimum+2})
        result = {"complement": complement, "approximation_multiplicity": multiplicity,
                  "simple_image": module_record(image), "Q": module_record(quotient),
                  "approximations": approximations, "mutated_cartan": changed,
                  "projective_dimensions": projective_dims, "rows": rows,
                  "triangular_dimension_lower_bound": lower}
        assert lower == (5152 if complement == 3 else 9232)
        if old is not None:
            assert result == old
        print(f"complement {complement}: core dimension {sum(projective_dims)}, "
              f"triangular lower bound {lower}, seconds {time.monotonic()-start:.2f}", flush=True)
        results.append(result)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    assert (args.output is None) != (args.verify is None)
    field = qpa.Field.rational()
    if args.verify:
        payload = json.loads(args.verify.read_text())
        core = make_core(field, payload["core"])
        modules = [load_module(core, field, payload["core"], r) for r in payload["coefficient_modules"]]
        calculate(core, field, payload["core"], modules, payload["mutations"])
        print("Verified the stored finite mutation and dimension-bound data.")
        return
    core_path = Path("data/auslander-reiten-counterexample/tensor-first-core.json")
    module_path = Path("data/auslander-reiten-counterexample/periodic-quotient-arc.json")
    core_data, module_data = core_path.read_bytes(), module_path.read_bytes()
    full_core, previous = json.loads(core_data), json.loads(module_data)
    presentation = {key: full_core[key] for key in ["vertices", "arrows", "relations"]}
    core = make_core(field, presentation)
    modules = [load_module(core, field, presentation, r) for r in previous["rows"]]
    mutations = calculate(core, field, presentation, modules)
    payload = {"schema": 1, "date": datetime.now().astimezone().isoformat(), "agent": "/root",
               "field": "Q", "backend": {"name": "qpa-rust", "version": version("qpa-rust"),
                                           "python": platform.python_version()},
               "conventions": "right modules; traversal-order path products; vertices ee,ef,fe,ff",
               "source_certificates": [{"path": str(path), "sha256": sha256(data).hexdigest()}
                                       for path, data in [(core_path, core_data), (module_path, module_data)]],
               "core": presentation, "coefficient_modules": [module_record(m) for m in modules],
               "mutations": mutations,
               "scope": "two finite mutation inputs and the stated dimension inequalities; no final ARC matrices"}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2)+"\n")


if __name__ == "__main__":
    main()
