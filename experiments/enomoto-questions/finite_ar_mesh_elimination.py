"""Check integer mesh elimination against the preserved ENO-011 certificates.

This reads certified AR matrices and support decisions; it does not execute
algebra/module operations or rerun QPA. Run from the repository root.
"""

import hashlib
import json
import platform
import sys
from datetime import datetime
from pathlib import Path
from time import perf_counter

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.finite_ar_reconstruction import FiniteARGraph


def main():
    source = ROOT / "data/enomoto-questions/eno011-extension-check.json"
    raw = source.read_bytes()
    prior = json.loads(raw)
    assert prior["complete"]
    result = {"date": datetime.now().astimezone().isoformat(), "agent": "/root",
              "python": platform.python_version(),
              "source": str(source.relative_to(ROOT)),
              "source_sha256": hashlib.sha256(raw).hexdigest(), "cases": []}
    for case in prior["cases"]:
        started = perf_counter()
        n = case["indecomposables"]
        right = tuple(tuple(row) for row in case["theta_right"])
        tau = tuple(tuple(row) for row in case["tau_right"])
        graph = FiniteARGraph(right, tuple(zip(*right)), tau, tuple(zip(*tau)))
        decisions = {c["support_mask"]: c["closed"] for c in case["certificates"]}
        assert set(decisions) == set(range(1 << n))
        closed_masks = [m for m, closed in decisions.items() if closed]
        records = []
        for mask in range(1 << n):
            support = frozenset(i for i in range(n) if mask >> i & 1)
            certificate = graph.extension_closure_elimination_test(support)
            assert certificate.closed == decisions[mask], (case["name"], mask)
            if not certificate.closed:
                a = certificate.mesh_coefficients
                assert all(v >= 0 for v in a)
                assert all(a[j] == 0 for j in range(n) if not any(row[j] for row in tau))
                z = [sum((int(i == j) - right[i][j] + tau[i][j]) * a[j]
                         for j in range(n)) for i in range(n)]
                assert all(z[i] <= 0 for i in range(n) if i not in support)
                assert certificate.forced == frozenset(i for i in range(n)
                                                      if i not in support and z[i] < 0)
            expected = (1 << n) - 1
            for closed in closed_masks:
                if mask & closed == mask:
                    expected &= closed
            closure = graph.extension_closure_support(support)
            actual = sum(1 << i for i in closure)
            assert actual == expected, (case["name"], mask, actual, expected)
            records.append({"support_mask": mask, "closed": certificate.closed,
                            "closure_mask": actual, "forced": sorted(certificate.forced),
                            "mesh_coefficients": certificate.mesh_coefficients,
                            "eliminated": certificate.eliminated})
        record = {"name": case["name"], "source_field": case["field"],
                  "indecomposables": n, "theta_right": right, "tau_right": tau,
                  "checked": len(records), "closed": len(closed_masks),
                  "elapsed_seconds": perf_counter() - started, "certificates": records}
        result["cases"].append(record)
        print(json.dumps({k: v for k, v in record.items()
                          if k not in {"certificates", "theta_right", "tau_right"}}), flush=True)
    output = ROOT / "data/enomoto-questions/finite-ar-mesh-elimination.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(str(output))


if __name__ == "__main__":
    main()
