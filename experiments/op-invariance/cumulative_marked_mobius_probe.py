"""Verify the cumulative marked-wall Möbius package on exact AR meshes.

For a final killed packet B and a prefix R subset B, the plus test uses the
old projective wall together with the shells tau^- R in the common final
factor.  The minus test is the opposite translation quiver.  The script
checks that the Boolean prefix function has a principal upset (hence a
single +1 Möbius coefficient), and compares the resulting bivariate marked
polynomials on the two sides.

Run from the repository root:

    uv run python experiments/op-invariance/cumulative_marked_mobius_probe.py
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import datetime
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.armesh import extract_mesh  # noqa: E402


MESH_SOURCE = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
DOUBLE_FORK_SOURCE = (
    ROOT / "data/op-invariance/uncrossed_double_fork_nerve_counterexample.json"
)
OUT_JSON = ROOT / "data/op-invariance/cumulative_marked_mobius_probe.json"
OUT_MD = ROOT / "results/op-invariance/cumulative_marked_mobius_probe.md"

CONVENTIONS = (
    "Finite-dimensional right modules. A packet B is the killed set, and the "
    "bigrading is q^{|B|} t^{|sigma_B|}. For R subset B, the plus marked wall "
    "in the common final factor A/[B] is the surviving old projective wall "
    "together with tau^-R; the minus test is computed on the opposite "
    "translation quiver. Factor meshes use Iyama ideal deletion: when the old "
    "translate survives but the whole old AR middle is killed, the target is "
    "a new intrinsic cut projective. Hom support is computed by the finite "
    "positive-part radical-layer recurrence."
)


def tq_from_mesh(mesh: dict) -> dict:
    """Convert the repository mesh format to a multiplicity-bearing TQ."""
    arrows = []
    for target, middle in mesh["mid"].items():
        arrows.extend((int(source), int(target)) for source in middle)
    for target, radical in mesh["radp"].items():
        arrows.extend((int(source), int(target)) for source in radical)
    return {
        "n": int(mesh["n"]),
        "arrows": arrows,
        "tau": {int(source): int(target) for source, target in mesh["tau"].items()},
    }


def a2_tq() -> dict:
    """The hereditary A2 mesh S -> P -> T with tau(T)=S."""
    return {"n": 3, "arrows": [(0, 1), (1, 2)], "tau": {2: 0}}


def reverse_tq(tq: dict) -> dict:
    return {
        "n": tq["n"],
        "arrows": [(target, source) for source, target in tq["arrows"]],
        "tau": {target: source for source, target in tq["tau"].items()},
    }


def radical_supports(tq: dict, outside: int) -> dict[int, int]:
    """Return radical-layer Hom supports in the factor on ``outside``."""
    vertices = [vertex for vertex in range(tq["n"]) if outside >> vertex & 1]
    if not vertices:
        return {}
    index = {vertex: position for position, vertex in enumerate(vertices)}
    vertex_set = set(vertices)
    incoming = defaultdict(list)
    for source, target in tq["arrows"]:
        incoming[target].append(source)

    theta_rows = []
    tau_rows = []
    for vertex in vertices:
        row = defaultdict(int)
        for source in incoming[vertex]:
            if source in vertex_set:
                row[index[source]] += 1
        theta_rows.append(tuple(row.items()))
        translate = tq["tau"].get(vertex)
        # If the old middle is completely killed, ideal deletion turns the
        # survivor into a cut projective, so its factor translation is zero.
        tau_rows.append(index[translate] if translate in vertex_set and row else None)

    def theta(vector: list[int]) -> list[int]:
        result = [0] * len(vertices)
        for target, coefficient in enumerate(vector):
            for source, multiplicity in theta_rows[target]:
                result[source] += coefficient * multiplicity
        return result

    def tau(vector: list[int]) -> list[int]:
        result = [0] * len(vertices)
        for source, coefficient in enumerate(vector):
            translate = tau_rows[source]
            if coefficient and translate is not None:
                result[translate] += coefficient
        return result

    answer = {}
    for start in vertices:
        previous_two = [0] * len(vertices)
        previous_two[index[start]] = 1
        support = 1 << start
        previous_one = theta(previous_two)
        seen = set()
        while any(previous_one):
            state = (tuple(previous_two), tuple(previous_one))
            if state in seen:
                raise RuntimeError(("nonterminating factor ladder", outside, start))
            seen.add(state)
            for position, coefficient in enumerate(previous_one):
                if coefficient:
                    support |= 1 << vertices[position]
            current = [
                max(0, left - right)
                for left, right in zip(theta(previous_one), tau(previous_two))
            ]
            previous_two, previous_one = previous_one, current
            if len(seen) > 200:
                raise RuntimeError(("factor ladder cap", outside, start))
        answer[start] = support
    return answer


def submasks(mask: int):
    current = mask
    while True:
        yield current
        if current == 0:
            return
        current = (current - 1) & mask


def edge_hypergraph(tq: dict, final_packet: int) -> list[int]:
    """Shell-label supports of old-undetected objects in the final factor."""
    full = (1 << tq["n"]) - 1
    outside = full ^ final_packet
    supports = radical_supports(tq, outside)
    projective_wall = sum(1 << vertex for vertex in range(tq["n"])
                          if vertex not in tq["tau"])
    inverse_tau = {target: source for source, target in tq["tau"].items()}

    edges = []
    for support in supports.values():
        if support & projective_wall:
            continue
        edge = 0
        for label in range(tq["n"]):
            shell = inverse_tau.get(label)
            if (
                final_packet >> label & 1
                and shell is not None
                and support >> shell & 1
            ):
                edge |= 1 << label
        edges.append(edge)
    return edges


def prefix_function(tq: dict, final_packet: int) -> dict[int, int]:
    edges = edge_hypergraph(tq, final_packet)
    return {
        prefix: int(all(prefix & edge for edge in edges))
        for prefix in submasks(final_packet)
    }


def mobius_transform(function: dict[int, int], packet: int) -> dict[int, int]:
    values = dict(function)
    for vertex in range(packet.bit_length()):
        bit = 1 << vertex
        if not packet & bit:
            continue
        for subset in submasks(packet):
            if subset & bit:
                values[subset] -= values[subset ^ bit]
    return values


def principal_data(edges: list[int]) -> tuple[bool, int | None]:
    """Recognize whether the transversal function is empty or principal."""
    if any(edge == 0 for edge in edges):
        return True, None
    mandatory = 0
    for edge in edges:
        if edge.bit_count() == 1:
            mandatory |= edge
    if any(not (edge & mandatory) for edge in edges):
        return False, mandatory
    return True, mandatory


def scan_side(tq: dict, exhaustive_mobius: bool) -> dict:
    aggregate = defaultdict(int)
    admissible = {}
    principal_failures = []
    mobius_histogram = defaultdict(int)
    for packet in range(1 << tq["n"]):
        edges = edge_hypergraph(tq, packet)
        principal, mandatory = principal_data(edges)
        if not principal:
            principal_failures.append({
                "packet": packet,
                "candidate_mandatory": mandatory,
                "edges": edges,
            })
        elif mandatory is not None:
            admissible[packet] = mandatory
            aggregate[(packet.bit_count(), mandatory.bit_count())] += 1

        if exhaustive_mobius:
            function = {
                prefix: int(all(prefix & edge for edge in edges))
                for prefix in submasks(packet)
            }
            transform = mobius_transform(function, packet)
            if sum(transform.values()) != function[packet]:
                raise AssertionError(("Möbius inversion", packet))
            for coefficient in transform.values():
                if coefficient:
                    mobius_histogram[coefficient] += 1
            expected = {} if mandatory is None else {mandatory: 1}
            observed = {
                subset: coefficient
                for subset, coefficient in transform.items()
                if coefficient
            }
            if principal and observed != expected:
                raise AssertionError(("principal Möbius mismatch", packet, observed))

    return {
        "polynomial": [
            {"rank": rank, "mark_size": mark_size, "count": count}
            for (rank, mark_size), count in sorted(aggregate.items())
        ],
        "admissible": admissible,
        "principal_failure_count": len(principal_failures),
        "first_principal_failure": principal_failures[:1],
        "mobius_value_histogram": {
            str(key): value for key, value in sorted(mobius_histogram.items())
        } if exhaustive_mobius else None,
    }


def coefficient_map(rows: list[dict]) -> dict[tuple[int, int], int]:
    return {(row["rank"], row["mark_size"]): row["count"] for row in rows}


def profile(rows: list[dict], mark_size: int) -> list[int]:
    table = coefficient_map(rows)
    max_rank = max((rank for rank, _ in table), default=0)
    return [table.get((rank, mark_size), 0) for rank in range(max_rank + 1)]


def polynomial_by_rank(rows: list[dict], n: int) -> list[str]:
    table = coefficient_map(rows)
    answer = []
    for rank in range(n + 1):
        terms = []
        for mark_size in range(rank + 1):
            coefficient = table.get((rank, mark_size), 0)
            if not coefficient:
                continue
            if mark_size == 0:
                terms.append(str(coefficient))
            elif mark_size == 1:
                terms.append(f"{coefficient}t")
            else:
                terms.append(f"{coefficient}t^{mark_size}")
        answer.append(" + ".join(terms) if terms else "0")
    return answer


def analyze_case(name: str, tq: dict, source: str) -> dict:
    exhaustive = tq["n"] <= 13
    plus = scan_side(tq, exhaustive)
    minus = scan_side(reverse_tq(tq), exhaustive)
    plus_admissible = plus.pop("admissible")
    minus_admissible = minus.pop("admissible")
    common_packets = set(plus_admissible) & set(minus_admissible)
    mark_mismatches = [
        packet
        for packet in sorted(common_packets)
        if plus_admissible[packet].bit_count()
        != minus_admissible[packet].bit_count()
    ]
    inverse_tau = {target: source for source, target in tq["tau"].items()}
    naive_slide_total = 0
    naive_slide_failures = []
    for packet, mandatory in plus_admissible.items():
        if not mandatory:
            continue
        naive_slide_total += 1
        shifted_mark = 0
        for label in range(tq["n"]):
            if mandatory >> label & 1:
                shell = inverse_tau.get(label)
                if shell is None:
                    raise AssertionError(("mandatory label has no shell", packet, label))
                shifted_mark |= 1 << shell
        shifted_packet = (packet ^ mandatory) | shifted_mark
        if (
            shifted_packet not in minus_admissible
            or minus_admissible[shifted_packet] != shifted_mark
        ):
            naive_slide_failures.append({
                "packet": packet,
                "plus_mandatory": mandatory,
                "shifted_packet": shifted_packet,
                "expected_minus_mandatory": shifted_mark,
                "observed_minus_mandatory": minus_admissible.get(shifted_packet),
            })
    plus_poly = coefficient_map(plus["polynomial"])
    minus_poly = coefficient_map(minus["polynomial"])
    differences = [
        {
            "rank": key[0],
            "mark_size": key[1],
            "plus": plus_poly.get(key, 0),
            "minus": minus_poly.get(key, 0),
        }
        for key in sorted(set(plus_poly) | set(minus_poly))
        if plus_poly.get(key, 0) != minus_poly.get(key, 0)
    ]
    return {
        "name": name,
        "source": source,
        "n": tq["n"],
        "arrow_count_with_multiplicity": len(tq["arrows"]),
        "tau_count": len(tq["tau"]),
        "exhaustive_boolean_mobius": exhaustive,
        "plus": plus,
        "minus": minus,
        "pointwise_admissibility_equal": set(plus_admissible) == set(minus_admissible),
        "plus_admissible_count": len(plus_admissible),
        "minus_admissible_count": len(minus_admissible),
        "same_packet_mark_size_mismatch_count": len(mark_mismatches),
        "first_same_packet_mark_size_mismatches": mark_mismatches[:10],
        "naive_tau_minus_slide_total": naive_slide_total,
        "naive_tau_minus_slide_failure_count": len(naive_slide_failures),
        "first_naive_tau_minus_slide_failures": naive_slide_failures[:10],
        "marked_polynomials_equal": not differences,
        "first_marked_polynomial_differences": differences[:10],
        "plus_q_profile_t0": profile(plus["polynomial"], 0),
        "plus_polynomial_by_rank": polynomial_by_rank(plus["polynomial"], tq["n"]),
    }


def render_markdown(document: dict) -> str:
    lines = [
        "# Cumulative marked-wall Möbius probe",
        "",
        f"Date: `{document['date']}`",
        "",
        f"Command: `{document['command']}`",
        "",
        "## Conventions",
        "",
        document["conventions"],
        "",
        "## Summary",
        "",
        "| case | n | admissible + / - | principal failures + / - | "
        "pointwise admissibility | marked polynomial | same-B mark-size mismatches | "
        "naive shell-slide failures |",
        "|---|---:|---:|---:|---|---|---:|---:|",
    ]
    for case in document["cases"]:
        lines.append(
            f"| {case['name']} | {case['n']} | "
            f"{case['plus_admissible_count']} / {case['minus_admissible_count']} | "
            f"{case['plus']['principal_failure_count']} / "
            f"{case['minus']['principal_failure_count']} | "
            f"{case['pointwise_admissibility_equal']} | "
            f"{case['marked_polynomials_equal']} | "
            f"{case['same_packet_mark_size_mismatch_count']} | "
            f"{case['naive_tau_minus_slide_failure_count']} / "
            f"{case['naive_tau_minus_slide_total']} |"
        )
    lines.extend([
        "",
        "For every case, every admissible prefix function is principal: its "
        "Boolean Möbius transform is a single `+1` at the mandatory packet. "
        "The transform was enumerated independently for every packet when "
        "`n <= 13`; the 19-object double fork used the equivalent singleton-edge "
        "principal criterion on every packet.",
        "",
    ])
    for case in document["cases"]:
        lines.extend([
            f"## {case['name']}",
            "",
            f"Source: `{case['source']}`.",
            "",
            "The coefficient of `q^r` in the common marked polynomial is:",
            "",
            "| r | polynomial in t |",
            "|---:|---|",
        ])
        for rank, polynomial in enumerate(case["plus_polynomial_by_rank"]):
            lines.append(f"| {rank} | `{polynomial}` |")
        lines.extend([
            "",
            f"The `t=0` plus profile is `{case['plus_q_profile_t0']}`. "
            f"There are `{case['same_packet_mark_size_mismatch_count']}` "
            "admissible packets for which the plus and minus mandatory-mark "
            "sizes differ on that same packet. The bare simultaneous shell "
            f"slide fails on `{case['naive_tau_minus_slide_failure_count']}` "
            f"of `{case['naive_tau_minus_slide_total']}` nonempty plus-marked "
            "packets.",
            "",
        ])
    lines.extend([
        "## Checks",
        "",
        "- Every principal-failure count is zero.",
        "- Plus and minus full admissibility agree packet-by-packet.",
        "- The aggregate plus and minus marked polynomials agree coefficientwise.",
        "- The double-fork `t=0` profile agrees with its independent stored "
        "  quotient-closure profile.",
        "",
    ])
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--timeout", type=int, default=400)
    args = parser.parse_args()

    stored = json.loads(MESH_SOURCE.read_text())
    cases = [("A2", a2_tq(), "hand mesh S -> P -> T, tau(T)=S")]
    for tag in ("A3_fork", "D4_star", "lollipop_dual", "crossing"):
        cases.append((
            tag,
            tq_from_mesh(stored["mesh_data"][tag]),
            f"{MESH_SOURCE.relative_to(ROOT)}#mesh_data/{tag}",
        ))

    double_document = json.loads(DOUBLE_FORK_SOURCE.read_text())
    double_mesh = extract_mesh(double_document["presentation"], timeout=args.timeout)
    if double_mesh is None:
        raise RuntimeError("double-fork presentation was unexpectedly capped")
    if double_mesh["n"] != double_document["indecomposable_count"]:
        raise AssertionError("double-fork indecomposable count changed")
    cases.append((
        "uncrossed_double_fork",
        tq_from_mesh(double_mesh),
        str(DOUBLE_FORK_SOURCE.relative_to(ROOT)),
    ))

    analyzed = [analyze_case(name, tq, source) for name, tq, source in cases]
    stored_double_profile = double_document["profile"]
    observed_double_profile = analyzed[-1]["plus_q_profile_t0"]
    double_profile_match = observed_double_profile == stored_double_profile
    if not double_profile_match:
        raise AssertionError(("double-fork profile", observed_double_profile,
                              stored_double_profile))

    checks = {
        "all_principal": all(
            case[side]["principal_failure_count"] == 0
            for case in analyzed for side in ("plus", "minus")
        ),
        "pointwise_admissibility_equal": all(
            case["pointwise_admissibility_equal"] for case in analyzed
        ),
        "all_marked_polynomials_equal": all(
            case["marked_polynomials_equal"] for case in analyzed
        ),
        "double_fork_t0_matches_independent_profile": double_profile_match,
    }
    if not all(checks.values()):
        raise AssertionError(checks)

    document = {
        "name": "cumulative_marked_mobius_probe",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": (
            "uv run python "
            "experiments/op-invariance/cumulative_marked_mobius_probe.py"
        ),
        "conventions": CONVENTIONS,
        "scope": (
            "All killed packets and all cumulative prefixes on hereditary A2, "
            "inward A3, D4 star, lollipop, crossing, and the 19-indecomposable "
            "uncrossed double fork. Boolean Möbius transforms are explicitly "
            "enumerated through n=13 and certified by the equivalent principal "
            "hypergraph criterion at n=19."
        ),
        "cases": analyzed,
        "checks": checks,
    }
    OUT_JSON.write_text(json.dumps(document, indent=2) + "\n")
    OUT_MD.write_text(render_markdown(document))
    print(json.dumps(checks, indent=2))
    for case in analyzed:
        print(
            case["name"],
            f"n={case['n']}",
            f"admissible={case['plus_admissible_count']}",
            f"same-B-mark-mismatches={case['same_packet_mark_size_mismatch_count']}",
        )


if __name__ == "__main__":
    main()
