"""Check kernel blindness and the first differential-aware Hall repair/no-go.

The fixed discriminator is the equioriented hereditary A4 cross-owner pair

    B={0,1,2,3}, C={0,4,5,6}.

Its ordinary-morphism/contact graph has a minimal defect-one block.  The
missing edge is the mesh relation 8->9->7, equivalently the degree-two class
between the corresponding simple functors.  The same degree-two rule preserves
Hall on the inward and equioriented A3 discriminators, but the actual crossing
algebra refutes it universally: the first repairing edge is a nonminimal
relation-ideal multiple.

Run from the repository root:

    uv run python experiments/op-invariance/characteristic_dm_mesh_cut_probe.py
"""
from __future__ import annotations

from collections import Counter, deque
from datetime import datetime
from fractions import Fraction
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))
OUT_JSON = ROOT / "data/op-invariance/characteristic_dm_mesh_cut_probe.json"
OUT_MD = ROOT / "results/op-invariance/characteristic_dm_mesh_cut_probe.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/characteristic_dm_mesh_cut_probe.py"
)


CASES = {
    "inward_A3": {
        "tq": {
            "n": 6,
            "tau": {3: 2, 4: 1, 5: 0},
            "arrows": [(4, 3), (2, 4), (0, 4), (4, 5), (1, 0), (1, 2)],
        },
        "left": [1],
        "right": [3],
        "plus_witnesses": {1: [3]},
        "minus_witnesses": {3: [1]},
    },
    "equioriented_A3": {
        "tq": {
            "n": 6,
            "tau": {3: 5, 4: 1, 5: 2},
            "arrows": [(4, 3), (5, 4), (0, 4), (1, 5), (1, 0), (2, 1)],
        },
        "left": [1, 2],
        "right": [3, 4],
        "plus_witnesses": {1: [3], 2: [5]},
        "minus_witnesses": {3: [5], 4: [2]},
    },
    "equioriented_A4": {
        "tq": {
            "n": 10,
            "tau": {4: 7, 5: 9, 6: 1, 7: 8, 8: 3, 9: 2},
            "arrows": [
                (5, 4),
                (7, 5),
                (6, 5),
                (9, 6),
                (0, 6),
                (9, 7),
                (2, 8),
                (8, 9),
                (1, 9),
                (1, 0),
                (2, 1),
                (3, 2),
            ],
        },
        "plus_top": [0, 1, 2, 3],
        "minus_top": [0, 4, 5, 6],
        "left": [1, 2, 3],
        "right": [4, 5, 6],
        "plus_witnesses": {1: [4], 2: [7], 3: [8]},
        "minus_witnesses": {4: [7], 5: [8], 6: [3]},
    },
}


CROSSING = {
    "tq": {
        "n": 13,
        "tau": {5: 8, 6: 12, 7: 11, 8: 0, 9: 3, 10: 4, 11: 10, 12: 9},
        "arrows": [
            (11, 5),
            (12, 5),
            (5, 6),
            (5, 7),
            (10, 8),
            (9, 8),
            (0, 9),
            (0, 10),
            (1, 11),
            (8, 11),
            (2, 12),
            (8, 12),
            (4, 0),
            (3, 0),
            (10, 1),
            (9, 2),
        ],
    },
    "plus_top": [0, 1, 2, 4, 6, 9],
    "minus_top": [1, 2, 5, 6, 11, 12],
    "left": [0, 4, 9],
    "right": [5, 11, 12],
    "plus_witnesses": {0: [11], 4: [10], 9: [7]},
    "minus_witnesses": {5: [8], 11: [3], 12: [4]},
}


A4_DIMENSION_VECTORS = [
    [1, 1, 1, 1],
    [0, 1, 1, 1],
    [0, 0, 1, 1],
    [0, 0, 0, 1],
    [1, 0, 0, 0],
    [1, 1, 0, 0],
    [1, 1, 1, 0],
    [0, 1, 0, 0],
    [0, 0, 1, 0],
    [0, 1, 1, 0],
]


# Exact factor-Green columns.  The script verifies the factor equations rather
# than assuming that these are hammocks.
A4_HAMMOCKS = {
    "plus": {
        1: {"witness": 4, "values": [0, 0, 0, 0, 1, 1, 1, 0, 0, 0]},
        2: {"witness": 7, "values": [0, 0, 0, 0, 0, 0, 0, 1, 0, 1]},
        3: {"witness": 8, "values": [0, 0, 0, 0, 0, 0, 0, 0, 1, 0]},
    },
    "minus": {
        4: {"witness": 7, "values": [0, 0, 0, 0, 0, 0, 0, 1, 0, 0]},
        5: {"witness": 8, "values": [0, 0, 0, 0, 0, 0, 0, 0, 1, 1]},
        6: {"witness": 3, "values": [0, 1, 1, 1, 0, 0, 0, 0, 0, 0]},
    },
}


def reverse_tq(tq: dict) -> dict:
    return {
        "n": tq["n"],
        "tau": {target: source for source, target in tq["tau"].items()},
        "arrows": [(target, source) for source, target in tq["arrows"]],
    }


def incoming(tq: dict) -> list[list[int]]:
    answer = [[] for _ in range(tq["n"])]
    for source, target in tq["arrows"]:
        answer[target].append(source)
    return answer


def reachability(tq: dict) -> list[set[int]]:
    outgoing = [[] for _ in range(tq["n"])]
    for source, target in tq["arrows"]:
        outgoing[source].append(target)
    answer = []
    for start in range(tq["n"]):
        seen = {start}
        queue = deque([start])
        while queue:
            for target in outgoing[queue.popleft()]:
                if target not in seen:
                    seen.add(target)
                    queue.append(target)
        answer.append(seen)
    return answer


def translation_incidence(tq: dict) -> bool:
    arrows = Counter(tq["arrows"])
    return all(
        arrows[y, endpoint] == arrows[translated, y]
        for endpoint, translated in tq["tau"].items()
        for y in range(tq["n"])
    )


def support(case: dict, mode: str) -> list[list[int]]:
    tq = case["tq"]
    paths = reachability(tq)
    answer = []
    for d in case["left"]:
        row = []
        plus = case["plus_witnesses"][d]
        for e in case["right"]:
            minus = case["minus_witnesses"][e]
            adjacent = e in plus or d in minus
            if mode in {"degree_zero", "degree_two"}:
                adjacent = adjacent or any(m == p for m in minus for p in plus)
            if mode == "degree_two":
                adjacent = adjacent or any(
                    tq["tau"].get(p) == m for m in minus for p in plus
                )
            if mode == "characteristic":
                adjacent = adjacent or any(
                    p in paths[m] for m in minus for p in plus
                )
            row.append(int(adjacent))
        answer.append(row)
    return answer


def matching_size(matrix: list[list[int]]) -> int:
    if not matrix:
        return 0
    matching = [-1] * len(matrix[0])

    def augment(left: int, seen: set[int]) -> bool:
        for right, value in enumerate(matrix[left]):
            if not value or right in seen:
                continue
            seen.add(right)
            if matching[right] < 0 or augment(matching[right], seen):
                matching[right] = left
                return True
        return False

    return sum(augment(left, set()) for left in range(len(matrix)))


def minimal_deficient_sets(matrix: list[list[int]]) -> list[dict]:
    neighborhoods = [
        {right for right, value in enumerate(row) if value} for row in matrix
    ]
    deficient = []
    for mask in range(1, 1 << len(matrix)):
        left = [index for index in range(len(matrix)) if mask >> index & 1]
        right = set().union(*(neighborhoods[index] for index in left))
        if len(right) >= len(left):
            continue
        if any(
            other != mask
            and other & mask == other
            and len(
                set().union(
                    *(
                        neighborhoods[index]
                        for index in range(len(matrix))
                        if other >> index & 1
                    )
                )
            )
            < other.bit_count()
            for other in range(1, mask)
        ):
            continue
        deficient.append(
            {
                "left_indices": left,
                "right_indices": sorted(right),
                "deficiency": len(left) - len(right),
            }
        )
    return deficient


def phi(tq: dict, vertices: list[int] | None = None, *, factor: bool = False):
    vertices = list(range(tq["n"])) if vertices is None else list(vertices)
    index = {vertex: position for position, vertex in enumerate(vertices)}
    predecessors = incoming(tq)
    matrix = [
        [Fraction(i == j) for j in range(len(vertices))]
        for i in range(len(vertices))
    ]
    for endpoint in vertices:
        internal = [source for source in predecessors[endpoint] if source in index]
        for source in internal:
            matrix[index[source]][index[endpoint]] -= 1
        translated = tq["tau"].get(endpoint)
        if translated in index and (internal or not factor):
            matrix[index[translated]][index[endpoint]] += 1
    return matrix


def matvec(matrix, vector):
    return [sum((x * y for x, y in zip(row, vector)), Fraction(0)) for row in matrix]


def owner_edge(tq: dict, top: list[int], hammock: list[Fraction]) -> list[int]:
    support_vertices = {i for i, value in enumerate(hammock) if value}
    inverse_tau = {target: source for source, target in tq["tau"].items()}
    return sorted(
        label for label in top if inverse_tau.get(label) in support_vertices
    )


def verify_hammock(tq: dict, top: list[int], owner: int, record: dict) -> dict:
    outside = [vertex for vertex in range(tq["n"]) if vertex not in top]
    values = [Fraction(value) for value in record["values"]]
    restricted = [values[vertex] for vertex in outside]
    factor_value = matvec(phi(tq, outside, factor=True), restricted)
    expected = [Fraction(vertex == record["witness"]) for vertex in outside]
    defect = matvec(phi(tq), values)
    charge = [
        sum(
            (
                defect[vertex] * A4_DIMENSION_VECTORS[vertex][coordinate]
                for vertex in range(tq["n"])
            ),
            Fraction(0),
        )
        for coordinate in range(4)
    ]
    projectives = {vertex for vertex in range(tq["n"]) if vertex not in tq["tau"]}
    return {
        "owner": owner,
        "witness": record["witness"],
        "hammock": values,
        "defect": defect,
        "K0_charge": charge,
        "factor_green_equation": factor_value == expected,
        "owner_edge": owner_edge(tq, top, values),
        "avoids_projectives": not any(values[vertex] for vertex in projectives),
    }


def crossing_differential_analysis() -> dict:
    """Use the shared QPA oracle to certify the first Ext^2-top failure."""

    from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle
    from subcat.qpa_pipeline_lib import run_gap_program

    status, output = run_gap_program(oracle_program(FL1_CASES["crossing"]), 300)
    if status != "ok":
        raise RuntimeError(f"crossing QPA oracle failed: {status}\n{output[-1000:]}")
    oracle = parse_oracle(output)
    tq = CROSSING["tq"]
    if oracle["tau"] != tq["tau"]:
        raise AssertionError(("crossing tau labels changed", oracle["tau"], tq["tau"]))

    hom_dimensions = {}
    hom_support = []
    degree_two_support = []
    for d in CROSSING["left"]:
        hom_row = []
        degree_two_row = []
        plus = CROSSING["plus_witnesses"][d]
        for e in CROSSING["right"]:
            minus = CROSSING["minus_witnesses"][e]
            direct = e in plus or d in minus
            hom_nonzero = False
            mesh_nonzero = False
            for m in minus:
                for p in plus:
                    # Every minus witness in this fixed pair is simple, so the
                    # oracle emits one IMG row per basis homomorphism.
                    dimension = len(oracle["images"].get((m, p), []))
                    hom_dimensions[f"{m}->{p}"] = dimension
                    hom_nonzero = hom_nonzero or dimension > 0
                    mesh_nonzero = mesh_nonzero or tq["tau"].get(p) == m
            hom_row.append(int(direct or hom_nonzero))
            degree_two_row.append(int(direct or hom_nonzero or mesh_nonzero))
        hom_support.append(hom_row)
        degree_two_support.append(degree_two_row)

    characteristic = support(CROSSING, "characteristic")
    relation_relay_support = [row[:] for row in degree_two_support]
    # The relay 8->11 followed by the mesh relation 11->5->7 supplies (9,5).
    relation_relay_support[2][0] = 1
    relay_path = [8, 11, 5, 7]
    edges = set(tq["arrows"])
    source_witnesses = sorted(
        {
            witness
            for witnesses in CROSSING["minus_witnesses"].values()
            for witness in witnesses
        }
    )
    endomorphism_dimensions = {
        vertex: len(oracle["images"].get((vertex, vertex), []))
        // sum(oracle["metadata"][vertex]["dimension_vector"])
        for vertex in range(tq["n"])
    }
    return {
        "field": "GF(2); the displayed simple-module/Hom zeroes persist over its algebraic closure",
        "plus_top": CROSSING["plus_top"],
        "minus_top": CROSSING["minus_top"],
        "left": CROSSING["left"],
        "right": CROSSING["right"],
        "plus_witnesses": CROSSING["plus_witnesses"],
        "minus_witnesses": CROSSING["minus_witnesses"],
        "source_witness_dimension_vectors": {
            witness: oracle["metadata"][witness]["dimension_vector"]
            for witness in source_witnesses
        },
        "target_7_dimension_vector": oracle["metadata"][7]["dimension_vector"],
        "endomorphism_dimensions": endomorphism_dimensions,
        "hom_dimensions": hom_dimensions,
        "hom_support": hom_support,
        "degree_two_support": degree_two_support,
        "characteristic_support": characteristic,
        "hom_matching_size": matching_size(hom_support),
        "degree_two_matching_size": matching_size(degree_two_support),
        "characteristic_matching_size": matching_size(characteristic),
        "degree_two_minimal_deficient_sets": minimal_deficient_sets(
            degree_two_support
        ),
        "relation_relay_path": relay_path,
        "relation_relay_mesh_suffix": [11, 5, 7],
        "relation_relay_support": relation_relay_support,
        "relation_relay_matching_size": matching_size(relation_relay_support),
        "checks": {
            "translation_incidence": translation_incidence(tq),
            "all_minus_witnesses_simple": all(
                sum(oracle["metadata"][witness]["dimension_vector"]) == 1
                for witness in source_witnesses
            ),
            "owner_9_witness_7_simple": sum(
                oracle["metadata"][7]["dimension_vector"]
            )
            == 1,
            "all_crossing_indecomposables_are_bricks": all(
                dimension == 1 for dimension in endomorphism_dimensions.values()
            ),
            "owner_9_has_no_Hom_edge": hom_support[2] == [0, 0, 0],
            "owner_9_has_no_simple_Ext2_edge": degree_two_support[2]
            == [0, 0, 0],
            "simple_Ext2_top_not_Hall": matching_size(degree_two_support) == 2,
            "whole_characteristic_is_Hall": matching_size(characteristic) == 3,
            "relay_is_arrow_times_mesh_relation": all(
                edge in edges for edge in zip(relay_path, relay_path[1:])
            )
            and tq["tau"][7] == 11
            and incoming(tq)[7] == [5],
            "relation_relay_repairs_Hall": matching_size(relation_relay_support)
            == 3,
        },
    }


def add_vectors(vectors: list[list[Fraction]]) -> list[Fraction]:
    return [sum(entries, Fraction(0)) for entries in zip(*vectors)]


def subtract(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    return [x - y for x, y in zip(left, right)]


def clean(value):
    if isinstance(value, Fraction):
        return int(value) if value.denominator == 1 else str(value)
    if isinstance(value, dict):
        return {str(key): clean(item) for key, item in value.items()}
    if isinstance(value, list):
        return [clean(item) for item in value]
    return value


def render(document: dict) -> str:
    a4 = document["cases"]["equioriented_A4"]
    crossing = document["crossing_relation_relay"]
    return "\n".join(
        [
            "# Characteristic DM mesh-cut probe",
            "",
            f"Date: `{document['date']}`",
            "",
            f"Command: `{COMMAND}`",
            "",
            "## Fixed A4 discriminator",
            "",
            "For `B={0,1,2,3}` and `C={0,4,5,6}`, the owner shores are",
            "`D={1,2,3}` and `E={4,5,6}`.  Since all six boundary witnesses",
            "are simple modules, degree-zero witness composition means identity",
            "of equal witnesses, in addition to the two direct-contact clauses.",
            "",
            f"- degree-zero/contact support: `{a4['degree_zero_support']}`;",
            f"- degree-two mesh support: `{a4['degree_two_support']}`;",
            f"- whole-characteristic support: `{a4['characteristic_support']}`.",
            "",
            "The degree-zero graph has matching size two and the unique minimal",
            "deficient block `D0={1,2}`, `N(D0)={4}`.  Its deficiency is one.",
            "The missing diagonal edge `(2,5)` is represented by the almost split",
            "mesh `8->9->7`, with `tau(7)=8`.  Its ordinary composite is zero,",
            "but the mesh relation is the nonzero degree-two class in the minimal",
            "projective resolution of the simple functor at `7`.  Adding just this",
            "edge gives the matching `(1,4),(2,5),(3,6)`.",
            "",
            "Every one of the six exact singleton hammocks avoids the projective",
            "wall and has zero module-K0 charge.  For the deficient block, the",
            f"nonzero split chain is `{document['A4_block_split_relation']}`,",
            "while its K0 charge is zero.  Thus ordinary additive charge cannot",
            "detect the defect-one block; the degree-two differential can.",
            "",
            "## Mandatory A3 controls",
            "",
            "| case | degree-zero support | degree-two support | matching |",
            "|---|---|---|---:|",
            f"| inward A3 | `{document['cases']['inward_A3']['degree_zero_support']}` | `{document['cases']['inward_A3']['degree_two_support']}` | `{document['cases']['inward_A3']['degree_two_matching_size']}` |",
            f"| equioriented A3 | `{document['cases']['equioriented_A3']['degree_zero_support']}` | `{document['cases']['equioriented_A3']['degree_two_support']}` | `{document['cases']['equioriented_A3']['degree_two_matching_size']}` |",
            "",
            "The degree-two rule preserves Hall on both discriminators and is a",
            "strict subgraph of the whole-characteristic K2,2 in equioriented A3.",
            "It is therefore not tautologically the complete reachability support.",
            "",
            "## Crossing refutes the simple Ext2 mesh-cut candidate",
            "",
            "For the actual crossing algebra and masks `B=599`, `C=6246`,",
            "the Hom/contact and Hom-plus-simple-Ext2 supports are both",
            f"`{crossing['degree_two_support']}`.  Owner `9` is an isolated left",
            "vertex, so the singleton block `{9}|empty` has deficiency one.",
            "All its minus witnesses and plus witness `7` are distinct simples,",
            "and none is `tau(7)=11`; both Hom and the semisimple Ext2 top are",
            "therefore genuinely zero on that row.",
            "",
            "Whole characteristic reachability is still perfectly matchable.",
            "The first differential-aware repair is the nonminimal relation relay",
            f"`{crossing['relation_relay_path']}`: the arrow `8->11` multiplied by",
            "the mesh relation `11->5->7`.  Adding its `(9,5)` entry gives support",
            f"`{crossing['relation_relay_support']}` and matching size three.",
            "Thus the full relation ideal/bar differential, not only simple-functor",
            "Ext2, is forced by an actual A5-positive control.",
            "",
            "## Checks",
            "",
            f"All permanent assertions passed: `{document['checks']}`.",
            "",
        ]
    )


def main() -> None:
    cases = {}
    for name, case in CASES.items():
        degree_zero = support(case, "degree_zero")
        degree_two = support(case, "degree_two")
        characteristic = support(case, "characteristic")
        cases[name] = {
            "left": case["left"],
            "right": case["right"],
            "plus_witnesses": case["plus_witnesses"],
            "minus_witnesses": case["minus_witnesses"],
            "translation_incidence": translation_incidence(case["tq"]),
            "degree_zero_support": degree_zero,
            "degree_two_support": degree_two,
            "characteristic_support": characteristic,
            "degree_zero_matching_size": matching_size(degree_zero),
            "degree_two_matching_size": matching_size(degree_two),
            "characteristic_matching_size": matching_size(characteristic),
            "degree_zero_minimal_deficient_sets": minimal_deficient_sets(degree_zero),
        }

    a4 = CASES["equioriented_A4"]
    a4_tq = a4["tq"]
    reverse = reverse_tq(a4_tq)
    hammock_records = {"plus": {}, "minus": {}}
    for owner, record in A4_HAMMOCKS["plus"].items():
        hammock_records["plus"][owner] = verify_hammock(
            a4_tq, a4["plus_top"], owner, record
        )
    for owner, record in A4_HAMMOCKS["minus"].items():
        hammock_records["minus"][owner] = verify_hammock(
            reverse, a4["minus_top"], owner, record
        )

    block_relation = subtract(
        add_vectors(
            [
                hammock_records["plus"][1]["defect"],
                hammock_records["plus"][2]["defect"],
            ]
        ),
        hammock_records["minus"][4]["defect"],
    )
    block_charge = [
        sum(
            (
                block_relation[vertex] * A4_DIMENSION_VECTORS[vertex][coordinate]
                for vertex in range(10)
            ),
            Fraction(0),
        )
        for coordinate in range(4)
    ]
    crossing = crossing_differential_analysis()

    a4_mesh = [8, 9, 7]
    a4_edges = set(a4_tq["arrows"])
    checks = {
        "all_translation_incidence": all(
            case["translation_incidence"] for case in cases.values()
        ),
        "all_characteristic_supports_perfect": all(
            case["characteristic_matching_size"] == len(case["left"])
            for case in cases.values()
        ),
        "degree_two_supports_perfect_on_A3_A4": all(
            case["degree_two_matching_size"] == len(case["left"])
            for case in cases.values()
        ),
        "A4_degree_zero_has_expected_DM_defect": cases["equioriented_A4"][
            "degree_zero_minimal_deficient_sets"
        ]
        == [{"left_indices": [0, 1], "right_indices": [0], "deficiency": 1}],
        "A4_mesh_relation_is_exact": a4_tq["tau"][7] == 8
        and all(edge in a4_edges for edge in zip(a4_mesh, a4_mesh[1:]))
        and incoming(a4_tq)[7] == [9],
        "all_A4_boundary_witnesses_are_simple": all(
            sum(A4_DIMENSION_VECTORS[witness]) == 1
            for side in (a4["plus_witnesses"], a4["minus_witnesses"])
            for witnesses in side.values()
            for witness in witnesses
        ),
        "all_A4_factor_green_equations": all(
            record["factor_green_equation"]
            for side in hammock_records.values()
            for record in side.values()
        ),
        "all_A4_owner_edges_singleton": all(
            record["owner_edge"] == [record["owner"]]
            for side in hammock_records.values()
            for record in side.values()
        ),
        "all_A4_hammocks_avoid_projectives": all(
            record["avoids_projectives"]
            for side in hammock_records.values()
            for record in side.values()
        ),
        "all_A4_kernel_charges_zero": all(
            not any(record["K0_charge"])
            for side in hammock_records.values()
            for record in side.values()
        ),
        "A4_block_relation_nonzero_but_K0_zero": any(block_relation)
        and not any(block_charge)
        and block_relation == [-1, 0, 1, 0, 0, 1, 0, 0, 0, 0],
        "equioriented_A3_degree_two_is_strict_subsupport": cases[
            "equioriented_A3"
        ]["degree_two_support"]
        != cases["equioriented_A3"]["characteristic_support"],
        "crossing_refutes_simple_Ext2_mesh_cut": all(
            crossing["checks"].values()
        ),
    }
    if not all(checks.values()):
        raise AssertionError(checks)

    document = {
        "name": "characteristic_dm_mesh_cut_probe",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "scope": (
            "Three fixed actual hereditary controls (inward A3, equioriented A3, "
            "and equioriented A4 masks B=15, C=113), plus the actual crossing "
            "masks B=599, C=6246."
        ),
        "conventions": (
            "Whole-characteristic adjacency uses direct contacts or directed "
            "witness reachability. Degree zero retains direct contacts and identity "
            "witness composition; in A4 this is the full Hom support because all "
            "boundary witnesses are pairwise simple. Degree two also joins m=tau(p), "
            "the one-dimensional simple-functor Ext^2 mesh class over an "
            "algebraically closed field."
        ),
        "cases": cases,
        "A4_dimension_vectors": A4_DIMENSION_VECTORS,
        "A4_hammocks": hammock_records,
        "A4_mesh_relation_path": a4_mesh,
        "A4_mesh_cut_edge": {"left_owner": 2, "right_owner": 5},
        "A4_block_split_relation": block_relation,
        "A4_block_K0_charge": block_charge,
        "crossing_relation_relay": crossing,
        "checks": checks,
    }
    cleaned = clean(document)
    OUT_JSON.write_text(json.dumps(cleaned, indent=2) + "\n")
    OUT_MD.write_text(render(cleaned))
    print(json.dumps(cleaned["checks"], indent=2))


if __name__ == "__main__":
    main()
