"""Check the first symmetric host for the Tachikawa II attack with Rust QPA.

Run from the repository root:
uv run python experiments/homological-implications/tachikawa_trivial_extension_host.py

This is a GF(2) presentation check, not a search for self-orthogonal modules.
"""

import json
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


def main():
    field = qpa.Field.prime(2)
    names = ["x0", "x1", "x2"]
    path_algebra = qpa.PathAlgebra(
        field, qpa.Quiver(["v"], [("v", "v", name) for name in names])
    )
    x0, x1, x2 = [path_algebra.generator(name) for name in names]
    generators = [x0, x1, x2]
    relations = [
        x0 * x0,
        x0 * x1,
        x1 * x1,
        x2 * x1,
        x2 * x2,
        x1 * x0 - x0 * x2,
        x2 * x0 - x1 * x2,
    ]
    relations += [x * y * z for x in generators for y in generators for z in generators]
    algebra = path_algebra.quotient(relations)
    extension = qpa.QuiverAlgebra.from_quotient_algebra(algebra).trivial_extension()
    assert extension is not None
    quotient = extension.quotient_algebra
    projectives = quotient.indecomposable_projectives()
    assert len(projectives) == 1
    regular = projectives[0]
    result = {
        "date": datetime.now().astimezone().isoformat(),
        "engine": "Rust QPA through Python",
        "engine_version": version("qpa-rust"),
        "field": "GF(2)",
        "module_side": "right; row vectors; path products in traversal order",
        "command": "uv run python experiments/homological-implications/tachikawa_trivial_extension_host.py",
        "scope": "One algebra and its trivial extension; no module census or conjecture certificate",
        "A_dimension": int(algebra.dimension()),
        "B_dimension": int(quotient.dimension()),
        "B_loewy_length": extension.loewy_length,
        "B_symmetric": extension.is_symmetric_algebra(),
        "B_cartan_matrix": extension.cartan_matrix(),
        "regular_radical_series": regular.radical_series(),
        "regular_end_dimension": len(regular.hom_basis_to(regular)),
        "regular_ext1_dimension": regular.ext1(regular).dimension,
        "B_qpa_presentation": extension.qpa_text(),
    }
    assert result["A_dimension"] == 6
    assert result["B_dimension"] == 12
    assert result["B_loewy_length"] == 4
    assert result["B_symmetric"] is True
    assert result["B_cartan_matrix"] == [[12]]
    assert result["regular_end_dimension"] == 12
    assert result["regular_ext1_dimension"] == 0
    output = Path("data/homological-implications/tachikawa-trivial-extension-host.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "B_qpa_presentation"}, indent=2))
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
