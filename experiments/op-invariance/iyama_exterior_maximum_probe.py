"""Exact probe for the Iyama one-shell exterior maximum principle.

The fixed computation has two purposes.

1. Verify a minimal actual-algebra obstruction to the naive assertion that
   positivity of the principal Green solution on the deleted one-arrow shell
   forces positivity throughout the exterior.
2. Exhaustively check the proved strict/tau-separated exterior theorem on the
   thirteen established AR meshes with at most thirteen indecomposables.

Run from the repository root:

    bash tools/uv-run python \
      experiments/op-invariance/iyama_exterior_maximum_probe.py
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime
from fractions import Fraction
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.greenfiber import (  # noqa: E402
    ambient_phi,
    arrow_graph,
    bits,
    column_vector,
    exact,
    inverse,
    neighborhood,
    restrict,
    row_vector,
)


INPUT = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
OUTPUT_JSON = ROOT / "data/op-invariance/iyama_exterior_maximum_probe.json"
OUTPUT_MD = ROOT / "results/op-invariance/iyama_exterior_maximum_probe.md"
CASE_CAP = 13


def normalize_mesh(record: dict) -> dict:
    n = record["n"]
    return {
        "n": n,
        "proj": {int(key): bool(value) for key, value in record["proj"].items()},
        "inj": {int(key): bool(value) for key, value in record["inj"].items()},
        "tau": {int(key): int(value) for key, value in record["tau"].items()},
        "mid": {
            vertex: list(record["mid"].get(str(vertex), []))
            for vertex in range(n)
        },
        "radp": {
            vertex: list(record["radp"].get(str(vertex), []))
            for vertex in range(n)
        },
    }


def submasks(mask: int):
    current = mask
    while True:
        yield current
        if current == 0:
            return
        current = (current - 1) & mask


def solve(phi, wall, kept: int, side: str):
    n = len(phi)
    deleted = [vertex for vertex in range(n) if not (kept >> vertex & 1)]
    green = inverse(restrict(phi, deleted))
    if green is None:
        return None, deleted
    local_wall = [wall[vertex] for vertex in deleted]
    solution = (
        row_vector(local_wall, green)
        if side == "Q"
        else column_vector(green, local_wall)
    )
    return tuple(solution), deleted


def nonnegative(matrix) -> bool:
    return all(value >= 0 for row in matrix for value in row)


def nonpositive(matrix) -> bool:
    return all(value <= 0 for row in matrix for value in row)


def serialize_matrix(matrix):
    return [[exact(value) for value in row] for row in matrix]


def matrix_product(left, right):
    if not left:
        return []
    return [
        [
            sum(
                left[row][middle] * right[middle][column]
                for middle in range(len(right))
            )
            for column in range(len(right[0]))
        ]
        for row in range(len(left))
    ]


def scan_case(name: str, mesh: dict) -> dict:
    n = mesh["n"]
    full = (1 << n) - 1
    phi = ambient_phi(mesh)
    graph = arrow_graph(mesh)
    walls = {
        "Q": [int(mesh["proj"][vertex]) for vertex in range(n)],
        "S": [int(mesh["inj"][vertex]) for vertex in range(n)],
    }
    solutions = {side: {} for side in ("Q", "S")}
    families = {side: [] for side in ("Q", "S")}
    for side in ("Q", "S"):
        for kept in range(1 << n):
            solution, deleted = solve(phi, walls[side], kept, side)
            solutions[side][kept] = solution, deleted
            if solution is not None and all(value > 0 for value in solution):
                families[side].append(kept)

    biclosed = sorted(set(families["Q"]) & set(families["S"]))
    stats = {side: Counter() for side in ("Q", "S")}
    first_raw_failure = {side: None for side in ("Q", "S")}

    for residual in biclosed:
        packet = full ^ residual
        if not packet:
            continue
        shell_vertices = neighborhood(graph, bits(packet), 1)
        shell_mask = sum(1 << vertex for vertex in shell_vertices)
        for side in ("Q", "S"):
            bases = {state & residual for state in families[side]}
            for base in bases:
                baseline, baseline_deleted = solutions[side][base]
                if baseline is None or not all(value > 0 for value in baseline):
                    raise AssertionError((name, side, bits(base), "projected base"))
                boundary_zero = [
                    vertex for vertex in baseline_deleted if shell_mask >> vertex & 1
                ]
                exterior = [
                    vertex for vertex in baseline_deleted
                    if not (shell_mask >> vertex & 1)
                ]
                exterior_inverse = inverse(restrict(phi, exterior))
                if side == "Q":
                    cross = [
                        [phi[source][target] for target in exterior]
                        for source in boundary_zero
                    ]
                else:
                    cross = [
                        [phi[source][target] for target in boundary_zero]
                        for source in exterior
                    ]
                theorem_hypothesis = (
                    exterior_inverse is not None
                    and nonnegative(exterior_inverse)
                    and nonpositive(cross)
                )
                stats[side]["base_states"] += 1
                stats[side]["exterior_singular_base_states"] += int(
                    exterior_inverse is None
                )
                stats[side]["theorem_hypothesis_base_states"] += int(
                    theorem_hypothesis
                )

                # A restored packet vertex has no AR arrow to the exterior by
                # definition of the one-arrow shell.  Under the cross-block
                # nonpositivity hypothesis its only other possible Euler entry,
                # the positive tau entry, is therefore absent as well.
                if theorem_hypothesis:
                    for restored_vertex in bits(packet):
                        if side == "Q":
                            entries = [phi[restored_vertex][x] for x in exterior]
                        else:
                            entries = [phi[x][restored_vertex] for x in exterior]
                        if any(entries):
                            raise AssertionError(
                                (name, side, restored_vertex, exterior, entries)
                            )

                for restored in submasks(packet):
                    stats[side]["restoration_tests"] += 1
                    solution, deleted = solutions[side][base | restored]
                    if solution is None:
                        stats[side]["singular_restorations"] += 1
                        continue
                    by_vertex = dict(zip(deleted, solution))
                    boundary = [
                        vertex for vertex in deleted if shell_mask >> vertex & 1
                    ]
                    current_exterior = [
                        vertex for vertex in deleted
                        if not (shell_mask >> vertex & 1)
                    ]
                    boundary_positive = all(
                        by_vertex[vertex] > 0 for vertex in boundary
                    )
                    exterior_positive = all(
                        by_vertex[vertex] > 0 for vertex in current_exterior
                    )
                    if boundary_positive:
                        stats[side]["boundary_positive_restorations"] += 1
                    if boundary_positive and not exterior_positive:
                        stats[side]["raw_maximum_failures"] += 1
                        current_exterior_inverse = inverse(
                            restrict(phi, current_exterior)
                        )
                        stats[side]["raw_maximum_failures_nonsingular_exterior"] += int(
                            current_exterior_inverse is not None
                        )
                        if first_raw_failure[side] is None:
                            first_raw_failure[side] = {
                                "residual": bits(residual),
                                "packet": bits(packet),
                                "base": bits(base),
                                "restored": bits(restored),
                                "shell": shell_vertices,
                                "deleted_shell": boundary,
                                "exterior": current_exterior,
                                "deleted": deleted,
                                "green": [exact(value) for value in solution],
                                "exterior_matrix": serialize_matrix(
                                    restrict(phi, current_exterior)
                                ),
                                "exterior_nonsingular": (
                                    current_exterior_inverse is not None
                                ),
                            }
                    if theorem_hypothesis and boundary_positive:
                        stats[side]["theorem_applications"] += 1
                        if not exterior_positive:
                            stats[side]["theorem_failures"] += 1

    return {
        "n": n,
        "Q_closed_count": len(families["Q"]),
        "S_closed_count": len(families["S"]),
        "biclosed_residual_count": len(biclosed),
        "Q": dict(stats["Q"]),
        "S": dict(stats["S"]),
        "first_raw_failure": first_raw_failure,
    }


def obstruction(mesh: dict) -> dict:
    phi = ambient_phi(mesh)
    if phi != [
        [1, 0, 0, 0, -1, 0],
        [0, 1, 0, 0, 0, -1],
        [0, 0, 1, 1, 0, -1],
        [0, 0, 1, 1, -1, 0],
        [0, -1, -1, 0, 1, 1],
        [-1, 0, 0, -1, 1, 1],
    ]:
        raise AssertionError("unexpected Nakayama mesh ordering")
    packet = [0, 1]
    residual = [2, 3, 4, 5]
    deleted = [0, 2, 3, 4, 5]
    shell = [0, 1, 4, 5]
    exterior = [2, 3]
    packet_inverse = inverse(restrict(phi, packet))
    principal_inverse = inverse(restrict(phi, deleted))
    if packet_inverse is None or principal_inverse is None:
        raise AssertionError("witness principal block unexpectedly singular")
    principal = restrict(phi, deleted)
    identity = [
        [Fraction(row == column) for column in range(len(deleted))]
        for row in range(len(deleted))
    ]
    if (
        matrix_product(principal, principal_inverse) != identity
        or matrix_product(principal_inverse, principal) != identity
    ):
        raise AssertionError("displayed witness inverse failed multiplication")
    packet_q = row_vector([1, 1], packet_inverse)
    packet_s = column_vector(packet_inverse, [1, 1])
    q_green = row_vector([1, 0, 0, 0, 0], principal_inverse)
    s_green = column_vector(principal_inverse, [1, 0, 0, 0, 0])
    expected = [
        Fraction(3, 2),
        Fraction(1),
        Fraction(-1, 2),
        Fraction(1, 2),
        Fraction(1, 2),
    ]
    if q_green != expected or s_green != expected:
        raise AssertionError((q_green, s_green))
    if not all(value > 0 for value in packet_q + packet_s):
        raise AssertionError("residual is not bi-closed")
    deleted_shell_positions = [deleted.index(vertex) for vertex in (0, 4, 5)]
    exterior_positions = [deleted.index(vertex) for vertex in exterior]
    if not all(expected[position] > 0 for position in deleted_shell_positions):
        raise AssertionError("shell is not positive")
    if all(expected[position] > 0 for position in exterior_positions):
        raise AssertionError("exterior obstruction disappeared")
    exterior_matrix = restrict(phi, exterior)
    if inverse(exterior_matrix) is not None:
        raise AssertionError("obstruction must have singular exterior")
    return {
        "algebra": "k(1->2->1)/(aba,bab), selfinjective Nakayama with two simples and Loewy length three",
        "module_labels": {
            "0": "P1=[S1,S2,S1]",
            "1": "P2=[S2,S1,S2]",
            "2": "S1",
            "3": "S2",
            "4": "rad(P2)=[S1,S2]",
            "5": "rad(P1)=[S2,S1]",
        },
        "mesh": {
            "projective_injective": [0, 1],
            "tau": {str(key): value for key, value in mesh["tau"].items()},
            "middle_terms": {str(key): value for key, value in mesh["mid"].items()},
            "projective_radicals": {
                str(key): value for key, value in mesh["radp"].items()
            },
        },
        "phi": phi,
        "biclosed_residual": residual,
        "packet": packet,
        "base": [],
        "restored": [1],
        "deleted": deleted,
        "shell": shell,
        "deleted_shell": [0, 4, 5],
        "exterior": exterior,
        "principal_inverse": serialize_matrix(principal_inverse),
        "Q_green": [exact(value) for value in q_green],
        "S_green": [exact(value) for value in s_green],
        "exterior_matrix": exterior_matrix,
        "exterior_rank": 1,
        "exterior_left_kernel_generator": [1, -1],
    }


def render(payload: dict) -> str:
    summary = payload["summary"]
    witness = payload["obstruction"]
    lines = [
        "# Iyama exterior maximum-principle probe",
        "",
        f"Date: `{payload['date']}`",
        "",
        f"Command: `{payload['command']}`",
        "",
        "Conventions: finite-dimensional right modules; `Phi=I-Theta^++Tau^+`;",
        "deleted-set principal Green rows/columns use exact rational arithmetic.",
        "Packets are complements of principal-criterion Q/S bi-closed residuals,",
        "and the shell is the closed undirected one-AR-arrow neighborhood.",
        "",
        "## Actual-algebra obstruction",
        "",
        f"For `{witness['algebra']}`, the packet `{witness['packet']}` has bi-closed",
        f"residual `{witness['biclosed_residual']}`.  From the empty base, restore",
        f"`{witness['restored']}`.  In deleted order `{witness['deleted']}`, both",
        f"Green vectors are `{witness['Q_green']}`.  The deleted shell",
        f"`{witness['deleted_shell']}` is strictly positive, while the exterior",
        f"`{witness['exterior']}` is not.  Its matrix is",
        f"`{witness['exterior_matrix']}`, of rank one.",
        "",
        "Thus plain shell positivity does not imply exterior positivity.  The",
        "exterior is singular, so this does not contradict the theorem for a",
        "nonsingular exterior with nonnegative inverse and a nonpositive cross",
        "block; it shows that that Schur decomposition is not exhaustive.",
        "",
        "## Fixed-corpus theorem check",
        "",
        f"The exhaustive fixed scope contains `{summary['case_count']}` actual AR",
        f"meshes with at most `{CASE_CAP}` indecomposables,",
        f"`{summary['base_side_states']}` packet/base/side states, and",
        f"`{summary['restoration_tests']}` restorations.  The strict/tau-separated",
        f"hypotheses hold on `{summary['theorem_hypothesis_base_side_states']}`",
        f"base/side states and are applied to `{summary['theorem_applications']}`",
        f"boundary-positive restorations.  Theorem failures: `{summary['theorem_failures']}`.",
        f"Raw shell-positivity failures: `{summary['raw_maximum_failures']}`, all",
        "in the displayed Nakayama case and all with singular exterior.",
        "",
        "This finite check is a regression certificate, not the proof.  The proof",
        "is the support-preserving nonnegative Green-kernel argument in the paired",
        "campaign note.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    source = json.loads(INPUT.read_text())
    selected = {
        name: normalize_mesh(record)
        for name, record in source["mesh_data"].items()
        if record["n"] <= CASE_CAP
    }
    cases = {name: scan_case(name, mesh) for name, mesh in selected.items()}
    witness = obstruction(selected["nak2c3"])

    def total(key: str) -> int:
        return sum(row[side].get(key, 0) for row in cases.values() for side in ("Q", "S"))

    summary = {
        "case_count": len(cases),
        "base_side_states": total("base_states"),
        "restoration_tests": total("restoration_tests"),
        "boundary_positive_restorations": total("boundary_positive_restorations"),
        "exterior_singular_base_side_states": total("exterior_singular_base_states"),
        "theorem_hypothesis_base_side_states": total("theorem_hypothesis_base_states"),
        "theorem_applications": total("theorem_applications"),
        "theorem_failures": total("theorem_failures"),
        "raw_maximum_failures": total("raw_maximum_failures"),
        "raw_maximum_failures_nonsingular_exterior": total(
            "raw_maximum_failures_nonsingular_exterior"
        ),
    }
    if summary["theorem_failures"]:
        raise SystemExit("strict/tau-separated maximum theorem failure")
    if summary["raw_maximum_failures"] != 8:
        raise AssertionError(summary)
    if summary["raw_maximum_failures_nonsingular_exterior"]:
        raise AssertionError(summary)
    if any(
        sum(row[side].get("raw_maximum_failures", 0) for side in ("Q", "S"))
        for name, row in cases.items()
        if name != "nak2c3"
    ):
        raise AssertionError("raw maximum failure outside nak2c3")
    payload = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/iyama_exterior_maximum_probe.py"
        ),
        "conventions": {
            "modules": "finite-dimensional right modules",
            "phi": "I-Theta^++Tau^+, columns are mesh targets",
            "Q": "alpha_D^T Phi_D^-1 > 0",
            "S": "Phi_D^-1 beta_D > 0",
            "shell": "closed undirected one-AR-arrow neighborhood of packet S",
            "arithmetic": "exact over Q",
        },
        "scope": (
            "all 13 meshes with n<=13 in ladder_law_full_verification_v1; "
            "every principal-criterion bi-closed residual, every projected "
            "Q/S base, every packet restoration"
        ),
        "summary": summary,
        "obstruction": witness,
        "cases": cases,
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    OUTPUT_MD.write_text(render(payload))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
