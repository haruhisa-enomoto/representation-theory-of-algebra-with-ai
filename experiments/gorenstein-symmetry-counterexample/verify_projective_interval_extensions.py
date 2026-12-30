"""Minimal projective extensions and evaluation on the four rational right intervals."""

import argparse
import json
import platform
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

import qpa
import sympy as sp

SOURCE = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")


def seed(manifest):
    data = json.loads(manifest.read_text())
    quiver = qpa.Quiver(
        [str(x) for x in data["vertices"]], [tuple(a) for a in data["arrows"]]
    )
    field = qpa.Field.rational()
    path = qpa.PathAlgebra(field, quiver)
    relations = []
    for terms in data["relations"]:
        rel = path.zero()
        for c, w in terms:
            rel += path.element(quiver.path(w)).scale_left(field.element(c))
        relations.append(rel)
    return path.quotient(relations)


def interval(ring, i):
    return ring.module_from_integer_matrices(
        [int(k in (i - 1, i)) for k in range(5)], [(f"s{i - 1}", [[1]])]
    ).dual()


def extension(ring, proj, u):
    groups = [u.ext1(p) for p in proj]
    inc = u.projective_cover().kernel_inclusion()
    selected = []
    for target in range(5):
        group = groups[target]
        rows = []
        for a, b, name in ring.quiver.arrows:
            j = int(a.split("_")[0])
            k = int(b.split("_")[0])
            if j != target:
                continue
            h = ring.homomorphism_of_projectives_from_matrix(
                [[ring.path(ring.quiver.path([name]))]],
                proj[k].projective_description(),
                proj[j].projective_description(),
            )
            for g in groups[k].basis:
                rows.append(
                    [sp.Rational(str(c)) for c in group.coefficients(g.compose(h))]
                )
        radical = sp.Matrix(rows) if rows else sp.zeros(0, group.dimension)
        pivots = radical.rref()[1]
        selected.extend(
            (target, i, group.basis[i])
            for i in range(group.dimension)
            if i not in pivots
        )
    kernel = qpa.MatrixModule.direct_sum([proj[j] for j, _, _ in selected])
    morphism = inc.source.zero_map_to(kernel)
    for (_, _, g), h in zip(selected, kernel.direct_sum_inclusions(), strict=True):
        morphism = morphism.add(g.compose(h))
    embedding, _ = inc.push_out_with(morphism)
    return (
        [space.dimension for space in groups],
        [[a, b] for a, b, _ in selected],
        embedding,
    )


def evaluation_ranks(module, projectives):
    morphisms = [module.hom_basis_to(p) for p in projectives]
    ranks = []
    for i, size in enumerate(module.dimension_vector):
        independent = sp.zeros(0, size)
        for j, basis in enumerate(morphisms):
            if not projectives[j].dimension_vector[i]:
                continue
            for h in basis:
                matrix = sp.Matrix(
                    [[sp.Rational(str(c)) for c in row] for row in h.vertex_matrices[i]]
                )
                reduced, pivots = independent.col_join(matrix.T).rref()
                independent = reduced[: len(pivots), :]
                if independent.rows == size:
                    break
            if independent.rows == size:
                break
        ranks.append(independent.rows)
    return [len(x) for x in morphisms], ranks


def mixed_family(ring, projectives, simple, u, universal):
    actions = [
        ("s2", [[0, 0], [1, 0], [0, 1]]),
        ("s3", [[1, 0, 0]]),
        ("u2", [[1, 0, 0], [0, 0, 0]]),
        ("v2", [[0, 0, 0], [1, 0, 0]]),
        ("u3", [[0], [-1], [0]]),
        ("v3", [[0], [0], [-1]]),
    ]
    six = ring.module_from_integer_matrices([0, 0, 2, 3, 1], actions)
    w6 = six.dual().first_syzygy()
    socle = simple.hom_basis_to(w6)
    projection = next(
        h for h in w6.hom_basis_to(u) if any(not p.compose(h).is_zero for p in socle)
    )
    assert projection.is_surjective
    w8 = projection.kernel()
    assert w8.dimension_vector == [0, 0, 0, 9, 13]
    objects = [*projectives, simple, u, w6, w8]
    cartan = sp.Matrix([[a.hom_dimension_to(b) for b in objects] for a in objects])
    column = [x.hom_dimension_to(universal) for x in objects]
    row = [universal.hom_dimension_to(x) for x in objects]
    # Hom(V,-) is exact on the defining extension, since Ext¹(V,R)=0.
    end_dimension = row[1] + 6 * row[4] + row[6]
    assert column == [2, 13, 35, 63, 49, 32, 0, 143, 143]
    assert row == [80, 152, 132, 62, 12, 6, 7, 62, 55] and end_dimension == 231
    cartan = cartan.row_join(sp.Matrix(column)).col_join(
        sp.Matrix([[*row, end_dimension]])
    )
    selected = [*range(7), 8, 9]
    example = cartan.extract(selected, selected)
    assert sum(example) == 1821 and example.det() == 15

    n = sp.symbols("n")
    formulas = []
    for keep_u in (False, True):
        for keep_w6 in (False, True):
            labels = list(range(6))
            if keep_u:
                labels.append(6)
            if keep_w6:
                labels.append(7)
            labels.append(9)
            fixed = cartan.extract(labels, labels)
            to_line = cartan.extract(labels, [8])
            from_line = cartan.extract([8], labels)
            reduced = fixed.row_join(n * to_line).col_join(
                from_line.row_join(sp.Matrix([[1 + 36 * n]]))
            )
            determinant = sp.factor(reduced.det())
            product = reduced.inv() * fixed.T.col_join(to_line.T)
            x, y = (sp.factor(product[0, j]) for j in (0, 1))
            if keep_w6:
                assert determinant == -13 and x == sp.Rational(315, 13)
            else:
                assert determinant == 43 - 28 * n
                assert sp.factor(x - 9 * (36 * n - 37) / (28 * n - 43)) == 0
                assert sp.factor(y - 5 * (300 * n - 287) / (28 * n - 43)) == 0
            formulas.append([keep_u, keep_w6, str(determinant), str(x), str(y)])
    return {
        "order": ["P0", "P1", "P2", "P3", "P4", "S", "U", "W6", "W8", "V"],
        "cartan": [[int(c) for c in row] for row in cartan.tolist()],
        "example_dimension": int(sum(example)),
        "example_determinant": int(example.det()),
        "parameter_formulas": formulas,
    }


def check(manifest):
    old = seed(manifest)
    ring = old.opposite()
    proj = ring.indecomposable_projectives()
    simple = ring.simple_modules()[4]
    cases = {}
    for i in (1, 2, 3):
        u = interval(old, i)
        row = [u.ext1_dimension(y) for y in proj]
        evaluation = [u.hom_dimension_to(y) for y in proj]
        assert not any(row) and not any(evaluation)
        cases[str(i)] = {
            "ext_row": row,
            "maps_to_projectives": evaluation,
            "V": u.dimension_vector,
            "torsionless": False,
        }
    u = interval(old, 4)
    row, indices, embedding = extension(ring, proj, u)
    kernel, v = embedding.source, embedding.range
    projection = embedding.cokernel_projection()
    maps, ranks = evaluation_ranks(v, proj)
    soc = [simple.hom_dimension_to(x) for x in (kernel, v, projection.range)]
    proj_factor = all(
        g.compose(h).is_zero
        for p in proj
        for g in simple.hom_basis_to(p)
        for h in p.hom_basis_to(u)
    )
    assert row == [13, 41, 50, 28, 6]
    assert indices == [[1, 40]] + [[4, j] for j in range(6)]
    assert v.dimension_vector == ranks == [2, 13, 35, 63, 49]
    assert soc == [32, 32, 1] and proj_factor
    assert all(h.compose(projection).is_zero for h in simple.hom_basis_to(v))
    direct = [p.is_direct_summand_of(v) for p in proj]
    post = [v.ext1_dimension(p) for p in proj]
    assert not any(direct) and not any(post)
    cases["4"] = {
        "ext_row": row,
        "universal_ext_basis_indices": indices,
        "projective_kernel": kernel.dimension_vector,
        "V": v.dimension_vector,
        "evaluation_ranks": ranks,
        "maps_to_projectives": maps,
        "torsionless": True,
        "S4_socle_kernel_middle_quotient": soc,
        "quotient_socle_rank": 0,
        "S4_to_U_via_projectives_rank": 0,
        "projective_summands": direct,
        "V_ext1_to_projectives": post,
        "mixed_family": mixed_family(old, proj, simple, u, v),
    }
    return cases


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--verify", type=Path)
    group.add_argument("--output", type=Path)
    args = parser.parse_args()
    cases = check(args.source)
    record = {
        "field": "Q",
        "qpa-rust": version("qpa-rust"),
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "run_utc": datetime.now(timezone.utc).isoformat(),
        "convention": "QPA right modules over the stored quiver model paper-left intervals; their duals are tested over the opposite. Old projective order 0..4.",
        "scope": "the four minimal universal projective extensions of the adjacent dual s-intervals",
        "cases": cases,
    }
    if args.output:
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    else:
        original = json.loads(args.verify.read_text())
        assert original["field"] == "Q" and original["cases"] == cases
    print(
        "Verified all four universal extensions, regular evaluations and the fourth socle map."
    )


if __name__ == "__main__":
    main()
