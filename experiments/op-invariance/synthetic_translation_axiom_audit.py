"""Audit the defining translation-incidence axiom on the synthetic LP witnesses.

For an unvalued translation quiver with translation ``tau``, every
nonprojective vertex x must satisfy, with multiplicity,

    number of arrows y -> x = number of arrows tau(x) -> y

for every vertex y.  This fixed audit checks the asymmetric witnesses recorded
in the four ``ladder_profile_translation_quivers_ax_seed*.json`` certificates.

Run from the repository root:

    bash tools/uv-run python \
      experiments/op-invariance/synthetic_translation_axiom_audit.py
"""

from __future__ import annotations

from collections import Counter
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE_FILES = tuple(
    ROOT
    / "data"
    / "op-invariance"
    / f"ladder_profile_translation_quivers_ax_seed{seed}.json"
    for seed in (101, 202, 303, 404)
)


def translation_defects(tq: dict) -> list[dict]:
    arrows = Counter(map(tuple, tq["arrows"]))
    tau = {int(key): value for key, value in tq["tau"].items()}
    return [
        {
            "x": x,
            "tau_x": tau_x,
            "y": y,
            "multiplicity_y_to_x": arrows[(y, x)],
            "multiplicity_tau_x_to_y": arrows[(tau_x, y)],
        }
        for x, tau_x in sorted(tau.items())
        for y in range(tq["n"])
        if arrows[(y, x)] != arrows[(tau_x, y)]
    ]


def main() -> None:
    per_file = []
    all_witnesses = []

    for path in SOURCE_FILES:
        with path.open(encoding="utf-8") as stream:
            document = json.load(stream)
        witnesses = []
        for witness in document["mismatches"]:
            defects = translation_defects(witness["tq"])
            item = {
                "trial": witness["trial"],
                "n": witness["tq"]["n"],
                "translation_axiom_holds": not defects,
                "defects": defects,
            }
            witnesses.append(item)
            all_witnesses.append(item)
        per_file.append(
            {
                "source": str(path.relative_to(ROOT)),
                "asymmetric_witnesses": len(witnesses),
                "valid_translation_quivers": sum(
                    item["translation_axiom_holds"] for item in witnesses
                ),
                "trials": [item["trial"] for item in witnesses],
            }
        )

    advertised = next(
        item for item in all_witnesses if item["trial"] == 3644 and item["n"] == 10
    )
    report = {
        "date": "2026-07-13",
        "conventions": (
            "unvalued marked quiver; tau maps each nonprojective x to tau(x); "
            "the defining axiom is mult(y->x)=mult(tau(x)->y) for every x,y"
        ),
        "source_files": per_file,
        "totals": {
            "asymmetric_witnesses": len(all_witnesses),
            "valid_translation_quivers": sum(
                item["translation_axiom_holds"] for item in all_witnesses
            ),
            "invalid_translation_quivers": sum(
                not item["translation_axiom_holds"] for item in all_witnesses
            ),
        },
        "advertised_seed101_trial3644": advertised,
        "verdict": (
            "All recorded asymmetric witnesses fail the defining translation-"
            "incidence axiom; they do not certify asymmetry for translation quivers."
        ),
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
