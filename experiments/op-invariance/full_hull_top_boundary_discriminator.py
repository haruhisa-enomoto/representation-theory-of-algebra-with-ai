"""Test the rank-free full-hull top and boundary-neutrality proposals.

This uses only the current long-pivot and active-defect control artifacts.  It
groups hereditary coordinate states by the full hull without retaining rank,
computes the canonical unrestricted top U_H, and checks heredity and the two
boundary conditions.  The run is a targeted discriminator, not a census.
"""
from __future__ import annotations

from collections import defaultdict
from datetime import datetime
import hashlib
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))
from subcat.faithful_oracle import (  # noqa: E402
    FL1_CASES,
    oracle_program,
    parse_oracle,
)
from subcat.qpa_closure import closure_families  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


SOURCE_LONG = ROOT / "data/op-invariance/long_approximation_pivot_audit.json"
SOURCE_ACTIVE = ROOT / "data/op-invariance/active_defect_corner_exchange_probe.json"
OUTPUT_JSON = ROOT / "data/op-invariance/full_hull_top_boundary_discriminator.json"
OUTPUT_MD = ROOT / "results/op-invariance/full_hull_top_boundary_discriminator.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/full_hull_top_boundary_discriminator.py"
)
CONVENTIONS = (
    "A is a basic finite-dimensional representation-finite k-algebra and all "
    "modules are right modules; n=|ind A|. A subset C is quotient-closed when "
    "ind Fac(add C)=C, using quotients of direct sums, not merely of individual "
    "members; submodule closure is dual. R_Q(A;q)=sum_(C in L_Q)q^|C| and "
    "R_S(A)=R_Q(A^op). Here k=GF(2), indices and masks are zero-based, "
    "Omega=ind B-Inj B, and P_R=add(Proj B union tau^-R)."
)


def bits(mask: int):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def make_mask(vertices) -> int:
    return sum(1 << vertex for vertex in vertices)


def closure_in_family(family: set[frozenset[int]], seed_mask: int) -> int:
    seed = frozenset(bits(seed_mask))
    candidates = [closed for closed in family if seed <= closed]
    if not candidates:
        raise AssertionError("full module set must be closed")
    return make_mask(frozenset.intersection(*candidates))


def source_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def active_hull_rows(case: dict, parsed: dict) -> list[dict]:
    n = len(parsed["dimensions"])
    quotient_closed, submodule_closed = closure_families(
        n, parsed["dimensions"], parsed["images"]
    )
    inj_mask = make_mask(parsed["injectives"])
    proj_mask = make_mask(parsed["projectives"])
    tau_minus = parsed["tau_minus"]
    rows = []
    for state in case["hereditary_masks"]:
        pwall = proj_mask | make_mask(tau_minus[z] for z in bits(state))
        rows.append(
            {
                "state": state,
                "rank": state.bit_count(),
                "quotient_hull": closure_in_family(
                    quotient_closed, inj_mask | state
                ),
                "submodule_hull": closure_in_family(
                    submodule_closed, pwall
                ),
                "quotient_boundary": closure_in_family(
                    quotient_closed, inj_mask | state
                )
                == inj_mask | state,
                "submodule_boundary": closure_in_family(
                    submodule_closed, pwall
                )
                == pwall,
            }
        )
    return rows


def parsed_from_long(case: dict) -> dict:
    return {
        "dimensions": [row["dimension_vector"] for row in case["modules"]],
        "injectives": [
            row["index"] for row in case["modules"] if row["injective"]
        ],
        "projectives": [
            row["index"] for row in case["modules"] if row["projective"]
        ],
        "tau": {
            row["index"]: row["tau"]
            for row in case["modules"]
            if row["tau"] is not None
        },
        "tau_minus": {
            row["index"]: row["tau_minus"]
            for row in case["modules"]
            if row["tau_minus"] is not None
        },
    }


def analyze_case(source: str, name: str, rows: list[dict], parsed: dict) -> dict:
    hereditary = {row["state"] for row in rows}
    state_hull = {
        row["state"]: (row["quotient_hull"], row["submodule_hull"])
        for row in rows
    }
    groups = defaultdict(list)
    for row in rows:
        groups[(row["quotient_hull"], row["submodule_hull"])].append(row)

    n = len(parsed["dimensions"])
    inj_mask = make_mask(parsed["injectives"])
    proj_mask = make_mask(parsed["projectives"])
    omega_mask = ((1 << n) - 1) & ~inj_mask
    tau = parsed["tau"]
    tau_minus = parsed["tau_minus"]
    detailed = []
    for (quotient_hull, submodule_hull), members in sorted(groups.items()):
        quotient_ground = quotient_hull & omega_mask
        submodule_ground = make_mask(
            tau[vertex]
            for vertex in bits(submodule_hull & ~proj_mask)
        )
        top = quotient_ground & submodule_ground
        top_pwall = proj_mask | make_mask(tau_minus[z] for z in bits(top))
        top_hereditary = top in hereditary
        top_same_hull = top_hereditary and state_hull[top] == (
            quotient_hull,
            submodule_hull,
        )
        q_boundary = quotient_hull == inj_mask | top
        s_boundary = submodule_hull == top_pwall
        q_candidates = sorted(
            row["state"] for row in members if row["quotient_boundary"]
        )
        s_candidates = sorted(
            row["state"] for row in members if row["submodule_boundary"]
        )
        expected_q = (
            [quotient_ground]
            if quotient_ground & ~submodule_ground == 0
            else []
        )
        expected_s = (
            [submodule_ground]
            if submodule_ground & ~quotient_ground == 0
            else []
        )
        if q_candidates != expected_q or s_candidates != expected_s:
            raise AssertionError(
                (name, "boundary uniqueness", q_candidates, expected_q, s_candidates, expected_s)
            )
        detailed.append(
            {
                "quotient_hull": quotient_hull,
                "submodule_hull": submodule_hull,
                "hereditary_states": sorted(row["state"] for row in members),
                "hereditary_ranks": sorted({row["rank"] for row in members}),
                "rank_spanning": len({row["rank"] for row in members}) > 1,
                "U_Q": quotient_ground,
                "U_S": submodule_ground,
                "U_H": top,
                "U_H_hereditary": top_hereditary,
                "U_H_has_same_hull": top_same_hull,
                "U_H_Q_boundary": q_boundary,
                "U_H_S_boundary": s_boundary,
                "Q_boundary_states": q_candidates,
                "S_boundary_states": s_candidates,
            }
        )

    spanning = [row for row in detailed if row["rank_spanning"]]
    top_failures = [
        row
        for row in detailed
        if not row["U_H_hereditary"] or not row["U_H_has_same_hull"]
    ]
    spanning_bi_failures = [
        row
        for row in spanning
        if not (row["U_H_Q_boundary"] and row["U_H_S_boundary"])
    ]
    summary = {
        "source": source,
        "case": name,
        "n": n,
        "hereditary_states": len(hereditary),
        "rank_free_hereditary_hulls": len(detailed),
        "rank_spanning_hulls": len(spanning),
        "top_heredity_failures_all_hulls": len(top_failures),
        "bi_boundary_top_failures_on_rank_spanning_hulls": len(
            spanning_bi_failures
        ),
        "spanning_top_boundary_types": {
            "bi": sum(
                row["U_H_Q_boundary"] and row["U_H_S_boundary"]
                for row in spanning
            ),
            "Q_only": sum(
                row["U_H_Q_boundary"] and not row["U_H_S_boundary"]
                for row in spanning
            ),
            "S_only": sum(
                row["U_H_S_boundary"] and not row["U_H_Q_boundary"]
                for row in spanning
            ),
            "neither": sum(
                not row["U_H_Q_boundary"] and not row["U_H_S_boundary"]
                for row in spanning
            ),
        },
    }
    return {
        "summary": summary,
        "rank_spanning_rows": spanning,
        "top_heredity_failure_rows": top_failures,
        "spanning_bi_boundary_failure_rows": spanning_bi_failures,
    }


def main() -> None:
    long_payload = json.loads(SOURCE_LONG.read_text())
    active_payload = json.loads(SOURCE_ACTIVE.read_text())
    analyses = []

    for case in long_payload["cases"]:
        analyses.append(
            analyze_case(
                "long_approximation_pivot_audit",
                case["case"],
                case["hereditary_hull_rows"],
                parsed_from_long(case),
            )
        )

    for case in active_payload["cases"]:
        name = case["case"]
        status, output = run_gap_program(oracle_program(FL1_CASES[name]), 700)
        if status != "ok":
            raise RuntimeError((name, output[-5000:]))
        parsed = parse_oracle(output)
        analyses.append(
            analyze_case(
                "active_defect_corner_exchange_probe",
                name,
                active_hull_rows(case, parsed),
                parsed,
            )
        )

    summaries = [analysis["summary"] for analysis in analyses]
    if any(summary["top_heredity_failures_all_hulls"] for summary in summaries):
        raise AssertionError("canonical top heredity failed in the fixed battery")

    crossing = next(
        analysis
        for analysis in analyses
        if analysis["summary"]["case"] == "crossing"
    )
    crossing_witness = next(
        row
        for row in crossing["spanning_bi_boundary_failure_rows"]
        if row["quotient_hull"] == 8183
        and row["submodule_hull"] == 8127
    )
    expected_witness = {
        "hereditary_states": [2833, 3857],
        "hereditary_ranks": [5, 6],
        "U_Q": 7953,
        "U_S": 3865,
        "U_H": 3857,
        "U_H_hereditary": True,
        "U_H_has_same_hull": True,
        "U_H_Q_boundary": False,
        "U_H_S_boundary": False,
    }
    for key, value in expected_witness.items():
        if crossing_witness[key] != value:
            raise AssertionError(("crossing witness", key, crossing_witness[key], value))

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "name": "rank-free full-hull top/boundary discriminator",
        "date": now,
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "scope": (
            "The five long-approximation control records and seven active-defect "
            "control records over GF(2). A3 fork/zigzag, lollipop, and "
            "commutative diamond/square occur in both source pipelines, so the "
            "twelve records represent nine algebra configurations. This is a "
            "fixed mechanism battery, not a census."
        ),
        "source_artifacts": {
            str(SOURCE_LONG.relative_to(ROOT)): source_hash(SOURCE_LONG),
            str(SOURCE_ACTIVE.relative_to(ROOT)): source_hash(SOURCE_ACTIVE),
        },
        "case_summaries": summaries,
        "crossing_bi_boundary_refutation": crossing_witness,
        "top_heredity_observation": {
            "status": "verified-computationally in the exact fixed scope only",
            "records": len(summaries),
            "unique_algebra_configurations": 9,
            "total_rank_free_hulls_checked_with_pipeline_duplicates": sum(
                summary["rank_free_hereditary_hulls"] for summary in summaries
            ),
            "total_top_heredity_failures": 0,
        },
        "checks": {
            "boundary_uniqueness_formulas_hold": True,
            "crossing_refutes_rank_span_implies_bi_boundary_top": True,
            "top_is_hereditary_and_same_hull_in_fixed_scope": True,
        },
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")

    table = "\n".join(
        "| {source} | {case} | {hereditary_states} | "
        "{rank_free_hereditary_hulls} | {rank_spanning_hulls} | "
        "{top_heredity_failures_all_hulls} | "
        "{bi_boundary_top_failures_on_rank_spanning_hulls} |".format(**summary)
        for summary in summaries
    )
    boundary_table = "\n".join(
        f"| {summary['case']} | {summary['spanning_top_boundary_types']['bi']} | "
        f"{summary['spanning_top_boundary_types']['Q_only']} | "
        f"{summary['spanning_top_boundary_types']['S_only']} | "
        f"{summary['spanning_top_boundary_types']['neither']} |"
        for summary in summaries
        if summary["rank_spanning_hulls"]
    )
    witness = crossing_witness
    markdown = f"""# Rank-free full-hull top/boundary discriminator

Date: {now}

Command: `{COMMAND}`

Conventions: {CONVENTIONS}

Scope: {payload['scope']}

## Exact outcome

The proposed implication "a hereditary full-hull fiber spanning multiple
ranks has a bi-boundary unrestricted top" is refuted by the actual crossing
control. The weaker observation that the canonical top is hereditary survives
every hereditary hull in this exact fixed battery, but is not proved beyond
it.

Scope audit: the full-hull boundary candidates are first identified among
unrestricted coordinate generators, but no hereditary graph-vertex condition
is missing. For every coordinate state `R`, `Fac(I_R)=I_R` makes the
relative-injective wall quotient-closed, so an `E_R`-injective coresolution
stops after one step and `E_R` is hereditary. Dually,
`Sub(P_R)=P_R` gives a one-step `E_R`-projective resolution. Thus every
candidate satisfying either boundary closure condition automatically passes
the corner-amplitude/heredity test. This implication is one-way: a general
hereditary state need not be a Q or S boundary.

| source | case | hereditary states | rank-free hulls | rank-spanning | top-heredity failures | spanning bi-top failures |
|---|---|---:|---:|---:|---:|---:|
{table}

For cases with rank-spanning hulls, top boundary types are:

| case | bi | Q only | S only | neither |
|---|---:|---:|---:|---:|
{boundary_table}

## Crossing refutation

The full hull `(F,S)=({witness['quotient_hull']},{witness['submodule_hull']})`
has hereditary generators `{witness['hereditary_states']}` at ranks
`{witness['hereditary_ranks']}`. Its two unrestricted grounds and top are

```text
U_Q={witness['U_Q']},       U_S={witness['U_S']},
U_H=U_Q intersect U_S={witness['U_H']}.
```

The top `U_H={witness['U_H']}` is hereditary and realizes the same hull, but
it is neither Q-boundary nor S-boundary. Thus the extra hereditary rank does
not contribute a neutral boundary pair in this hull.

## Source integrity

- `{SOURCE_LONG.relative_to(ROOT)}`: `{payload['source_artifacts'][str(SOURCE_LONG.relative_to(ROOT))]}`
- `{SOURCE_ACTIVE.relative_to(ROOT)}`: `{payload['source_artifacts'][str(SOURCE_ACTIVE.relative_to(ROOT))]}`
"""
    OUTPUT_MD.write_text(markdown)
    print(CONVENTIONS)
    print(
        "Full-hull top/boundary discriminator:",
        len(summaries),
        "records; crossing refutation certified; top-heredity failures 0",
    )


if __name__ == "__main__":
    main()
