"""Check brick-relevant quotients of the rational homological constructions.

QPA checks the finite algebra identities, displayed brick matrices, and the
surjection from the recorded 190-dimensional corner onto a hereditary affine
quiver. Exhaustiveness of the seed brick lists and the infinite families are
proved in the companion note, not inferred from the finite Hom/Ext checks.
"""

import argparse
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
from itertools import combinations
import json
from pathlib import Path

import qpa


def rational(field, value):
    value = Fraction(value)
    return field.element(value.numerator, value.denominator)


def central_steps(path, relations, steps, expected):
    """Verify specified central nilpotent quotients, not a centre heuristic."""
    algebra = path.quotient(relations)
    assert int(algebra.dimension()) == expected[0]
    records = []
    for generators, dimension in zip(steps, expected[1:], strict=True):
        images = [algebra.element(g) for g in generators]
        for image in images:
            assert not image.is_zero, "Redundant zero central generator"
            assert all(image * a == a * image for a in algebra.generators)
            assert image.pow(int(algebra.dimension())).is_zero
        relations = relations + generators
        algebra = path.quotient(relations)
        assert int(algebra.dimension()) == dimension
        records.append({"central_nilpotents": [str(g) for g in generators],
                        "quotient_dimension": dimension})
    return algebra, records


def brick_records(algebra, specifications):
    modules = [algebra.module_from_matrices(d, actions) for _, d, actions in specifications]
    hom = [[m.hom_dimension_to(n) for n in modules] for m in modules]
    assert all(hom[i][i] == 1 for i in range(len(modules)))
    assert all(not modules[i].isomorphic_to(modules[j])
               for i, j in combinations(range(len(modules)), 2))
    semibricks = []
    for size in range(len(modules) + 1):
        for subset in combinations(range(len(modules)), size):
            if all(hom[i][j] == hom[j][i] == 0 for i, j in combinations(subset, 2)):
                semibricks.append([specifications[i][0] for i in subset])
    return {
        "modules": [{"name": name, "dimension_vector": d, "arrow_actions": actions}
                    for name, d, actions in specifications],
        "hom_dimensions": hom,
        "self_ext1_dimensions": [m.ext1_dimension(m) for m in modules],
        "semibricks_in_displayed_list": semibricks,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corner-input", type=Path,
                        default=Path("data/auslander-reiten-counterexample/factor-swap-core-corner.json"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    field = qpa.Field.rational()
    scalar = lambda a, n: a.scale_left(rational(field, n))

    pc = qpa.PathAlgebra(field, qpa.Quiver(
        ["e", "f"], [("e", "e", "x"), ("e", "f", "u"), ("f", "e", "t")]))
    x, u, t = [pc.generator(n) for n in ["x", "u", "t"]]
    cr = [x * x, u * t * u - scalar(x * u, 3), t * u * t - scalar(t * x, 6)]
    c = pc.quotient(cr)
    reduced_c, c_steps = central_steps(pc, cr, [[x * u * t], [u * t + t * u], [x]],
                                         [10, 9, 5, 4])
    assert (reduced_c.generator("u") * reduced_c.generator("t")).is_zero
    assert (reduced_c.generator("t") * reduced_c.generator("u")).is_zero
    basic = [("S_e", [1, 0], []), ("S_f", [0, 1], []),
             ("R_u", [1, 1], [("u", [[1]])]),
             ("R_t", [1, 1], [("t", [[1]])])]
    c_bricks = brick_records(c, basic)
    assert len(c_bricks["semibricks_in_displayed_list"]) == 6

    pt = qpa.PathAlgebra(field, qpa.Quiver(
        ["e", "f"], [("e", "e", "x"), ("e", "f", "u"),
                     ("f", "e", "t"), ("e", "e", "w")]))
    x, u, t, w = [pt.generator(n) for n in ["x", "u", "t", "w"]]
    tr = [x * x, w * w, w * x + scalar(x * w, 2),
          u * t * u - scalar(x * u, 3), t * u * t - scalar(t * x, 6),
          u * t * w + scalar(w * u * t, 2) + scalar(x * w, 6)]
    twisted = pt.quotient(tr)
    reduced_t, t_steps = central_steps(
        pt, tr, [[x * u * t, x * u * t * w, t * x * w * u],
                 [u * t * w - scalar(x * w, 6)]], [20, 17, 16])
    xx, uu, tt, ww = [reduced_t.generator(n) for n in ["x", "u", "t", "w"]]
    assert uu * tt * ww == scalar(xx * ww, 6)
    assert ww * uu * tt == scalar(xx * ww, -6)
    extras = [
        ("B_u", [2, 1], [("w", [[0, 1], [0, 0]]), ("u", [[0], [1]])]),
        ("B_t", [2, 1], [("w", [[0, 1], [0, 0]]), ("t", [[1, 0]])]),
    ]
    t_bricks = brick_records(twisted, basic + extras)
    assert len(t_bricks["semibricks_in_displayed_list"]) == 8

    source_bytes = args.corner_input.read_bytes()
    source = json.loads(source_bytes)
    corner_paths = qpa.PathAlgebra(field, qpa.Quiver(
        source["vertices"], [tuple(a) for a in source["arrows"]]))
    affine = qpa.PathAlgebra(field, qpa.Quiver(
        ["v0", "v1", "v2"], [("v0", "v1", "a"),
                              ("v0", "v2", "b"), ("v2", "v1", "c")]))
    images = {name: affine.generator(name) for name in ["v0", "v1", "v2"]}
    images.update({"v3": affine.zero(), "a2": affine.generator("a"),
                   "a3": affine.generator("b"), "a9": affine.generator("c")})
    for _, _, name in source["arrows"]:
        images.setdefault(name, affine.zero())

    def evaluate(terms, path, mapping=None):
        out = path.zero()
        for names, coefficient in terms:
            value = path.one()
            for name in names:
                value = value * (path.generator(name) if mapping is None else mapping[name])
            out = out + value.scale_left(rational(field, coefficient))
        return out

    relations = [evaluate(r, corner_paths) for r in source["relations"]]
    corner = corner_paths.quotient(relations)
    assert corner.dimension() == "190"
    assert len(relations) == 508
    for i, relation in enumerate(source["relations"]):
        assert evaluate(relation, affine, images).is_zero, ("Affine quotient relation", i)
    # All vertices and arrows of the affine path algebra occur among the images.
    assert len(affine.canonical_basis()) == 7
    parameters = [0, 1, 2]
    family = []
    for parameter in parameters:
        family.append(corner.module_from_matrices(
            [1, 1, 1, 0], [("a2", [[parameter]]), ("a3", [[1]]), ("a9", [[1]])]))
    family_hom = [[m.hom_dimension_to(n) for n in family] for m in family]
    assert family_hom == [[int(i == j) for j in range(3)] for i in range(3)]
    affine_family = [affine.module_from_matrices(
        [1, 1, 1], [("a", [[parameter]]), ("b", [[1]]), ("c", [[1]])])
        for parameter in parameters]
    affine_ext = [m.ext1_dimension(m) for m in affine_family]
    assert affine_ext == [1, 1, 1]
    corner_ext = [m.ext1_dimension(m) for m in family]
    assert all(d >= 1 for d in corner_ext)

    output = {
        "schema": 1, "date": datetime.now().astimezone().isoformat(),
        "agent": "pi / openai / gpt-6-astra",
        "backend": {"name": "qpa-rust", "version": version("qpa-rust")},
        "field": "Q", "conventions": "right modules; traversal-order paths; row matrices",
        "seed_c": {"dimension": 10, "central_steps": c_steps, **c_bricks},
        "sign_twisted_seed": {"dimension": 20, "central_steps": t_steps, **t_bricks},
        "affine_quotient": {
            "source_certificate": str(args.corner_input),
            "source_sha256": sha256(source_bytes).hexdigest(),
            "corner_dimension": 190, "relations_checked": len(relations),
            "target_dimension": 7,
            "generator_images": {name: str(image) for name, image in images.items()},
            "sample_parameters": parameters, "sample_hom_dimensions": family_hom,
            "sample_affine_self_ext1": affine_ext, "sample_corner_self_ext1": corner_ext,
        },
        "scope": "Specified central quotient identities, displayed seed bricks and their finite Hom data, "
                 "all 508 affine quotient relation images, and three family members. "
                 "Exhaustiveness, arbitrary parameters, scalar extension, and transfer to the final "
                 "ARC algebra use the companion mathematical proof. No Asai counterexample is asserted.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"passed": True, "output": str(args.output),
                      "seed_brick_counts": [4, 6], "semibrick_counts": [6, 8],
                      "affine_relations_checked": len(relations),
                      "sample_corner_self_ext1": corner_ext}))


if __name__ == "__main__":
    main()
