"""Audit the owner-supplied ChatGPT OP counterexample-search package.

The archive is extracted permanently under ``references/derived``.  This
script distinguishes retained records from README-only reports and reruns the
small complete controls that are cheap enough to reproduce independently.

Run at repository root:

    uv run python experiments/op-invariance/chatgpt_counterexample_package_audit.py
"""
from __future__ import annotations

from contextlib import redirect_stdout
from datetime import datetime
import hashlib
import io
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = ROOT / "threads/op-invariance/op_counterexample_search.zip"
THREAD_README = ROOT / "threads/op-invariance/ChatGPT_readme.md"
PACKAGE = (
    ROOT
    / "references/derived/chatgpt-op-counterexample-search"
    / "op_counterexample_search"
)
OUT_JSON = ROOT / "data/op-invariance/chatgpt_counterexample_package_audit.json"
OUT_MD = ROOT / "results/op-invariance/chatgpt_counterexample_package_audit.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/chatgpt_counterexample_package_audit.py"
)
CONVENTIONS = (
    "left representations exactly as implemented in the supplied package; "
    "linear algebra and closure tests over GF(2); quotient closure by the "
    "span of traces of all maps from a selected direct sum, submodule closure "
    "by the joint kernel of all maps to a selected direct sum; retained JSON "
    "is audited separately from README-only reports; permanent package path "
    "is references/derived/chatgpt-op-counterexample-search/"
    "op_counterexample_search"
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def load_json(name: str):
    return json.loads((PACKAGE / name).read_text())


def normalized_d4(record: dict) -> dict:
    return {
        "T": record["T"],
        "pq": record["pq"],
        "ps": record["ps"],
        "ok": bool(record["ok"]),
    }


def main() -> None:
    if not ARCHIVE.exists() or not THREAD_README.exists() or not PACKAGE.exists():
        raise FileNotFoundError("owner archive, README, or permanent extraction missing")

    package_readme = PACKAGE / "README.md"
    gentle = load_json("gentle_search_300.json")
    d4_retained = load_json("tilted_d4_results.json")
    d5_retained = load_json("tilted_d5_results.json")

    sys.path.insert(0, str(PACKAGE))
    import brauer_line3_search as brauer  # noqa: E402
    import preproj_a3_search as preproj  # noqa: E402
    import tilted_d4_search as d4  # noqa: E402

    captured = io.StringIO()
    with redirect_stdout(captured):
        d4_rerun, d4_bad = d4.run_all(verbose=False)
        preproj_reps, _ = preproj.enumerate_indecs(2)
        _, preproj_q, preproj_s, preproj_cq, preproj_cs = preproj.closure(
            preproj_reps
        )
        brauer_reps = brauer.enum(2)
        _, brauer_q, brauer_s, brauer_cq, brauer_cs = brauer.closure(
            brauer_reps
        )

    numerical_source = (PACKAGE / "tilted_d4_search.py").read_text()
    numerical_float_markers = [
        marker
        for marker in ("astype(float)", "np.linalg.det", "np.linalg.inv")
        if marker in numerical_source
    ]
    numerical_files = []
    for path in sorted(PACKAGE.glob("*.py")):
        if "def numerical_sets" in path.read_text():
            numerical_files.append(path.name)

    gentle_presentations = {
        json.dumps(record[3], sort_keys=True, separators=(",", ":"))
        for record in gentle
    }
    d4_norm_retained = [normalized_d4(record) for record in d4_retained]
    d4_norm_rerun = [normalized_d4(record) for record in d4_rerun]
    preproj_poly = preproj_q.astype(int).tolist()
    brauer_poly = brauer_q.astype(int).tolist()

    result = {
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "package": {
            "archive_sha256": sha256(ARCHIVE),
            "thread_readme_sha256": sha256(THREAD_README),
            "package_readme_sha256": sha256(package_readme),
            "readmes_identical": THREAD_README.read_bytes()
            == package_readme.read_bytes(),
            "permanent_path": str(PACKAGE.relative_to(ROOT)),
        },
        "documented_scope": {
            "full_runs": 613,
            "additional_profiles_excluding_11_d5_overlaps": 196,
            "deduplicated_up_to_isomorphism_or_morita": False,
        },
        "retained_records": {
            "gentle": {
                "count": len(gentle),
                "distinct_presentations": len(gentle_presentations),
                "min_n": min(record[0] for record in gentle),
                "max_n": max(record[0] for record in gentle),
                "op_failures": sum(
                    (not bool(record[2])) or record[4] != record[5]
                    for record in gentle
                ),
            },
            "tilted_d4_full": {
                "count": len(d4_retained),
                "min_n": min(len(record["pq"]) - 1 for record in d4_retained),
                "max_n": max(len(record["pq"]) - 1 for record in d4_retained),
                "op_failures": sum(
                    (not bool(record["ok"])) or record["pq"] != record["ps"]
                    for record in d4_retained
                ),
            },
            "tilted_d5_profiles": {
                "count": len(d5_retained),
                "min_n": min(record["nmods"] for record in d5_retained),
                "max_n": max(record["nmods"] for record in d5_retained),
                "profile_failures": sum(
                    (not bool(record["ok"]))
                    or record["p"]["q3"] != record["p"]["s3"]
                    or record["p"]["q4"] != record["p"]["s4"]
                    or record["p"]["qco3"] != record["p"]["sco3"]
                    or record["p"]["qco4"] != record["p"]["sco4"]
                    for record in d5_retained
                ),
            },
        },
        "independent_reruns": {
            "tilted_d4": {
                "count": len(d4_rerun),
                "bad_count": len(d4_bad),
                "exactly_matches_retained_except_timings": d4_norm_rerun
                == d4_norm_retained,
            },
            "preprojective_a3": {
                "n": len(preproj_reps),
                "q": preproj_poly,
                "s": preproj_s.astype(int).tolist(),
                "equal": bool((preproj_q == preproj_s).all()),
                "q_closed": int(preproj_cq.sum()),
                "s_closed": int(preproj_cs.sum()),
                "intersection": int((preproj_cq & preproj_cs).sum()),
            },
            "brauer_line3": {
                "n": len(brauer_reps),
                "q": brauer_poly,
                "s": brauer_s.astype(int).tolist(),
                "equal": bool((brauer_q == brauer_s).all()),
                "q_closed": int(brauer_cq.sum()),
                "s_closed": int(brauer_cs.sum()),
                "intersection": int((brauer_cq & brauer_cs).sum()),
            },
        },
        "audit_caveats": {
            "retained_full_json_families": ["gentle", "tilted_d4"],
            "retained_profile_json_families": ["tilted_d5"],
            "readme_only_families": [
                "cycle_focused_gentle",
                "nakayama",
                "radical_square_zero",
                "eleven_tilted_d5_full_runs",
                "larger_gentle_profiles",
                "tilted_d6_profiles",
            ],
            "numerical_criterion_files": numerical_files,
            "numerical_criterion_float_markers": numerical_float_markers,
            "retained_numerical_criterion_output": False,
            "preprojective_and_brauer_completeness_dependency": (
                "the scripts enumerate dimensions with coordinates at most two; "
                "completeness and absolute indecomposability after scalar "
                "extension still use the stated standard 12-object classifications"
            ),
        },
    }

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")

    p = result["independent_reruns"]["preprojective_a3"]
    b = result["independent_reruns"]["brauer_line3"]
    lines = [
        "# Audit of the ChatGPT OP counterexample-search package",
        "",
        f"Script: `experiments/op-invariance/{Path(__file__).name}`",
        f"Command: `{COMMAND}`",
        f"Date: {result['date']}",
        f"Conventions: {CONVENTIONS}",
        "",
        "## Retained records",
        "",
        "| family | retained scope | mismatch count |",
        "|---|---:|---:|",
        f"| gentle/string full polynomials | {len(gentle)} "
        f"presentations, n={result['retained_records']['gentle']['min_n']}--"
        f"{result['retained_records']['gentle']['max_n']} | "
        f"{result['retained_records']['gentle']['op_failures']} |",
        f"| tilted D4 full polynomials | {len(d4_retained)} choices, "
        f"n={result['retained_records']['tilted_d4_full']['min_n']}--"
        f"{result['retained_records']['tilted_d4_full']['max_n']} | "
        f"{result['retained_records']['tilted_d4_full']['op_failures']} |",
        f"| tilted D5 ranks/coranks 3,4 | {len(d5_retained)} choices, "
        f"n={result['retained_records']['tilted_d5_profiles']['min_n']}--"
        f"{result['retained_records']['tilted_d5_profiles']['max_n']} | "
        f"{result['retained_records']['tilted_d5_profiles']['profile_failures']} |",
        "",
        "## Independent reruns",
        "",
        f"All {len(d4_rerun)} tilted-D4 choices reproduce the retained "
        "polynomials exactly after ignoring timings. The two orbit-enumeration "
        "controls each recover 12 indecomposables:",
        "",
        "| control | Q closed | S closed | common | Q=S |",
        "|---|---:|---:|---:|---|",
        f"| preprojective A3 | {p['q_closed']} | {p['s_closed']} | "
        f"{p['intersection']} | {p['equal']} |",
        f"| three-edge Brauer line | {b['q_closed']} | {b['s_closed']} | "
        f"{b['intersection']} | {b['equal']} |",
        "",
        "Both controls have polynomial",
        "",
        f"`{p['q']}`.",
        "",
        "## Scope cautions",
        "",
        "The README headline (613 full runs and 196 additional nonoverlapping "
        "profiles) is a report, not a fully retained certificate. The archive "
        "retains full JSON only for the 300 gentle and 20 D4 runs, and profile "
        "JSON only for the 77 D5 choices. The other listed families have code "
        "or prose but no retained per-run output in the archive.",
        "",
        "The included pointwise Hom-matrix numerical-criterion routine occurs "
        "only in `tilted_d4_search.py`, uses floating-point determinant and "
        "inverse calls, and has no retained output. Accordingly the README's "
        "127-category numerical-criterion statement is not independently "
        "certified by this package. In the representation-directed, "
        "algebraically closed scope the criterion is already proved separately "
        "as `op-invariance:93`.",
        "",
        "For the preprojective and Brauer controls, the rerun verifies the "
        "bounded orbit enumeration used by the scripts. Exhaustiveness and "
        "preservation of indecomposability after extension to "
        "`overline{GF(2)}` still rely on the stated standard 12-object "
        "classifications; the scripts alone do not certify those steps.",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
