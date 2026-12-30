"""Check symmetric Boolean decompositions without invoking a search solver."""

from datetime import datetime, timezone
import json
from pathlib import Path
import platform

from lib.finite_wide_lattice import wide_lattice_from_torsion

BASE = Path("data/brick-conjectures/gentle-rank-four-boolean")
SOURCE = Path("data/brick-conjectures/gentle-rank-four-completion.json")


def check_decomposition(wide, blocks, rank):
    assert sorted(i for block in blocks for i in block) == list(range(len(wide)))
    le = lambda i, j: wide[i]["mask"] & wide[j]["mask"] == wide[i]["mask"]
    # This also proves that comparable nodes with consecutive ranks are covers.
    assert all(wide[i]["rank"] < wide[j]["rank"]
               for i in range(len(wide)) for j in range(len(wide))
               if i != j and le(i, j))
    for block in blocks:
        size = len(block)
        assert size and size & (size - 1) == 0
        dimension = size.bit_length() - 1
        assert dimension <= rank and (rank - dimension) % 2 == 0
        offset = (rank - dimension) // 2
        for mask, node in enumerate(block):
            assert wide[node]["rank"] == offset + mask.bit_count()
            for bit in range(dimension):
                if not mask & (1 << bit):
                    assert le(node, block[mask | (1 << bit)])


def main():
    source = json.loads(SOURCE.read_text())["cases"]
    rows = json.loads(BASE.with_suffix(".certificate.json").read_text())["cases"]
    assert len(source) == len(rows) == 268
    assert [c["index"] for c in source] == list(range(268))
    assert [c["index"] for c in rows] == list(range(268))
    block_counts = {}
    for case, row in zip(source, rows):
        wide = wide_lattice_from_torsion(case["hom"], case["torsion_classes"], case["covers"])
        assert len(wide) == row["wide_count"]
        check_decomposition(wide, row["decomposition"], 4)
        for block in row["decomposition"]:
            dimension = len(block).bit_length() - 1
            block_counts[dimension] = block_counts.get(dimension, 0) + 1
    result = {"date": datetime.now(timezone.utc).isoformat(), "agent": "/root",
              "status": "verified", "cases": 268, "rank": 4, "field": "F5",
              "source": str(SOURCE), "python": platform.python_version(),
              "block_counts_by_dimension": block_counts}
    BASE.with_suffix(".verification.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
