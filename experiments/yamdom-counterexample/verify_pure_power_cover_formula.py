"""Check the proved pure-power cover formulas in eight finite QPA cases.

Run from the repository root using uv run python. Output is a JSON record.
The all-field theorem is proved separately in the linked research note.
"""

from importlib.metadata import version
import qpa
import json

F = qpa.Field.prime(5)
records = []
for r, s, t, d, e, a in [
    (1, 4, 3, 0, 0, 2),
    (2, 5, 3, 1, 1, 2),
    (3, 4, 2, 1, 0, 1),
    (3, 5, 2, 1, 2, 3),
    (4, 6, 3, 1, 2, 2),
    (4, 5, 2, 2, 1, 3),
    (4, 5, 2, 1, 0, 4),
    (3, 4, 2, 0, 1, 2),
]:
    vertices = [f"v{i}" for i in range(r)]
    arrows = [
        (f"v{i}", f"v{(i + degree) % r}", f"{letter}{i}")
        for letter, degree in [("x", d), ("y", e)]
        for i in range(r)
    ]
    P = qpa.PathAlgebra(F, qpa.Quiver(vertices, arrows))

    def word(A, start, letters):
        z = A.generator(f"v{start}")
        pos = start
        for letter in letters:
            z = z * A.generator(f"{letter}{pos}")
            pos = (pos + (d if letter == "x" else e)) % r
        return z

    rel = []
    for i in range(r):
        rel.extend(
            [
                word(P, i, "x" * s),
                word(P, i, "y" * t),
                word(P, i, "yx") - word(P, i, "xy").scale_left(F.element(2)),
            ]
        )
    A = P.quotient(rel)
    P0 = A.indecomposable_projectives()[0]
    g = P0.minimal_generating_set()[0].act_by_quotient_element(word(A, 0, "x" * a))
    M = P0.subrepresentation_inclusion([g]).cokernel()
    S = M
    actual = []
    predicted = []
    h = min(a, s - a)
    for n in range(1, 11):
        pc = S.projective_cover()
        K = pc.kernel()
        actual.append(
            len(K.hom_basis_to(M))
            - len(pc.source.hom_basis_to(M))
            + len(S.hom_basis_to(M))
        )
        S = K
        j = n // 2
        if n % 2:
            predicted.append(
                sum(
                    (b * e - (j * s + c) * d) % r == 0
                    for c in range(1, h + 1)
                    for b in range(t)
                )
            )
        else:
            predicted.append(
                sum(
                    (i * d + b * e - j * s * d) % r == 0
                    for i in range(h)
                    for b in range(t)
                )
            )
    assert actual == predicted, (r, s, t, d, e, a, actual, predicted)
    records.append(
        {
            "parameters": dict(zip(["r", "s", "t", "d", "e", "a"], [r, s, t, d, e, a])),
            "profile_degrees_1_through_10": actual,
        }
    )

print(
    json.dumps(
        {
            "schema": "yamagata-pure-power-cover-check-v1",
            "engine": "source-faithful QPA Python binding",
            "engine_version": version("qpa-rust"),
            "field": "GF(5)",
            "q": 2,
            "module_side": "right",
            "paths": "left-to-right traversal",
            "scope": "Eight listed covers and their pure-power quotient modules, Ext degrees 1 through 10.",
            "verified": True,
            "records": records,
        },
        indent=2,
    )
)
