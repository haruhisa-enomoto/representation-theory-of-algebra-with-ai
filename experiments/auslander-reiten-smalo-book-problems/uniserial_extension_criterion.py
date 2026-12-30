"""Check the ARS P3 restriction criterion using QPA module operations.

The finite scope enumerates every map from the projective-cover kernel to U
for the explicitly listed uniserial pairs over F_2. Actual pushout modules
are checked by their radical layers. The theorem itself is not computational.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
from itertools import product
import json
from pathlib import Path

import qpa


def restriction_data(submodule, quotient):
    """Right-module form of Hom(K,U) -> Hom(P J^c,U/U J)."""
    cover = quotient.projective_cover()
    inclusion = cover.kernel_inclusion()
    radical_inclusion = cover.source.identity()
    for _ in range(quotient.loewy_length):
        radical_inclusion = radical_inclusion.source.radical_inclusion().compose(
            radical_inclusion
        )
    into_kernel = inclusion.lift_inclusion(radical_inclusion)
    assert into_kernel is not None
    basis = inclusion.source.hom_basis_to(submodule)
    assert basis is not None
    top = submodule.top_projection()
    restrictions = [into_kernel.compose(f).compose(top) for f in basis]
    return inclusion, basis, into_kernel, top, restrictions


def truncated_uniserials(n):
    field = qpa.Field.prime(2)
    algebra = qpa.QuotientAlgebra.truncated(
        field, qpa.Quiver(["v"], [("v", "v", "x")]), n
    )
    modules = []
    for length in range(1, n + 1):
        matrix = [[int(j == i + 1) for j in range(length)] for i in range(length)]
        modules.append(
            (f"U{length}", algebra.module_from_integer_matrices([length], [("x", matrix)]))
        )
    return algebra, modules


def acyclic_uniserials(fork):
    arrows = [("1", "2", "a"), ("1" if fork else "2", "3", "b")]
    algebra = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(["1", "2", "3"], arrows))
    modules = [(f"S{i + 1}", s) for i, s in enumerate(algebra.simple_modules())]
    modules.append(("M12", algebra.module_from_integer_matrices([1, 1, 0], [("a", [[1]])])))
    modules.append(
        (
            "M13" if fork else "M23",
            algebra.module_from_integer_matrices([1, 0, 1] if fork else [0, 1, 1], [("b", [[1]])]),
        )
    )
    if not fork:
        modules.append(("M123", algebra.indecomposable_projectives()[0]))
    return algebra, modules


def check_pair(algebra_label, name_u, submodule, name_v, quotient):
    assert submodule.dimension == submodule.loewy_length
    assert quotient.dimension == quotient.loewy_length
    inc, basis, into_kernel, top, restrictions = restriction_data(submodule, quotient)
    predicted_exists = any(not f.is_zero for f in restrictions)
    records = []
    for coefficients in product((0, 1), repeat=len(basis)):
        f = inc.source.zero_map_to(submodule)
        for coefficient, basis_map in zip(coefficients, basis):
            if coefficient:
                f = f + basis_map
        detected = not into_kernel.compose(f).compose(top).is_zero
        pushout = inc.push_out_with(f)
        assert pushout is not None
        submodule_embedding, projective_map = pushout
        middle = submodule_embedding.range
        assert submodule_embedding.is_injective
        assert middle.dimension == submodule.dimension + quotient.dimension
        assert submodule_embedding.cokernel().isomorphic_to(quotient)
        layers = middle.radical_series()
        uniserial = all(sum(layer) == 1 for layer in layers)
        assert detected == uniserial, (algebra_label, name_u, name_v, coefficients)
        if detected:
            assert projective_map.is_surjective
            # The explicit construction P/ker(f) gives the same middle term.
            kernel_in_projective = f.kernel_inclusion().compose(inc)
            assert kernel_in_projective.cokernel().isomorphic_to(middle)
        records.append({"coefficients": list(coefficients), "detected": detected, "radical_layers": layers})
    assert predicted_exists == any(row["detected"] for row in records)
    return {
        "algebra": algebra_label,
        "U": name_u,
        "V": name_v,
        "hom_dimension": len(basis),
        "uniserial_extension_exists": predicted_exists,
        "maps": records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows = []
    families = [
        ("F2[x]/x3", truncated_uniserials(3)),
        ("F2[x]/x4", truncated_uniserials(4)),
        ("line_A3", acyclic_uniserials(False)),
        ("fork_A3", acyclic_uniserials(True)),
    ]
    for label, (_, modules) in families:
        for (name_u, u), (name_v, v) in product(modules, repeat=2):
            rows.append(check_pair(label, name_u, u, name_v, v))
    data = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "QPA Rust port through Python bindings",
        "qpa_version": version("qpa-rust"),
        "field": "F_2",
        "module_side": "right; equivalently left over the opposite algebra",
        "paths": "left-to-right traversal; row-vector actions",
        "pairs": len(rows),
        "maps": sum(len(row["maps"]) for row in rows),
        "positive_pairs": sum(row["uniserial_extension_exists"] for row in rows),
        "positive_maps": sum(m["detected"] for row in rows for m in row["maps"]),
        "rows": rows,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({key: value for key, value in data.items() if key != "rows"}, indent=2))


if __name__ == "__main__":
    main()
