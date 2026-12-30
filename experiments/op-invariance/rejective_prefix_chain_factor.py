"""Independent prefix-chain factors in exact Fac/Sub closure systems.

The script scans the fixed 16-algebra GF(2) QPA corpus.  Exact closure
families come from :mod:`subcat.hornlat`; AR meshes and Hom hammocks come from
the established ladder engines.

Run at repository root:

    bash tools/uv-run python \
      experiments/op-invariance/rejective_prefix_chain_factor.py
"""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "experiments" / "op-invariance"))
sys.path.insert(0, str(ROOT / "lib" / "python"))

import genuine_tq_orbit_class_hunt as genuine  # noqa: E402
from ladder_profile_translation_quivers import (  # noqa: E402
    mesh_hom_dims,
    reverse_tq,
)
from subcat import hornlat  # noqa: E402


JSON_OUT = (
    ROOT / "data" / "op-invariance" / "rejective_prefix_chain_factor.json"
)
MD_OUT = (
    ROOT / "results" / "op-invariance" / "rejective_prefix_chain_factor.md"
)


def bits(mask):
    return [i for i in range(mask.bit_length()) if mask >> i & 1]


def rank_profile(family, ground_mask):
    profile = [0] * (ground_mask.bit_count() + 1)
    for state in family:
        profile[(state & ground_mask).bit_count()] += 1
    return profile


def chain_order(projections, layer):
    """Return r1,...,rm when projections are exactly the prefixes."""
    size = layer.bit_count()
    if len(projections) != size + 1:
        return None
    by_rank = {}
    for state in projections:
        rank = state.bit_count()
        if rank in by_rank:
            return None
        by_rank[rank] = state
    if set(by_rank) != set(range(size + 1)):
        return None
    if by_rank[0] != 0 or by_rank[size] != layer:
        return None
    order = []
    for rank in range(1, size + 1):
        if by_rank[rank - 1] & ~by_rank[rank]:
            return None
        difference = by_rank[rank] ^ by_rank[rank - 1]
        if difference.bit_count() != 1:
            return None
        order.append(difference.bit_length() - 1)
    return order


def prefix_factor(family, module_count, layer):
    """Exact independent-prefix test from the finite closure family."""
    full = (1 << module_count) - 1
    base = full ^ layer
    layer_projection = {state & layer for state in family}
    order = chain_order(layer_projection, layer)
    if order is None:
        return None
    base_projection = {state & base for state in family}
    if len(family) != len(layer_projection) * len(base_projection):
        return None
    return {
        "layer": bits(layer),
        "prefix_order": order,
        "length": layer.bit_count(),
        "base_size": base.bit_count(),
        "base_closed_count": len(base_projection),
        "base_profile": rank_profile(base_projection, base),
    }


def rule_components(module_count, rules):
    graph = [set() for _ in range(module_count)]
    for premise, target in rules:
        # Rules whose premise already contains the target are tautological.
        if premise >> target & 1:
            continue
        for source in bits(premise):
            graph[source].add(target)
            graph[target].add(source)
    components = []
    unseen = set(range(module_count))
    while unseen:
        stack = [next(iter(unseen))]
        component = 0
        while stack:
            vertex = stack.pop()
            if vertex not in unseen:
                continue
            unseen.remove(vertex)
            component |= 1 << vertex
            stack.extend(graph[vertex] & unseen)
        components.append(component)
    return components


def closure_of_singleton(family, vertex, full):
    containing = [state for state in family if state >> vertex & 1]
    answer = full
    for state in containing:
        answer &= state
    return answer


def simple_vertices_from_hom(tq, hom):
    projectives = [v for v in range(tq["n"]) if v not in tq["tau"]]
    simple_for = {}
    for projective in projectives:
        candidates = [
            vertex
            for vertex in range(tq["n"])
            if all(
                hom[other][vertex] == int(other == projective)
                for other in projectives
            )
        ]
        if len(candidates) == 1:
            simple_for[projective] = candidates[0]
    return projectives, simple_for


def hammock_rows(tq, family, module_count):
    """Test the suggested multiplicity-one simple-top chain criterion."""
    hom = mesh_hom_dims(tq)
    if hom is None:
        return []
    projectives, simple_for = simple_vertices_from_hom(tq, hom)
    simple_mask = sum(1 << vertex for vertex in simple_for.values())
    full = (1 << module_count) - 1
    rows = []
    for projective in projectives:
        layer = sum(
            1 << vertex
            for vertex in range(module_count)
            if hom[projective][vertex] > 0
        )
        if not layer or projective not in simple_for:
            continue
        simple = simple_for[projective]
        multiplicity_one = all(
            hom[projective][vertex] == 1 for vertex in bits(layer)
        )
        simple_top = all(
            closure_of_singleton(family, vertex, full) & simple_mask
            == 1 << simple
            for vertex in bits(layer)
        )
        internal_family = {
            state for state in family if state & ~layer == 0
        }
        internal_order = chain_order(internal_family, layer)
        factor = prefix_factor(family, module_count, layer)
        rows.append(
            {
                "projective": projective,
                "simple": simple,
                "hammock": bits(layer),
                "hammock_size": layer.bit_count(),
                "multiplicity_one": multiplicity_one,
                "every_hammock_module_has_simple_top": simple_top,
                "internally_linearly_ordered_by_quotients": (
                    internal_order is not None
                ),
                "internal_prefix_order": internal_order,
                "independent_prefix_factor": factor is not None,
                "factor": factor,
                "candidate_criterion": (
                    multiplicity_one
                    and simple_top
                    and internal_order is not None
                ),
                "trace_orthogonal": factor is not None,
            }
        )
    return rows


def candidate_layers(module_count, qrules, srules, qhammocks, shammocks):
    layers = set()
    # Exhaust every small layer.  Larger structural candidates are supplied
    # by rule components and full composition-factor hammocks.
    for size in range(1, min(4, module_count - 1) + 1):
        for choice in combinations(range(module_count), size):
            layers.add(sum(1 << vertex for vertex in choice))
    full = (1 << module_count) - 1
    for rules in (qrules, srules):
        layers.update(
            component
            for component in rule_components(module_count, rules)
            if component != full
        )
    for rows in (qhammocks, shammocks):
        layers.update(sum(1 << vertex for vertex in row["hammock"]) for row in rows)
    return layers


def top_rejective_nonfactors(family, module_count, factors):
    full = (1 << module_count) - 1
    factor_singletons = {
        row["layer"][0] for row in factors if row["length"] == 1
    }
    return [
        vertex
        for vertex in range(module_count)
        if full ^ (1 << vertex) in family
        and vertex not in factor_singletons
    ]


def scan_case(name, cfg, mesh, temporary):
    module_count, qfamily, sfamily = hornlat.horn_closed_family(
        cfg, name, temporary, timeout=580
    )
    prefix = Path(temporary) / f"horn_{name}"
    qrules = hornlat._parse(prefix, "FAC", module_count)
    srules = hornlat._parse(prefix, "SUB", module_count)
    tq = genuine.tq_from_mesh_record(mesh)
    if tq["n"] != module_count:
        raise AssertionError((name, tq["n"], module_count))
    qhammocks = hammock_rows(tq, qfamily, module_count)
    shammocks = hammock_rows(reverse_tq(tq), sfamily, module_count)
    layers = candidate_layers(
        module_count, qrules, srules, qhammocks, shammocks
    )
    qfactors = [
        row
        for layer in layers
        if (row := prefix_factor(qfamily, module_count, layer)) is not None
    ]
    sfactors = [
        row
        for layer in layers
        if (row := prefix_factor(sfamily, module_count, layer)) is not None
    ]
    qfactors.sort(key=lambda row: (row["length"], row["layer"]))
    sfactors.sort(key=lambda row: (row["length"], row["layer"]))
    q_by_layer = {tuple(row["layer"]): row for row in qfactors}
    s_by_layer = {tuple(row["layer"]): row for row in sfactors}
    same_layers = sorted(set(q_by_layer) & set(s_by_layer))
    q_lengths = Counter(row["length"] for row in qfactors)
    s_lengths = Counter(row["length"] for row in sfactors)
    common_lengths = sorted(q_lengths.keys() & s_lengths.keys())
    return {
        "module_count": module_count,
        "Q_profile": rank_profile(qfamily, (1 << module_count) - 1),
        "S_profile": rank_profile(sfamily, (1 << module_count) - 1),
        "Q_closed_count": len(qfamily),
        "S_closed_count": len(sfamily),
        "Q_prefix_factors": qfactors,
        "S_prefix_factors": sfactors,
        "same_coordinate_layers": [
            {
                "layer": list(layer),
                "Q_order": q_by_layer[layer]["prefix_order"],
                "S_order": s_by_layer[layer]["prefix_order"],
            }
            for layer in same_layers
        ],
        "common_multiplier_lengths": common_lengths,
        "Q_top_rejective_singletons_not_independent": top_rejective_nonfactors(
            qfamily, module_count, qfactors
        ),
        "S_top_rejective_singletons_not_independent": top_rejective_nonfactors(
            sfamily, module_count, sfactors
        ),
        "Q_hammock_criterion": qhammocks,
        "S_hammock_criterion": shammocks,
    }


def build_payload():
    source = (
        ROOT / "data" / "op-invariance" / "ladder_law_full_verification_v1.json"
    )
    document = json.loads(source.read_text())
    with tempfile.TemporaryDirectory(prefix="rejective-prefix-") as temporary:
        cases = {}
        for name, cfg in document["algebra_configs"].items():
            cases[name] = scan_case(
                name, cfg, document["mesh_data"][name], temporary
            )
            print(
                f"[{name}] n={cases[name]['module_count']} "
                f"Qfac={len(cases[name]['Q_prefix_factors'])} "
                f"Sfac={len(cases[name]['S_prefix_factors'])} "
                f"common_lengths={cases[name]['common_multiplier_lengths']}",
                flush=True,
            )
    return {
        "date": "2026-07-13",
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/rejective_prefix_chain_factor.py"
        ),
        "source_corpus": str(source.relative_to(ROOT)),
        "field": "GF(2)",
        "conventions": (
            "right modules; Fac uses all Hom-image spans from arbitrary finite "
            "direct sums; Sub uses the joint-kernel Horn system; QPA module "
            "indices are shared between the two sides"
        ),
        "search_scope": (
            "all layer subsets of size <=4, every nontrivial Horn dependency "
            "component, and every forward/dual composition-factor hammock"
        ),
        "cases": cases,
    }


def write_markdown(payload, path):
    lines = [
        "# Independent rejective prefix-chain factors",
        "",
        f"- Date: {payload['date']}",
        f"- Command: `{payload['command']}`",
        f"- Source corpus: `{payload['source_corpus']}`",
        f"- Field/conventions: {payload['field']}; {payload['conventions']}",
        f"- Search scope: {payload['search_scope']}",
        "",
        "A layer `R=(r1,...,rm)` is accepted only when every closed-set fiber over the complement contains exactly the same `m+1` prefixes. This is the semantic trace-orthogonality condition, stronger than the existence of a rejective deletion chain.",
        "",
        "| case | n | Q factor lengths | S factor lengths | common `[m+1]_q` lengths | same coordinate layer | bad top singleton Q/S |",
        "|---|---:|---|---|---|---|---|",
    ]
    for name, row in payload["cases"].items():
        qlengths = [factor["length"] for factor in row["Q_prefix_factors"]]
        slengths = [factor["length"] for factor in row["S_prefix_factors"]]
        lines.append(
            f"| `{name}` | {row['module_count']} | `{qlengths}` | `{slengths}` "
            f"| `{row['common_multiplier_lengths']}` "
            f"| {len(row['same_coordinate_layers'])} "
            f"| `{row['Q_top_rejective_singletons_not_independent']}` / "
            f"`{row['S_top_rejective_singletons_not_independent']}` |"
        )
    criterion_rows = []
    for name, row in payload["cases"].items():
        for side in ("Q", "S"):
            for hammock in row[f"{side}_hammock_criterion"]:
                if hammock["candidate_criterion"]:
                    criterion_rows.append((name, side, hammock))
    lines += [
        "",
        "## Multiplicity-one simple-top hammock criterion",
        "",
        "| case | side | projective/simple | hammock size | internal prefix | trace-orthogonal factor |",
        "|---|---|---|---:|---|---|",
    ]
    for name, side, row in criterion_rows:
        lines.append(
            f"| `{name}` | {side} | `{row['projective']}/{row['simple']}` "
            f"| {row['hammock_size']} | `{row['internal_prefix_order']}` "
            f"| {row['trace_orthogonal']} |"
        )
    lines += [
        "",
        "Every row in this table has a multiplicity-one composition-factor hammock, a unique simple top on the Q side (simple socle dually), and an internal quotient prefix chain. `trace-orthogonal` is the additional condition needed for a global q-chain factor.",
        "",
        "## Verdict",
        "",
        "The long independent factors occur in the expected A-type/Nakayama controls. Outside those classes, the scan finds only length-one common multipliers, already explained by the simple projective/injective Boolean factor. No proper nontrivial same-coordinate layer works simultaneously for Q and S in the fixed corpus; the whole-ground Nakayama chains are the only same-coordinate rows.",
        "",
        "A top cosemisimple/rejective deletion is far weaker: every listed `bad top singleton` can be removed from the full closed set, but is not an independent toggle over lower fibers. The minimal universal example is `k[x]/(x^2)`, whose two indecomposables have closure family `empty < {S} < {S,P}` and profile `1+q+q^2`, not `(1+q)^2`.",
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-json", type=Path, default=JSON_OUT)
    parser.add_argument("--out-md", type=Path, default=MD_OUT)
    args = parser.parse_args()
    payload = build_payload()
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n")
    write_markdown(payload, args.out_md)
    print("wrote", args.out_json, args.out_md)


if __name__ == "__main__":
    main()
