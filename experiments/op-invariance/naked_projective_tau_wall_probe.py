"""Probe wall visibility versus intrinsic right rejectivity after killing P.

The underlying additive factors are reconstructed as finite mesh categories
over GF(2).  The positive-part ladder independently recomputes their Hom
dimensions.  For every projective deletion in three A3 controls, the script
enumerates:

* visibility from the surviving ambient projective wall;
* visibility from the relative-extriangulated projective wall;
* visibility from the intrinsic tau-projective wall; and
* intrinsic right-rejective subcategories, by brute-force monic right
  approximations.

It also records the two minimal hand-checkable zero-middle witnesses.  Run:

    uv run python experiments/op-invariance/naked_projective_tau_wall_probe.py
"""

from __future__ import annotations

from collections import defaultdict
from itertools import product
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
DATA = ROOT / "data/op-invariance/naked_projective_tau_wall_probe.json"
RESULT = ROOT / "results/op-invariance/naked_projective_tau_wall_probe.md"


def rref(rows: list[int]) -> tuple[list[int], list[int]]:
    rows = [row for row in rows if row]
    pivot_rows = []
    pivots = []
    while rows:
        rows = [row for row in rows if row]
        if not rows:
            break
        pivot = min((row & -row).bit_length() - 1 for row in rows)
        pos = next(i for i, row in enumerate(rows) if row >> pivot & 1)
        prow = rows.pop(pos)
        rows = [row ^ prow if row >> pivot & 1 else row for row in rows]
        for i, old in enumerate(pivot_rows):
            if old >> pivot & 1:
                pivot_rows[i] ^= prow
        pivot_rows.append(prow)
        pivots.append(pivot)
        order = sorted(range(len(pivots)), key=lambda i: pivots[i])
        pivot_rows = [pivot_rows[i] for i in order]
        pivots = [pivots[i] for i in order]
    return pivot_rows, pivots


def rank(columns: list[int]) -> int:
    return len(rref(columns)[0])


class MeshCategory:
    def __init__(self, mesh: dict, killed: int):
        self.original_n = mesh["n"]
        self.vertices = [v for v in range(self.original_n) if not killed >> v & 1]
        self.pos = {v: i for i, v in enumerate(self.vertices)}
        arrows = []
        for target, middle in mesh["mid"].items():
            for source in middle:
                arrows.append((int(source), int(target)))
        for target, radical in mesh["radp"].items():
            for source in radical:
                arrows.append((int(source), int(target)))
        self.arrows = [arrow for arrow in arrows if arrow[0] in self.pos and arrow[1] in self.pos]
        self.outgoing = defaultdict(list)
        for aid, (source, target) in enumerate(self.arrows):
            self.outgoing[source].append((aid, target))

        # Paths are (start, tuple of arrow ids).  The quivers in this probe
        # are acyclic, so recursive enumeration terminates.
        self.paths = []
        self.path_end = []
        self.path_index = {}
        for source in self.vertices:
            self._add_paths(source, source, ())
        self.by_pair = defaultdict(list)
        for pid, (path, target) in enumerate(zip(self.paths, self.path_end)):
            self.by_pair[(path[0], target)].append(pid)

        # Mesh relations inherited from the original AR category, with every
        # term through a killed vertex deleted.
        base_relations = []
        original_arrows = defaultdict(list)
        for aid, arrow in enumerate(self.arrows):
            original_arrows[arrow].append(aid)
        tau = {int(k): int(v) for k, v in mesh["tau"].items()}
        for target_text, middle in mesh["mid"].items():
            target = int(target_text)
            translate = tau[target]
            if target not in self.pos or translate not in self.pos:
                continue
            terms = []
            for mid in map(int, middle):
                if mid not in self.pos:
                    continue
                left = original_arrows.get((translate, mid), [])
                right = original_arrows.get((mid, target), [])
                if len(left) != 1 or len(right) != 1:
                    raise AssertionError((translate, mid, target, left, right))
                terms.append((left[0], right[0]))
            if terms:
                base_relations.append((translate, target, terms))

        relation_rows = defaultdict(list)
        for rel_source, rel_target, terms in base_relations:
            for prefix_id in self.by_pair[(rel_source, rel_source)]:
                # This identity-only loop is superseded below; retained for
                # clarity that prefixes/suffixes include identities.
                del prefix_id
            prefixes = [
                pid for (source, target), pids in self.by_pair.items()
                if target == rel_source for pid in pids
            ]
            suffixes = [
                pid for (source, target), pids in self.by_pair.items()
                if source == rel_target for pid in pids
            ]
            for pre in prefixes:
                for post in suffixes:
                    pre_start, pre_arrows = self.paths[pre]
                    post_start, post_arrows = self.paths[post]
                    assert post_start == rel_target
                    target = self.path_end[post]
                    row = 0
                    pair_paths = self.by_pair[(pre_start, target)]
                    local = {pid: i for i, pid in enumerate(pair_paths)}
                    for term in terms:
                        arrows_word = pre_arrows + term + post_arrows
                        pid = self.path_index[(pre_start, arrows_word)]
                        row ^= 1 << local[pid]
                    if row:
                        relation_rows[(pre_start, target)].append(row)

        self.hom = {}
        for pair, pids in self.by_pair.items():
            rows, pivots = rref(relation_rows[pair])
            free = [i for i in range(len(pids)) if i not in pivots]
            self.hom[pair] = {
                "pids": pids,
                "rows": rows,
                "pivots": pivots,
                "free": free,
            }

    def _add_paths(self, start: int, current: int, arrows_word: tuple[int, ...]):
        key = (start, arrows_word)
        if key in self.path_index:
            return
        pid = len(self.paths)
        self.path_index[key] = pid
        self.paths.append(key)
        self.path_end.append(current)
        for aid, target in self.outgoing[current]:
            self._add_paths(start, target, arrows_word + (aid,))

    def dim(self, source: int, target: int) -> int:
        data = self.hom.get((source, target))
        return 0 if data is None else len(data["free"])

    def reduce_path_vector(self, source: int, target: int, vector: int) -> int:
        data = self.hom[(source, target)]
        for row, pivot in zip(data["rows"], data["pivots"]):
            if vector >> pivot & 1:
                vector ^= row
        answer = 0
        for out_pos, path_pos in enumerate(data["free"]):
            if vector >> path_pos & 1:
                answer |= 1 << out_pos
        return answer

    def compose(self, left_source: int, middle: int, target: int, g: int, f: int) -> int:
        """Return f*g for g:left_source->middle and f:middle->target."""
        left_data = self.hom[(left_source, middle)]
        right_data = self.hom[(middle, target)]
        target_data = self.hom[(left_source, target)]
        target_local = {pid: i for i, pid in enumerate(target_data["pids"])}
        vector = 0
        for gi, gpos in enumerate(left_data["free"]):
            if not (g >> gi & 1):
                continue
            gpid = left_data["pids"][gpos]
            _, garrows = self.paths[gpid]
            for fi, fpos in enumerate(right_data["free"]):
                if not (f >> fi & 1):
                    continue
                fpid = right_data["pids"][fpos]
                _, farrows = self.paths[fpid]
                pid = self.path_index[(left_source, garrows + farrows)]
                vector ^= 1 << target_local[pid]
        return self.reduce_path_vector(left_source, target, vector)

    def has_monic_right_approx(self, subset: int, target: int) -> bool:
        dvertices = [v for v in self.vertices if subset >> self.pos[v] & 1]
        if target in dvertices:
            return True
        if not dvertices:
            return True
        max_mult = max(self.dim(d, target) for d in dvertices)
        for multiplicities in product(range(max_mult + 1), repeat=len(dvertices)):
            copies = [
                d for d, mult in zip(dvertices, multiplicities) for _ in range(mult)
            ]
            # A monomorphism cannot have a larger representable Hom row than
            # the target, and a right approximation must match every D row.
            row_dims = {
                z: sum(self.dim(z, d) for d in copies) for z in self.vertices
            }
            if any(row_dims[z] > self.dim(z, target) for z in self.vertices):
                continue
            if any(row_dims[d] != self.dim(d, target) for d in dvertices):
                continue
            component_spaces = [self.dim(d, target) for d in copies]
            total_coordinates = sum(component_spaces)
            for fmask in range(1 << total_coordinates):
                components = []
                offset = 0
                for d, width in zip(copies, component_spaces):
                    components.append((d, (fmask >> offset) & ((1 << width) - 1)))
                    offset += width
                monic = True
                surjective_on_d = True
                for z in self.vertices:
                    columns = []
                    for d, f in components:
                        for basis in range(self.dim(z, d)):
                            columns.append(self.compose(z, d, target, 1 << basis, f))
                    current_rank = rank(columns)
                    if current_rank != len(columns):
                        monic = False
                        break
                    if z in dvertices and current_rank != self.dim(z, target):
                        surjective_on_d = False
                        break
                if monic and surjective_on_d:
                    return True
        return False

    def right_rejective_family(self) -> set[int]:
        family = set()
        for subset in range(1 << len(self.vertices)):
            if all(self.has_monic_right_approx(subset, x) for x in self.vertices):
                family.add(subset)
        return family


def factor_tq(mesh: dict, killed_vertex: int) -> dict:
    arrows = []
    for target, middle in mesh["mid"].items():
        arrows.extend((int(source), int(target)) for source in middle)
    for target, radical in mesh["radp"].items():
        arrows.extend((int(source), int(target)) for source in radical)
    survivors = {v for v in range(mesh["n"]) if v != killed_vertex}
    arrows = [arrow for arrow in arrows if arrow[0] in survivors and arrow[1] in survivors]
    incoming = defaultdict(list)
    for source, target in arrows:
        incoming[target].append(source)
    tau = {}
    for source_text, target in mesh["tau"].items():
        source = int(source_text)
        if source in survivors and target in survivors and incoming[source]:
            tau[source] = target
    return {"vertices": sorted(survivors), "arrows": arrows, "tau": tau}


def original_tq(mesh: dict) -> dict:
    arrows = []
    for target, middle in mesh["mid"].items():
        arrows.extend((int(source), int(target)) for source in middle)
    for target, radical in mesh["radp"].items():
        arrows.extend((int(source), int(target)) for source in radical)
    return {
        "n": mesh["n"],
        "arrows": arrows,
        "tau": {int(source): int(target) for source, target in mesh["tau"].items()},
    }


def bits(mask: int) -> list[int]:
    return [vertex for vertex in range(mask.bit_length()) if mask >> vertex & 1]


def factor_ladder_data(tq: dict, outside: int):
    vertices = bits(outside)
    index = {vertex: pos for pos, vertex in enumerate(vertices)}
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
        theta_rows.append(tuple(sorted(row.items())))
        translate = tq["tau"].get(vertex)
        tau_rows.append(index[translate] if translate in vertex_set and row else None)

    def theta(vector):
        result = [0] * len(vertices)
        for target, coefficient in enumerate(vector):
            for source, multiplicity in theta_rows[target]:
                result[source] += coefficient * multiplicity
        return result

    def tau(vector):
        result = [0] * len(vertices)
        for source, coefficient in enumerate(vector):
            translate = tau_rows[source]
            if coefficient and translate is not None:
                result[translate] += coefficient
        return result

    return vertices, index, theta, tau


def radical_layers(tq: dict, outside: int, start_vertex: int) -> list[list[int]]:
    vertices, index, theta, tau = factor_ladder_data(tq, outside)
    previous_two = [0] * len(vertices)
    previous_two[index[start_vertex]] = 1
    layers = [[start_vertex]]
    previous_one = theta(previous_two)
    steps = 0
    while any(previous_one):
        layers.append(
            [vertices[pos] for pos, coefficient in enumerate(previous_one) if coefficient]
        )
        steps += 1
        if steps > 100:
            raise RuntimeError("factor ladder did not terminate")
        current = [
            max(0, left - right)
            for left, right in zip(theta(previous_one), tau(previous_two))
        ]
        previous_two, previous_one = previous_one, current
    return layers


def visible_family(tq: dict, killed_packet: int, wall: int) -> set[int]:
    full = (1 << tq["n"]) - 1
    factor_ground = full ^ killed_packet
    family = set()
    state = factor_ground
    while True:
        outside = full ^ (killed_packet | state)
        good = True
        for vertex in bits(outside):
            reaches = any(
                wall >> root & 1
                for layer in radical_layers(tq, outside, vertex)
                for root in layer
            )
            if not reaches:
                good = False
                break
        if good:
            family.add(state)
        if state == 0:
            break
        state = (state - 1) & factor_ground
    return family


def family_profile(family: set[int], ground: list[int]) -> list[int]:
    return [sum(mask.bit_count() == rank for mask in family) for rank in range(len(ground) + 1)]


def ladder_hom_dims(tq: dict) -> dict[tuple[int, int], int]:
    vertices = tq["vertices"]
    incoming = defaultdict(list)
    for source, target in tq["arrows"]:
        incoming[target].append(source)
    answer = {}
    for target in vertices:
        prev2 = {target: 1}
        acc = defaultdict(int, prev2)
        prev1 = defaultdict(int)
        for source in incoming[target]:
            prev1[source] += 1
        while prev1:
            for source, coeff in prev1.items():
                acc[source] += coeff
            current = defaultdict(int)
            for vertex, coeff in prev1.items():
                for source in incoming[vertex]:
                    current[source] += coeff
            for vertex, coeff in prev2.items():
                translate = tq["tau"].get(vertex)
                if translate is not None:
                    current[translate] -= coeff
            current = defaultdict(int, {v: max(0, c) for v, c in current.items() if c > 0})
            prev2, prev1 = prev1, current
        for source in vertices:
            answer[(source, target)] = acc[source]
    return answer


def family_record(family: set[int], ground: list[int]) -> dict:
    return {
        "count": len(family),
        "profile": family_profile(family, ground),
        "subsets": [bits(mask) for mask in sorted(family)],
    }


def minimal_witnesses() -> dict:
    all_two = {0, 1, 2, 3}
    return {
        "hereditary_A2_kill_nonsimple_projective": {
            "survivors": {"0": "S (simple projective)", "1": "T (simple injective)"},
            "canonical_extriangle": "S -> 0 -> T",
            "cross_homs_zero": True,
            "walls": {
                "old_plus": [0],
                "relative_extriangulated_plus": [0],
                "intrinsic_tau_plus": [0, 1],
                "cut_plus": [1],
                "relative_extriangulated_minus": [1],
                "intrinsic_tau_minus": [0, 1],
                "cut_minus": [0],
            },
            "families": {
                "ambient_quotient_closed": family_record({2, 3}, [0, 1]),
                "extriangulated_deflation_closed": family_record({2, 3}, [0, 1]),
                "intrinsic_plus_root_visibility": family_record(all_two, [0, 1]),
                "intrinsic_right_rejective": family_record(all_two, [0, 1]),
                "ambient_submodule_closed": family_record({1, 3}, [0, 1]),
                "extriangulated_inflation_closed": family_record({1, 3}, [0, 1]),
                "intrinsic_minus_root_visibility": family_record(all_two, [0, 1]),
                "intrinsic_left_rejective": family_record(all_two, [0, 1]),
            },
        },
        "dual_numbers_kx_over_x2_kill_projective_injective": {
            "survivors": {"0": "S"},
            "canonical_extriangle": "S -> 0 -> S",
            "walls": {
                "old_plus": [],
                "relative_extriangulated_plus": [],
                "intrinsic_tau_plus": [0],
                "cut_plus": [0],
                "relative_extriangulated_minus": [],
                "intrinsic_tau_minus": [0],
                "cut_minus": [0],
            },
            "families": {
                "ambient_quotient_closed": family_record({1}, [0]),
                "extriangulated_deflation_closed": family_record({1}, [0]),
                "intrinsic_plus_root_visibility": family_record({0, 1}, [0]),
                "intrinsic_right_rejective": family_record({0, 1}, [0]),
                "ambient_submodule_closed": family_record({1}, [0]),
                "extriangulated_inflation_closed": family_record({1}, [0]),
                "intrinsic_minus_root_visibility": family_record({0, 1}, [0]),
                "intrinsic_left_rejective": family_record({0, 1}, [0]),
            },
        },
    }


def render_results(payload: dict) -> str:
    lines = [
        "# Naked projective tau-wall probe",
        "",
        "Command:",
        "",
        "```text",
        "uv run python experiments/op-invariance/naked_projective_tau_wall_probe.py",
        "```",
        "",
        "The mesh categories and monic right approximations are enumerated over GF(2).",
        "The displayed inward-A3 separation itself is field-independent: the empty",
        "subcategory is always right rejective, while the listed object receives no",
        "nonzero map from the intrinsic plus wall.",
        "",
        "| algebra | killed P | old wall | relative wall | intrinsic wall | cut | old visibility | relative visibility | intrinsic visibility | RR |",
        "|---|---:|---|---|---|---|---:|---:|---:|---:|",
    ]
    for row in payload["controls"]:
        wall = row["walls"]
        fam = row["families"]
        lines.append(
            f"| {row['algebra']} | {row['killed_projective']} | {wall['old_plus']} "
            f"| {wall['relative_extriangulated_plus']} | {wall['intrinsic_tau_plus']} "
            f"| {wall['cut_plus']} | {fam['ambient_old_visibility']['count']} "
            f"| {fam['relative_projective_visibility']['count']} "
            f"| {fam['intrinsic_tau_visibility']['count']} "
            f"| {fam['intrinsic_right_rejective']['count']} |"
        )
    lines += [
        "",
        "Decisive inward-A3 rows:",
        "",
        "- killing endpoint P0: intrinsic visibility has 12 subsets, RR has 16;",
        "  object 3 has zero Hom from every intrinsic plus-projective;",
        "- killing endpoint P2 is the dual-shaped plus-side witness: 12 versus 16;",
        "- killing the central simple P1 gives equality, 20 versus 20.",
        "",
        "The JSON contains every accepted subset and the independently matched Hom",
        "dimension tables.",
    ]
    return "\n".join(lines) + "\n"


def main():
    source = json.loads(SOURCE.read_text())
    controls = []
    expected_counts = {
        ("A3_fork", 0): (8, 12, 12, 16),
        ("A3_fork", 1): (12, 20, 20, 20),
        ("A3_fork", 2): (8, 12, 12, 16),
        ("A3_line", 0): (6, 6, 6, 10),
        ("A3_line", 1): (8, 12, 24, 24),
        ("A3_line", 2): (12, 18, 18, 18),
        ("A3_rad2", 0): (6, 6, 12, 12),
        ("A3_rad2", 1): (6, 6, 12, 12),
        ("A3_rad2", 2): (9, 12, 12, 12),
        ("A4_line", 0): (24, 24, 24, 32),
        ("A4_line", 1): (30, 48, 48, 80),
        ("A4_line", 2): (40, 72, 144, 144),
        ("A4_line", 3): (60, 96, 96, 96),
        ("A4_mixed", 0): (40, 72, 72, 84),
        ("A4_mixed", 1): (60, 108, 108, 108),
        ("A4_mixed", 2): (20, 60, 120, 160),
        ("A4_mixed", 3): (60, 96, 96, 96),
    }
    for name in ("A3_fork", "A3_line", "A3_rad2", "A4_line", "A4_mixed"):
        mesh = source["mesh_data"][name]
        projectives = [int(v) for v, value in mesh["proj"].items() if value]
        for killed in projectives:
            category = MeshCategory(mesh, 1 << killed)
            tq = factor_tq(mesh, killed)
            full_tq = original_tq(mesh)
            expected_hom = ladder_hom_dims(tq)
            actual_hom = {
                (x, y): category.dim(x, y)
                for x in category.vertices
                for y in category.vertices
            }
            assert actual_hom == expected_hom
            rr = category.right_rejective_family()
            rr_global = {
                sum(
                    1 << vertex
                    for pos, vertex in enumerate(category.vertices)
                    if mask >> pos & 1
                )
                for mask in rr
            }
            plus = [v for v in category.vertices if v not in tq["tau"]]
            old_wall = sum(1 << v for v in projectives if v != killed)
            relative_wall = old_wall | sum(
                1 << source
                for source, target in full_tq["tau"].items()
                if target == killed and source != killed
            )
            intrinsic_wall = sum(1 << v for v in plus)
            families = {
                "ambient_old_visibility": visible_family(
                    full_tq, 1 << killed, old_wall
                ),
                "relative_projective_visibility": visible_family(
                    full_tq, 1 << killed, relative_wall
                ),
                "intrinsic_tau_visibility": visible_family(
                    full_tq, 1 << killed, intrinsic_wall
                ),
                "intrinsic_right_rejective": rr_global,
            }
            counts = tuple(len(families[key]) for key in families)
            assert counts == expected_counts[(name, killed)], (name, killed, counts)
            invisible_from_intrinsic = [
                x
                for x in category.vertices
                if all(category.dim(q, x) == 0 for q in plus)
            ]
            controls.append(
                {
                    "algebra": name,
                    "killed_projective": killed,
                    "survivors": category.vertices,
                    "walls": {
                        "old_plus": bits(old_wall),
                        "relative_extriangulated_plus": bits(relative_wall),
                        "intrinsic_tau_plus": plus,
                        "cut_plus": bits(intrinsic_wall & ~relative_wall),
                    },
                    "invisible_from_intrinsic_plus_before_further_quotient": invisible_from_intrinsic,
                    "families": {
                        key: family_record(value, category.vertices)
                        for key, value in families.items()
                    },
                    "equalities": {
                        "ambient_equals_relative_visibility": families["ambient_old_visibility"]
                        == families["relative_projective_visibility"],
                        "relative_equals_intrinsic_visibility": families["relative_projective_visibility"]
                        == families["intrinsic_tau_visibility"],
                        "intrinsic_visibility_equals_RR": families["intrinsic_tau_visibility"]
                        == families["intrinsic_right_rejective"],
                        "intrinsic_visibility_is_subset_of_RR": families["intrinsic_tau_visibility"]
                        <= families["intrinsic_right_rejective"],
                    },
                    "intrinsic_visible_but_not_RR": [
                        bits(mask)
                        for mask in sorted(
                            families["intrinsic_tau_visibility"]
                            - families["intrinsic_right_rejective"]
                        )
                    ],
                    "factor_hom_dimensions": {
                        f"{source}->{target}": dimension
                        for (source, target), dimension in sorted(actual_hom.items())
                    },
                }
            )

    payload = {
        "schema": "naked_projective_tau_wall_probe_v1",
        "conventions": {
            "mesh_field": "GF(2)",
            "family_state": "a subset of surviving indecomposables killed at the next factor step",
            "visibility": "every object left after the next factor receives a nonzero map from a surviving marked wall object",
            "right_rejective": "every indecomposable has a monic right add(state)-approximation",
            "relative_plus_wall": "pi add(A,tau^-P)",
            "intrinsic_plus_wall": "plus-projective vertices of the additive factor tau-category",
        },
        "minimal_witnesses": minimal_witnesses(),
        "controls": controls,
        "verdict": (
            "The intrinsic tau-projective wall can contain cut-projectives not in the "
            "extriangulated wall, and even when the two walls agree their rooted-factor "
            "visibility family can be strictly smaller than intrinsic right rejectivity."
        ),
    }
    DATA.write_text(json.dumps(payload, indent=2) + "\n")
    RESULT.write_text(render_results(payload))
    print(f"wrote {DATA.relative_to(ROOT)}")
    print(f"wrote {RESULT.relative_to(ROOT)}")
    print("all 17 A3/A4 projective-deletion controls passed")


if __name__ == "__main__":
    main()
