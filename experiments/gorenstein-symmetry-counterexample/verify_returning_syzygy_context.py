"""Build the two rational scalar-vertex algebras and check the stated syzygies or Ext dimensions."""
import argparse
from datetime import datetime, timezone
from fractions import Fraction
from importlib.metadata import version
import json
from pathlib import Path
import platform
from random import Random

import qpa

SOURCE = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")


def presentation(source, gamma_only):
    arrows = [tuple(a) for a in source["arrows"] if not gamma_only or a[2][0] not in "uv"]
    quiver = qpa.Quiver([str(i) for i in source["vertices"]], arrows)
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    relations = []
    for terms in source["relations"][:45] if gamma_only else source["relations"]:
        rel = path.zero()
        for value, word in terms:
            rel += path.element(quiver.path(word)).scale_left(path.field.element(value))
        relations.append(rel)
    return path.quotient(relations)


def inflate(module, gamma, full):
    return full.module_from_matrices(module.dimension_vector, [
        (name, mat) for (_, _, name), mat in zip(gamma.quiver.arrows, module.arrow_matrices, strict=True)
    ])


def encoded(poly):
    return [[str(Fraction(str(c.numerator)) / Fraction(str(c.denominator))),
             [letter.name for letter in p.walk_or_vertex()]] for p, c in poly.terms]


def convert(poly, target):
    result = target.zero()
    for word, coefficient in poly.terms:
        letters = word.walk_or_vertex()
        term = target.generator(letters[0].name)
        for letter in letters[1:]:
            term *= target.generator(letter.name)
        result += term.scale_left(coefficient)
    return result


def context(full, module, pairing, inclusion):
    # QPA arrows follow travel order and present the opposite of the algebra in the note.
    cover = module.projective_cover()
    kernel = cover.kernel_inclusion()
    relations_map = kernel.source.projective_cover().compose(kernel)
    columns = relations_map.projective_matrix()
    images = cover.compose(pairing).compose(inclusion).projective_matrix()[0]
    vertices = [str(v - 1) for v in cover.source.projective_description()]
    names = [f"m{i}" for i in range(len(vertices))]
    old = full.quiver.arrows
    arrows = old + [("4", "f", "delta")] + [("f", v, n) for v, n in zip(vertices, names, strict=True)]
    path = qpa.PathAlgebra(full.field, qpa.Quiver(full.quiver.vertices + ["f"], arrows))
    generators = [path.generator(n) for n in names]
    delta = path.generator("delta")
    relations = [convert(rel, path) for rel in full.relations]
    for column in zip(*columns, strict=True):
        rel = path.zero()
        for m, coefficient in zip(generators, column, strict=True):
            rel += m * convert(coefficient, path)
        relations.append(rel)
    for m, im, v in zip(generators, images, vertices, strict=True):
        relations.append(delta * m - convert(im, path))
        if v == "4":
            relations.append(m * delta)
    relations.extend(path.generator(n) * delta for _, target, n in old if target == "4")
    return path.quotient(relations), {"vertices": path.quiver.vertices, "arrows": list(map(list, arrows)),
                                     "relations": [encoded(r) for r in relations]}


def simple_summands(module):
    return module.socle_inclusion().compose(module.top_projection()).image_module().dimension_vector



def extension_quotient(injection, projective_map, cover):
    """Identify the pushout modulo the first term with the given quotient of the cover."""
    from sympy import Matrix, zeros

    module = injection.range
    target = cover.range

    def matrix(morphism, v):
        rows, columns = morphism.source.dimension_vector[v], morphism.range.dimension_vector[v]
        if not rows or not columns:
            return zeros(rows, columns)
        return Matrix([[str(c) for c in row] for row in morphism.vertex_matrices[v]])

    assert projective_map.source.arrow_matrices == cover.source.arrow_matrices
    matrices = []
    for v, (dm, dl) in enumerate(zip(module.dimension_vector, target.dimension_vector, strict=True)):
        if dl == 0:
            matrices.append([[0] for _ in range(dm)])
            continue
        source = matrix(injection, v).col_join(matrix(projective_map, v))
        images = zeros(injection.source.dimension_vector[v], dl).col_join(matrix(cover, v))
        pivots = list(source.T.rref()[1])
        induced = source[pivots, :].inv() * images[pivots, :]
        assert source * induced == images
        matrices.append([[Fraction(str(c)) for c in row] for row in induced.tolist()])
    quotient = module.homomorphism_to(target, matrices)
    assert quotient.is_surjective and injection.compose(quotient).is_zero
    return quotient


def point_kernel_context(full, gamma, maps, inclusion):

    def point(hom):
        return inflate(hom.cokernel(), gamma, full)

    kernel = qpa.MatrixModule.direct_sum([point(maps[2].add(maps[3])), point(maps[0])])
    column = inclusion.source
    channels = column.basis_elements()[-2:]
    generators = []
    for channel in channels:
        for word in ("EFH", "EFt"):
            old_path = full.quiver.path([f"{letter}{3-i}" for i, letter in enumerate(word)])
            generators.append(channel.act_by(full.path(old_path)))
    embedding = column.subrepresentation_inclusion(generators)
    single = column.subrepresentation(generators[:2])
    other = column.subrepresentation(generators[2:])
    image = embedding.source
    assert single.dimension_vector == [3, 2, 0, 0, 0] and single.isomorphic_to(other)
    assert image.dimension_vector == [2*n for n in single.dimension_vector]
    old_projective = full.indecomposable_projectives()[0]
    old_cosyzygy = old_projective.injective_envelope().cokernel()
    s0, s1 = full.simple_modules()[:2]
    constituent_ext = {
        "Ext3_image_copy": single.first_syzygy().ext1_dimension(old_cosyzygy),
        "Ext2_S0": s0.first_syzygy().ext1_dimension(old_projective),
        "Ext3_S1": s1.first_syzygy().ext1_dimension(old_cosyzygy),
        "Ext2_kernel": kernel.first_syzygy().ext1_dimension(old_projective),
    }
    assert list(constituent_ext.values()) == [27, 13, 31, 0]
    extensions = image.ext1(kernel)
    assert extensions.dimension == 16
    rng = Random(8)
    coefficients = [rng.randint(1, 31) for _ in extensions.basis]
    representative = extensions.basis[0].source.zero_map_to(kernel)
    for value, basis in zip(coefficients, extensions.basis, strict=True):
        representative = representative.add(basis.scale(full.field.element(value)))
    injection, projective_map = extensions.syzygy_inclusion.push_out_with(representative)
    module = injection.range
    quotient = extension_quotient(injection, projective_map, image.projective_cover())
    pairing = quotient.compose(embedding)
    assert module.dimension_vector == [8, 12, 12, 8, 2]
    assert pairing.image_module().dimension_vector == image.dimension_vector
    left_side, quiver = context(full, module, pairing, inclusion)
    assert int(left_side.dimension()) == 380
    projective = left_side.indecomposable_projectives()[0]
    new_simple = left_side.simple_modules()[5]
    cosyzygy = projective.injective_envelope().cokernel()
    second = new_simple.first_syzygy().first_syzygy()
    cover_hom = sum(n*d for n, d in zip(second.top().dimension_vector, cosyzygy.dimension_vector, strict=True))
    third = second.first_syzygy()
    hom_second = second.hom_dimension_to(cosyzygy)
    hom_third = third.hom_dimension_to(cosyzygy)
    fourth_ext = hom_third - cover_hom + hom_second
    assert (hom_second, cover_hom, hom_third, fourth_ext) == (136, 726, 686, 96)
    return {"dimension": 380, "kernel": kernel.dimension_vector, "image": image.dimension_vector,
            "bridge": module.dimension_vector, "extension_coefficients": coefficients, "old_ext": constituent_ext,
            "opposite_travel_presentation": quiver, "cosyzygy_of_P0": cosyzygy.dimension_vector,
            "second_syzygy": second.dimension_vector, "third_syzygy": third.dimension_vector,
            "dimension_shift_hom": [hom_second, cover_hom, hom_third], "fourth_ext": fourth_ext}


def calculate(source, example):
    gamma = presentation(source, True)
    full = presentation(source, False)
    assert (int(gamma.dimension()), int(full.dimension())) == (80, 336)
    p3, p4 = gamma.indecomposable_projectives()[3:]
    maps = p3.hom_basis_to(p4)
    # The last five arrows in Gamma are E3,F3,H3,t3,s3. Identify their Hom maps at the generator.
    assert [a[2] for a in gamma.quiver.arrows[-5:]] == ["E3", "F3", "H3", "t3", "s3"]
    assert [f.vertex_matrices[3] for f in maps] == p4.arrow_matrices[-5:]
    point = inflate(maps[2].add(maps[3]).cokernel(), gamma, full)
    inclusion = inflate(p4, gamma, full).projective_cover().kernel_inclusion()
    if example == 380:
        return point_kernel_context(full, gamma, maps, inclusion)
    target = inclusion.source
    module = point
    syzygies = []
    for degree in range(5):
        syzygies.append({"degree": degree, "dims": module.dimension_vector,
                         "top": module.top().dimension_vector,
                         "hom_to_ideal": module.hom_dimension_to(target)})
        if degree < 4:
            module = module.first_syzygy()
    maps = module.hom_basis_to(target)
    assert len(maps) == 43 and module.dimension_vector == [89, 147, 108, 45, 8]
    rng = Random(371)
    coefficients = [rng.randint(1, 31) for _ in maps]
    pairing = module.zero_map_to(target)
    for coefficient, morphism in zip(coefficients, maps, strict=True):
        pairing = pairing.add(morphism.scale(full.field.element(coefficient)))
    opposite, quiver = context(full, module, pairing, inclusion)
    assert int(opposite.dimension()) == 735
    algebra = opposite.opposite()
    sf = algebra.simple_modules()[5]
    s4 = algebra.simple_modules()[4]
    i0 = algebra.indecomposable_injectives()[0]
    assert sf.first_syzygy().isomorphic_to(s4)
    computed = {}
    for name, obj in (("S_f", sf), ("S_4", s4), ("I_0", i0)):
        omega = obj.first_syzygy()
        computed[name] = {"syzygy": omega.dimension_vector, "simple_summands": simple_summands(omega)}
    assert [computed[name]["simple_summands"][5] for name in ("S_4", "I_0")] == [5, 3]
    return {"base": "Gamma336, rational semisimple point x=H+t", "syzygies": syzygies,
            "pairing_coefficients": coefficients, "pairing_image": pairing.image_module().dimension_vector,
            "dimension": 735, "opposite_travel_presentation": quiver, "right_modules": computed}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--example", type=int, choices=[380, 735], help="defaults to 735 for generation")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--verify", type=Path)
    args = parser.parse_args()
    saved = json.loads(args.verify.read_text())["result"] if args.verify else None
    example = args.example or (saved["dimension"] if saved else 735)
    result = calculate(json.loads(args.source.read_text()), example)
    if args.output:
        record = {"result": result, "qpa_rust": version("qpa-rust"), "python": platform.python_version(),
                  "platform": platform.platform(), "utc": datetime.now(timezone.utc).isoformat()}
        args.output.write_text(json.dumps(record, separators=(",", ":")) + "\n")
    else:
        assert result == saved, "certificate differs from exact replay"
    print(f"Verified the {example}-dimensional algebra and its homological calculation.")


if __name__ == "__main__":
    main()
