"""Generate or check the rational module used in the small GSC exclusions.

All algebra/module operations use the source-faithful QPA engine. The verifier
checks the saved module, not the expensive endomorphism conversion. It does not
audit the mathematical split-extension or mutation arguments.
"""
import json,re,time
from pathlib import Path
import qpa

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




E_PRESENTATION = {'vertices': ['ee', 'ef', 'fe', 'ff'], 'arrows': [['ee', 'ee', 'x1_e'], ['ee', 'fe', 'u1_e'], ['fe', 'ee', 't1_e'], ['ef', 'ef', 'x1_f'], ['ef', 'ff', 'u1_f'], ['ff', 'ef', 't1_f'], ['ee', 'ee', 'x2_e'], ['ee', 'ef', 'u2_e'], ['ef', 'ee', 't2_e'], ['fe', 'fe', 'x2_f'], ['fe', 'ff', 'u2_f'], ['ff', 'fe', 't2_f'], ['ee', 'ee', 'w']], 'relations': ['(1)*x1_e^2', '(-3)*x1_e*u1_e+(1)*u1_e*t1_e*u1_e', '(-6)*t1_e*x1_e+(1)*t1_e*u1_e*t1_e', '(1)*x1_f^2', '(-3)*x1_f*u1_f+(1)*u1_f*t1_f*u1_f', '(-6)*t1_f*x1_f+(1)*t1_f*u1_f*t1_f', '(1)*x2_e^2', '(-3)*x2_e*u2_e+(1)*u2_e*t2_e*u2_e', '(-6)*t2_e*x2_e+(1)*t2_e*u2_e*t2_e', '(1)*x2_f^2', '(-3)*x2_f*u2_f+(1)*u2_f*t2_f*u2_f', '(-6)*t2_f*x2_f+(1)*t2_f*u2_f*t2_f', '(1)*x1_e*x2_e+(-1)*x2_e*x1_e', '(1)*x1_e*u2_e+(-1)*u2_e*x1_f', '(1)*x1_f*t2_e+(-1)*t2_e*x1_e', '(1)*u1_e*x2_f+(-1)*x2_e*u1_e', '(1)*u1_e*u2_f+(-1)*u2_e*u1_f', '(1)*u1_f*t2_f+(-1)*t2_e*u1_e', '(1)*t1_e*x2_e+(-1)*x2_f*t1_e', '(1)*t1_e*u2_e+(-1)*u2_f*t1_f', '(1)*t1_f*t2_e+(-1)*t2_f*t1_e', '(1)*w^2', '(2)*x1_e*w+(1)*w*x1_e', '(6)*x1_e*w+(1)*u1_e*t1_e*w+(2)*w*u1_e*t1_e', '(2)*x2_e*w+(1)*w*x2_e', '(6)*x2_e*w+(1)*u2_e*t2_e*w+(2)*w*u2_e*t2_e']}


def generate(path):
    field = qpa.Field.rational()
    base = make_algebra(field, E_PRESENTATION, False).opposite()
    core = make_algebra(field, E_PRESENTATION, True).opposite()
    differential = base.simple_modules()[3].projective_resolution().differential(6)
    current = induce_projective_map(differential, core).cokernel()
    for _ in range(3):
        current = current.injective_envelope().cokernel()
    assert current.dimension_vector == [48, 32, 32, 18]
    X = core.simple_modules()[3]
    assert not X.hom_basis_to(current)
    extension = X.ext1(current)
    assert extension.dimension == 1
    pushout = extension.syzygy_inclusion.push_out_with(extension.basis[0])
    assert pushout is not None and pushout[0].is_injective
    W = pushout[0].range
    record = {
        "schema": "gsc-socle-free-bridge-v1", "field": "Q",
        "backend": "qpa 0.1.0",
        "conventions": "left E encoded as right Eop, row-vector matrices, paths multiply in traversal order",
        "E_presentation": E_PRESENTATION, "W": module_record(W),
        "expected": {"E_dimension": 200,
                     "W_dimension_vector": [48, 32, 32, 19],
                     "Hom_X_W_dimension": 0}}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=2) + "\n")
    print("Generated", path)


def verify(path):
    from fractions import Fraction
    record = json.loads(path.read_text())
    assert record["schema"] == "gsc-socle-free-bridge-v1"
    assert record["field"] == "Q"
    assert record["E_presentation"] == E_PRESENTATION
    field = qpa.Field.rational()
    core = make_algebra(field, E_PRESENTATION, True).opposite()
    assert int(core.dimension()) == 200
    saved = record["W"]
    assert saved["dimension_vector"] == [48, 32, 32, 19]
    def scalar(value):
        value = Fraction(value)
        return field.element(value.numerator, value.denominator)
    matrices = [(arrow[2], [[scalar(x) for x in row] for row in matrix])
                for arrow, matrix in zip(core.quiver.arrows,
                                         saved["arrow_matrices"], strict=True)]
    W = qpa.QuiverAlgebra.from_quotient_algebra(core).right_module_over_path_algebra_with_dimensions(
        saved["dimension_vector"], matrices)
    assert W is not None, "Saved matrices do not define an Eop module"
    X = core.simple_modules()[3]
    assert len(X.hom_basis_to(W)) == 0
    print("Verified over Q: dim E=200, dimvec W=(48,32,32,19), Hom_E(X,W)=0.")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    operation = parser.add_mutually_exclusive_group(required=True)
    operation.add_argument("--generate", type=Path)
    operation.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.generate:
        generate(args.generate)
    else:
        verify(args.verify)
