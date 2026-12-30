#!/usr/bin/env python3
"""Exact bounded seed screen over eight-dimensional quantum exterior algebras.

All algebra, module, endomorphism, and Ext operations use native QPA over Q.
The scan does not assert all-degree self-orthogonality from its finite window.
"""

import argparse
from datetime import datetime
from fractions import Fraction
import hashlib
import importlib.metadata
import json
from pathlib import Path
import platform
import signal
import sys
import time

import qpa

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "--output",
    type=Path,
    default=Path(
        "data/auslander-reiten-counterexample/arc-quantum-exterior-seeds/certificate.json"
    ),
)
args = parser.parse_args()
signal.alarm(300)
start = time.monotonic()
k = qpa.Field.rational()


def scalar(value):
    c = Fraction(value)
    return k.element(c.numerator, c.denominator)


def presentation(algebra):
    return {
        "vertices": algebra.quiver.vertices,
        "arrows": algebra.quiver.arrows,
        "relations": [
            [
                [[g.name for g in path.walk_or_vertex()], str(coefficient)]
                for path, coefficient in relation.terms
            ]
            for relation in algebra.relations
        ],
    }


records = []
for family, parameters in [
    ("two_coordinate", range(-4, 5)),
    ("transitive_three_coordinate", range(-2, 5)),
]:
    for r in parameters:
        a = Fraction(2) ** r
        b = Fraction(1) if family == "two_coordinate" else a / 2
        p = qpa.PathAlgebra(k, qpa.Quiver(["e"], [("e", "e", name) for name in "xyz"]))
        x, y, z = [p.generator(name) for name in "xyz"]
        B = p.quotient(
            [
                x * x,
                y * y,
                z * z,
                y * x + (x * y).scale_left(scalar(2)),
                z * x + (x * z).scale_left(scalar(a)),
                z * y + (y * z).scale_left(scalar(b)),
            ]
        )
        assert int(B.dimension()) == 8
        P = B.indecomposable_projectives()[0]
        w = (
            B.generator("x") - B.generator("y")
            if family == "two_coordinate"
            else B.generator("x") + B.generator("y") + B.generator("z")
        )
        generator = P.minimal_generating_set()[0].act_by(w)
        M = generator.hom_from_projective().cokernel_projection().range
        assert M.dimension == 4 and not M.is_projective
        construction = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic([P, M])
        assert not construction.relations_may_be_incomplete
        C = construction.quotient_algebra
        end_dimension = M.hom_dimension_to(M)
        assert end_dimension == (4 if family == "two_coordinate" and r == 0 else 3)
        assert int(C.dimension()) == 16 + end_dimension
        record = {
            "family": family,
            "r": r,
            "a": str(a),
            "b": str(b),
            "B_dimension": 8,
            "M_dimension": 4,
            "End_M_dimension": end_dimension,
            "C_dimension": int(C.dimension()),
            "C": presentation(C),
            "sides": [],
        }
        for side, algebra in [("right", C), ("left_via_opposite", C.opposite())]:
            simples = algebra.simple_modules()
            S = simples[1]
            projectives = algebra.indecomposable_projectives()
            assert S.dimension == 1 and not S.is_projective
            hom_regular = [S.hom_dimension_to(Q) for Q in projectives]
            assert hom_regular == [0, 0]
            N = S
            rows = []
            for degree in range(1, 10):
                values = N.ext1_dimensions([S] + projectives)
                rows.append(
                    {
                        "degree": degree,
                        "syzygy_dimension": N.dimension,
                        "self_Ext": values[0],
                        "regular_Ext_by_projective": values[1:],
                    }
                )
                if values[0]:
                    break  # An explicit self-extension already excludes this seed.
                N = N.first_syzygy()
            nonzero_regular = [
                (row["degree"], row["regular_Ext_by_projective"])
                for row in rows
                if any(row["regular_Ext_by_projective"])
            ]
            failure = (
                "positive self-extension"
                if rows[-1]["self_Ext"]
                else "regular Ext is nonzero in multiple degrees"
            )
            assert rows[-1]["self_Ext"] or len(nonzero_regular) >= 2
            if family == "transitive_three_coordinate":
                assert len(rows) == 9 and all(row["self_Ext"] == 0 for row in rows)
                assert nonzero_regular == [(2, [0, 2]), (3, [0, 1])]
            record["sides"].append(
                {
                    "side": side,
                    "Hom_to_regular": hom_regular,
                    "rows": rows,
                    "pure_seed_failure": failure,
                }
            )
        records.append(record)
        print(
            f"{family} r={r}: dim C={int(C.dimension())}; both sides excluded",
            flush=True,
        )
assert len(records) == 16
result = {
    "scope": "16 specified seeds, both sides, degrees 1..9 or first positive self-extension",
    "records": records,
    "_provenance": {
        "date": datetime.now().astimezone().isoformat(),
        "agent": "OpenAI coding agent",
        "backend": "qpa-rust",
        "version": importlib.metadata.version("qpa-rust"),
        "field": "Q",
        "python": platform.python_version(),
        "platform": platform.platform(),
        "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "command": sys.argv,
        "elapsed_seconds": time.monotonic() - start,
    },
}
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps(result, indent=2) + "\n")
print(
    "PASS: all 16 specified seeds fail the pure higher-degree seed condition; no ARC construction"
)
