#!/usr/bin/env python3
"""P-40: escalate the open sides of the one-side-certified target rows.

Claims 45/46 certified one self-injective dimension infinite on 3,359
census/extension rows; a row is a GSC counterexample iff its OPEN side
is finite. This stratum escalates every open side whose bound-8 run
stopped at the syzygy bound (slow growth, escalatable) to bound 18
with dimension cap 400 — one-sided runs via
lib.bounded_pd_by_syzygy_termination. Open sides that stopped at the
dimension cap are excluded (geometric growth; deeper bounds cannot
terminate them — recorded, not recomputed). GF(2) targets whose keys
were already escalated to bound 18 in E-1/E-2 are skipped as closed.

ANY termination is a certified counterexample (the other side is
infinite by chi-integrality): it is printed loudly and recheck run.

Algebra rebuild is uniform: relations = xor/RREF spans of every stored
key part component + all paths of the Loewy-truncation degree;
extension rows additionally get their extra line's relation element.
Validation per algebra: dimension equals the stored one.

Output: data/gorenstein-symmetry-proof/escalation-one-sided-targets.json
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from collections import Counter
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.gorenstein_symmetry_qpa import (  # noqa: E402
    bounded_pd_by_syzygy_termination,
    dual_regular_module,
    gorenstein_symmetry_verdict,
    recheck_candidate,
)

CX = ROOT / "data/gorenstein-symmetry-counterexample"
GP = ROOT / "data/gorenstein-symmetry-proof"
OUT_FILE = GP / "escalation-one-sided-targets.json"

_spec = importlib.util.spec_from_file_location(
    "p38census",
    ROOT / "experiments/gorenstein-symmetry-proof/chi-integrality-certificates-census.py",
)
p38 = importlib.util.module_from_spec(_spec)
sys.modules["p38census"] = p38
_spec.loader.exec_module(p38)

FIELDS = {"GF(2)": qpa.Field.prime(2), "GF(3)": qpa.Field.prime(3)}


def xor_basis(vectors):
    basis = {}
    for vector in vectors:
        while vector:
            leading = vector.bit_length() - 1
            if leading in basis:
                vector ^= basis[leading]
            else:
                basis[leading] = vector
                break
    return [basis[k] for k in sorted(basis, reverse=True)]


def path_element(gens, path):
    term = None
    for name in path:
        term = gens[name] if term is None else term * gens[name]
    return term


def component_element_gf2(gens, paths, mask):
    element = None
    for pos in range(len(paths)):
        if mask >> pos & 1:
            term = path_element(gens, paths[pos])
            element = term if element is None else element + term
    return element


def component_element_gf3(gens, paths, row):
    element = None
    for pos, value in enumerate(row):
        if not value % 3:
            continue
        term = path_element(gens, paths[pos])
        for _ in range(value % 3):
            element = term if element is None else element + term
    return element


def build_algebra(arrows, nverts, loewy, key, field, extra=None):
    """extra = (degree, component, line) for extension rows."""
    quiver = qpa.Quiver.indexed(nverts, [(s, t, n) for n, s, t in arrows])
    parent = qpa.PathAlgebra(FIELDS[field], quiver)
    gens = {n: parent.generator(n) for n, _, _ in arrows}
    relations = []
    degrees = list(range(2, loewy))
    assert len(key) == len(degrees)
    for part, degree in zip(key, degrees):
        comps = p38.paths_of_degree(arrows, degree)
        for comp, members in part:
            # Census masks/RREF rows index paths in SORTED order
            # (stratum1.paths_of_degree sorts; p38's does not).
            paths = sorted(comps[tuple(comp)])
            if field == "GF(2)":
                for mask in xor_basis(sorted(set(members) - {0})):
                    relations.append(component_element_gf2(gens, paths, mask))
            else:
                for row in members:
                    relations.append(component_element_gf3(gens, paths, row))
    if extra is not None:
        degree, comp, line = extra
        paths = sorted(p38.paths_of_degree(arrows, degree)[tuple(comp)])
        if field == "GF(2)":
            relations.append(component_element_gf2(gens, paths, line))
        else:
            relations.append(component_element_gf3(gens, paths, line))
    for comp, paths in p38.paths_of_degree(arrows, loewy).items():
        for path in paths:
            relations.append(path_element(gens, path))
    return parent.quotient(relations)


def quiver_arrow_map():
    mapping = {}
    for p in CX.glob("stratum*.json"):
        d = json.loads(p.read_text())
        arrows = tuple(tuple(a) for a in d["arrows"])
        name = d["quiver"]
        if name in mapping:
            assert mapping[name] == arrows, name
        else:
            mapping[name] = arrows
    return mapping


def escalated_keys():
    done = set()
    for p in CX.glob("escalation*.json"):
        d = json.loads(p.read_text())
        for row in d.get("rows", []):
            done.add(json.dumps(row["key"]))
    return done


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--bound", type=int, default=18)
    parser.add_argument("--cap", type=int, default=400)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--source", choices=("census", "extensions", "all"), default="all")
    parser.add_argument("--output", type=Path, default=OUT_FILE)
    args = parser.parse_args()

    arrows_of = quiver_arrow_map()
    already = escalated_keys()
    cache = {}

    def rows_of(fname):
        if fname not in cache:
            cache[fname] = json.loads((CX / fname).read_text())
        return cache[fname]

    jobs = []
    if args.source in ("census", "all"):
        cert = json.loads((GP / "chi-integrality-certificates-census.json").read_text())
        for t in cert["one_sided_targets"]:
            data = rows_of(t["file"])
            row = data["rows"][t["row_index"]]
            side = t["side_open"]
            if row[f"{side}_stop_reason"] != "bound":
                continue
            jobs.append(
                {
                    "source": "census",
                    "file": t["file"],
                    "row_index": t["row_index"],
                    "side_open": side,
                    "quiver": data["quiver"],
                    "field": data.get("field", "GF(2)"),
                    "loewy": 5 if "loewy5" in t["file"] else 4,
                    "key": row["key"],
                    "extra": None,
                    "dim": row["algebra_dimension"],
                }
            )
    if args.source in ("extensions", "all"):
        cert = json.loads((GP / "chi-integrality-certificates-extensions.json").read_text())
        for t in cert["one_sided_targets"]:
            data = rows_of(t["file"])
            row = data["rows"][t["row_index"]]
            side = t["side_open"]
            if row[f"{side}_stop_reason"] != "bound":
                continue
            field = data.get("field", "GF(3)" if "gf3" in t["file"] else "GF(2)")
            jobs.append(
                {
                    "source": "extensions",
                    "file": t["file"],
                    "row_index": t["row_index"],
                    "side_open": side,
                    "quiver": row["quiver"],
                    "field": field,
                    "loewy": 4,
                    "key": row["anchor_key"],
                    "extra": (3, tuple(row["extension_component"]), row["extension_line"]),
                    "dim": row["algebra_dimension"],
                }
            )

    counters = Counter(total_slow_growth_targets=len(jobs))
    results = []
    counterexamples = []
    started = time.time()
    done = 0
    for job in jobs:
        if job["extra"] is None and json.dumps(job["key"]) in already:
            counters["skipped_already_escalated_to_18"] += 1
            continue
        arrows = arrows_of[job["quiver"]]
        nverts = max(max(s, t) for _, s, t in arrows)
        A = build_algebra(
            arrows, nverts, job["loewy"], job["key"], job["field"], job["extra"]
        )
        assert int(str(A.dimension())) == job["dim"], (job, str(A.dimension()))
        if job["side_open"] == "left":
            module = dual_regular_module(A)
        else:
            B = A.opposite
            B = B() if callable(B) else B
            module = dual_regular_module(B)
        run = bounded_pd_by_syzygy_termination(
            module, args.bound, dimension_cap=args.cap
        )
        counters[f"stop_{run.stop_reason}"] += 1
        counters["escalated"] += 1
        record = {
            **{k: job[k] for k in ("source", "file", "row_index", "side_open", "quiver", "field", "dim")},
            "open_side_pd": run.value,
            "stop_reason": run.stop_reason,
            "steps_explored": len(run.steps),
            "final_syzygy_dimension": sum(run.steps[-1]) if run.steps else 0,
        }
        results.append(record)
        if run.stop_reason == "terminated":
            verdict = gorenstein_symmetry_verdict(A, bound=args.bound, dimension_cap=args.cap)
            record["census_verdict"] = verdict.to_dict()
            if verdict.status == "counterexample_candidate":
                record["recheck"] = recheck_candidate(A, verdict, extra_depth=20).to_dict()
            counterexamples.append(record)
            print("COUNTEREXAMPLE CANDIDATE:", json.dumps(record), flush=True)
        done += 1
        if done % 25 == 0:
            print(
                f"[escalate] {done}/{len(jobs)} {dict(counters)} "
                f"{round(time.time() - started, 1)}s",
                flush=True,
            )
        if args.limit and done >= args.limit:
            break
    payload = {
        "schema": "escalation-one-sided-targets-v1",
        "engine": {
            "name": "qpa rust port (python binding)",
            "port_git_commit": getattr(qpa, "PORT_GIT_COMMIT", "unknown"),
        },
        "bound": args.bound,
        "dimension_cap": args.cap,
        "scope": (
            "every one-side-certified target row (claims 45/46) whose open "
            "side stopped at syzygy bound 8 (slow growth); open side "
            f"escalated one-sidedly to bound {args.bound}, cap {args.cap}; "
            "dimension-capped open sides excluded by design; GF(2) keys "
            "already escalated in E-1/E-2 skipped as closed"
        ),
        "counters": dict(counters),
        "results": results,
        "counterexample_candidates": counterexamples,
        "elapsed_seconds": round(time.time() - started, 2),
    }
    args.output.write_text(json.dumps(payload, indent=1))
    print("wrote", args.output, dict(counters))


if __name__ == "__main__":
    main()
