"""Finite QPA check of the explicit all-degree hand certificate.

Run from the repository root with --output PATH or --verify PATH.
The finite Ext window is a check; periodic syzygies and the written
projective resolutions establish all-degree statements.
"""

import argparse
import json
from datetime import datetime
from pathlib import Path
from importlib.metadata import version

import qpa


ARROWS = [("v0", "v1", "a"), ("v1", "v0", "c"),
          ("v1", "v1", "x"), ("v1", "v1", "y")]
RELATIONS = ["ax", "xx", "yx", "yy", "yc", "ca"]


def algebra_for(field, opposite=False):
    arrows = [(t, s, a) for s, t, a in ARROWS] if opposite else ARROWS
    quiver = qpa.Quiver(["v0", "v1"], arrows)
    path_algebra = qpa.PathAlgebra(field, quiver)
    words = [word[::-1] for word in RELATIONS] if opposite else RELATIONS
    relations = [path_algebra.generator(w[0]) * path_algebra.generator(w[1])
                 for w in words]
    return path_algebra.quotient(relations)


def ext_window(source, target, count):
    current = source
    values = []
    for _ in range(count):
        values.append(current.ext1(target).dimension)
        current = current.first_syzygy()
    return values


def verify(field, label):
    record = {"field": label, "sides": {}}
    for opposite in (False, True):
        algebra = algebra_for(field, opposite)
        assert algebra.dimension() == "10"
        simple = algebra.simple_modules()[0]
        omega = simple.first_syzygy()
        omega2 = omega.first_syzygy()
        assert omega.dimension_vector == [1, 2]
        assert omega.isomorphic_to(omega2)
        loop = "x" if opposite else "y"
        arrow = "a" if opposite else "c"
        model = algebra.module_from_integer_matrices(
            [1, 2],
            [("a", [[1], [0]]) if opposite else ("a", [[0, 0]]),
             ("c", [[0, 0]]) if opposite else ("c", [[1], [0]]),
             ("x", [[0, 1], [0, 0]]) if opposite else ("x", [[0, 0], [0, 0]]),
             ("y", [[0, 0], [0, 0]]) if opposite else ("y", [[0, 1], [0, 0]])],
        )
        assert model.isomorphic_to(omega)
        values = ext_window(simple, simple, 6)
        assert values == [0] * 6
        resolution = simple.projective_resolution()
        terms = [resolution.object(i).dimension_vector for i in range(7)]
        assert terms == [[2, 2]] + [[2, 4]] * 6
        record["sides"]["left_via_opposite" if opposite else "right"] = {
            "algebra_dimension": 10,
            "syzygy_dimension_vector": omega.dimension_vector,
            "period_one_certified": True,
            "projective_terms_degrees_0_through_6": terms,
            "self_ext_dimensions_degrees_1_through_6": values,
            "periodic_model_nonzero_loop": loop,
            "periodic_model_nonzero_cross_arrow": arrow,
        }
        if not opposite:
            n = algebra.module_from_integer_matrices(
                [2, 2],
                [("a", [[0, 0], [0, 1]]),
                 ("c", [[1, 0], [0, 0]]),
                 ("x", [[0, 1], [0, 0]]),
                 ("y", [[0, 1], [0, 0]])],
            )
            sn = ext_window(simple, n, 4)
            ns = ext_window(n, simple, 4)
            assert sn == ns == [0] * 4
            nn = n.ext1(n).dimension
            assert nn > 0
            record["normal_form_B_equal_one"] = {
                "dimension_vector": n.dimension_vector,
                "ext_S_N_degrees_1_through_4": sn,
                "ext_N_S_degrees_1_through_4": ns,
                "first_self_ext_dimension": nn,
            }
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path, help="Write the checked certificate")
    mode.add_argument("--verify", type=Path, help="Verify an existing certificate")
    args = parser.parse_args()
    result = {
        "schema_version": 1,
        "run_date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "QPA Rust port through Python bindings",
        "version": version("qpa-rust"),
        "path_convention": "traversal order; right modules, left via opposite",
        "presentation": {
            "vertices": ["v0", "v1"],
            "arrows": [list(a) for a in ARROWS],
            "relations": RELATIONS,
            "simple_vertex": "v0",
        },
        "records": [verify(qpa.Field.prime(2), "GF(2)"),
                    verify(qpa.Field.rational(), "Q")],
    }
    if args.verify:
        expected = json.loads(args.verify.read_text())
        for key in ("schema_version", "path_convention", "presentation", "records"):
            if expected[key] != result[key]:
                raise AssertionError(f"Certificate mismatch in {key}")
        print(json.dumps({"verified": str(args.verify), "fields": ["GF(2)", "Q"],
                          "module_sides": ["right", "left via opposite"],
                          "engine_version": result["version"]}))
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps({"written": str(args.output), "checks_passed": True}))


if __name__ == "__main__":
    main()
