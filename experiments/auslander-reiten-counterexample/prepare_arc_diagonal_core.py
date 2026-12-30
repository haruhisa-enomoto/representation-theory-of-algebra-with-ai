"""Extract and check a 31-relation presentation of the diagonal core R.

This is NOT a presentation of the final 7708-dimensional ARC algebra. It
supplies the two diagonal copies; their connecting arrows remain separate work.
All quotient and ideal calculations use Python QPA over Q.
"""
from argparse import ArgumentParser
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
from math import gcd, lcm
from pathlib import Path
import json
import platform
import time

import qpa


def scalar_string(value):
    return value.numerator if value.denominator == "1" else f"{value.numerator}/{value.denominator}"


def polynomial(algebra, field, record):
    result = algebra.zero()
    for names, coefficient in record:
        term = algebra.generator(names[0])
        for name in names[1:]:
            term = term * algebra.generator(name)
        c = Fraction(coefficient)
        result += term.scale_left(field.element(c.numerator, c.denominator))
    return result


def primitive_record(poly):
    terms = [([g.name for g in path.walk_or_vertex()], Fraction(scalar_string(c)))
             for path, c in poly.terms]
    denominator = lcm(*(c.denominator for _, c in terms))
    coefficients = [int(c * denominator) for _, c in terms]
    divisor = gcd(*coefficients)
    return [[names, str(c // divisor)] for (names, _), c in zip(terms, coefficients, strict=True)]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path(
        "data/auslander-reiten-counterexample/factor-swap-core-corner.json"))
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if bool(args.output) == bool(args.verify):
        parser.error("choose exactly one of --output and --verify")
    start = time.monotonic()
    original = json.loads(args.input.read_text())
    field = qpa.Field.rational()
    paths = qpa.PathAlgebra(field, qpa.Quiver(
        original["vertices"], [tuple(a) for a in original["arrows"]]))
    relations = [polynomial(paths, field, r) for r in original["relations"]]
    old = paths.quotient(relations)
    assert old.dimension() == "190"
    if args.verify:
        saved = json.loads(args.verify.read_text())
        assert saved["vertices"] == original["vertices"]
        assert saved["arrows"] == original["arrows"]
        record = saved["relations"]
    else:
        record = [primitive_record(r) for r in old.ideal.minimal_generating_set()]
    compact = [polynomial(paths, field, r) for r in record]
    new = paths.quotient(compact)
    assert new.dimension() == "190"
    assert len(record) == 31
    # Mutual containment proves equality of the two defining ideals.
    assert all(old.element(r).is_zero for r in compact)
    assert all(new.element(r).is_zero for r in relations)
    assert new.cartan_matrix() == original["cartan"]
    assert all(len(names) >= 2 for r in record for names, _ in r)
    print("PASS: same ideal; dimension 190; 4 vertices, 13 arrows, 31 relations", flush=True)
    if args.output:
        payload = {
            "date": datetime.now().astimezone().isoformat(), "agent": "OpenAI coding agent",
            "backend": "Python QPA", "qpa_version": version("qpa-rust"),
            "python_version": platform.python_version(), "field": "Q",
            "scope": "The diagonal core R only, not the final ARC algebra Lambda.",
            "final_arc_presentation_complete": False,
            "conventions": "Traversal-order paths; vertices v0=ee+, v1=ee-, v2=m, v3=ff+.",
            "source": {"path": str(args.input), "sha256": sha256(args.input.read_bytes()).hexdigest()},
            "vertices": original["vertices"], "arrows": original["arrows"],
            "relations": record, "dimension": 190, "cartan": original["cartan"],
            "checks": {"original_relation_count": len(relations), "compact_relation_count": 31,
                       "original_relations_vanish_in_compact_quotient": True,
                       "compact_relations_vanish_in_original_quotient": True},
            "elapsed_seconds": time.monotonic() - start,
        }
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(payload, indent=2) + "\n")
        print(args.output)


if __name__ == "__main__":
    main()
