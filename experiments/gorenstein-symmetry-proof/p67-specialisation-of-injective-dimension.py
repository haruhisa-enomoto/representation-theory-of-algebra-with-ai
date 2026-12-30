#!/usr/bin/env python3
"""P-67: how `id` varies in a one-parameter family over finite fields.

Theorem P67-1 reduces GSC to finite fields by two specialisation steps:

- `pd = infinity` at the generic point propagates to EVERY point of the
  parameter space (non-projectivity is a closed condition);
- `pd <= n` at the generic point survives on a dense OPEN subset.

Over a finite field there is no generic point to compute at, so the
testable shadow is this: for a family defined over the prime field, the
set of parameter values with finite `id` is the set of points of a fixed
Zariski open (or its complement), so as the field grows the EXCEPTIONAL
set — the minority behaviour — must stay bounded, while the majority
scales with the field.  A family whose exceptional set grew with `2^m`
would contradict the semicontinuity the theorem rests on.

The script scans a fixed list of parameterised presentations over
`GF(2)`, `GF(4)`, `GF(8)`, `GF(16)` and reports, per family and per
field, the partition of the nonzero parameters by `(id(_AA), id(A_A))`.
"""

from __future__ import annotations

import argparse
import itertools
import json
import platform
import time
from importlib.metadata import version
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
import sys  # noqa: E402

sys.path.insert(0, str(ROOT))
from lib.gorenstein_symmetry_qpa import (  # noqa: E402
    bounded_pd_by_syzygy_termination,
    dual_regular_module,
)


# Each family: (name, vertices, arrows, builder).  The builder receives the
# parent path algebra, a name -> generator map and the parameter `q`, and
# returns the relation list.  `q` runs over the whole field.
FAMILIES = {
    # one vertex, two loops, Loewy length 3
    "quantum-exterior": {
        "vertices": ["v"],
        "arrows": [("v", "v", "x"), ("v", "v", "y")],
        "relations": lambda g, q: [
            g["x"] * g["x"],
            g["y"] * g["y"],
            g["x"] * g["y"] + (g["y"] * g["x"]).scale_left(q),
        ],
        "degree": 3,
    },
    "loops-xx-minus-yx": {
        "vertices": ["v"],
        "arrows": [("v", "v", "x"), ("v", "v", "y")],
        "relations": lambda g, q: [
            g["x"] * g["x"] + (g["y"] * g["x"]).scale_left(q),
            g["y"] * g["y"],
            g["x"] * g["y"],
        ],
        "degree": 3,
    },
    "loops-xy-only": {
        "vertices": ["v"],
        "arrows": [("v", "v", "x"), ("v", "v", "y")],
        "relations": lambda g, q: [
            g["x"] * g["y"] + (g["y"] * g["x"]).scale_left(q),
        ],
        "degree": 3,
    },
    # Ringel--Zhang Lambda(q), six dimensional local
    "ringel-zhang": {
        "vertices": ["v"],
        "arrows": [("v", "v", "x"), ("v", "v", "y"), ("v", "v", "z")],
        "relations": lambda g, q: [
            g["x"] * g["x"],
            g["y"] * g["y"],
            g["z"] * g["z"],
            g["z"] * g["y"],
            g["y"] * g["x"] + (g["x"] * g["y"]).scale_left(q),
            g["x"] * g["z"] - g["z"] * g["x"],
            g["y"] * g["z"] - g["z"] * g["x"],
        ],
        "degree": None,
    },
    # two vertices with a loop: ab and xx are parallel paths 1 -> 1
    "cycle-with-loop": {
        "vertices": ["1", "2"],
        "arrows": [("1", "2", "a"), ("2", "1", "b"), ("1", "1", "x")],
        "relations": lambda g, q: [
            g["a"] * g["b"] + (g["x"] * g["x"]).scale_left(q),
        ],
        "degree": 3,
    },
    "cycle-with-loop-plus-ba": {
        "vertices": ["1", "2"],
        "arrows": [("1", "2", "a"), ("2", "1", "b"), ("1", "1", "x")],
        "relations": lambda g, q: [
            g["a"] * g["b"] + (g["x"] * g["x"]).scale_left(q),
            g["b"] * g["a"],
        ],
        "degree": 3,
    },
}


def paths_of_degree(arrows, degree):
    words = [((source, target, name),) for source, target, name in arrows]
    for _ in range(degree - 1):
        extended = []
        for word in words:
            for arrow in arrows:
                if word[-1][1] == arrow[0]:
                    extended.append(word + (arrow,))
        words = extended
    return [tuple(step[2] for step in word) for word in words]


def field_elements(field, degree):
    """All elements of `GF(2^degree)`, zero first, in polynomial-basis order.

    Zero is kept in the scan on purpose: the degenerate member of a
    family is where an open condition is allowed to fail, so it is the
    predicted location of the exceptional class.
    """

    if degree == 1:
        return [field.element(0), field.element(1)]
    values = []
    for coefficients in itertools.product(range(2), repeat=degree):
        values.append(field.element_from_coefficients(list(coefficients)))
    return values


def build(field, spec, scalar):
    quiver = qpa.Quiver(spec["vertices"], spec["arrows"])
    parent = qpa.PathAlgebra(field, quiver)
    generators = {name: parent.generator(name) for _s, _t, name in spec["arrows"]}
    relations = list(spec["relations"](generators, scalar))
    if spec["degree"] is not None:
        for path in paths_of_degree(spec["arrows"], spec["degree"]):
            element = generators[path[0]]
            for name in path[1:]:
                element = element * generators[name]
            relations.append(element)
    return parent.quotient(relations)


def injective_dimensions(algebra, bound, dimension_cap):
    left = bounded_pd_by_syzygy_termination(
        dual_regular_module(algebra), bound, dimension_cap=dimension_cap
    )
    right = bounded_pd_by_syzygy_termination(
        dual_regular_module(algebra.opposite()), bound, dimension_cap=dimension_cap
    )
    return left, right


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--degrees", default="1,2,3,4")
    parser.add_argument("--families", default=",".join(FAMILIES))
    parser.add_argument("--bound", type=int, default=8)
    parser.add_argument("--dimension-cap", type=int, default=400)
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()

    degrees = [int(value) for value in arguments.degrees.split(",") if value]
    families = [name for name in arguments.families.split(",") if name]

    started = time.time()
    records = []
    for name in families:
        spec = FAMILIES[name]
        for degree in degrees:
            field = qpa.Field.prime(2) if degree == 1 else qpa.Field.extension(2, degree)
            profile = {}
            for scalar in field_elements(field, degree):
                algebra = build(field, spec, scalar)
                left, right = injective_dimensions(
                    algebra, arguments.bound, arguments.dimension_cap
                )
                key = f"{left.value}/{right.value}"
                profile.setdefault(key, []).append(str(scalar))
            majority = max(profile, key=lambda k: len(profile[k]))
            exceptional = sum(
                len(values) for key, values in profile.items() if key != majority
            )
            records.append(
                {
                    "family": name,
                    "field": f"GF(2^{degree})",
                    "parameters": sum(len(values) for values in profile.values()),
                    "profile": {key: values for key, values in sorted(profile.items())},
                    "majority": majority,
                    "exceptional_count": exceptional,
                    "dimension": int(
                        build(field, spec, field_elements(field, degree)[0]).dimension()
                    ),
                }
            )
            print(
                f"{name} GF(2^{degree}): "
                f"{records[-1]['parameters']} parameters, majority {majority}, "
                f"exceptional {exceptional} "
                f"({time.time() - started:.1f}s)",
                flush=True,
            )

    elapsed = time.time() - started
    payload = {
        "schema_version": 1,
        "engine": {
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "python": platform.python_version(),
        },
        "scope": {
            "families": families,
            "fields": [f"GF(2^{degree})" for degree in degrees],
            "parameters": "every scalar of each field, zero included",
            "measurement": "id(_AA)/id(A_A) through the thread's standard test",
            "bound": arguments.bound,
            "dimension_cap": arguments.dimension_cap,
        },
        "records": records,
        "elapsed_seconds": round(elapsed, 2),
    }
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"elapsed {elapsed:.1f}s -> {arguments.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
