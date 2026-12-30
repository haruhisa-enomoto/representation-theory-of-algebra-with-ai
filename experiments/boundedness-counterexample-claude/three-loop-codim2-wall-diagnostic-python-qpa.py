#!/usr/bin/env python3
"""Wall diagnostic for the 3-loop codim-2 rigid population.

The cap-4 sweep found 208 Ext¹-rigid non-proj-inj modules across the
322 canonical codim-2 hosts, every one failing closure certification.
The certifier has two distinct failure modes that the sweep did not
record:

  rejected   — a syzygy type T has Ext¹(T, M) ≠ 0: a PROVEN higher
               self-Ext obstruction (Ext^{i>1}(M, M) ≠ 0),
  unresolved — the type bound or dimension bound was exceeded before
               the closure stabilized: no obstruction proved, the
               wall could be a budget artifact.

This pass re-runs exactly the rigid-carrying classes (read from the
banked sweep JSONs) and records, per rigid module: closure status,
number of syzygy types found, obstruction dimension if any, and for
rejected modules the syzygy position at which the obstruction
appeared.  An 'unresolved' population would justify a high-budget
recheck; a pure 'rejected' population is measured evidence for a
split-local obstruction theorem.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    append_isomorphism_type,
    indecomposable_summands,
)

_here = Path(__file__)
_spec = importlib.util.spec_from_file_location(
    "three_loop_hunt",
    _here.with_name("three-loop-subspace-local-hunt-python-qpa.py"))
_hunt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_hunt)


def diagnose_closure(module, type_bound, dimension_bound):
    """self_orthogonal_closure with full failure telemetry."""
    first = module.first_syzygy()
    if dimension_bound is not None and first.dimension > dimension_bound:
        return {"status": "unresolved", "reason": "dimension_bound",
                "types": 0, "obstruction_dim": int(first.dimension)}
    types = []
    for summand in indecomposable_summands(first):
        if not append_isomorphism_type(types, summand, type_bound):
            return {"status": "unresolved", "reason": "type_bound",
                    "types": len(types)}
    position = 0
    while position < len(types):
        current = types[position]
        e = current.ext1(module).dimension
        if e:
            return {"status": "rejected", "position": position,
                    "types": len(types),
                    "witness_dim": int(current.dimension),
                    "ext1_dim": int(e)}
        nxt = current.first_syzygy()
        if dimension_bound is not None and nxt.dimension > dimension_bound:
            return {"status": "unresolved", "reason": "dimension_bound",
                    "types": len(types),
                    "obstruction_dim": int(nxt.dimension)}
        for summand in indecomposable_summands(nxt):
            if not append_isomorphism_type(types, summand, type_bound):
                return {"status": "unresolved", "reason": "type_bound",
                        "types": len(types)}
        position += 1
    return {"status": "certified", "types": len(types)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sweep-json", type=Path, nargs="+",
                        required=True)
    parser.add_argument("--classes-cache", type=Path, required=True)
    parser.add_argument("--module-dim", type=int, default=4)
    parser.add_argument("--type-bound", type=int, default=80)
    parser.add_argument("--closure-cap", type=int, default=400)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    started = time.perf_counter()

    def stamp():
        return f"[{round(time.perf_counter() - started, 1)}s]"

    rigid_spans = set()
    for p in args.sweep_json:
        d = json.loads(p.read_text())
        for r in d["results"]:
            if r.get("status") == "scanned" and r["rigid_nonprojinj"]:
                rigid_spans.add(r["span"])
    classes = [(tuple(c), s) for c, s in
               json.loads(args.classes_cache.read_text())]
    todo = []
    for idx, (span, size) in enumerate(classes):
        label = "-".join(f"{v:03x}" for v in sorted(span))
        if label in rigid_spans:
            todo.append((idx, span, label))
    print(f"{len(todo)} rigid-carrying classes of {len(classes)} "
          f"{stamp()}", flush=True)

    import qpa  # noqa: F401

    summary = {"rejected": 0, "unresolved": 0, "certified": 0}
    per_class = []
    for idx, span, label in todo:
        forms = []
        rows_seen = []
        for v in sorted(span):
            cand = rows_seen + [[(v >> (8 - 3 * i - j)) & 1
                                 for i in range(3) for j in range(3)]]
            if len(_hunt.kernel_basis_gf2(cand, 9)) == 9 - len(cand):
                rows_seen = cand
                forms.append(v)
        field, alg = _hunt.build_host(forms)
        import qpa as _q
        QA = _q.QuiverAlgebra.from_quotient_algebra(alg)
        mods = QA.all_indec_modules_of_length_at_most(args.module_dim)
        entries = []
        for m in mods:
            if m.is_projective or m.is_injective:
                continue
            if m.ext1(m).dimension:
                continue
            diag = diagnose_closure(m, args.type_bound, args.closure_cap)
            diag["module_dim"] = int(m.dimension)
            summary[diag["status"]] += 1
            entries.append(diag)
            if diag["status"] != "rejected":
                print(f"#{idx} {label}: dim {m.dimension} -> "
                      f"{diag} {stamp()}", flush=True)
        per_class.append({"class": idx, "span": label,
                          "rigid": len(entries), "diagnostics": entries})
    print(f"WALL DIAGNOSTIC: {summary} {stamp()}", flush=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps({
            "scan": "3-loop codim-2 closure-failure diagnostic",
            "module_dim": args.module_dim,
            "type_bound": args.type_bound,
            "closure_cap": args.closure_cap,
            "summary": summary,
            "per_class": per_class,
            "seconds": round(time.perf_counter() - started, 1),
        }, indent=1))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
