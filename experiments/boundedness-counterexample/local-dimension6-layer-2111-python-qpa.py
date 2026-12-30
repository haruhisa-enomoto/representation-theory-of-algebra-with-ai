"""Search split-local dimension-six two-loop algebras with layers (1,2,1,1,1)."""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import mutually_orthogonal, self_orthogonal_closure  # noqa: E402


ARROWS = (("v", "v", "x"), ("v", "v", "y"))
RELATION_WORDS = ("xy", "yx", "yy")


def paths(parent: qpa.PathAlgebra, length: int):
    current = [(label, parent.generator(label)) for _, _, label in ARROWS]
    for _ in range(1, length):
        current = [
            (word + label, element * parent.generator(label))
            for word, element in current
            for _, _, label in ARROWS
        ]
    return dict(current)


def build(mask: int):
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2), qpa.Quiver(["v"], list(ARROWS))
    )
    quadratic = paths(parent, 2)
    cubic_tail = paths(parent, 3)["xxx"]
    quartic_tail = paths(parent, 4)["xxxx"]
    relations = []
    for index, word in enumerate(RELATION_WORDS):
        relation = quadratic[word]
        if mask & (1 << (2 * index)):
            relation = relation + cubic_tail
        if mask & (1 << (2 * index + 1)):
            relation = relation + quartic_tail
        relations.append(relation)
    relations.extend(paths(parent, 5).values())
    quotient = parent.quotient(relations)
    return quotient, qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def residue_degree(module: qpa.MatrixModule) -> int:
    endomorphisms = module.endomorphism_algebra()
    return endomorphisms.dimension - len(endomorphisms.radical_basis_matrices)


def run(mask: int, bound: int):
    quotient, algebra = build(mask)
    modules = algebra.all_indec_modules_of_length_at_most(bound)
    closures = {}
    unresolved = 0
    for index, module in enumerate(modules):
        closure = self_orthogonal_closure(module, 256, 1024)
        if closure.status == "certified":
            closures[index] = closure
        elif closure.status == "unresolved":
            unresolved += 1
    pairs = []
    for left, right in itertools.combinations(closures, 2):
        if mutually_orthogonal(
            modules[left], closures[left], modules[right], closures[right]
        ):
            pairs.append((left, right))
    return {
        "mask": f"{mask:02x}",
        "algebra_dimension": int(quotient.dimension()),
        "relations": [
            {
                "leading_word": word,
                "cubic_tail": bool(mask & (1 << (2 * index))),
                "quartic_tail": bool(mask & (1 << (2 * index + 1))),
            }
            for index, word in enumerate(RELATION_WORDS)
        ],
        "module_bound": bound,
        "indecomposables": len(modules),
        "self_orthogonal": [
            {
                "index": index,
                "dimension": modules[index].dimension,
                "residue_degree": residue_degree(modules[index]),
            }
            for index in closures
        ],
        "compatible_pairs": [
            {
                "indices": pair,
                "dimensions": [modules[index].dimension for index in pair],
            }
            for pair in pairs
        ],
        "unresolved": unresolved,
        "witness": bool(pairs),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=5)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    valid_masks = []
    for mask in range(64):
        quotient, _ = build(mask)
        if quotient.dimension() == "6":
            valid_masks.append(mask)
    print(f"normalized_masks=64 dimension_six={len(valid_masks)}", flush=True)
    rows = []
    for position, mask in enumerate(valid_masks):
        row = run(mask, args.bound)
        rows.append(row)
        print(
            f"case={position + 1}/{len(valid_masks)} mask={mask:02x}"
            f" indec={row['indecomposables']}"
            f" so={len(row['self_orthogonal'])}"
            f" pairs={len(row['compatible_pairs'])}"
            f" unresolved={row['unresolved']}",
            flush=True,
        )
        if row["witness"]:
            print("WITNESS", json.dumps(row, sort_keys=True), flush=True)
            break
    totals = {
        "normalized_masks": 64,
        "dimension_six_presentations": len(valid_masks),
        "searched": len(rows),
        "indecomposables": sum(int(row["indecomposables"]) for row in rows),
        "self_orthogonal": sum(len(row["self_orthogonal"]) for row in rows),
        "compatible_pairs": sum(len(row["compatible_pairs"]) for row in rows),
        "unresolved": sum(int(row["unresolved"]) for row in rows),
        "witnesses": sum(bool(row["witness"]) for row in rows),
    }
    print(json.dumps(totals, sort_keys=True))
    if args.output:
        args.output.write_text(
            json.dumps(
                {"field": "GF(2)", "module_side": "right", "rows": rows, "totals": totals},
                indent=2,
                sort_keys=True,
            )
            + "\n"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
