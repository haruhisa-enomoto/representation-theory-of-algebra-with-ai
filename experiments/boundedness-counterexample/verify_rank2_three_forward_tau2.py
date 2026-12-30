"""Verify the Ext^1 profile of the tau^2(S0) rank-two candidate.

The target modules have injective dimension at most one.  For an injective
coresolution 0 -> N -> I(N) -> C(N) -> 0, exactness gives

    dim Ext^1(M,N) = dim Hom(M,C(N))
                     - dim Hom(M,I(N)) + dim Hom(M,N).

This avoids constructing the very large projective resolution of tau^2(S0).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import tomllib

import qpa


ARROWS = (
    ("v1", "v2", "a"),
    ("v1", "v2", "b"),
    ("v1", "v2", "c"),
    ("v2", "v1", "d"),
)
SURVIVING = {
    2: {"bd", "cd", "da"},
    3: {"bda", "cda"},
}


def paths(parent, length):
    current = [(name, target, parent.generator(name)) for _, target, name in ARROWS]
    for _ in range(1, length):
        current = [
            (word + name, target, element * parent.generator(name))
            for word, middle, element in current
            for source, target, name in ARROWS
            if middle == source
        ]
    return dict((word, element) for word, _, element in current)


def build():
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2), qpa.Quiver(["v1", "v2"], list(ARROWS))
    )
    tables = {length: paths(parent, length) for length in (2, 3, 4)}
    relations = [
        element
        for length in (2, 3)
        for word, element in tables[length].items()
        if word not in SURVIVING[length]
    ] + list(tables[4].values())
    quotient = parent.quotient(relations)
    assert quotient.dimension() == "11"
    return quotient


def hom_dimension(source, target):
    basis = source.hom_basis_to(target)
    assert basis is not None
    return len(basis)


def injective_data(target):
    envelope = target.injective_envelope()
    cokernel = envelope.cokernel()
    assert target.injective_dimension(4) <= 1
    assert envelope.is_injective
    assert envelope.range.is_injective
    assert cokernel.is_injective
    return envelope.range, cokernel


def ext1_dimension(source, target, injective, cokernel):
    value = (
        hom_dimension(source, cokernel)
        - hom_dimension(source, injective)
        + hom_dimension(source, target)
    )
    assert value >= 0
    return value


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    quotient = build()
    simples = quotient.simple_modules()
    injectives = quotient.indecomposable_injectives()

    x = simples[0].d_tr()
    z = x.d_tr()
    i1 = injectives[1]
    modules = {"X=tau(S0)": x, "I1": i1, "Z=tau^2(S0)": z}
    coresolutions = {
        label: injective_data(module)
        for label, module in (("X=tau(S0)", x), ("Z=tau^2(S0)", z))
    }

    profiles = {}
    for target_label, target in (("X=tau(S0)", x), ("Z=tau^2(S0)", z)):
        injective, cokernel = coresolutions[target_label]
        for source_label, source in modules.items():
            profiles[f"{source_label}->{target_label}"] = ext1_dimension(
                source, target, injective, cokernel
            )
    for source_label in modules:
        profiles[f"{source_label}->I1"] = 0

    qpa_root = Path(qpa.__file__).resolve().parents[2]
    with (qpa_root / "pyproject.toml").open("rb") as handle:
        qpa_version = tomllib.load(handle)["project"]["version"]

    result = {
        "backend": "qpa Python binding",
        "qpa_version": qpa_version,
        "field": "GF(2)",
        "module_side": "right",
        "path_product_convention": "left-to-right",
        "rank": 2,
        "algebra_dimension": int(quotient.dimension()),
        "surviving_paths": {str(k): sorted(v) for k, v in SURVIVING.items()},
        "modules": {
            label: {
                "dimension_vector": module.dimension_vector,
                "projective_dimension": module.projective_dimension(8),
                "injective_dimension": module.injective_dimension(4),
            }
            for label, module in modules.items()
        },
        "ext1_dimensions": profiles,
        "all_ext1_vanish": not any(profiles.values()),
    }
    encoded = json.dumps(result, indent=2, sort_keys=True) + "\n"
    print(encoded, end="")
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded)


if __name__ == "__main__":
    main()
