"""Verify the restricted-representable top gates for mandatory bypass frames.

This is a targeted exact Hom-space audit of the frozen cyclic Nakayama
controls used by the terminal-wall campaign.  It constructs the thin
uniserial modules over GF(2), computes ideal-factor Hom spaces, and checks the
two one-boundary conditions

    v_x M_x <= J(E) M_b,
    ker(M_a -> M_x) <= J(E) M_a,

where E=End_U(P)^op and M_y=U(P,y).  It also compares them with the stronger
literal mesh-annihilation and component-monicity conditions.

Run from the repository root:

    uv run python experiments/op-invariance/factor_hom_bypass_top_gates.py
"""

from __future__ import annotations

from collections import Counter
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

from subcat.thinreps import Rep, hom_basis, rank2


ROOT = Path(__file__).resolve().parents[2]
INPUT_KUPISCH = ROOT / "data/op-invariance/terminal_nakayama_kupisch_2343.json"
INPUT_C3J3 = ROOT / "data/op-invariance/terminal_multifixed_cyclic_nakayama_c3j3.json"
OUTPUT_JSON = ROOT / "data/op-invariance/factor_hom_bypass_top_gates.json"
OUTPUT_MD = ROOT / "results/op-invariance/factor_hom_bypass_top_gates.md"
COMMAND = "uv run python experiments/op-invariance/factor_hom_bypass_top_gates.py"


def file_hash(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def bits(mask: int, n: int) -> list[int]:
    return [vertex for vertex in range(n) if mask >> vertex & 1]


def thin_uniserial_rep(n: int, top: int, length: int) -> Rep:
    layers = [(top + index) % n for index in range(length)]
    position = {vertex: index for index, vertex in enumerate(layers)}
    dimensions = [int(vertex in position) for vertex in range(n)]
    matrices = []
    for source in range(n):
        target = (source + 1) % n
        if not dimensions[target]:
            matrices.append([])
        else:
            matrices.append(
                [
                    int(
                        source in position
                        and position[target] == position[source] + 1
                    )
                ]
            )
    return Rep(f"M({top},{length})", dimensions, matrices)


def flatten(morphism: list[list[int]], source: Rep, target: Rep) -> int:
    vector = 0
    offset = 0
    for vertex in range(len(source.dims)):
        for row in morphism[vertex]:
            for column in range(source.dims[vertex]):
                if row >> column & 1:
                    vector |= 1 << offset
                offset += 1
    return vector


def compose(
    first: list[list[int]], second: list[list[int]], middle: Rep
) -> list[list[int]]:
    """Return second after first, with first: source->middle."""
    answer = []
    for vertex in range(len(middle.dims)):
        rows = []
        for second_row in second[vertex]:
            row = 0
            for middle_column in range(middle.dims[vertex]):
                if second_row >> middle_column & 1:
                    row ^= first[vertex][middle_column]
            rows.append(row)
        answer.append(rows)
    return answer


class ThinFactorHom:
    """Exact GF(2) Hom and ideal-factor ranks for the named thin modules."""

    def __init__(self, data: dict):
        modules = data["exact_AR_reconstruction"]["canonical_modules"]
        self.n_vertices = 1 + max(int(row["top"]) for row in modules.values())
        self.arrows = [
            (vertex, (vertex + 1) % self.n_vertices)
            for vertex in range(self.n_vertices)
        ]
        self.indecomposables = [
            thin_uniserial_rep(
                self.n_vertices,
                int(modules[str(index)]["top"]),
                int(modules[str(index)]["length"]),
            )
            for index in range(len(modules))
        ]
        self.n = len(self.indecomposables)
        self.hom = [
            [
                hom_basis(self.arrows, source, target)
                for target in self.indecomposables
            ]
            for source in self.indecomposables
        ]
        assert max(
            len(space) for row in self.hom for space in row
        ) <= 1, "the named controls should have one-dimensional Hom spaces"

    def through_span(self, source: int, target: int, killed: set[int]) -> list[int]:
        spanning_vectors = []
        for middle in killed:
            for first in self.hom[source][middle]:
                for second in self.hom[middle][target]:
                    composite = flatten(
                        compose(first, second, self.indecomposables[middle]),
                        self.indecomposables[source],
                        self.indecomposables[target],
                    )
                    if composite:
                        spanning_vectors.append(composite)
        return spanning_vectors

    def factor_dimension_A(
        self, source: int, target: int, killed: set[int]
    ) -> int:
        return len(self.hom[source][target]) - rank2(
            self.through_span(source, target, killed)
        )

    def factor_dimension(
        self, shore: str, source: int, target: int, killed: set[int]
    ) -> int:
        if shore == "Q":
            return self.factor_dimension_A(source, target, killed)
        return self.factor_dimension_A(target, source, killed)

    def postcomposition_rank_A(
        self, wall_source: int, source: int, target: int, killed: set[int]
    ) -> int:
        assert len(self.hom[source][target]) == 1
        boundary_map = self.hom[source][target][0]
        killed_domain = self.through_span(wall_source, source, killed)
        chosen = []
        span = list(killed_domain)
        for morphism in self.hom[wall_source][source]:
            vector = flatten(
                morphism,
                self.indecomposables[wall_source],
                self.indecomposables[source],
            )
            if rank2(span + [vector]) > rank2(span):
                chosen.append(morphism)
                span.append(vector)
        killed_target = self.through_span(wall_source, target, killed)
        images = []
        for morphism in chosen:
            image = flatten(
                compose(morphism, boundary_map, self.indecomposables[source]),
                self.indecomposables[wall_source],
                self.indecomposables[target],
            )
            if image:
                images.append(image)
        return rank2(killed_target + images) - rank2(killed_target)

    def postcomposition_rank_op(
        self, wall_source: int, source: int, target: int, killed: set[int]
    ) -> int:
        # In A^op, source->target is target->source in A and
        # Hom_Aop(wall_source,source)=Hom_A(source,wall_source).
        assert len(self.hom[target][source]) == 1
        boundary_map = self.hom[target][source][0]
        killed_domain = self.through_span(source, wall_source, killed)
        chosen = []
        span = list(killed_domain)
        for morphism in self.hom[source][wall_source]:
            vector = flatten(
                morphism,
                self.indecomposables[source],
                self.indecomposables[wall_source],
            )
            if rank2(span + [vector]) > rank2(span):
                chosen.append(morphism)
                span.append(vector)
        killed_target = self.through_span(target, wall_source, killed)
        images = []
        for morphism in chosen:
            image = flatten(
                compose(boundary_map, morphism, self.indecomposables[source]),
                self.indecomposables[target],
                self.indecomposables[wall_source],
            )
            if image:
                images.append(image)
        return rank2(killed_target + images) - rank2(killed_target)

    def postcomposition_rank(
        self,
        shore: str,
        wall_source: int,
        source: int,
        target: int,
        killed: set[int],
    ) -> int:
        if shore == "Q":
            return self.postcomposition_rank_A(
                wall_source, source, target, killed
            )
        return self.postcomposition_rank_op(
            wall_source, source, target, killed
        )

    def factor_composition_rank_A(
        self, source: int, middle: int, target: int, killed: set[int]
    ) -> int:
        killed_target = self.through_span(source, target, killed)
        composites = []
        for first in self.hom[source][middle]:
            for second in self.hom[middle][target]:
                composite = flatten(
                    compose(first, second, self.indecomposables[middle]),
                    self.indecomposables[source],
                    self.indecomposables[target],
                )
                if composite:
                    composites.append(composite)
        return rank2(killed_target + composites) - rank2(killed_target)

    def factor_composition_rank(
        self,
        shore: str,
        source: int,
        middle: int,
        target: int,
        killed: set[int],
    ) -> int:
        if shore == "Q":
            return self.factor_composition_rank_A(
                source, middle, target, killed
            )
        # source->middle->target in A^op is target->middle->source in A.
        return self.factor_composition_rank_A(
            target, middle, source, killed
        )


def normalized_translation_quiver(data: dict, shore: str) -> dict:
    ar = data["exact_AR_reconstruction"]
    arrows = [tuple(edge) for edge in ar["arrows"]]
    tau = {int(source): int(target) for source, target in ar["tau"].items()}
    if shore == "S":
        arrows = [(target, source) for source, target in arrows]
        tau = {target: source for source, target in tau.items()}
    return {"n": len(ar["canonical_modules"]), "arrows": arrows, "tau": tau}


def projective_wall(tq: dict) -> set[int]:
    return set(range(tq["n"])) - set(tq["tau"])


def predecessor_zone(tq: dict, packet: int) -> int:
    zone = packet
    for source, target in tq["arrows"]:
        if packet >> target & 1:
            zone |= 1 << source
    return zone


def projective_covers(data: dict, shore: str) -> dict[int, int]:
    modules = data["exact_AR_reconstruction"]["canonical_modules"]
    n = len(modules)
    if shore == "Q":
        wall = set(data["exact_AR_reconstruction"]["projectives"])
        return {
            index: next(
                int(candidate)
                for candidate, row in modules.items()
                if int(candidate) in wall
                and int(row["top"]) == int(modules[str(index)]["top"])
            )
            for index in range(n)
        }

    wall = set(data["exact_AR_reconstruction"]["injectives_and_reverse_walls"])
    number_of_simples = len(data["algebra"]["Kupisch"])

    def socle(index: int) -> int:
        row = modules[str(index)]
        return (int(row["top"]) + int(row["length"]) - 1) % number_of_simples

    return {
        index: next(candidate for candidate in wall if socle(candidate) == socle(index))
        for index in range(n)
    }


def radical_component_rank(
    model: ThinFactorHom,
    shore: str,
    wall_source: int,
    target: int,
    killed: set[int],
    old_wall: set[int],
) -> int:
    # In the named thin controls End_U(P_i)=GF(2), and the verification below
    # excludes factor-isomorphisms between distinct P_i.  Hence the radical of
    # End_U(P) consists exactly of off-diagonal maps.  Each component Hom space
    # is at most one-dimensional, so a nonzero such composite has rank one.
    return int(
        any(
            model.factor_composition_rank(
                shore, wall_source, middle, target, killed
            )
            for middle in old_wall
            if middle != wall_source
        )
    )


def old_wall_pairwise_nonisomorphic(
    model: ThinFactorHom, shore: str, killed: set[int], old_wall: set[int]
) -> bool:
    dimension = lambda source, target: model.factor_dimension(
        shore, source, target, killed
    )
    for left in old_wall:
        assert dimension(left, left) == 1
        for right in old_wall:
            if left >= right:
                continue
            if not (dimension(left, right) and dimension(right, left)):
                continue
            left_identity = model.factor_composition_rank(
                shore, left, right, left, killed
            )
            right_identity = model.factor_composition_rank(
                shore, right, left, right, killed
            )
            if left_identity and right_identity:
                return False
    return True


def audit_base(
    model: ThinFactorHom,
    data: dict,
    shore: str,
    base: int,
    frame: dict,
    covers: dict[int, int],
) -> dict:
    n = model.n
    x, a, z, b = (frame[key] for key in ("x", "a", "z", "b"))
    tq = normalized_translation_quiver(data, shore)
    old_objects = set(bits(base, n))
    old_wall = old_objects & projective_wall(tq)
    killed = set(range(n)) - old_objects - {x}
    killed_with_x = killed | {x}
    assert old_wall
    assert old_wall_pairwise_nonisomorphic(model, shore, killed, old_wall)

    dimension = lambda source, target, ground=killed: model.factor_dimension(
        shore, source, target, ground
    )
    post_rank = lambda wall_source, source, target: model.postcomposition_rank(
        shore, wall_source, source, target, killed
    )
    radical_rank = lambda wall_source, target: radical_component_rank(
        model, shore, wall_source, target, killed, old_wall
    )

    m_x_dimension = sum(dimension(projective, x) for projective in old_wall)
    m_a_dimension = sum(dimension(projective, a) for projective in old_wall)
    base_a_dimension = sum(
        dimension(projective, a, killed_with_x) for projective in old_wall
    )

    full_faithful_on_old_wall = all(
        dimension(projective, target)
        == dimension(projective, target, killed_with_x)
        for projective in old_wall
        for target in old_objects
    )
    old_death_invariance = all(
        (sum(dimension(projective, target) for projective in old_wall) > 0)
        == (
            sum(
                dimension(projective, target, killed_with_x)
                for projective in old_wall
            )
            > 0
        )
        for target in old_objects
    )
    frame_shadowing = m_x_dimension > 0 or base_a_dimension == 0
    support_form_of_fs = m_a_dimension == 0 or m_x_dimension > 0
    assert frame_shadowing == support_form_of_fs

    literal_boundary_annihilation = all(
        post_rank(projective, x, b) == 0 for projective in old_wall
    )
    mesh_kernel_surjectivity = all(
        dimension(projective, x) == 0
        or (
            dimension(projective, a) == 1
            and post_rank(projective, a, x) == 1
            and post_rank(projective, a, z) == 0
        )
        for projective in old_wall
    )
    assert literal_boundary_annihilation == mesh_kernel_surjectivity

    component_monicity = all(
        post_rank(projective, a, x) == dimension(projective, a)
        for projective in old_wall
    )
    boundary_top_gate = all(
        post_rank(projective, x, b) <= radical_rank(projective, b)
        for projective in old_wall
    )
    fs_radical_kernel_gate = all(
        dimension(projective, a) - post_rank(projective, a, x)
        <= radical_rank(projective, a)
        for projective in old_wall
    )

    trace_targets = []
    all_trace_in_radical = True
    top_escape = True
    for target in sorted(old_objects):
        target_trace_dimension = 0
        target_radical_dimension = 0
        target_m_dimension = 0
        target_top_survivors = 0
        for projective in old_wall:
            m_dimension = dimension(projective, target)
            quotient_dimension = dimension(
                projective, target, killed_with_x
            )
            trace_dimension = m_dimension - quotient_dimension
            radical_dimension = radical_rank(projective, target)
            target_m_dimension += m_dimension
            target_trace_dimension += trace_dimension
            target_radical_dimension += radical_dimension
            all_trace_in_radical &= trace_dimension <= radical_dimension
            target_top_survivors += int(
                m_dimension > max(trace_dimension, radical_dimension)
            )
        if target_trace_dimension:
            trace_targets.append(
                {
                    "target": target,
                    "trace_dimension": target_trace_dimension,
                    "radical_dimension": target_radical_dimension,
                    "M_dimension": target_m_dimension,
                    "top_survivor_count": target_top_survivors,
                    "projective_cover": covers[target],
                    "cover_in_old_wall": covers[target] in old_wall,
                    "cover_survives_base": (
                        covers[target] in old_wall
                        and dimension(covers[target], target, killed_with_x) > 0
                    ),
                }
            )
        if target_m_dimension and not target_top_survivors:
            top_escape = False

    canonical_cover_escape = all(
        row["cover_in_old_wall"] and row["cover_survives_base"]
        for row in trace_targets
    )
    cover_a = covers[a]
    canonical_fs_cover = (
        m_a_dimension == 0
        or (
            cover_a in old_wall
            and post_rank(cover_a, a, x) > 0
        )
    )

    assert boundary_top_gate
    assert fs_radical_kernel_gate
    assert all_trace_in_radical
    assert top_escape
    assert old_death_invariance
    assert frame_shadowing
    assert canonical_cover_escape
    assert canonical_fs_cover

    lost_component_witnesses = []
    for projective in sorted(old_wall):
        for target in sorted(old_objects):
            if dimension(projective, target) and not dimension(
                projective, target, killed_with_x
            ):
                alternatives = [
                    other
                    for other in sorted(old_wall)
                    if dimension(other, target, killed_with_x)
                ]
                lost_component_witnesses.append(
                    {
                        "lost_projective": projective,
                        "target": target,
                        "surviving_projectives": alternatives,
                    }
                )

    return {
        "base": base,
        "old_wall": sorted(old_wall),
        "M_x_dimension": m_x_dimension,
        "M_a_dimension": m_a_dimension,
        "base_M_a_dimension": base_a_dimension,
        "literal_boundary_annihilation": literal_boundary_annihilation,
        "mesh_kernel_surjectivity": mesh_kernel_surjectivity,
        "full_faithful_on_old_wall": full_faithful_on_old_wall,
        "component_monicity": component_monicity,
        "boundary_top_gate": boundary_top_gate,
        "fs_radical_kernel_gate": fs_radical_kernel_gate,
        "all_trace_in_radical": all_trace_in_radical,
        "top_escape": top_escape,
        "old_death_invariance": old_death_invariance,
        "frame_shadowing": frame_shadowing,
        "canonical_cover_escape": canonical_cover_escape,
        "canonical_fs_cover": canonical_fs_cover,
        "trace_targets": trace_targets,
        "lost_component_witnesses": lost_component_witnesses,
    }


def audit_kupisch_shore(data: dict, shore: str, frame: dict) -> dict:
    model = ThinFactorHom(data)
    tq = normalized_translation_quiver(data, shore)
    covers = projective_covers(data, shore)
    full = (1 << model.n) - 1
    frame_mask = sum(1 << frame[key] for key in ("a", "z", "b"))
    rows = []
    for base in range(1 << model.n):
        if base >> frame["x"] & 1 or base & frame_mask != frame_mask:
            continue
        if predecessor_zone(tq, base) != full:
            continue
        if not (set(bits(base, model.n)) & projective_wall(tq)):
            continue
        rows.append(audit_base(model, data, shore, base, frame, covers))

    expected_count = 100 if shore == "Q" else 104
    assert len(rows) == expected_count
    summary_keys = [
        "literal_boundary_annihilation",
        "mesh_kernel_surjectivity",
        "full_faithful_on_old_wall",
        "component_monicity",
        "boundary_top_gate",
        "fs_radical_kernel_gate",
        "all_trace_in_radical",
        "top_escape",
        "old_death_invariance",
        "frame_shadowing",
        "canonical_cover_escape",
        "canonical_fs_cover",
    ]
    summary = {key: sum(row[key] for row in rows) for key in summary_keys}
    lost_profiles = Counter(
        (
            witness["lost_projective"],
            witness["target"],
            tuple(witness["surviving_projectives"]),
        )
        for row in rows
        for witness in row["lost_component_witnesses"]
    )
    return {
        "shore": shore,
        "frame": frame,
        "full_zone_wall_base_count": len(rows),
        "summary_counts": summary,
        "lost_component_witness_profiles": [
            {
                "lost_projective": key[0],
                "target": key[1],
                "surviving_projectives": list(key[2]),
                "base_count": count,
            }
            for key, count in sorted(lost_profiles.items())
        ],
        "bases": rows,
    }


def audit_c3_obstruction(data: dict) -> dict:
    model = ThinFactorHom(data)
    shore = "Q"
    frame = {"x": 2, "a": 6, "z": 3, "b": 8}
    base = 459
    old_objects = set(bits(base, model.n))
    old_wall = old_objects & set(data["exact_AR_reconstruction"]["projectives"])
    killed = set(range(model.n)) - old_objects - {frame["x"]}
    killed_with_x = killed | {frame["x"]}
    assert old_wall_pairwise_nonisomorphic(model, shore, killed, old_wall)

    dimension = lambda source, target, ground=killed: model.factor_dimension(
        shore, source, target, ground
    )
    post_rank = lambda wall_source, source, target: model.postcomposition_rank(
        shore, wall_source, source, target, killed
    )
    radical_rank = lambda wall_source, target: radical_component_rank(
        model, shore, wall_source, target, killed, old_wall
    )
    b = frame["b"]
    x = frame["x"]
    per_projective = []
    for projective in sorted(old_wall):
        m_b = dimension(projective, b)
        quotient_b = dimension(projective, b, killed_with_x)
        trace_b = m_b - quotient_b
        radical_b = radical_rank(projective, b)
        per_projective.append(
            {
                "projective": projective,
                "M_b_dimension": m_b,
                "N_b_dimension": trace_b,
                "J_M_b_dimension": radical_b,
                "base_M_b_dimension": quotient_b,
                "v_x_M_x_rank": post_rank(projective, x, b),
            }
        )

    boundary_top_gate = all(
        row["v_x_M_x_rank"] <= row["J_M_b_dimension"]
        for row in per_projective
    )
    all_trace_in_radical_at_b = all(
        row["N_b_dimension"] <= row["J_M_b_dimension"]
        for row in per_projective
    )
    top_escape_at_b = any(
        row["M_b_dimension"]
        > max(row["N_b_dimension"], row["J_M_b_dimension"])
        for row in per_projective
    )
    literal_boundary_annihilation = all(
        row["v_x_M_x_rank"] == 0 for row in per_projective
    )
    fs_radical_kernel_gate = all(
        dimension(projective, frame["a"])
        - post_rank(projective, frame["a"], x)
        <= radical_rank(projective, frame["a"])
        for projective in old_wall
    )

    assert not boundary_top_gate
    assert not all_trace_in_radical_at_b
    assert not top_escape_at_b
    assert not literal_boundary_annihilation
    assert fs_radical_kernel_gate
    assert dimension(0, b) == 1
    assert dimension(0, b, killed_with_x) == 0

    return {
        "algebra": "kC3/J^3",
        "base": base,
        "frame": frame,
        "x_is_projective": x
        in set(data["exact_AR_reconstruction"]["projectives"]),
        "old_wall": sorted(old_wall),
        "killed_before_base_quotient": sorted(killed),
        "per_projective_at_b": per_projective,
        "literal_boundary_annihilation": literal_boundary_annihilation,
        "boundary_top_gate": boundary_top_gate,
        "all_trace_in_radical_at_b": all_trace_in_radical_at_b,
        "top_escape_at_b": top_escape_at_b,
        "fs_radical_kernel_gate": fs_radical_kernel_gate,
        "projective_cover_of_b": x,
        "mechanism": (
            "U(P0,b)=[x](P0,b) is a nonzero E-top class; its quotient by "
            "[x] is zero, and the canonical projective cover of b is the "
            "toggled projective x itself"
        ),
    }


def markdown_report(result: dict) -> str:
    q = result["kupisch_2343"]["Q"]
    s = result["kupisch_2343"]["S"]

    def count(row: dict, key: str) -> int:
        return row["summary_counts"][key]

    return f"""# Restricted-representable bypass top gates

Date: {result['date']}

Command: `{COMMAND}`

This is a targeted exact Hom-space audit of the frozen Kupisch `(2,3,4,3)`
and `kC3/J^3` controls, not an algebra census.

For `U=(mod A)/[B]`, `P` the old-wall sum, `E=End_U(P)^op`, and
`M_y=U(P,y)`, the checked one-boundary gates are

```text
v_x M_x subset J(E) M_b,
ker(M_a -> M_x) subset J(E) M_a.
```

| condition | Kupisch Q (`{q['full_zone_wall_base_count']}` bases) | Kupisch S (`{s['full_zone_wall_base_count']}` bases) |
|---|---:|---:|
| literal `v_x M_x=0` / mesh-kernel surjectivity | {count(q, 'literal_boundary_annihilation')} | {count(s, 'literal_boundary_annihilation')} |
| full faithfulness after killing `x` | {count(q, 'full_faithful_on_old_wall')} | {count(s, 'full_faithful_on_old_wall')} |
| componentwise monicity `M_a -> M_x` | {count(q, 'component_monicity')} | {count(s, 'component_monicity')} |
| radical boundary gate at `b` | {count(q, 'boundary_top_gate')} | {count(s, 'boundary_top_gate')} |
| radical-kernel FS gate at `a` | {count(q, 'fs_radical_kernel_gate')} | {count(s, 'fs_radical_kernel_gate')} |
| all old `x`-traces lie in `J(E)M_w` | {count(q, 'all_trace_in_radical')} | {count(s, 'all_trace_in_radical')} |
| old-death invariance `(OD)` | {count(q, 'old_death_invariance')} | {count(s, 'old_death_invariance')} |
| frame-shadowing `(FS)` | {count(q, 'frame_shadowing')} | {count(s, 'frame_shadowing')} |

Thus literal mesh annihilation explains only `72/100` Q bases and `76/104`
S bases; component monicity explains only `82/100` and `92/104`.  Passing to
the old-wall `E`-top closes exactly the missing bases: both radical gates hold
on all `100/104` slices.  The single boundary inclusion at `b` propagates to
`[x](P,w) subset J(E)M_w` for every old `w`, so Nakayama gives `(OD)` without
following any positive factor ladder.  The radical-kernel inclusion similarly
gives `(FS)`.

The exact top-escape condition

```text
[x](P,w) + J(E)M_w != M_w
```

is equivalent, by Nakayama, to `(U/[x])(P,w) != 0` when `M_w != 0`; it is a
tool-bearing reformulation of `(OD)`, not an independent proof.  The checked
boundary condition is genuinely stronger: it forces the whole `x`-trace into
the radical and is local to `b`.

At the `kC3/J^3` obstruction `459 -> 463`, the old-wall calculation already
fails before using the fact that `x=2` is a new projective.  At `b=8`,
`U(P0,b)=[x](P0,b)` is one-dimensional, `J(E)M_b=0`, and the base quotient is
zero.  Hence literal annihilation, radical containment, and top escape all
fail; the projective cover of `b` is precisely the toggled `x`.  The FS
radical-kernel gate still holds, agreeing with the fact that this witness
obstructs `(OD)`, not `(FS)`.
"""


def main() -> None:
    kupisch = json.loads(INPUT_KUPISCH.read_text())
    c3j3 = json.loads(INPUT_C3J3.read_text())
    q_frame = {"x": 7, "a": 11, "z": 10, "b": 9}
    s_frame = {"x": 4, "a": 11, "z": 3, "b": 0}
    result = {
        "name": "factor_hom_bypass_top_gates",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "scope": (
            "the 100/104 full-zone wall bases of the frozen Kupisch "
            "(2,3,4,3) Q/S bypass frames and the kC3/J3 mask-459 obstruction; "
            "not an algebra census"
        ),
        "conventions": {
            "modules": "right modules in the campaign; thin left-representation model with matching factor-Hom support",
            "U": "ambient module category factored by the complement of C union {x}",
            "base_category": "U/[x]",
            "P": "direct sum of original projectives surviving in the old base C; x is nonwall in the theorem",
            "E": "End_U(P)^op",
            "M_y": "U(P,y), a finite left E-module by precomposition",
            "N_y": "[x](P,y), the E-submodule of maps factoring through x",
            "radical": "J(E)M_y; in the named thin controls computed from off-diagonal old-wall factor Homs after excluding factor-isomorphisms",
            "opposite_shore": "Hom_Aop(s,t)=Hom_A(t,s); projective covers are original injective envelopes",
            "field": "exact GF(2) linear algebra on split thin uniserial modules",
        },
        "sources": {
            "experiments/op-invariance/factor_hom_bypass_top_gates.py": file_hash(
                ROOT / "experiments/op-invariance/factor_hom_bypass_top_gates.py"
            ),
            str(INPUT_KUPISCH.relative_to(ROOT)): file_hash(INPUT_KUPISCH),
            str(INPUT_C3J3.relative_to(ROOT)): file_hash(INPUT_C3J3),
            "lib/python/subcat/thinreps.py": file_hash(
                ROOT / "lib/python/subcat/thinreps.py"
            ),
        },
        "kupisch_2343": {
            "Q": audit_kupisch_shore(kupisch, "Q", q_frame),
            "S": audit_kupisch_shore(kupisch, "S", s_frame),
        },
        "bare_mesh_obstruction": audit_c3_obstruction(c3j3),
        "verdict": {
            "literal_mesh_annihilation_proves_all_kupisch_bases": False,
            "component_monicity_proves_all_kupisch_bases": False,
            "radical_boundary_gate_proves_all_kupisch_bases": True,
            "radical_kernel_fs_gate_proves_all_kupisch_bases": True,
            "c3j3_mask459_passes_radical_boundary_gate": False,
        },
    }
    OUTPUT_JSON.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    OUTPUT_MD.write_text(markdown_report(result))
    print(markdown_report(result), end="")


if __name__ == "__main__":
    main()
