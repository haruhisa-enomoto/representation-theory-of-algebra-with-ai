"""Selected one-point-extension tests for the OP amplifier campaign.

The experiment deliberately tests only extensions with an independent
representation-finite certificate.  It also runs finite-type diagnostics on
the theoretically natural D4/lollipop marked amplifiers which leave the
representation-finite scope.

Conventions: finite-dimensional basic algebras over GF(2), right modules.
The triangular algebra [[A,0],[M,k]] is presented by adding a source `star`.
For M=P_i this adds `star -> i` without a new relation.  For M=S_i it also
kills every continuation by an old arrow leaving i.  Quotient closure uses
traces of direct sums; submodule closure uses the independent joint-kernel
criterion in `subcat.nonsb_op_test.profiles`.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib/python"))

from subcat.nonsb_op_test import gap_program, op_cfg, profiles
from subcat.qpa_pipeline_lib import monomial_string_certificate, run_gap_program


A3_FORK = {
    "vertices": ["1", "2", "3"],
    "arrows": [("a", "1", "2"), ("b", "3", "2")],
    "mono": [],
    "bi": [],
}

D4 = {
    "vertices": ["0", "1", "2", "3"],
    "arrows": [("a", "0", "1"), ("b", "0", "2"), ("c", "0", "3")],
    "mono": [],
    "bi": [],
}

D5 = {
    "vertices": ["0", "1", "2", "3", "4"],
    "arrows": [
        ("a", "0", "1"),
        ("b", "0", "2"),
        ("c", "0", "3"),
        ("d", "1", "4"),
    ],
    "mono": [],
    "bi": [],
}

LOLLIPOP = {
    "vertices": ["1", "2"],
    "arrows": [("a", "1", "2"), ("x", "2", "2")],
    "mono": [["a", "x"], ["x", "x", "x"]],
    "bi": [],
}

CROSSING = {
    "vertices": ["0", "1", "2", "3", "4"],
    "arrows": [
        ("a", "1", "0"),
        ("b", "2", "0"),
        ("c", "0", "3"),
        ("d", "0", "4"),
    ],
    "mono": [["a", "d"], ["b", "c"]],
    "bi": [],
}

BOWTIE = {
    "vertices": ["1", "2", "3"],
    "arrows": [
        ("a1", "1", "3"),
        ("a2", "2", "3"),
        ("a3", "3", "1"),
        ("a4", "3", "2"),
    ],
    "mono": [["a1", "a4"], ["a2", "a3"], ["a3", "a1"], ["a4", "a2"]],
    "bi": [],
}


def source_extension(config: dict, vertex: str, module_kind: str) -> dict:
    """Bound-quiver presentation of A[P_vertex] or A[S_vertex]."""
    if "star" in config["vertices"]:
        raise ValueError("the reserved source name 'star' is already present")
    arrow = "new"
    mono = [list(path) for path in config.get("mono", [])]
    if module_kind == "simple":
        mono.extend(
            [arrow, label]
            for label, source, _target in config["arrows"]
            if source == vertex
        )
    elif module_kind != "projective":
        raise ValueError(module_kind)
    return {
        "vertices": list(config["vertices"]) + ["star"],
        "arrows": list(config["arrows"]) + [(arrow, "star", vertex)],
        "mono": mono,
        "bi": [(list(left), list(right)) for left, right in config.get("bi", [])],
    }


FINITE_CASES = {
    "A3_fork_S2": {
        "description": "A3 fork extended by the central simple; hereditary D4",
        "base": "A3_fork",
        "module": "S_2",
        "config": source_extension(A3_FORK, "2", "simple"),
        "certificate": "hereditary Dynkin D4",
    },
    "D4_S0": {
        "description": "D4 source-center simple-injective extension",
        "base": "D4",
        "module": "S_0",
        "config": source_extension(D4, "0", "simple"),
        "certificate": "radical-square-zero; nontrivial separated components D4 and A2",
    },
    "D4_S1": {
        "description": "D4 leaf-simple extension; hereditary D5",
        "base": "D4",
        "module": "S_1=P_1",
        "config": source_extension(D4, "1", "simple"),
        "certificate": "hereditary Dynkin D5",
    },
    "lollipop_P1": {
        "description": "lollipop projective-tail extension",
        "base": "lollipop",
        "module": "P_1",
        "config": source_extension(LOLLIPOP, "1", "projective"),
        "certificate": "representation-finite monomial string algebra with no band",
    },
    "crossing_P1": {
        "description": "crossing projective-tail extension",
        "base": "crossing",
        "module": "P_1",
        "config": source_extension(CROSSING, "1", "projective"),
        "certificate": "representation-finite monomial string algebra with no band",
    },
    "bowtie_P1": {
        "description": "bowtie projective-tail extension",
        "base": "bowtie",
        "module": "P_1",
        "config": source_extension(BOWTIE, "1", "projective"),
        "certificate": "representation-finite monomial string algebra with no band",
    },
}

BASES = {
    "A3_fork": A3_FORK,
    "D4": D4,
    "D5": D5,
    "lollipop": LOLLIPOP,
    "crossing": CROSSING,
    "bowtie": BOWTIE,
}


WALLS = {
    "D4_P0": {
        "description": "the unique Q singleton cone of size 5, P_0=(1,1,1,1)",
        "config": source_extension(D4, "0", "projective"),
        "structural_obstruction": "underlying quiver is affine D4 (four-arm star)",
    },
    "D4_highest_root": {
        "description": "the unique S singleton cone of size 4, H=(2,1,1,1)",
        "config": {
            "vertices": ["0", "1", "2", "3", "star"],
            "arrows": list(D4["arrows"])
            + [("u", "star", "0"), ("v", "star", "0")],
            "mono": [["v", "a"], ["u", "b"]],
            "bi": [(["u", "c"], ["v", "c"])],
        },
        "structural_obstruction": "killing the three leaves gives the Kronecker algebra on star=>0",
    },
    "lollipop_P2": {
        "description": "lollipop projective P_2=(0,3)",
        "config": source_extension(LOLLIPOP, "2", "projective"),
        "structural_obstruction": "QPA Bongartz test certifies infinite type",
    },
    "lollipop_N13": {
        "description": "largest lollipop Q-cone module N=(1,3)",
        "config": {
            "vertices": ["1", "2", "star"],
            "arrows": [
                ("a", "1", "2"),
                ("x", "2", "2"),
                ("u", "star", "1"),
                ("v", "star", "2"),
            ],
            "mono": [["a", "x"], ["x", "x", "x"]],
            "bi": [(["u", "a"], ["v", "x", "x"])],
        },
        "structural_obstruction": "QPA Bongartz test certifies infinite type",
    },
}


def convolution(left: list[int], right: list[int]) -> list[int]:
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def string_certificate(config: dict) -> dict:
    vertices = {name: index + 1 for index, name in enumerate(config["vertices"])}
    normalized = {
        "vertices": len(vertices),
        "arrows": [
            {"name": label, "source": vertices[source], "target": vertices[target]}
            for label, source, target in config["arrows"]
        ],
        "relations": [{"path": list(path)} for path in config.get("mono", [])],
    }
    if config.get("bi"):
        return {"supported": False, "reason": "binomial relation present"}
    return monomial_string_certificate(normalized)


def profile_or_fail(config: dict, want_sub: bool, timeout: int) -> tuple[list[int], list[int] | None]:
    quotient, submodule, error = profiles(config, want_sub=want_sub, timeout=timeout)
    if error is not None or quotient is None:
        raise RuntimeError(error or "profile computation returned no quotient profile")
    return quotient, submodule


def finite_type_status(config: dict, timeout: int) -> tuple[str, str]:
    setup = gap_program(config).split("mods :=", 1)[0]
    program = (
        setup
        + 'answer := IsFiniteTypeAlgebra(A);; Print("TYPESTATUS ", answer, "\\n");\nQUIT;'
    )
    status, output = run_gap_program(program, timeout)
    if status != "ok":
        raise RuntimeError(f"finite-type diagnostic failed: {status}: {output[-500:]}")
    answer = next(
        (line.split()[1] for line in output.splitlines() if line.startswith("TYPESTATUS ")),
        None,
    )
    if answer is None:
        raise RuntimeError(f"finite-type status missing: {output[-500:]}")
    diagnostic = "\n".join(line for line in output.splitlines() if not line.startswith("TYPESTATUS "))
    return answer, diagnostic


def run(timeout: int) -> dict:
    base_profiles: dict[str, list[int]] = {}

    def base_profile(name: str) -> list[int]:
        if name not in base_profiles:
            quotient, submodule = profile_or_fail(BASES[name], True, timeout)
            if quotient != submodule:
                raise AssertionError(f"base OP control failed on {name}")
            base_profiles[name] = quotient
        return base_profiles[name]

    rows = []
    for name, spec in FINITE_CASES.items():
        quotient, submodule = profile_or_fail(spec["config"], True, timeout)
        # `profiles(..., want_sub=False)` currently exposes a scoping bug in
        # the shared oracle, so compute and discard the opposite Sub profile.
        opposite, _ = profile_or_fail(op_cfg(spec["config"]), True, timeout)
        cert = string_certificate(spec["config"])
        row = {
            "case": name,
            "description": spec["description"],
            "base": spec["base"],
            "module": spec["module"],
            "config": spec["config"],
            "representation_finite_certificate": spec["certificate"],
            "string_certificate": cert,
            "module_count": len(quotient) - 1,
            "closed_set_count": sum(quotient),
            "quotient_profile": quotient,
            "submodule_profile": submodule,
            "opposite_quotient_profile": opposite,
            "triple_match": quotient == submodule == opposite,
            "rank_palindromic": quotient == list(reversed(quotient)),
        }
        if name == "A3_fork_S2":
            row["prediction"] = "profile equals hereditary D4"
            row["prediction_holds"] = quotient == base_profile("D4")
        elif name == "D4_S0":
            row["prediction"] = "[3]_q times D4 (simple-injective compensation theorem)"
            row["prediction_holds"] = quotient == convolution(base_profile("D4"), [1, 1, 1])
        elif name == "D4_S1":
            row["prediction"] = "profile equals hereditary D5"
            row["prediction_holds"] = quotient == base_profile("D5")
        elif name == "lollipop_P1":
            row["prediction"] = "[6]_q times the lollipop profile"
            row["prediction_holds"] = quotient == convolution(base_profile("lollipop"), [1] * 6)
        else:
            row["prediction"] = None
            row["prediction_holds"] = None
        if not row["triple_match"]:
            raise AssertionError(f"OP mismatch found in selected finite case {name}")
        if row["prediction_holds"] is False:
            raise AssertionError(f"predicted control failed in {name}")
        if "string algebra" in spec["certificate"]:
            if not cert.get("representation_finite_by_string_no_band"):
                raise AssertionError(f"string/no-band certificate failed in {name}: {cert}")
            if cert.get("string_module_count") != row["module_count"]:
                raise AssertionError(f"string count and QPA list disagree in {name}")
        rows.append(row)

    wall_rows = []
    for name, spec in WALLS.items():
        status, diagnostic = finite_type_status(spec["config"], timeout)
        if status != "false":
            raise AssertionError(f"expected infinite-type wall was not certified in {name}: {status}")
        wall_rows.append(
            {
                "case": name,
                "description": spec["description"],
                "config": spec["config"],
                "finite_type_status": status,
                "structural_obstruction": spec["structural_obstruction"],
                "qpa_diagnostic": diagnostic,
            }
        )

    return {
        "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "module_convention": "right modules",
        "quotient_convention": "quotients of direct sums via full trace",
        "submodule_convention": "submodules of direct sums via independent joint kernels",
        "statement": "six selected representation-finite one-point extensions triple-match; four natural marked amplifiers are representation-infinite",
        "finite_cases": rows,
        "infinite_type_walls": wall_rows,
        "base_profiles": base_profiles,
    }


def markdown(payload: dict, command: str) -> str:
    lines = [
        "# One-point-extension amplifier: selected exact controls",
        "",
        f"Date: `{payload['created_at']}`",
        "Field: `GF(2)` (field-independence unchecked). Right modules.",
        "Quotient closure uses the full trace of direct sums; Sub uses the independent joint-kernel computation.",
        f"Command: `{command}`",
        "",
        "## Representation-finite extensions",
        "",
        "| case | module | #ind | #closed | palindromic | Q=S=Q(op) | prediction |",
        "|---|---|---:|---:|---|---|---|",
    ]
    for row in payload["finite_cases"]:
        prediction = row["prediction"] or "none"
        if row["prediction_holds"] is not None:
            prediction += f" ({'PASS' if row['prediction_holds'] else 'FAIL'})"
        lines.append(
            f"| `{row['case']}` | `{row['module']}` | {row['module_count']} | "
            f"{row['closed_set_count']} | {row['rank_palindromic']} | "
            f"{'MATCH' if row['triple_match'] else '**MISMATCH**'} | {prediction} |"
        )
    lines += ["", "Exact profiles:", ""]
    for row in payload["finite_cases"]:
        lines.append(f"- `{row['case']}`: `{row['quotient_profile']}`")
    lines += [
        "",
        "The monomial string cases carry an independent string/no-band certificate and exact string-module count in the JSON.",
        "The remaining finite cases are hereditary Dynkin or radical-square-zero with Dynkin separated quiver.",
        "",
        "## Natural marked amplifiers outside finite type",
        "",
        "| case | marked module | finite type | obstruction |",
        "|---|---|---|---|",
    ]
    for row in payload["infinite_type_walls"]:
        lines.append(
            f"| `{row['case']}` | {row['description']} | `{row['finite_type_status']}` | "
            f"{row['structural_obstruction']} |"
        )
    lines += [
        "",
        "The D4 rows are structural: the Q exceptional point produces affine D4, while the S exceptional point has a Kronecker quotient.",
        "For the two lollipop rows, QPA's Bongartz test returns `false`, a sufficient infinite-type certificate.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-json", type=Path, required=True)
    parser.add_argument("--out-md", type=Path, required=True)
    parser.add_argument("--timeout", type=int, default=900)
    args = parser.parse_args()
    payload = run(args.timeout)
    command = (
        "bash tools/uv-run python experiments/op-invariance/one_point_extension_amplifier_probe.py "
        f"--out-json {args.out_json} --out-md {args.out_md} --timeout {args.timeout}"
    )
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n")
    args.out_md.write_text(markdown(payload, command))


if __name__ == "__main__":
    main()
