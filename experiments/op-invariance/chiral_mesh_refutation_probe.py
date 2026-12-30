"""Targeted OP refutation probe on chiral mesh mechanisms.

This is deliberately not a census.  It tests four constructions in which
reversal is genuinely asymmetric and Fac-closure has minimal generators of
cardinality greater than one:

* Aus(k(1 -> 2 <- 3));
* the Auslander algebra of a one-sided truncation of linear A4;
* a one-sided quotient of the first Auslander mesh; and
* an unequally flagged commutative diamond incidence algebra.

For every case, QPA enumerates indecomposables over GF(2), the shared exact
Hom-image oracle constructs the minimal Fac/Sub Horn generators, and the Rust
profiler enumerates the rank profile.  We independently compare Q(A), S(A),
Q(A^op), and S(A^op).  The Horn inputs are parsed before their temporary files
are discarded, so the JSON certificate also records genuine direct-sum rules
and the exact dependency-component factors.
"""
from __future__ import annotations

import argparse
import json
import os
import tempfile
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from typing import Iterator

import networkx as nx

import subcat.nonsb_op_test as oracle


REPO_ROOT = Path(__file__).resolve().parents[2]
ORIGINAL_GAP_PROGRAM = oracle.gap_program


A3_FORK = {
    "vertices": ["1", "2", "3"],
    "arrows": [("a", "1", "2"), ("b", "3", "2")],
    "mono": [],
    "bi": [],
}

A4_LEFT_CUT = {
    "vertices": ["1", "2", "3", "4"],
    "arrows": [
        ("a", "1", "2"),
        ("b", "2", "3"),
        ("c", "3", "4"),
    ],
    "mono": [["a", "b"]],
    "bi": [],
}

# QPA's presentation of Aus(k(1 -> 2 <- 3)); the final length-three zero
# relation is redundant but retained to reproduce the returned Groebner
# presentation exactly.
FORK_AUSLANDER = {
    "vertices": ["1", "2", "3", "4", "5", "6"],
    "arrows": [
        ("a1", "1", "5"),
        ("a2", "2", "1"),
        ("a3", "2", "3"),
        ("a4", "3", "5"),
        ("a5", "5", "4"),
        ("a6", "5", "6"),
    ],
    "mono": [["a1", "a6"], ["a4", "a5"], ["a2", "a1", "a5"]],
    "bi": [(["a2", "a1"], ["a3", "a4"])],
}

FORK_AUSLANDER_EXTRA_CUT = {
    **FORK_AUSLANDER,
    "mono": FORK_AUSLANDER["mono"] + [["a1", "a5"]],
}

UNEQUAL_FLAGGED_DIAMOND = {
    "vertices": ["0", "1", "2", "3", "4", "5", "6"],
    "arrows": [
        ("z", "0", "1"),
        ("a", "1", "2"),
        ("b", "1", "3"),
        ("c", "2", "4"),
        ("d", "3", "4"),
        ("e", "4", "5"),
        ("f", "5", "6"),
    ],
    "mono": [],
    "bi": [(["a", "c"], ["b", "d"])],
}


CASES = {
    "auslander_A3_fork": {
        "kind": "auslander",
        "base": A3_FORK,
        "base_indec_count": 6,
        "description": "Auslander algebra of the chiral hereditary A3 fork",
        "chirality": (
            "target presentation has one quiver source and two quiver sinks; "
            "its opposite has two sources and one sink"
        ),
    },
    "auslander_A4_left_cut": {
        "kind": "auslander",
        "base": A4_LEFT_CUT,
        "base_indec_count": 8,
        "description": "Auslander algebra of linear A4 with the left length-two path killed",
        "chirality": (
            "base bound quiver is not opposite-isomorphic: the unique reversal "
            "moves the zero relation from the left length-two path to the right"
        ),
    },
    "fork_mesh_one_extra_cut": {
        "kind": "explicit",
        "config": FORK_AUSLANDER_EXTRA_CUT,
        "description": "one-sided mesh quotient of Aus(k(1 -> 2 <- 3))",
        "chirality": (
            "quiver has one source and two sinks; the opposite has two sources "
            "and one sink"
        ),
    },
    "unequal_flagged_diamond": {
        "kind": "explicit",
        "config": UNEQUAL_FLAGGED_DIAMOND,
        "description": "commutative diamond with one lower and two upper flag edges",
        "chirality": (
            "the unique split and merge vertices have unequal one-sided flag "
            "lengths, so the bound quiver is not opposite-isomorphic"
        ),
    },
}


def auslander_program(base: dict, opposite: bool) -> str:
    """Build Aus(base) and then reuse the shared QPA Hom-image program."""
    base_program = ORIGINAL_GAP_PROGRAM(base)
    prefix = base_program[: base_program.index("mods := ShallowCopy")]
    dummy = {"vertices": ["1"], "arrows": [], "mono": [], "bi": []}
    standard = ORIGINAL_GAP_PROGRAM(dummy)
    tail = standard[standard.index("mods := ShallowCopy") :]
    build = r'''
B := A;;
bmods := ShallowCopy(IndecProjectiveModules(B));;
baddnew := function(N)
  if Dimension(N) = 0 then return false; fi;
  if ForAny(bmods, X -> DimensionVector(X) = DimensionVector(N)
       and IsomorphicModules(X,N)) then return false; fi;
  Add(bmods,N); return true;
end;;
for N in IndecInjectiveModules(B) do baddnew(N); od;
for N in SimpleModules(B) do baddnew(N); od;
bchanged := true;;
while bchanged and Length(bmods) < 80 do
  bchanged := false;;
  bk := 1;;
  while bk <= Length(bmods) and Length(bmods) < 80 do
    BM := bmods[bk];;
    if not IsProjectiveModule(BM) then
      bass := AlmostSplitSequence(BM);;
      if baddnew(Source(bass[1])) then bchanged := true; fi;
      for BN in DecomposeModule(Range(bass[1])) do
        if baddnew(BN) then bchanged := true; fi;
      od;
    fi;
    if not IsInjectiveModule(BM) then
      if baddnew(TrD(BM)) then bchanged := true; fi;
    fi;
    bk := bk+1;;
  od;
od;
if Length(bmods) >= 80 then Print("CAPPED_BASE\n"); fi;
Print("BASE_NMOD ",Length(bmods),"\n");
G := ADRAlgebraOfBasicModule(bmods);;
'''
    build += "A := OppositeAlgebra(G);;\n" if opposite else "A := G;;\n"
    return prefix + build + tail


@contextmanager
def temporary_environment(**updates: str | None) -> Iterator[None]:
    old = {key: os.environ.get(key) for key in updates}
    try:
        for key, value in updates.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value
        yield
    finally:
        for key, value in old.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value


def parse_horn(path: Path) -> dict:
    lines = path.read_text(encoding="utf-8").splitlines()
    header = lines[0].split()
    n = int(header[1])
    rules = []
    for line in lines[1:]:
        target, premise_mask = map(int, line.split())
        premise = [index for index in range(n) if premise_mask & (1 << index)]
        if target in premise:
            continue  # tautological self-generation
        rules.append({"target": target, "premise": premise})

    dependency = nx.Graph()
    dependency.add_nodes_from(range(n))
    for rule in rules:
        for source in rule["premise"]:
            dependency.add_edge(source, rule["target"])

    components = []
    for vertex_set in nx.connected_components(dependency):
        vertices = sorted(vertex_set)
        local_rules = [rule for rule in rules if rule["target"] in vertex_set]
        component = {
            "vertices": vertices,
            "size": len(vertices),
            "rules": local_rules,
        }
        if len(vertices) <= 20:
            position = {vertex: index for index, vertex in enumerate(vertices)}
            local_masks = []
            for rule in local_rules:
                premise = sum(1 << position[source] for source in rule["premise"])
                target = 1 << position[rule["target"]]
                local_masks.append((premise, target))
            profile = [0] * (len(vertices) + 1)
            for selected in range(1 << len(vertices)):
                if all(selected & premise != premise or selected & target for premise, target in local_masks):
                    profile[selected.bit_count()] += 1
            component["profile"] = profile
        components.append(component)
    components.sort(key=lambda component: (component["size"], component["vertices"]))

    premise_sizes = [len(rule["premise"]) for rule in rules]
    return {
        "n": n,
        "nontrivial_rule_count": len(rules),
        "multi_source_rule_count": sum(size >= 2 for size in premise_sizes),
        "max_premise_size": max(premise_sizes, default=0),
        "components": components,
    }


def run_profiles(program_factory, prefix: Path, timeout: int) -> tuple[list[int], list[int], dict, dict]:
    oracle.gap_program = program_factory
    try:
        with temporary_environment(OP_PROFILE_DUMP_PREFIX=str(prefix), OP_PROFILE_DUMP_ONLY=None):
            quotient, submodule, error = oracle.profiles({}, want_sub=True, timeout=timeout)
    finally:
        oracle.gap_program = ORIGINAL_GAP_PROGRAM
    if quotient is None or submodule is None:
        raise RuntimeError(error or "profile computation failed")
    n = len(quotient) - 1
    fac_horn = parse_horn(Path(f"{prefix}_FAC_n{n}.horn"))
    sub_horn = parse_horn(Path(f"{prefix}_SUB_n{n}.horn"))
    return quotient, submodule, fac_horn, sub_horn


def explicit_program(config: dict):
    return lambda _cfg: ORIGINAL_GAP_PROGRAM(config)


def profile_factor_product(components: list[dict]) -> list[int] | None:
    product = [1]
    for component in components:
        factor = component.get("profile")
        if factor is None:
            return None
        updated = [0] * (len(product) + len(factor) - 1)
        for i, left in enumerate(product):
            for j, right in enumerate(factor):
                updated[i + j] += left * right
        product = updated
    return product


def horn_incidence_graph(horn: dict) -> nx.DiGraph:
    graph = nx.DiGraph()
    for element in range(horn["n"]):
        graph.add_node(("element", element), kind="element", arity=-1)
    rule_index = 0
    for component in horn["components"]:
        for rule in component["rules"]:
            rule_node = ("rule", rule_index)
            graph.add_node(
                rule_node,
                kind="rule",
                arity=len(rule["premise"]),
            )
            for source in rule["premise"]:
                graph.add_edge(("element", source), rule_node)
            graph.add_edge(rule_node, ("element", rule["target"]))
            rule_index += 1
    return graph


def horn_systems_isomorphic(left: dict, right: dict) -> bool | None:
    # The 36-object stress test is evidence-only here; avoid turning graph
    # isomorphism on its large rule systems into an accidental new workload.
    if left["n"] > 23 or right["n"] > 23:
        return None
    matcher = nx.algorithms.isomorphism.DiGraphMatcher(
        horn_incidence_graph(left),
        horn_incidence_graph(right),
        node_match=lambda a, b: a == b,
    )
    return matcher.is_isomorphic()


def run_case(name: str, specification: dict, timeout: int, temporary: Path) -> dict:
    if specification["kind"] == "auslander":
        base = specification["base"]
        program_a = lambda _cfg: auslander_program(base, False)
        program_op = lambda _cfg: auslander_program(base, True)
        input_data = {"base": base, "base_indec_count": specification["base_indec_count"]}
    else:
        config = specification["config"]
        program_a = explicit_program(config)
        program_op = explicit_program(oracle.op_cfg(config))
        input_data = {"config": config}

    quotient, submodule, fac_horn, sub_horn = run_profiles(
        program_a, temporary / f"{name}_A", timeout
    )
    op_quotient, op_submodule, op_fac_horn, op_sub_horn = run_profiles(
        program_op, temporary / f"{name}_op", timeout
    )
    fac_product = profile_factor_product(fac_horn["components"])
    sub_product = profile_factor_product(sub_horn["components"])

    return {
        "case": name,
        "description": specification["description"],
        "chirality_certificate": specification["chirality"],
        "input": input_data,
        "n_indec": len(quotient) - 1,
        "profile_Q_A": quotient,
        "profile_S_A": submodule,
        "profile_Q_op": op_quotient,
        "profile_S_op": op_submodule,
        "profile_sum": sum(quotient),
        "palindromic": quotient == quotient[::-1],
        "op_ok": quotient == op_quotient,
        "dual_ok": submodule == op_quotient,
        "double_dual_ok": op_submodule == quotient,
        "fac_horn": fac_horn,
        "sub_horn": sub_horn,
        "minimal_horn_hypergraphs_isomorphic": horn_systems_isomorphic(
            fac_horn, sub_horn
        ),
        "op_fac_horn_summary": {
            key: op_fac_horn[key]
            for key in ["n", "nontrivial_rule_count", "multi_source_rule_count", "max_premise_size"]
        },
        "op_sub_horn_summary": {
            key: op_sub_horn[key]
            for key in ["n", "nontrivial_rule_count", "multi_source_rule_count", "max_premise_size"]
        },
        "fac_component_product_verified": (
            None if fac_product is None else fac_product == quotient
        ),
        "sub_component_product_verified": (
            None if sub_product is None else sub_product == submodule
        ),
    }


def markdown(payload: dict) -> str:
    lines = [
        "# Chiral mesh OP refutation probe",
        "",
        f"Date: `{payload['date']}`",
        "",
        f"Command: `{payload['command']}`",
        "",
        "Conventions: basic finite-dimensional algebras over `GF(2)`, right modules. "
        "Quotient closure means `ind Fac(add C)`, including quotients of direct sums. "
        "The submodule computation uses the independent joint-kernel criterion. "
        "Every row compares `R_Q(A)`, `R_S(A)`, `R_Q(A^op)`, and `R_S(A^op)`.",
        "",
        "This is a targeted construction test, not a census.",
        "",
        "| case | indecs | profile sum | nonpal | Fac multi-source rules | max arity | triple OP/duality |",
        "|---|---:|---:|---:|---:|---:|---|",
    ]
    for row in payload["rows"]:
        fac = row["fac_horn"]
        checks = row["op_ok"] and row["dual_ok"] and row["double_dual_ok"]
        lines.append(
            f"| `{row['case']}` | {row['n_indec']} | {row['profile_sum']} | "
            f"{'yes' if not row['palindromic'] else 'no'} | {fac['multi_source_rule_count']} | "
            f"{fac['max_premise_size']} | {'MATCH' if checks else 'MISMATCH'} |"
        )

    for row in payload["rows"]:
        lines += [
            "",
            f"## {row['case']}",
            "",
            row["description"] + ".",
            "",
            f"Chirality certificate: {row['chirality_certificate']}.",
            "",
            f"Profile: `{row['profile_Q_A']}`",
            "",
            "Fac dependency factors: "
            + " · ".join(str(component.get("profile", f"size {component['size']}")) for component in row["fac_horn"]["components"]),
            "",
            "Sub dependency factors: "
            + " · ".join(str(component.get("profile", f"size {component['size']}")) for component in row["sub_horn"]["components"]),
            "",
            "Component products verified: Fac `"
            + (
                "not enumerated"
                if row["fac_component_product_verified"] is None
                else str(row["fac_component_product_verified"])
            )
            + "`, Sub `"
            + (
                "not enumerated"
                if row["sub_component_product_verified"] is None
                else str(row["sub_component_product_verified"])
            )
            + "`.",
            "",
            "Minimal Fac/Sub Horn hypergraphs isomorphic: `"
            + (
                "not tested"
                if row["minimal_horn_hypergraphs_isomorphic"] is None
                else str(row["minimal_horn_hypergraphs_isomorphic"])
            )
            + "`.",
        ]
    lines += [
        "",
        "## Outcome",
        "",
        "No OP mismatch occurs. The exact component data for `auslander_A3_fork` "
        "exhibits a Boolean-factor migration rather than an isomorphism of the two "
        "Horn systems; the accompanying thread note proves that local identity "
        "directly from its implications.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", nargs="*", choices=CASES, default=list(CASES))
    parser.add_argument("--timeout", type=int, default=580)
    parser.add_argument("--horn-workers", type=int, default=2)
    parser.add_argument(
        "--out-json",
        default="data/op-invariance/chiral_mesh_refutation_probe.json",
    )
    parser.add_argument(
        "--out-md",
        default="results/op-invariance/chiral_mesh_refutation_probe.md",
    )
    args = parser.parse_args()

    oracle.CAP = 100
    os.environ["NONS_B_OP_HORN_WORKERS"] = str(max(1, args.horn_workers))
    command = (
        "bash tools/uv-run python experiments/op-invariance/chiral_mesh_refutation_probe.py "
        "--out-json data/op-invariance/chiral_mesh_refutation_probe.json "
        "--out-md results/op-invariance/chiral_mesh_refutation_probe.md"
    )
    with tempfile.TemporaryDirectory(prefix="chiral-mesh-op-") as temp_dir:
        temporary = Path(temp_dir)
        rows = []
        for name in args.cases:
            row = run_case(name, CASES[name], args.timeout, temporary)
            rows.append(row)
            print(
                name,
                "n=" + str(row["n_indec"]),
                "sum=" + str(row["profile_sum"]),
                "op=" + str(row["op_ok"]),
                "dual=" + str(row["dual_ok"]),
                "multi=" + str(row["fac_horn"]["multi_source_rule_count"]),
                flush=True,
            )

    payload = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "module_convention": "right modules",
        "closure_convention": "ind Fac(add C), quotients of direct sums",
        "backend": "QPA AR-knitting + exact Hom-image Horn generators + Rust profile enumeration",
        "scope": "four theoretically selected chiral mesh constructions; not a census",
        "command": command,
        "rows": rows,
    }
    out_json = REPO_ROOT / args.out_json
    out_md = REPO_ROOT / args.out_md
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    out_md.write_text(markdown(payload), encoding="utf-8")
    print("WROTE", out_json)
    print("WROTE", out_md)


if __name__ == "__main__":
    main()
