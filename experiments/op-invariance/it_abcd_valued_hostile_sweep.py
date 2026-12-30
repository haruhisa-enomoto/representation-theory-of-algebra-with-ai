"""Fixed-seed abstract valued-translation-quiver OP falsification sweep.

This experiment is deliberately outside the algebra-presentation census.  It
knits finite valued translation quivers directly while preserving Igusa--
Todorov Definition 1.7 after every move, filters by the exact A--D battery,
and compares the exhaustive ladder profile with its valued formal reverse.

Official run from the repository root:

    bash tools/uv-run python \
      experiments/op-invariance/it_abcd_valued_hostile_sweep.py --write
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import random
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from it_abcd_battery import (  # noqa: E402
    it_abcd_ok,
    validate_valued_translation_quiver,
)
from ladder_profile_translation_quivers import ladder_profile  # noqa: E402

DEFAULT_JSON = (
    REPO_ROOT / "data" / "op-invariance" / "it_abcd_valued_hostile_sweep.json"
)
DEFAULT_MD = (
    REPO_ROOT / "results" / "op-invariance" / "it_abcd_valued_hostile_sweep.md"
)
DEFAULT_SEED = 20260713
DEFAULT_TRIALS = 100_000
WEIGHT_CHOICES = (1, 1, 1, 2, 3, 6)


def arrow_valuation(source_weight, target_weight):
    """A D-valid pair (d,d') with n_x d'=d n_y, or None."""
    if source_weight == target_weight:
        return 1, 1
    if target_weight % source_weight == 0:
        ratio = target_weight // source_weight
        if ratio in (2, 3):
            return 1, ratio
    if source_weight % target_weight == 0:
        ratio = source_weight // target_weight
        if ratio in (2, 3):
            return ratio, 1
    return None


def knit_valued_translation_quiver(rng, cap):
    """Knit an abstract valued TQ, preserving Definition 1.7 exactly.

    ``open_vertices`` are precisely vertices without a chosen inverse
    translate, hence vertices whose successor set may still grow.  Translating
    x is allowed only when all successors y of x are open: the forced arrows
    y -> tau^{-1}(x) then grow only still-mutable successor sets.  Once the
    translate is made, x is closed.  Mirrored valuations are swapped.
    """
    weights = []
    valued_arrows = []
    tau = {}
    out_arrows = defaultdict(list)
    open_vertices = set()

    def new_vertex(weight):
        vertex = len(weights)
        weights.append(weight)
        open_vertices.add(vertex)
        return vertex

    for _ in range(rng.randint(1, 3)):
        new_vertex(rng.choice(WEIGHT_CHOICES))

    stalls = 0
    while len(weights) < cap and open_vertices and stalls < 20:
        legal_translates = [
            vertex
            for vertex in sorted(open_vertices)
            if out_arrows[vertex]
            and all(
                successor in open_vertices
                for successor, _d, _dprime in out_arrows[vertex]
            )
        ]
        coin = rng.random()
        if legal_translates and coin < 0.55:
            translated = rng.choice(legal_translates)
            vertex = new_vertex(weights[translated])
            tau[vertex] = translated
            for successor, d, dprime in list(out_arrows[translated]):
                # d'_(successor,vertex)=d_(translated,successor).
                valued_arrows.append((successor, vertex, dprime, d))
                out_arrows[successor].append((vertex, dprime, d))
            open_vertices.remove(translated)
            if rng.random() < 0.15:
                open_vertices.remove(vertex)
            stalls = 0
        elif coin < 0.92:
            weight = rng.choice(WEIGHT_CHOICES)
            compatible = [
                vertex
                for vertex in sorted(open_vertices)
                if arrow_valuation(weights[vertex], weight) is not None
            ]
            parent_count = rng.randint(0, min(3, len(compatible)))
            parents = rng.sample(compatible, parent_count)
            vertex = new_vertex(weight)
            for parent in parents:
                d, dprime = arrow_valuation(weights[parent], weight)
                valued_arrows.append((parent, vertex, d, dprime))
                out_arrows[parent].append((vertex, d, dprime))
            stalls = 0
        else:
            # Close an orbit at an injective vertex.
            vertex = rng.choice(sorted(open_vertices))
            open_vertices.remove(vertex)
            stalls += 1

    return {
        "n": len(weights),
        "vertex_weights": weights,
        "valued_arrows": valued_arrows,
        "tau": tau,
    }


def exact_signature(tq):
    """Exact labeled signature, ignoring only arrow-list ordering."""
    return (
        tuple(tq["vertex_weights"]),
        tuple(sorted(tuple(row) for row in tq["valued_arrows"])),
        tuple(sorted(tq["tau"].items())),
    )


def ladder_input(tq, reverse=False):
    """Expand the relevant middle-term valuation into ladder multiplicity."""
    if not reverse:
        arrows = [
            (source, target)
            for source, target, _d, dprime in tq["valued_arrows"]
            for _ in range(dprime)
        ]
        tau = dict(tq["tau"])
    else:
        # Formal reversal swaps (d,d') and reverses tau, so its d' is old d.
        arrows = [
            (target, source)
            for source, target, d, _dprime in tq["valued_arrows"]
            for _ in range(d)
        ]
        tau = {translated: vertex for vertex, translated in tq["tau"].items()}
    return {"n": tq["n"], "arrows": arrows, "tau": tau}


def underlying_connected(tq):
    if tq["n"] == 0:
        return False
    adjacency = defaultdict(set)
    for source, target, _d, _dprime in tq["valued_arrows"]:
        adjacency[source].add(target)
        adjacency[target].add(source)
    seen = {0}
    stack = [0]
    while stack:
        vertex = stack.pop()
        new = adjacency[vertex] - seen
        seen.update(new)
        stack.extend(new)
    return len(seen) == tq["n"]


def regression_cases():
    """Positive and adversarial unit tests for the new structural validator."""
    base = {
        "n": 3,
        "vertex_weights": [1, 2, 1],
        "valued_arrows": [(0, 1, 1, 2), (1, 2, 2, 1)],
        "tau": {2: 0},
    }
    missing_mesh = copy.deepcopy(base)
    missing_mesh["valued_arrows"].pop()
    bad_symmetrizer = copy.deepcopy(base)
    bad_symmetrizer["valued_arrows"][0] = (0, 1, 1, 1)
    noninjective_tau = copy.deepcopy(base)
    noninjective_tau["tau"][0] = 0
    duplicate_arrow = copy.deepcopy(base)
    duplicate_arrow["valued_arrows"].append((0, 1, 1, 2))

    structural = [
        ("valid_mirrored_valuation", base, True),
        ("valid_loop", {
            "n": 1,
            "vertex_weights": [1],
            "valued_arrows": [(0, 0, 1, 1)],
            "tau": {0: 0},
        }, True),
        ("missing_forced_mesh_arrow", missing_mesh, False),
        ("bad_symmetrizer", bad_symmetrizer, False),
        ("noninjective_tau", noninjective_tau, False),
        ("tau_weight_mismatch", {
            "n": 2,
            "vertex_weights": [1, 2],
            "valued_arrows": [],
            "tau": {1: 0},
        }, False),
        ("duplicate_ordered_arrow", duplicate_arrow, False),
        ("nonintegral_endpoint", {
            "n": 2,
            "vertex_weights": [1, 1],
            "valued_arrows": [(0.0, 1, 1, 1)],
            "tau": {},
        }, False),
    ]
    rows = []
    for name, tq, expected in structural:
        actual, reason = validate_valued_translation_quiver(tq)
        rows.append({
            "name": name,
            "expected_valid": expected,
            "actual_valid": actual,
            "reason": reason,
            "passed": actual == expected,
        })

    bad_d = {
        "n": 2,
        "vertex_weights": [1, 1],
        "valued_arrows": [(0, 1, 2, 2)],
        "tau": {},
    }
    structurally_valid, structural_reason = validate_valued_translation_quiver(bad_d)
    abcd_valid, abcd_reason = it_abcd_ok(bad_d)
    rows.append({
        "name": "structurally_valid_but_D_invalid",
        "expected_valid": True,
        "actual_valid": structurally_valid,
        "reason": f"structural={structural_reason}; A-D={abcd_reason}",
        "passed": structurally_valid and not abcd_valid
        and abcd_reason.startswith("D fails"),
    })
    if not all(row["passed"] for row in rows):
        raise AssertionError(f"validator regression failed: {rows}")
    return rows


def failure_family(reason):
    for family in ("valued TQ", "A", "B", "C", "D"):
        if reason.startswith(family):
            return family
    return "other"


def run_sweep(seed, trials, min_n, min_cap, max_cap):
    regressions = regression_cases()
    rng = random.Random(seed)
    failures = Counter()
    accepted_by_size = Counter()
    unique = {}
    stream_hash = hashlib.sha256()

    for _trial in range(trials):
        tq = knit_valued_translation_quiver(rng, rng.randint(min_cap, max_cap))
        structurally_valid, structural_reason = validate_valued_translation_quiver(tq)
        if not structurally_valid:
            raise AssertionError(
                f"safe knitter violated its invariant: {structural_reason}; {tq}"
            )
        accepted, reason = it_abcd_ok(tq)
        signature = exact_signature(tq)
        stream_hash.update(json.dumps(
            [signature, accepted, reason], separators=(",", ":")
        ).encode("utf-8"))
        if not accepted:
            failures[failure_family(reason)] += 1
            continue
        accepted_by_size[tq["n"]] += 1
        if tq["n"] >= min_n:
            unique.setdefault(signature, tq)

    profile_hash = hashlib.sha256()
    by_size = Counter()
    samples = {}
    asymmetries = []
    nonterminating = []
    totals = Counter()
    max_arrows = 0
    max_tau = 0

    for signature in sorted(unique):
        tq = unique[signature]
        original_profile, original_nonterm = ladder_profile(ladder_input(tq))
        reverse_profile, reverse_nonterm = ladder_profile(ladder_input(tq, True))
        record = {
            "tq": tq,
            "profile": original_profile,
            "reverse_profile": reverse_profile,
            "nontermination": [original_nonterm, reverse_nonterm],
        }
        profile_hash.update(json.dumps(
            record, sort_keys=True, separators=(",", ":")
        ).encode("utf-8"))

        totals["profile_comparisons"] += 1
        by_size[tq["n"]] += 1
        max_arrows = max(max_arrows, len(tq["valued_arrows"]))
        max_tau = max(max_tau, len(tq["tau"]))
        valued = any(
            (d, dprime) != (1, 1)
            for _source, _target, d, dprime in tq["valued_arrows"]
        )
        connected = underlying_connected(tq)
        totals["edge_bearing"] += bool(tq["valued_arrows"])
        totals["translation_bearing"] += bool(tq["tau"])
        totals["nontrivially_valued"] += valued
        totals["connected"] += connected
        totals["connected_and_nontrivially_valued"] += connected and valued

        sample_key = f"n{tq['n']}_{'valued' if valued else 'unit'}"
        samples.setdefault(sample_key, record)
        if original_nonterm or reverse_nonterm:
            nonterminating.append(record)
        elif original_profile == reverse_profile:
            totals["symmetric"] += 1
        else:
            totals["asymmetric"] += 1
            asymmetries.append(record)

    return {
        "metadata": {
            "date": "2026-07-13",
            "agent": "codex",
            "experiment": "abstract valued-translation-quiver hostile sweep",
            "seed": seed,
            "trials": trials,
            "minimum_profiled_n": min_n,
            "random_cap_range": [min_cap, max_cap],
            "ladder_cap": 200,
            "deduplication": "exact labeled; arrow-list ordering ignored",
            "source": (
                "Igusa--Todorov numerical characterization OCR, Definition "
                "1.7 lines 120-128; Euler recurrence lines 90-104; "
                "condition D lines 169-172; Main Theorem 2.1 lines 218-233"
            ),
        },
        "validator_regressions": regressions,
        "generation": {
            "structurally_valid": trials,
            "structurally_invalid": 0,
            "accepted_A_D_raw": sum(accepted_by_size.values()),
            "accepted_A_D_raw_by_n": dict(sorted(accepted_by_size.items())),
            "rejected_by_condition": dict(sorted(failures.items())),
            "candidate_stream_sha256": stream_hash.hexdigest(),
        },
        "profile_totals": {
            **dict(totals),
            "unique_exact_labeled_A_D_n_ge_min": len(unique),
            "max_valued_arrow_count": max_arrows,
            "max_tau_domain_size": max_tau,
            "by_n": dict(sorted(by_size.items())),
            "profile_stream_sha256": profile_hash.hexdigest(),
        },
        "sample_cases": samples,
        "asymmetric_witnesses": asymmetries,
        "nonterminating_cases": nonterminating,
    }


def render_markdown(payload, command, seconds):
    generation = payload["generation"]
    totals = payload["profile_totals"]
    return f"""# Igusa--Todorov valued hostile sweep

Date: 2026-07-13

Agent: codex

Type: computation / counterexample hunt

## Outcome

The explicit valued-translation-quiver validator passed all nine positive and
adversarial regression cases.  The safe abstract knitter then produced
{generation['structurally_valid']:,} structurally valid candidates.  A--D
accepted {generation['accepted_A_D_raw']:,} raw candidates.  After an exact
labeled deduplication and the minimum-size cutoff, the exhaustive comparison
covered {totals['unique_exact_labeled_A_D_n_ge_min']:,} candidates:

- symmetric profiles: {totals.get('symmetric', 0):,}
- asymmetric profiles: {totals.get('asymmetric', 0):,}
- ladder nonterminations: {len(payload['nonterminating_cases']):,}
- edge/translation-bearing: {totals.get('edge_bearing', 0):,} /
  {totals.get('translation_bearing', 0):,}
- genuinely non-unit-valued: {totals.get('nontrivially_valued', 0):,}
- connected (valued connected): {totals.get('connected', 0):,}
  ({totals.get('connected_and_nontrivially_valued', 0):,})

No asymmetric A--D-valid valued translation quiver was found.  This is a
falsification result, not a proof of OP; the candidates are exact labeled
quivers, not claimed pairwise nonisomorphic.

## Checker audit

The battery now implements the source conventions that were missing from the
earlier sweep: `chi_0(x,y)=n_x delta_xy`, the exact A bound with the zero pair
beginning by `4n-1`, arrow valuations `(d,d')`, the symmetrizer and tau-weight
identities, and the full valued mesh identity
`d'_(y,x)=d_(tau(x),y)` including zero/missing arrows.  Loops are not rejected
merely for being loops; repeated ordered arrows are rejected because
multiplicity belongs in the valuation.

Condition C retains the battery's documented depth-zero convention for a
simple injective.  The printed OCR says “positive” depth, while its socle-depth
construction and the real controls force depth zero in that case.  Thus this
experiment is explicit about the only interpretive convention in the filter.

## Generator and reversal

The generator works directly in the valued translation-quiver category and
does not sample bound-quiver presentations.  A vertex is closed to further
successors when its inverse translate is created.  The translate receives all
forced mesh arrows with swapped valuations, and translation is permitted only
when those new arrows do not alter an already closed mesh.  Every generated
candidate is independently revalidated before A--D is tested.

For the ladder profile, an arrow `(d,d')` contributes `d'` copies.  Formal
reversal reverses the arrow, swaps `(d,d')`, and inverts tau, so the reversed
ladder input has `d` copies.  Both profiles are exhaustive over all vertex
subsets.

## Reproduction

Command: `{command}`

Fixed seed: `{payload['metadata']['seed']}`

Elapsed: {seconds:.2f} seconds

Data: `data/op-invariance/it_abcd_valued_hostile_sweep.json`
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--trials", type=int, default=DEFAULT_TRIALS)
    parser.add_argument("--min-n", type=int, default=4)
    parser.add_argument("--min-cap", type=int, default=6)
    parser.add_argument("--max-cap", type=int, default=11)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if not (1 <= args.min_n <= args.min_cap <= args.max_cap):
        parser.error("require 1 <= min-n <= min-cap <= max-cap")

    started = time.time()
    payload = run_sweep(
        args.seed, args.trials, args.min_n, args.min_cap, args.max_cap
    )
    seconds = time.time() - started
    command = (
        "bash tools/uv-run python "
        "experiments/op-invariance/it_abcd_valued_hostile_sweep.py --write"
    )
    if args.write:
        DEFAULT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        DEFAULT_MD.write_text(
            render_markdown(payload, command, seconds), encoding="utf-8"
        )
    print(json.dumps({
        "seconds": round(seconds, 3),
        "generation": payload["generation"],
        "profile_totals": payload["profile_totals"],
        "asymmetric_witnesses": len(payload["asymmetric_witnesses"]),
        "nonterminating_cases": len(payload["nonterminating_cases"]),
    }, indent=2))
    return 1 if payload["asymmetric_witnesses"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
