"""Hostile one-AR-shell Green-fiber sweep on realizable algebras.

Every case is a concrete representation-finite bound-quiver algebra over
GF(2).  Fac uses the full Hom-image Horn system and Sub the independent
joint-kernel Horn system.  Packets are complements of bi-closed residuals.

Run from the repository root:

    bash tools/uv-run python \
      experiments/op-invariance/iyama_shell_realizable_hostile_sweep.py
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime
import itertools
import json
from pathlib import Path
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat import hornlat  # noqa: E402
from subcat.armesh import extract_mesh  # noqa: E402
from subcat.greenfiber import scan_packet_fibers  # noqa: E402


OUT_JSON = ROOT / "data/op-invariance/iyama_shell_realizable_hostile_sweep.json"
OUT_MD = ROOT / "results/op-invariance/iyama_shell_realizable_hostile_sweep.md"


@dataclass(frozen=True)
class Case:
    name: str
    config: dict
    group: str
    certificate: str
    packet_cap: int


def a5_cases():
    n = 5
    for orientation in range(1 << (n - 1)):
        arrows = []
        for edge in range(n - 1):
            source, target = (
                (edge, edge + 1)
                if orientation >> edge & 1
                else (edge + 1, edge)
            )
            arrows.append((f"a{edge}", str(source), str(target)))
        composable = []
        for edge in range(n - 2):
            left, right = arrows[edge], arrows[edge + 1]
            if left[2] == right[1]:
                composable.append([left[0], right[0]])
            elif right[2] == left[1]:
                composable.append([right[0], left[0]])
        for relation_mask in range(1 << len(composable)):
            relations = [
                path
                for index, path in enumerate(composable)
                if relation_mask >> index & 1
            ]
            name = (
                f"A5_o{orientation:04b}_"
                f"r{relation_mask:0{len(composable)}b}"
            )
            yield Case(
                name,
                {
                    "vertices": [str(vertex) for vertex in range(n)],
                    "arrows": arrows,
                    "mono": relations,
                    "bi": [],
                },
                "A5_monomial_quotients",
                "quotient of hereditary Dynkin A5",
                5,
            )


def branch_cases():
    for n, masks, packet_cap in ((5, range(2), 10), (6, range(1, 4), 8)):
        vertices = [str(vertex) for vertex in range(n)]
        arrows = [("a", "0", "1"), ("b", "0", "2"), ("c0", "0", "3")]
        arm = ["c0"]
        for index, source in enumerate(range(3, n - 1), 1):
            arrows.append((f"c{index}", str(source), str(source + 1)))
            arm.append(f"c{index}")
        paths = [[arm[index], arm[index + 1]] for index in range(len(arm) - 1)]
        for mask in masks:
            yield Case(
                f"D{n}_quot_{mask:0{len(paths)}b}",
                {
                    "vertices": vertices,
                    "arrows": arrows,
                    "mono": [
                        path for index, path in enumerate(paths) if mask >> index & 1
                    ],
                    "bi": [],
                },
                "branched_Dynkin_quotients",
                f"quotient of hereditary Dynkin D{n}",
                packet_cap,
            )

    vertices = [str(vertex) for vertex in range(6)]
    arrows = [
        ("a", "0", "1"),
        ("b", "0", "2"),
        ("d", "2", "3"),
        ("c", "0", "4"),
        ("e", "4", "5"),
    ]
    paths = [["b", "d"], ["c", "e"]]
    for mask in range(1, 4):
        yield Case(
            f"E6_quot_{mask:02b}",
            {
                "vertices": vertices,
                "arrows": arrows,
                "mono": [
                    path for index, path in enumerate(paths) if mask >> index & 1
                ],
                "bi": [],
            },
            "branched_Dynkin_quotients",
            "quotient of hereditary Dynkin E6",
            8,
        )


def stored_cases():
    one_point = json.loads(
        (ROOT / "data/op-invariance/one_point_extension_amplifier_probe.json").read_text()
    )
    for row in one_point["finite_cases"]:
        yield Case(
            "onepoint_" + row["case"],
            row["config"],
            "one_point_extensions",
            row["representation_finite_certificate"],
            10,
        )

    rejection = json.loads(
        (ROOT / "data/op-invariance/rejection_amplifier_probe.json").read_text()
    )
    for row in rejection["rows"][:4]:
        yield Case(
            "reject_insert_" + row["case"],
            row["insertion_config"],
            "rejection_insertions",
            "certified inverse singleton insertion over a Dynkin separated base",
            10,
        )

    legal = json.loads(
        (ROOT / "data/op-invariance/legal_rejection_targeted_hunt.json").read_text()
    )
    for index in (0, 1, 3):
        row = legal["chiral_mesh"]["cases"][index]
        yield Case(
            "chiral_" + row["name"],
            row["config"],
            "chiral_binomial_meshes",
            "QPA AR knitting stabilizes below the 60-indecomposable cap",
            10,
        )


def all_cases(groups: set[str] | None):
    cases = [*a5_cases(), *branch_cases(), *stored_cases()]
    if groups:
        cases = [case for case in cases if case.group in groups]
    return cases


def connected(config: dict) -> bool:
    graph = {vertex: set() for vertex in config["vertices"]}
    for _label, source, target in config["arrows"]:
        graph[source].add(target)
        graph[target].add(source)
    seen = {config["vertices"][0]}
    stack = list(seen)
    while stack:
        vertex = stack.pop()
        for neighbor in graph[vertex]:
            if neighbor not in seen:
                seen.add(neighbor)
                stack.append(neighbor)
    return len(seen) == len(graph)


def presentation_key(config: dict):
    """Canonical key up to vertex relabeling for these no-parallel inputs."""
    vertices = config["vertices"]
    index = {vertex: i for i, vertex in enumerate(vertices)}
    arrows = {
        label: (index[source], index[target])
        for label, source, target in config["arrows"]
    }
    if len(set(arrows.values())) != len(arrows):
        raise AssertionError("presentation key requires no parallel arrows")

    def word(path):
        return (arrows[path[0]][0],) + tuple(arrows[label][1] for label in path)

    edges = tuple(arrows.values())
    monomial = tuple(word(path) for path in config.get("mono", []))
    binomial = tuple(
        tuple(sorted((word(left), word(right))))
        for left, right in config.get("bi", [])
    )
    best = None
    for permutation in itertools.permutations(range(len(vertices))):
        def mapped(path):
            return tuple(permutation[vertex] for vertex in path)

        key = (
            tuple(sorted((permutation[x], permutation[y]) for x, y in edges)),
            tuple(sorted(mapped(path) for path in monomial)),
            tuple(
                sorted(
                    tuple(sorted((mapped(left), mapped(right))))
                    for left, right in binomial
                )
            ),
        )
        if best is None or key < best:
            best = key
    return best


def render(payload: dict) -> str:
    lines = [
        "# Realizable hostile sweep for Iyama one-shell compression",
        "",
        f"Date: `{payload['date']}`",
        "",
        f"Command: `{payload['command']}`",
        "",
        "Conventions: right modules over `GF(2)`; Fac is the full Hom-image",
        "Horn closure for quotients of arbitrary finite direct sums; Sub is the",
        "independent joint-kernel Horn closure. The AR shell is extracted from",
        "actual QPA almost-split sequences and projective radical decompositions.",
        "",
        f"- Concrete algebras: `{payload['summary']['case_count']}`.",
        f"- Connected presentations: `{payload['summary']['connected_case_count']}`;",
        f"  presentation-isomorphism classes: `{payload['summary']['presentation_class_count']}`.",
        f"- Packet/side systems: `{payload['summary']['packet_side_count']}`.",
        f"- Exact packet/base/side fibers: `{payload['summary']['exact_fiber_count']}`.",
        f"- One-shell Green collisions: `{payload['summary']['shell_collision_count']}`.",
        f"- Repeated one-shell signature groups: `{payload['summary']['repeated_shell_signature_group_count']}`",
        f"  (`{payload['summary']['shell_signature_base_compression']}` excess base occurrences",
        "  beyond one representative per group, aggregated over packet/side systems).",
        f"- Support-only shell collisions: `{payload['summary']['support_only_collision_count']}`.",
        "",
        "| group | cases/classes | packet sides | exact fibers | Green collisions | support-only collisions |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for group, row in payload["groups"].items():
        lines.append(
            f"| `{group}` | {row['case_count']}/{row['presentation_class_count']} | {row['packet_side_count']} | "
            f"{row['exact_fiber_count']} | {row['shell_collision_count']} | "
            f"{row['support_only_collision_count']} |"
        )
    lines += [
        "",
        "The zero-extended scalar Green vector on the closed undirected one-AR-arrow",
        "neighborhood determines the entire exact restoration fiber in this scope.",
        "This is finite verification, not a locality theorem: the scalar values are",
        "global principal solves and already contain remote residual information.",
        "",
        "Support alone is insufficient. The first stored support-only collision is",
        "included in the JSON certificate; its two bases have the same selected",
        "vertices on the shell but different positive Green heights and different",
        "exact restoration fibers.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--groups", nargs="*")
    parser.add_argument("--timeout", type=int, default=900)
    parser.add_argument("--out-json", type=Path, default=OUT_JSON)
    parser.add_argument("--out-md", type=Path, default=OUT_MD)
    args = parser.parse_args()

    selected = all_cases(set(args.groups) if args.groups else None)
    presentation_keys = {
        case.name: presentation_key(case.config) for case in selected
    }
    rows = []
    with tempfile.TemporaryDirectory(prefix="iyama-shell-realizable-") as temporary:
        for case in selected:
            n, q_family, s_family = hornlat.horn_closed_family(
                case.config, case.name, temporary, timeout=args.timeout
            )
            mesh = extract_mesh(case.config, timeout=args.timeout)
            if mesh is None or mesh["n"] != n:
                raise AssertionError((case.name, n, None if mesh is None else mesh["n"]))
            scan = scan_packet_fibers(mesh, q_family, s_family, case.packet_cap)
            row = {
                "case": case.name,
                "group": case.group,
                "representation_finite_certificate": case.certificate,
                **scan,
            }
            rows.append(row)
            shell_collisions = sum(
                row[side]["shell_collision_count"] for side in ("Q", "S")
            )
            exact_fibers = sum(
                row[side]["base_fiber_count"] for side in ("Q", "S")
            )
            print(
                case.name,
                f"n={n}",
                f"fibers={exact_fibers}",
                f"shell-collisions={shell_collisions}",
                flush=True,
            )

    def aggregate(subset):
        names = [row["case"] for row in subset]
        return {
            "case_count": len(subset),
            "connected_case_count": sum(
                connected(case.config) for case in selected if case.name in names
            ),
            "presentation_class_count": len(
                {presentation_keys[name] for name in names}
            ),
            "packet_side_count": sum(
                row[side]["packet_count"] for row in subset for side in ("Q", "S")
            ),
            "exact_fiber_count": sum(
                row[side]["base_fiber_count"] for row in subset for side in ("Q", "S")
            ),
            "shell_collision_count": sum(
                row[side]["shell_collision_count"] for row in subset for side in ("Q", "S")
            ),
            "repeated_shell_signature_group_count": sum(
                row[side]["repeated_shell_signature_group_count"]
                for row in subset
                for side in ("Q", "S")
            ),
            "shell_signature_base_compression": sum(
                row[side]["shell_signature_base_compression"]
                for row in subset
                for side in ("Q", "S")
            ),
            "support_only_collision_count": sum(
                row[side]["support_only_collision_count"]
                for row in subset
                for side in ("Q", "S")
            ),
        }

    groups = {
        group: aggregate([row for row in rows if row["group"] == group])
        for group in sorted({row["group"] for row in rows})
    }
    first_support_witness = next(
        (
            {
                "case": row["case"],
                **row[side]["support_only_collision_witness"],
            }
            for row in rows
            for side in ("Q", "S")
            if row[side]["support_only_collision_witness"] is not None
        ),
        None,
    )
    command = (
        "bash tools/uv-run python "
        "experiments/op-invariance/iyama_shell_realizable_hostile_sweep.py"
    )
    payload = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": command,
        "conventions": {
            "field": "GF(2)",
            "modules": "finite-dimensional right modules",
            "Fac": "full Hom-image Horn closure, including arbitrary direct sums",
            "Sub": "independent joint-kernel Horn closure",
            "packet": "complement of a Fac- and Sub-closed residual",
            "shell": "closed undirected one-arrow neighborhood in the actual AR mesh",
            "green": "exact rational principal solve, extended by zero on the kept base",
        },
        "summary": aggregate(rows),
        "groups": groups,
        "first_support_only_collision": first_support_witness,
        "cases": rows,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n")
    args.out_md.write_text(render(payload))
    print("wrote", args.out_json, args.out_md)
    if payload["summary"]["shell_collision_count"]:
        raise SystemExit("one-shell Green collision found")


if __name__ == "__main__":
    main()
