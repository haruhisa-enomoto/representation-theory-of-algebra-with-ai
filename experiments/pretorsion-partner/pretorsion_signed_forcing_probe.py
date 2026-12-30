#!/usr/bin/env python3
"""Exact signed-congruence forcing from a retained finite PT census.

The computation uses canonical signed cover labels and propagates them through
all meet/join image intervals.  It is intended for structural discriminators,
not broad census generation; the default run covers the four retained
hereditary D4 orientation classes.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from datetime import datetime
from functools import cache

import numpy as np
from subcat.qpa_pipeline_lib import REPO_ROOT


ROOT = REPO_ROOT
OUTPUT = ROOT / "data/pretorsion-partner/pretorsion_signed_forcing_d4.json"
MARKDOWN = ROOT / "results/pretorsion-partner/pretorsion_signed_forcing_d4.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/pretorsion-partner/pretorsion_signed_forcing_probe.py"
)
DEFAULT_CASES = (
    "D4_0in_hereditary",
    "D4_1in_hereditary",
    "D4_2in_hereditary",
    "D4_3in_hereditary",
)
PATHS = (
    ROOT / "data/pretorsion_residual_qpa.json",
    ROOT / "data/pretorsion_residual_qpa_a5_linear.json",
    ROOT / "data/pretorsion-partner/pretorsion_census_dynkin_d.json",
)


def load_case(name: str) -> dict:
    for path in PATHS:
        for case in json.loads(path.read_text())["cases"]:
            if case["case"] == name:
                return case
    raise KeyError(name)


def bit_index(power: int) -> int:
    assert power > 0 and power & (power - 1) == 0, power
    return power.bit_length() - 1


def analyze(name: str, block_size: int = 32) -> dict:
    case = load_case(name)
    nmod = case["module_count"]
    universe = 1 << nmod
    q_masks = np.array(
        sorted(int(mask) for mask in case["partner_relation"]["phi_masks"]),
        dtype=np.uint16,
    )
    s_masks = np.array(
        sorted(int(mask) for mask in case["partner_relation"]["psi_masks"]),
        dtype=np.uint16,
    )
    nq, ns = len(q_masks), len(s_masks)
    assert nq == case["qclosed_count"] and ns == case["sclosed_count"]

    qid_by_mask = np.full(universe, -1, dtype=np.int16)
    sid_by_mask = np.full(universe, -1, dtype=np.int16)
    qid_by_mask[q_masks] = np.arange(nq, dtype=np.int16)
    sid_by_mask[s_masks] = np.arange(ns, dtype=np.int16)

    # Least closed supersets of arbitrary supports.
    q_join_id = np.empty(universe, dtype=np.int16)
    s_join_id = np.empty(universe, dtype=np.int16)
    full = universe - 1
    for mask in range(universe):
        q_closure = full
        for closed in q_masks:
            value = int(closed)
            if value & mask == mask:
                q_closure &= value
        s_closure = full
        for closed in s_masks:
            value = int(closed)
            if value & mask == mask:
                s_closure &= value
        q_join_id[mask] = qid_by_mask[q_closure]
        s_join_id[mask] = sid_by_mask[s_closure]
    assert np.all(q_join_id >= 0) and np.all(s_join_id >= 0)

    pair_masks = [
        (row["T_mask"], row["F_mask"])
        for row in case["pretorsion_pairs"]
    ]
    pair_ids = [
        (int(qid_by_mask[t]), int(sid_by_mask[f])) for t, f in pair_masks
    ]
    pair_ids.sort()
    nelem = len(pair_ids)
    elem_qid = np.array([q for q, _s in pair_ids], dtype=np.int16)
    elem_sid = np.array([s for _q, s in pair_ids], dtype=np.int16)
    elem_qmask = q_masks[elem_qid]
    elem_smask = s_masks[elem_sid]
    elem_index = np.full((nq, ns), -1, dtype=np.int16)
    elem_index[elem_qid, elem_sid] = np.arange(nelem, dtype=np.int16)
    assert np.all(elem_index[elem_qid, elem_sid] >= 0)

    by_q: dict[int, list[int]] = defaultdict(list)
    by_s: dict[int, list[int]] = defaultdict(list)
    for qid, sid in pair_ids:
        by_q[qid].append(sid)
        by_s[sid].append(qid)

    # Constrained minimum partners used in the global meet/join formulas.
    mp_f = np.full((nq, ns), -1, dtype=np.int16)
    for qid in range(nq):
        partners = by_q[qid]
        for seed_sid in range(ns):
            seed = int(s_masks[seed_sid])
            answer = full
            for sid in partners:
                mask = int(s_masks[sid])
                if mask & seed == seed:
                    answer &= mask
            answer_sid = int(sid_by_mask[answer])
            assert answer_sid in partners, (qid, seed_sid, answer)
            mp_f[qid, seed_sid] = answer_sid

    mp_t = np.full((ns, nq), -1, dtype=np.int16)
    for sid in range(ns):
        partners = by_s[sid]
        for seed_qid in range(nq):
            seed = int(q_masks[seed_qid])
            answer = full
            for qid in partners:
                mask = int(q_masks[qid])
                if mask & seed == seed:
                    answer &= mask
            answer_qid = int(qid_by_mask[answer])
            assert answer_qid in partners, (sid, seed_qid, answer)
            mp_t[sid, seed_qid] = answer_qid

    # PT covers.  Rank-one middle changes are covers in each graded
    # fixed-half partner lattice.
    edges: list[tuple[int, int, int]] = []
    plus_adj: dict[int, dict[int, list[tuple[int, int]]]] = defaultdict(
        lambda: defaultdict(list)
    )
    minus_adj: dict[int, dict[int, list[tuple[int, int]]]] = defaultdict(
        lambda: defaultdict(list)
    )
    for sid, qids in by_s.items():
        fmask = int(s_masks[sid])
        for q0 in qids:
            t0 = int(q_masks[q0])
            for q1 in qids:
                t1 = int(q_masks[q1])
                if q0 == q1 or t0 & t1 != t0:
                    continue
                diff = (t1 & fmask) & ~(t0 & fmask)
                if diff.bit_count() != 1:
                    continue
                label = bit_index(diff)
                low = int(elem_index[q0, sid])
                high = int(elem_index[q1, sid])
                edges.append((low, high, label))
                plus_adj[sid][q0].append((q1, 1 << label))
    for qid, sids in by_q.items():
        tmask = int(q_masks[qid])
        for s0 in sids:
            f0 = int(s_masks[s0])
            for s1 in sids:
                f1 = int(s_masks[s1])
                if s0 == s1 or f1 & f0 != f1:
                    continue
                diff = (tmask & f0) & ~(tmask & f1)
                if diff.bit_count() != 1:
                    continue
                label = nmod + bit_index(diff)
                low = int(elem_index[qid, s0])
                high = int(elem_index[qid, s1])
                edges.append((low, high, label))
                minus_adj[qid][s0].append((s1, 1 << label))

    # A fixed canonical saturated chain for every comparable pair in each
    # fixed-half lattice.  The outer rectangle then supplies a chain in
    # every PT interval.
    plus_path = np.zeros((ns, nq, nq), dtype=np.uint32)
    for sid, qids in by_s.items():
        memo: dict[tuple[int, int], int] = {}

        def plus_chain(q0: int, q1: int) -> int:
            if q0 == q1:
                return 0
            key = (q0, q1)
            if key in memo:
                return memo[key]
            target = int(q_masks[q1])
            for qn, label_bit in plus_adj[sid][q0]:
                candidate = int(q_masks[qn])
                if candidate & target == candidate:
                    answer = label_bit | plus_chain(qn, q1)
                    memo[key] = answer
                    return answer
            raise AssertionError(("missing plus chain", sid, q0, q1))

        for q0 in qids:
            t0 = int(q_masks[q0])
            for q1 in qids:
                t1 = int(q_masks[q1])
                if t0 & t1 == t0:
                    plus_path[sid, q0, q1] = plus_chain(q0, q1)

    minus_path = np.zeros((nq, ns, ns), dtype=np.uint32)
    for qid, sids in by_q.items():
        memo: dict[tuple[int, int], int] = {}

        def minus_chain(s0: int, s1: int) -> int:
            if s0 == s1:
                return 0
            key = (s0, s1)
            if key in memo:
                return memo[key]
            target = int(s_masks[s1])
            for sn, label_bit in minus_adj[qid][s0]:
                candidate = int(s_masks[sn])
                if target & candidate == target:
                    answer = label_bit | minus_chain(sn, s1)
                    memo[key] = answer
                    return answer
            raise AssertionError(("missing minus chain", qid, s0, s1))

        for s0 in sids:
            f0 = int(s_masks[s0])
            for s1 in sids:
                f1 = int(s_masks[s1])
                if f1 & f0 == f1:
                    minus_path[qid, s0, s1] = minus_chain(s0, s1)

    def interval_chain_mask(low: np.ndarray, high: np.ndarray) -> np.ndarray:
        lq = elem_qid[low]
        ls = elem_sid[low]
        hq = elem_qid[high]
        hs = elem_sid[high]
        assert np.all((q_masks[lq] & q_masks[hq]) == q_masks[lq])
        assert np.all((s_masks[hs] & s_masks[ls]) == s_masks[hs])
        return plus_path[ls, lq, hq] | minus_path[hq, ls, hs]

    # If an a-labelled cover is collapsed, compatibility with meet and join
    # collapses both image intervals.  Their saturated-chain labels are
    # therefore directly forced by a.  Theorem F identifies every cover of
    # one signed label with the same principal congruence, so scanning all
    # covers and taking transitive closure is exact.
    nlabels = 2 * nmod
    direct = [(1 << label) for label in range(nlabels)]
    edge_array = np.array(edges, dtype=np.int32)
    for start in range(0, len(edges), block_size):
        block = edge_array[start : start + block_size]
        low = block[:, 0]
        high = block[:, 1]

        # Meets with every z.
        meet_q_low = qid_by_mask[
            q_masks[elem_qid[low]][:, None] & elem_qmask[None, :]
        ]
        meet_q_high = qid_by_mask[
            q_masks[elem_qid[high]][:, None] & elem_qmask[None, :]
        ]
        meet_seed_low = s_join_id[
            s_masks[elem_sid[low]][:, None] | elem_smask[None, :]
        ]
        meet_seed_high = s_join_id[
            s_masks[elem_sid[high]][:, None] | elem_smask[None, :]
        ]
        meet_s_low = mp_f[meet_q_low, meet_seed_low]
        meet_s_high = mp_f[meet_q_high, meet_seed_high]
        meet_low = elem_index[meet_q_low, meet_s_low]
        meet_high = elem_index[meet_q_high, meet_s_high]
        assert np.all(meet_low >= 0) and np.all(meet_high >= 0)
        meet_labels = np.bitwise_or.reduce(
            interval_chain_mask(meet_low, meet_high), axis=1
        )

        # Joins with every z.
        join_s_low = sid_by_mask[
            s_masks[elem_sid[low]][:, None] & elem_smask[None, :]
        ]
        join_s_high = sid_by_mask[
            s_masks[elem_sid[high]][:, None] & elem_smask[None, :]
        ]
        join_seed_low = q_join_id[
            q_masks[elem_qid[low]][:, None] | elem_qmask[None, :]
        ]
        join_seed_high = q_join_id[
            q_masks[elem_qid[high]][:, None] | elem_qmask[None, :]
        ]
        join_q_low = mp_t[join_s_low, join_seed_low]
        join_q_high = mp_t[join_s_high, join_seed_high]
        join_low = elem_index[join_q_low, join_s_low]
        join_high = elem_index[join_q_high, join_s_high]
        assert np.all(join_low >= 0) and np.all(join_high >= 0)
        join_labels = np.bitwise_or.reduce(
            interval_chain_mask(join_low, join_high), axis=1
        )

        for label, meet_mask, join_mask in zip(
            block[:, 2], meet_labels, join_labels, strict=True
        ):
            direct[int(label)] |= int(meet_mask) | int(join_mask)

    forcing = direct.copy()
    changed = True
    while changed:
        changed = False
        for source in range(nlabels):
            closure = forcing[source]
            for target in range(nlabels):
                if closure & (1 << target):
                    closure |= forcing[target]
            if closure != forcing[source]:
                forcing[source] = closure
                changed = True

    collisions = []
    unseen = set(range(nlabels))
    while unseen:
        source = min(unseen)
        component = sorted(
            target
            for target in unseen
            if forcing[source] & (1 << target)
            and forcing[target] & (1 << source)
        )
        unseen.difference_update(component)
        if len(component) > 1:
            collisions.append(component)

    def label_name(label: int) -> str:
        sign = "+" if label < nmod else "-"
        module = label % nmod
        dim = "".join(str(x) for x in case["modules"][module]["dimension_vector"])
        return f"{sign}M{module + 1}[{dim}]"

    forcing_covers: dict[str, list[str]] = {}
    for source in range(nlabels):
        targets = [
            target
            for target in range(nlabels)
            if target != source and forcing[source] & (1 << target)
        ]
        covers = []
        for target in targets:
            if any(
                middle != target
                and forcing[middle] & (1 << target)
                for middle in targets
            ):
                continue
            covers.append(label_name(target))
        forcing_covers[label_name(source)] = covers

    lengths = [sum(module["dimension_vector"]) for module in case["modules"]]
    length_violations = []
    for source in range(nlabels):
        for target in range(nlabels):
            if source == target or not forcing[source] & (1 << target):
                continue
            if lengths[source % nmod] >= lengths[target % nmod]:
                length_violations.append([label_name(source), label_name(target)])

    same_module_cross_sign = {}
    for module in range(nmod):
        plus, minus = module, nmod + module
        relations = []
        if forcing[plus] & (1 << minus):
            relations.append("+forces-")
        if forcing[minus] & (1 << plus):
            relations.append("-forces+")
        same_module_cross_sign[label_name(plus)[1:]] = relations

    congruence_count = None
    if not collisions:
        upsets = [0] * nlabels
        for source, downset in enumerate(forcing):
            for target in range(nlabels):
                if downset & (1 << target):
                    upsets[target] |= 1 << source

        @cache
        def count_downsets(remaining: int) -> int:
            if not remaining:
                return 1
            point_bit = remaining & -remaining
            point = point_bit.bit_length() - 1
            exclude_point = remaining & ~upsets[point]
            include_point = remaining & ~forcing[point]
            return count_downsets(exclude_point) + count_downsets(include_point)

        congruence_count = count_downsets((1 << nlabels) - 1)

    principal_quotient_classes = []
    for source in range(nlabels):
        parent = list(range(nelem))
        size = [1] * nelem

        def find(point: int) -> int:
            while parent[point] != point:
                parent[point] = parent[parent[point]]
                point = parent[point]
            return point

        def union(left: int, right: int) -> None:
            left, right = find(left), find(right)
            if left == right:
                return
            if size[left] < size[right]:
                left, right = right, left
            parent[right] = left
            size[left] += size[right]

        collapsed_labels = forcing[source]
        for low, high, label in edges:
            if collapsed_labels & (1 << label):
                union(low, high)
        principal_quotient_classes.append(
            sum(1 for point in range(nelem) if find(point) == point)
        )

    return {
        "case": name,
        "elements": nelem,
        "covers": len(edges),
        "plus_covers": sum(1 for _x, _y, label in edges if label < nmod),
        "minus_covers": sum(1 for _x, _y, label in edges if label >= nmod),
        "signed_labels": nlabels,
        "collisions": [list(map(label_name, component)) for component in collisions],
        "strict_forcing_relations": sum(
            (mask.bit_count() - 1) for mask in forcing
        ),
        "congruence_count": congruence_count,
        "strict_length_monotonicity": not length_violations,
        "length_violations": length_violations,
        "same_module_cross_sign": same_module_cross_sign,
        "forcing_covers": forcing_covers,
        "labels": [
            {
                "id": label,
                "name": label_name(label),
                "sign": "+" if label < nmod else "-",
                "module_index": label % nmod + 1,
                "dimension_vector": case["modules"][label % nmod][
                    "dimension_vector"
                ],
                "composition_length": lengths[label % nmod],
                "principal_quotient_classes": principal_quotient_classes[label],
                "directly_forces": [
                    target
                    for target in range(nlabels)
                    if direct[label] & (1 << target)
                ],
                "forces": [
                    target
                    for target in range(nlabels)
                    if forcing[label] & (1 << target)
                ],
                "forcing_covers": [
                    target
                    for target in range(nlabels)
                    if label_name(target) in forcing_covers[label_name(label)]
                ],
            }
            for label in range(nlabels)
        ],
        "forcing": {
            label_name(source): [
                label_name(target)
                for target in range(nlabels)
                if forcing[source] & (1 << target)
            ]
            for source in range(nlabels)
        },
        "direct": {
            label_name(source): [
                label_name(target)
                for target in range(nlabels)
                if direct[source] & (1 << target)
            ]
            for source in range(nlabels)
        },
    }


def assert_control_tables() -> None:
    expected = {
        "A2_hereditary": {
            "+M2[10]": {"+M3[11]", "-M3[11]"},
            "-M1[01]": {"+M3[11]", "-M3[11]"},
        },
        "A3_linear_hereditary": {
            "+M2[010]": {"+M3[011]", "+M6[111]", "-M3[011]", "-M6[111]"},
            "+M4[100]": {"+M5[110]", "+M6[111]", "-M5[110]", "-M6[111]"},
            "+M5[110]": {"+M6[111]", "-M6[111]"},
            "-M1[001]": {"+M3[011]", "+M6[111]", "-M3[011]", "-M6[111]"},
            "-M2[010]": {"+M5[110]", "+M6[111]", "-M5[110]", "-M6[111]"},
            "-M3[011]": {"+M6[111]", "-M6[111]"},
        },
    }
    for case_name, nontrivial in expected.items():
        result = analyze(case_name)
        strict = {
            source: set(targets) - {source}
            for source, targets in result["forcing"].items()
        }
        assert {source: targets for source, targets in strict.items() if targets} == nontrivial
        assert not result["collisions"]


def assert_op_duality(source: dict, target: dict, permutation: tuple[int, ...]) -> None:
    target_by_key = {
        (label["sign"], tuple(label["dimension_vector"])): label["id"]
        for label in target["labels"]
    }
    source_to_target = {}
    for label in source["labels"]:
        sign = "-" if label["sign"] == "+" else "+"
        dim = tuple(label["dimension_vector"][index] for index in permutation)
        source_to_target[label["id"]] = target_by_key[(sign, dim)]
    target_labels = {label["id"]: label for label in target["labels"]}
    for label in source["labels"]:
        mapped_source = source_to_target[label["id"]]
        mapped_forcing = {source_to_target[item] for item in label["forces"]}
        assert mapped_forcing == set(target_labels[mapped_source]["forces"])


def markdown_report(results: list[dict], generated_at: str) -> str:
    lines = [
        "# Signed forcing for hereditary `D4`",
        "",
        f"Generated: {generated_at}",
        "",
        f"Exact command: `{COMMAND}`",
        "",
        "All computations use the retained complete `GF(2)` pretorsion censuses.",
        "A forcing arrow means inclusion of principal cover congruences; the",
        "listed cover arrows are the transitive reductions.",
        "",
        "| case | `|PT|` | covers `+/-` | signed congruences | strict forcing relations | `|Con PT|` | collisions | strict length monotonicity |",
        "|---|---:|---:|---:|---:|---:|---:|---|",
    ]
    for result in results:
        lines.append(
            f"| {result['case']} | {result['elements']} | "
            f"{result['plus_covers']}/{result['minus_covers']} | "
            f"{result['signed_labels']} | {result['strict_forcing_relations']} | "
            f"{result['congruence_count']} | "
            f"{len(result['collisions'])} | "
            f"{'yes' if result['strict_length_monotonicity'] else 'no'} |"
        )
    lines += [
        "",
        "In every orientation all 24 signed labels are distinct, no `+M` and",
        "`-M` are comparable, and every strict forcing relation increases the",
        "composition length. Opposite orientations agree under module duality",
        "and sign exchange (including the arm relabeling in the mixed pair).",
        "",
        "For the hub-source orientation the only distinct equal-annihilator",
        "modules are the faithful roots `M11[1111]` and `M12[1112]`.",
        "Their principal quotient class counts give an explicit separator:",
        "",
        "| label | quotient classes |",
        "|---|---:|",
    ]
    hub_source = results[0]
    hub_labels = {label["name"]: label for label in hub_source["labels"]}
    for name in ("+M11[1111]", "-M11[1111]", "+M12[1112]", "-M12[1112]"):
        lines.append(
            f"| `{name}` | {hub_labels[name]['principal_quotient_classes']} |"
        )
    lines += [
        "",
        "## Hub-source forcing covers",
        "",
        "Here the hub is vertex 4 and the arrows are `4 -> 1,2,3`.",
        "The full relations and all other orientation tables are in the JSON artifact.",
        "",
        "| source | covers |",
        "|---|---|",
    ]
    labels = {label["id"]: label["name"] for label in hub_source["labels"]}
    for label in hub_source["labels"]:
        covers = ", ".join(labels[item] for item in label["forcing_covers"])
        lines.append(f"| `{label['name']}` | {covers or '—'} |")
    lines += [
        "",
        "## Verification",
        "",
        "- The cover list is reconstructed from all fixed-half rank-one middle changes.",
        "- Every cover label is propagated through every meet and join image interval;",
        "  transitive closure then gives the exact signed forcing preorder.",
        "- The stored `A2` and equioriented `A3` forcing tables are exact controls.",
        "- The `0/3`-in and `1/2`-in tables satisfy opposite-algebra duality exactly.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-controls", action="store_true")
    args = parser.parse_args()
    if not args.skip_controls:
        assert_control_tables()
    results = [analyze(name) for name in DEFAULT_CASES]
    assert_op_duality(results[0], results[3], (0, 1, 2, 3))
    assert_op_duality(results[1], results[2], (1, 2, 0, 3))
    for result in results:
        assert not result["collisions"]
        assert result["strict_length_monotonicity"]
        assert not any(result["same_module_cross_sign"].values())
    hub_labels = {label["name"]: label for label in results[0]["labels"]}
    assert {
        name: hub_labels[name]["principal_quotient_classes"]
        for name in ("+M11[1111]", "-M11[1111]", "+M12[1112]", "-M12[1112]")
    } == {
        "+M11[1111]": 5473,
        "-M11[1111]": 6049,
        "+M12[1112]": 5793,
        "-M12[1112]": 5297,
    }
    generated_at = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "schema": "pretorsion_signed_forcing_v1",
        "generated_at": generated_at,
        "command": COMMAND,
        "method": (
            "signed cover labels propagated through every meet/join image "
            "interval, followed by transitive closure"
        ),
        "controls": "exact stored A2 and equioriented A3 forcing tables",
        "cases": results,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    MARKDOWN.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n")
    MARKDOWN.write_text(markdown_report(results, generated_at))
    for result in results:
        print(
            result["case"],
            f"PT={result['elements']}",
            f"covers={result['covers']}",
            f"strict_forcing={result['strict_forcing_relations']}",
            f"collisions={len(result['collisions'])}",
        )


if __name__ == "__main__":
    main()
