"""Exact 311-input GF(2) diagnostic; resume completed inputs after any failure."""

import argparse
import itertools
import json
import platform
import subprocess
import sys
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
OUTPUT = ROOT / "data/gorenstein-symmetry-proof/monomial-canonical-endomorphism-test.json"
EDGES = list(itertools.combinations(range(1, 6), 2))
PATHS = [((i, j), (j, k)) for i, j in EDGES for j2, k in EDGES if j == j2]


def masks():
    for mask in range(1, 1 << len(PATHS)):
        relations = [path for i, path in enumerate(PATHS) if mask >> i & 1]
        if not any(a[1] == b[0] for a in relations for b in relations):
            yield mask


def inspect(mask):
    import qpa
    from lib.natural_endomorphism_qpa import natural_endomorphism_blocks, self_ext_diagnostic

    if mask not in set(masks()):
        raise ValueError("Input is outside the specified nonoverlapping relation class")
    names = {edge: f"a{edge[0]}{edge[1]}" for edge in EDGES}
    p = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver.indexed(5, [(i, j, names[i, j]) for i, j in EDGES]))
    relations = [[names[x], names[y]] for i, (x, y) in enumerate(PATHS) if mask >> i & 1]
    a = p.quotient([p.generator(x) * p.generator(y) for x, y in relations])
    injectives = a.indecomposable_injectives()
    t = qpa.MatrixModule.direct_sum(injectives)
    assert t.projective_dimension(2) == 2
    summands = []
    for inj in injectives:
        top = inj.first_syzygy().transpose()
        if top.dimension:
            summands.extend(top.decompose())
    # This preserves add(V). The block helper performs the final basic reduction.
    v = qpa.MatrixModule.direct_sum(qpa.MatrixModule.make_basic(summands))
    end = v.endomorphism_algebra()
    row = {
        "mask": mask, "relations": relations, "A_dimension": int(a.dimension()),
        "V_dimension_vector": v.dimension_vector, "E_dimension": end.dimension,
        "E_radical_dimension": len(end.radical_basis_matrices),
    }
    if not end.radical_basis_matrices:
        row.update(semisimple=True, natural_pd=0)
    else:
        row["blocks"] = [self_ext_diagnostic(block) for block in natural_endomorphism_blocks(v)]
        row["counterexample_to_2_tilting"] = any(
            block["pd"] is None or any(ext["dimension"] for ext in block["self_ext"])
            for block in row["blocks"]
        )
    return row


def run(fresh):
    expected = set(masks())
    assert len(expected) == 311
    if OUTPUT.exists() and not fresh:
        record = json.loads(OUTPUT.read_text())
        assert record["scope"] == "five vertices; all increasing arrows; nonempty nonoverlapping quadratic monomial relations"
    else:
        record = {
            "date": datetime.now().astimezone().isoformat(), "agent": "/root",
            "engine": "QPA Rust Python bindings", "version": version("qpa-rust"),
            "python": platform.python_version(), "field": "GF(2)",
            "scope": "five vertices; all increasing arrows; nonempty nonoverlapping quadratic monomial relations",
            "conventions": "Right QPA modules and traversal-order paths. Natural End modules are evaluated on the right and reduced blockwise by Morita equivalence.",
            "rows": [], "failures": [],
        }
    completed = {row["mask"]: row for row in record["rows"]}
    if not completed.keys() <= expected:
        raise ValueError("Checkpoint contains inputs outside this diagnostic")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    def save():
        record["rows"] = [completed[mask] for mask in sorted(completed)]
        OUTPUT.write_text(json.dumps(record, indent=2) + "\n")

    for mask in sorted(expected - completed.keys()):
        try:
            result = subprocess.run([sys.executable, __file__, "--case", str(mask)], capture_output=True, text=True, timeout=60)
            if result.returncode:
                raise RuntimeError(result.stderr)
            completed[mask] = json.loads(result.stdout)
        except (subprocess.TimeoutExpired, RuntimeError, json.JSONDecodeError) as error:
            record["failures"].append({"mask": mask, "error": str(error)})
            save()
            raise RuntimeError(f"Input {mask} failed; evidence saved. Repeat this command to retry.") from error
        save()
        if completed[mask].get("counterexample_to_2_tilting"):
            raise RuntimeError(f"Input {mask} refutes the proposed 2-tilting property; inspect the saved evidence")
    assert completed.keys() == expected
    assert not any(row.get("counterexample_to_2_tilting") for row in completed.values())
    print(json.dumps({"completed": len(completed), "nonsemisimple": sum(row["E_radical_dimension"] > 0 for row in completed.values())}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", type=int)
    parser.add_argument("--fresh", action="store_true", help="Recompute all inputs, replacing this diagnostic's checkpoint")
    args = parser.parse_args()
    if args.case is None:
        run(args.fresh)
    else:
        print(json.dumps(inspect(args.case)))
