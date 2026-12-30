"""Closed eight-cone certificate for the one-sided Frobenius-input boundary.

Run from the repository root:
    uv run python experiments/brick-semibrick-bicompact/verify_frobenius_one_sided_fan.py

One fixed rational differential per nonstalk ray; no search or retry.
Algebra, module and homotopy-Hom calculations use QPA and the maintained helper.
"""
from __future__ import annotations

import importlib.metadata
import json
import random
import sys
from datetime import datetime
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import qpa
from lib.two_term_complexes_qpa import two_term_shifted_hom_dimension

OUTPUT = ROOT / "data/brick-semibrick-bicompact/frobenius-one-sided-fan.json"
RAYS = [(1, 0), (0, 1), (-1, 0), (0, -1),
        (1, -2), (1, -1), (3, -2), (2, -1)]
SEED = 20261017


def verify():
    field = qpa.Field.rational()
    parent = qpa.PathAlgebra(field, qpa.Quiver(
        ["s", "r"], [("s", "s", "y"), ("s", "r", "a"), ("r", "r", "t")]))
    y, a, t = [parent.generator(name) for name in ["y", "a", "t"]]
    # Right modules over the opposite of the paper-left triangular algebra.
    alg = parent.quotient([y*y, t.pow(3), a*t*t-y*a*t])
    p, q = alg.indecomposable_projectives()
    assert int(alg.dimension()) == 9, "wrong algebra dimension"
    assert [p.dimension_vector, q.dimension_vector] == [[2, 4], [0, 3]], "wrong projectives"
    y, a, t = [alg.generator(name) for name in ["y", "a", "t"]]
    paths = [a, a*t, y*a, y*a*t]
    path_maps = [alg.homomorphism_of_projectives_from_matrix([[path]], [2], [1])
                 for path in paths]
    zero = alg.zero_module()
    complexes = [zero.zero_map_to(p), zero.zero_map_to(q),
                 p.zero_map_to(zero), q.zero_map_to(zero)]
    rng = random.Random(SEED)
    matrices = []
    for u, negative_v in RAYS[4:]:
        v = -negative_v
        source = qpa.MatrixModule.direct_sum([q]*v)
        target = qpa.MatrixModule.direct_sum([p]*u)
        projections = source.direct_sum_projections()
        inclusions = target.direct_sum_inclusions()
        coefficients = [[[rng.randrange(11) for _ in range(4)] for _ in range(v)]
                        for _ in range(u)]
        differential = source.zero_map_to(target)
        for i in range(u):
            for j in range(v):
                entry = q.zero_map_to(p)
                for coefficient, path_map in zip(coefficients[i][j], path_maps):
                    entry = entry + path_map.scale(field.element(coefficient))
                differential = differential + projections[j].compose(entry).compose(inclusions[i])
        complexes.append(differential)
        matrices.append({"g": [u, negative_v], "coefficients_of_a_at_ya_yat": coefficients})

    assert len(complexes) == len(RAYS) == 8
    slopes = [Fraction(u, -v) for u, v in RAYS[4:]]
    assert slopes == sorted(slopes), "incorrect quadrant ordering"
    determinants = []
    for i, (u, v) in enumerate(RAYS):
        x, y = RAYS[(i+1) % len(RAYS)]
        determinant = u*y-v*x
        assert determinant == 1, ("bad adjacent determinant", i, determinant)
        determinants.append(determinant)
        observed = tuple(a-b for a, b in zip(complexes[i].range.top().dimension_vector,
                                             complexes[i].source.top().dimension_vector))
        assert observed == (u, v), ("wrong g-vector", i, observed)

    self_hom = []
    for g, differential in zip(RAYS, complexes):
        value = two_term_shifted_hom_dimension(differential, differential)
        assert value == 0, ("self shifted Hom", g, value)
        self_hom.append(value)
        print(f"PASS self {g}", flush=True)
    adjacent = []
    for i, differential in enumerate(complexes):
        other = complexes[(i+1) % len(complexes)]
        values = [two_term_shifted_hom_dimension(differential, other),
                  two_term_shifted_hom_dimension(other, differential)]
        assert values == [0, 0], ("adjacent shifted Hom", i, values)
        adjacent.append(values)
        print(f"PASS adjacent {RAYS[i]} {RAYS[(i+1) % len(RAYS)]}", flush=True)

    payload = {
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "qpa-rust", "engine_version": importlib.metadata.version("qpa-rust"),
        "python_version": sys.version.split()[0], "field": "Q",
        "conventions": "right modules over the opposite algebra; row actions; traversal-order paths; complexes in degrees -1,0",
        "quiver": "loop y at s, arrow a:s->r, loop t at r",
        "relations": ["y^2", "t^3", "a t^2 - y a t"],
        "algebra_dimension": 9, "projective_dimensions": [[2, 4], [0, 3]],
        "g_vectors": RAYS, "fixed_seed": SEED, "coefficient_range": [0, 10],
        "path_matrices": matrices, "adjacent_determinants": determinants,
        "self_shifted_hom": self_hom, "adjacent_shifted_hom": adjacent,
        "scope": "one rational eight-cone cover: 8 self and 16 directed adjacent shifted-Hom vanishings",
        "all_checks_passed": True, "finite_cone_cover": True,
        "named_conjecture_counterexample": False,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2)+"\n")
    print(f"PASS: closed finite cover; wrote {OUTPUT.relative_to(ROOT)}", flush=True)


if __name__ == "__main__":
    verify()
