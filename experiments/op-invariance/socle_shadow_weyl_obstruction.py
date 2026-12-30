"""Exact obstruction to recovering OP boundary ranks from ``H_soc(A)``.

The script has three fixed tasks.

1.  It compares the split lollipops

       A_m = k(1 -a-> 2, x:2->2)/(a*x, x^m),  m=2,3,

    which have isomorphic separated-socle algebras.  Their exact Fac/Sub Horn
    systems give different two-edge hit tensors.
2.  It computes the object and closed-state fibres of the canonical socle
    shadow ``X |-> (top X, X*Omega)``.  The target is the epimorphism locus in
    the hereditary algebra of type ``A3 disjoint-union A1``.
3.  It identifies the two target no-hit loci with upper Bruhat intervals in
    ``W(A3) x W(A1)`` and checks the crossing/bowtie/D5 controls recorded by
    the earlier exact certificates.

This is a fixed structural certificate, not an algebra census and not an OP
proof.  The closure rules use genuine direct-sum generation.
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter, defaultdict, deque
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
LEAF_JSON = ROOT / "data/op-invariance/leaf_boundary_rotation_probe.json"
BRIDGE_JSON = ROOT / "data/op-invariance/bridge_boundary_fiber_probe.json"
FOREST_JSON = ROOT / "data/op-invariance/two_forest_leaf_obstruction.json"
OUT_JSON = ROOT / "data/op-invariance/socle_shadow_weyl_obstruction.json"
OUT_MD = ROOT / "results/op-invariance/socle_shadow_weyl_obstruction.md"


# A_2 = k(1-a->2, x:2->2)/(a*x,x^2).  Modules are
# 0=P1, 1=P2, 2=S1, 3=S2, 4=I2.  The only non-unary Fac implication is the
# genuine direct-sum generation {P1,P2}->I2.
M2_Q_RULES = [
    ((0,), 2),
    ((1,), 3),
    ((4,), 2),
    ((4,), 3),
    ((0, 1), 4),
]
M2_S_RULES = [
    ((0,), 3),
    ((1,), 3),
    ((4,), 0),
    ((4,), 1),
    ((4,), 3),
]

# Indecomposables in the epimorphism locus of H_soc.  The two omitted
# indecomposables of H_soc are the pure minus simples S2- and S1-.
TARGET_NAMES = {
    0: "E_a",
    1: "E_x",
    2: "S1+",
    3: "S2+",
    4: "E_ax",
    5: "S2-",
    6: "S1-",
}
TARGET_Q_RULES = [
    ((0,), 2),
    ((1,), 3),
    ((4,), 2),
    ((4,), 3),
    ((0, 1), 4),
]
TARGET_ACTIVE = {"a": frozenset({0, 4}), "x": frozenset({1, 4})}

# Shadows of the m=2 indecomposables are pairwise distinct.
M2_SHADOW = {
    0: frozenset({0}),  # P1 -> E_a
    1: frozenset({1}),  # P2 -> E_x
    2: frozenset({2}),  # S1 -> S1+
    3: frozenset({3}),  # S2 -> S2+
    4: frozenset({4}),  # I2 -> E_ax
}

# Numbering from leaf_boundary_rotation_probe.json:
# 0=P1, 1=P2, 2=S1, 3=I2, 4=S2, 5=P2^(A_2), 6=I2^(A_2).
M3_SHADOW = {
    0: frozenset({0}),
    1: frozenset({1}),
    2: frozenset({2}),
    3: frozenset({4}),
    4: frozenset({3}),
    5: frozenset({3}),
    6: frozenset({0, 3}),
}
M3_ACTIVE = {"a": frozenset({0, 3, 6}), "x": frozenset({1, 3})}
M2_ACTIVE = {"a": frozenset({0, 4}), "x": frozenset({1, 4})}


def close(
    seed: frozenset[int], rules: list[tuple[tuple[int, ...], int]]
) -> frozenset[int]:
    state = set(seed)
    changed = True
    while changed:
        changed = False
        for premise, target in rules:
            if target not in state and set(premise) <= state:
                state.add(target)
                changed = True
    return frozenset(state)


def closed_family(
    n: int, rules: list[tuple[tuple[int, ...], int]]
) -> set[frozenset[int]]:
    bottom = close(frozenset(), rules)
    family = {bottom}
    queue = deque([bottom])
    while queue:
        state = queue.popleft()
        for element in range(n):
            extension = close(state | {element}, rules)
            if extension not in family:
                family.add(extension)
                queue.append(extension)
    return family


def profile(states) -> list[int]:
    states = list(states)
    degree = max((len(state) for state in states), default=0)
    return [sum(len(state) == rank for state in states) for rank in range(degree + 1)]


def bit_tensor(
    family: set[frozenset[int]], active: dict[str, frozenset[int]]
) -> dict[str, list[int]]:
    answer = {}
    for hit_a in (False, True):
        for hit_x in (False, True):
            label = f"{int(hit_a)}{int(hit_x)}"
            answer[label] = profile(
                state
                for state in family
                if bool(state & active["a"]) == hit_a
                and bool(state & active["x"]) == hit_x
            )
    return answer


def shadow_state(
    state: frozenset[int], shadows: dict[int, frozenset[int]]
) -> frozenset[int]:
    generators: set[int] = set()
    for module in state:
        generators.update(shadows[module])
    return close(frozenset(generators), TARGET_Q_RULES)


def serialize_state(state: frozenset[int]) -> list[str]:
    return [TARGET_NAMES[index] for index in sorted(state)]


# W(A3)=S4.  Diagram nodes are 0--1--2; the lollipop H_soc orientation is
# 0 -> 1 <- 2.  In the right-module ORT convention the sink precedes the two
# commuting sources, so c=(1,0,2).  The first three slots are the right
# projectives S2-, E_a, E_x.
Permutation = tuple[int, int, int, int]
IDENTITY: Permutation = (1, 2, 3, 4)
C_ORDER = (1, 0, 2)
SLOT_MODULES = (5, 0, 1, 4, 3, 2)


def right_multiply_simple(w: Permutation, simple: int) -> Permutation:
    value = list(w)
    value[simple], value[simple + 1] = value[simple + 1], value[simple]
    return tuple(value)


def build_weyl_group():
    length = {IDENTITY: 0}
    reduced_word = {IDENTITY: ()}
    queue = deque([IDENTITY])
    while queue:
        w = queue.popleft()
        for simple in range(3):
            target = right_multiply_simple(w, simple)
            if target not in length:
                length[target] = length[w] + 1
                reduced_word[target] = reduced_word[w] + (simple,)
                queue.append(target)
    assert len(length) == 24 and max(length.values()) == 6
    return length, reduced_word


LENGTH, REDUCED_WORD = build_weyl_group()
SIMPLE = {
    simple: right_multiply_simple(IDENTITY, simple) for simple in range(3)
}


def multiply(x: Permutation, y: Permutation) -> Permutation:
    for simple in REDUCED_WORD[y]:
        x = right_multiply_simple(x, simple)
    return x


def from_word(word: tuple[int, ...]) -> Permutation:
    value = IDENTITY
    for simple in word:
        value = right_multiply_simple(value, simple)
    return value


def left_multiply_simple(simple: int, w: Permutation) -> Permutation:
    return multiply(SIMPLE[simple], w)


def sorting_positions(w: Permutation) -> frozenset[int]:
    current = w
    selected: set[int] = set()
    position = 0
    while LENGTH[current]:
        changed = False
        for simple in C_ORDER:
            candidate = left_multiply_simple(simple, current)
            if LENGTH[candidate] < LENGTH[current]:
                current = candidate
                selected.add(position)
                changed = True
            position += 1
        if not changed:
            raise RuntimeError("A3 c-sorting scan stalled")
    if selected and max(selected) >= 6:
        raise AssertionError("A3 sorting word escaped c^2")
    return frozenset(selected)


def bruhat_lower(y: Permutation) -> set[Permutation]:
    lower = {IDENTITY}
    for simple in REDUCED_WORD[y]:
        lower |= {right_multiply_simple(x, simple) for x in tuple(lower)}
    return lower


BRUHAT_LOWER = {w: bruhat_lower(w) for w in LENGTH}


def main() -> None:
    leaf_bytes = LEAF_JSON.read_bytes()
    bridge_bytes = BRIDGE_JSON.read_bytes()
    forest_bytes = FOREST_JSON.read_bytes()
    leaf = json.loads(leaf_bytes)
    bridge = json.loads(bridge_bytes)
    forest = json.loads(forest_bytes)

    m3 = leaf["lollipop"]
    m3_q_rules = [
        (tuple(premise), target) for premise, target in m3["Q_rules"]
    ]
    m3_s_rules = [
        (tuple(premise), target) for premise, target in m3["S_rules"]
    ]

    m2_q = closed_family(5, M2_Q_RULES)
    m2_s = closed_family(5, M2_S_RULES)
    m3_q = closed_family(7, m3_q_rules)
    m3_s = closed_family(7, m3_s_rules)
    assert profile(m2_q) == profile(m2_s) == [1, 2, 3, 3, 2, 1]
    assert profile(m3_q) == profile(m3_s) == [1, 2, 3, 4, 4, 3, 2, 1]

    m2_q_tensor = bit_tensor(m2_q, M2_ACTIVE)
    m2_s_tensor = bit_tensor(m2_s, M2_ACTIVE)
    m3_q_tensor = bit_tensor(m3_q, M3_ACTIVE)
    m3_s_tensor = bit_tensor(m3_s, M3_ACTIVE)
    assert m2_q_tensor == m2_s_tensor
    assert m3_q_tensor == m3_s_tensor
    assert m2_q_tensor != m3_q_tensor

    target_epi = closed_family(5, TARGET_Q_RULES)
    m2_images: dict[frozenset[int], list[frozenset[int]]] = defaultdict(list)
    m3_images: dict[frozenset[int], list[frozenset[int]]] = defaultdict(list)
    for state in m2_q:
        m2_images[shadow_state(state, M2_SHADOW)].append(state)
    for state in m3_q:
        m3_images[shadow_state(state, M3_SHADOW)].append(state)
    assert set(m2_images) == target_epi == set(m3_images)
    assert all(len(fibre) == 1 for fibre in m2_images.values())
    assert Counter(map(len, m3_images.values())) == Counter({1: 7, 2: 4, 5: 1})

    # A visible rank failure: S2 and {S2,U2} have the same shadow S2+.
    m3_rank_witness = (frozenset({4}), frozenset({4, 5}))
    assert all(state in m3_q for state in m3_rank_witness)
    assert shadow_state(m3_rank_witness[0], M3_SHADOW) == shadow_state(
        m3_rank_witness[1], M3_SHADOW
    ) == frozenset({3})

    # Add the two pure minus simples to recover all of L_Q(H_soc).
    full_h_rules = TARGET_Q_RULES
    full_h_family = closed_family(7, full_h_rules)
    assert len(full_h_family) == 48
    w0 = max(LENGTH, key=LENGTH.get)
    assert sorting_positions(w0) == frozenset(range(6))
    weyl_states = {}
    for w in LENGTH:
        missing = {SLOT_MODULES[position] for position in sorting_positions(w)}
        for a1_length in (0, 1):
            state = set(range(7)) - missing
            if a1_length:
                state.remove(6)
            weyl_states[(w, a1_length)] = frozenset(state)
    assert set(weyl_states.values()) == full_h_family
    image_coordinates = {
        coordinate
        for coordinate, state in weyl_states.items()
        if state in target_epi
    }
    assert len(image_coordinates) == 12

    interval_records = {}
    for edge, active in TARGET_ACTIVE.items():
        positions = frozenset(
            position
            for position, module in enumerate(SLOT_MODULES)
            if module in active
        )
        word = tuple(C_ORDER[position % 3] for position in sorted(positions))
        threshold = from_word(word)
        assert LENGTH[threshold] == 2
        no_hit = {
            coordinate
            for coordinate, state in weyl_states.items()
            if not state & active
        }
        interval = {
            (w, a1_length)
            for w in LENGTH
            for a1_length in (0, 1)
            if threshold in BRUHAT_LOWER[w]
        }
        assert no_hit == interval
        relative_profile = [
            sum(
                LENGTH[w] + a1_length - 2 == degree
                for w, a1_length in interval
            )
            for degree in range(6)
        ]
        assert relative_profile == [1, 4, 7, 7, 4, 1]
        image_no_hit = interval & image_coordinates
        assert len(image_no_hit) == 6
        interval_records[edge] = {
            "active_target_roots": [TARGET_NAMES[i] for i in sorted(active)],
            "active_sorting_positions": sorted(positions),
            "threshold_word": list(word),
            "threshold_permutation": list(threshold),
            "upper_interval_size_in_WA3xWA1": len(interval),
            "upper_interval_relative_profile": relative_profile,
            "states_in_socle_shadow_image": len(image_no_hit),
        }

    # The same target interval has different pullback sizes for m=2 and m=3.
    no_hit_pullbacks = {}
    for edge in ("a", "x"):
        no_hit_pullbacks[edge] = {
            "m2": sum(not (state & M2_ACTIVE[edge]) for state in m2_q),
            "m3": sum(not (state & M3_ACTIVE[edge]) for state in m3_q),
        }
    assert no_hit_pullbacks == {"a": {"m2": 6, "m3": 8}, "x": {"m2": 6, "m3": 12}}

    crossing = bridge["cases"]["crossing"]
    bowtie = bridge["cases"]["bowtie"]
    assert [
        len(crossing["ideals"][ideal]["hit_module_indices"])
        for ideal in ("ac", "bd")
    ] == [1, 1]
    assert [
        len(bowtie["ideals"][ideal]["hit_module_indices"])
        for ideal in ("a1a3", "a2a4")
    ] == [1, 1]

    d5 = forest["cases"]["d5_hidden_layer"]
    assert d5["G_soc_edges"] == [["h+", "k-"], ["i+", "j-"]]
    assert d5["right_projective_Pi_basis"] == ["e_i", "u", "ua", "uc"]
    assert d5["right_injective_Ij_dimension"] == 3
    # Crossing and D5 have exactly the same split separated-socle algebra:
    # two A2 components and six isolated vertices.  Relabel the two edges and
    # the unused vertex as displayed in the output.
    crossing_hsoc_edges = [["1+", "3-"], ["2+", "4-"]]
    d5_hsoc_edges = d5["G_soc_edges"]

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    command = (
        "bash tools/uv-run python "
        "experiments/op-invariance/socle_shadow_weyl_obstruction.py"
    )
    payload = {
        "date": now,
        "command": command,
        "scope": (
            "exact split m=2 and m=3 lollipop Horn/shadow comparison, exact "
            "W(A3)xW(A1) interval check, and read-only audit of the certified "
            "crossing, bowtie, and D5 controls; not a census"
        ),
        "field_scope": (
            "lollipop Horn rules and path arguments are field-independent; "
            "crossing/bowtie active-locus inputs were computed over GF(2)"
        ),
        "module_convention": "right modules",
        "source_artifacts": {
            str(LEAF_JSON.relative_to(ROOT)): hashlib.sha256(leaf_bytes).hexdigest(),
            str(BRIDGE_JSON.relative_to(ROOT)): hashlib.sha256(bridge_bytes).hexdigest(),
            str(FOREST_JSON.relative_to(ROOT)): hashlib.sha256(forest_bytes).hexdigest(),
        },
        "same_H_soc_lollipops": {
            "presentations": {
                "m2": "k(1-a->2,x:2->2)/(a*x,x^2)",
                "m3": "k(1-a->2,x:2->2)/(a*x,x^3)",
            },
            "common_semisimple_quotient": "k e1 x k e2",
            "common_omega_bimodule": "k(1->2) direct-sum k(2->2)",
            "common_H_soc_graph": "A3 disjoint-union A1, with 1+->2-<-2+ and 1- isolated",
            "m2_profile_Q_equals_S": profile(m2_q),
            "m3_profile_Q_equals_S": profile(m3_q),
            "hit_tensor_key": "first bit hits a; second bit hits x^(m-1)",
            "m2_hit_tensor_Q_equals_S": m2_q_tensor,
            "m3_hit_tensor_Q_equals_S": m3_q_tensor,
        },
        "socle_shadow": {
            "target_epimorphism_locus_modules": TARGET_NAMES,
            "m2_object_shadows": {
                str(i): serialize_state(state) for i, state in M2_SHADOW.items()
            },
            "m3_object_shadows": {
                str(i): serialize_state(state) for i, state in M3_SHADOW.items()
            },
            "target_closed_states": len(target_epi),
            "m2_state_map": {
                "image_size": len(m2_images),
                "fiber_size_distribution": dict(Counter(map(len, m2_images.values()))),
            },
            "m3_state_map": {
                "image_size": len(m3_images),
                "fiber_size_distribution": dict(Counter(map(len, m3_images.values()))),
                "rank_loss_witness": {
                    "source_states": [sorted(state) for state in m3_rank_witness],
                    "source_ranks": [len(state) for state in m3_rank_witness],
                    "common_shadow": serialize_state(frozenset({3})),
                },
                "fibers": {
                    "+".join(serialize_state(image)) or "empty": [
                        sorted(state)
                        for state in sorted(
                            fibre, key=lambda state: (len(state), tuple(state))
                        )
                    ]
                    for image, fibre in sorted(
                        m3_images.items(), key=lambda item: (len(item[0]), tuple(item[0]))
                    )
                },
            },
        },
        "Weyl_target": {
            "group": "W(A3) x W(A1)",
            "order": 48,
            "c_word_A3": list(C_ORDER),
            "c_sorting_slot_modules": [TARGET_NAMES[i] for i in SLOT_MODULES],
            "socle_shadow_image_size": len(image_coordinates),
            "no_hit_intervals": interval_records,
            "pullback_no_hit_state_counts": no_hit_pullbacks,
            "verdict": (
                "no-hit is an upper Bruhat interval in the hereditary target, "
                "but its pullback has Loewy-dependent fibres and grading"
            ),
        },
        "same_H_soc_crossing_D5": {
            "isomorphism_type": "2*A2 disjoint-union 6*A1",
            "crossing_edges": crossing_hsoc_edges,
            "D5_edges": d5_hsoc_edges,
            "relabeling_D5_to_crossing": {
                "i+": "1+",
                "j-": "3-",
                "h+": "2+",
                "k-": "4-",
                "v": "0",
            },
            "crossing_active_locus_sizes": {"ac": 1, "bd": 1},
            "D5_selected_edge": "i+--j- (path ua)",
            "D5_selected_root_lifts": {
                "P_i_dimension": len(d5["right_projective_Pi_basis"]),
                "I_j_dimension": d5["right_injective_Ij_dimension"],
                "distinct": True,
                "common_socle_shadow_component": "the unique mixed A2 root E_(i,j)",
            },
            "D5_leakage": "soc(P_i)=k(ua) direct-sum k(uc), but e_i*Omega=k(ua)",
        },
        "bowtie_control": {
            "H_soc_isomorphism_type": "2*A2 disjoint-union 2*A1",
            "active_locus_sizes": {"a1a3": 1, "a2a4": 1},
            "role": "both isolated edges are exposed projective-injective controls",
        },
    }

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    OUT_MD.write_text(
        f"""# Socle-shadow/Weyl obstruction certificate

Date: `{now}`

Command: `{command}`

Conventions: right modules.  Fac closure uses all displayed Horn premises,
including the arity-two generation `{{P1,P2}} -> I2`.  This is a fixed exact
comparison, not a census.

## Same separated-socle algebra, different boundary tensors

The split lollipops with `x^2=0` and `x^3=0` have the same semisimple quotient
and the same two-sided radical-socle bimodule, hence the same

`H_soc = A3 disjoint-union A1`, with `1+ -> 2- <- 2+`.

Their exact profiles are respectively

`{profile(m2_q)}` and `{profile(m3_q)}`.

Even the four cells marked by whether `a` and `x^(m-1)` are hit differ.  In
the JSON, bit `10` means only `a` is hit and bit `01` means only the deep-loop
ideal is hit.

## Socle-shadow fibres

The hereditary target has 12 quotient-closed states in its epimorphism locus.
For `m=2`, the shadow map is bijective on the five indecomposables and on all
12 states.  For `m=3`, it is still onto those 12 target states, but its fibre
sizes are `7` singletons, `4` doubletons, and one fibre of size `5`.
Already `{{S2}}` and `{{S2,U2}}` are quotient-closed source states of ranks one
and two with the same shadow `{{S2+}}`.

## Bruhat intervals survive only in the target

Using `c=s_1 s_0 s_2` for the inward `A3`, the no-`a` and no-`x` loci in
`L_Q(H_soc)` are upper Bruhat intervals.  Their threshold words are
`s_0 s_1` and `s_2 s_1`; each has 24 elements after the isolated `A1` factor,
with relative profile `[1,4,7,7,4,1]`.  Each interval meets the 12-state
socle-shadow image in six states.  Its pullback nevertheless depends on the
hidden Loewy length: the no-`a` counts are `6` and `8`, and the no-deep-loop
counts are `6` and `12`, for `m=2,3` respectively.

## Crossing, bowtie, and hidden-layer D5 controls

The crossing algebra and the hidden-layer D5 quotient have isomorphic full
separated-socle algebras, both `2*A2 disjoint-union 6*A1`.  Each crossing edge
has one active projective-injective lift.  For the D5 edge `i+--j-`, both
`P_i` and `I_j` lift the same mixed `A2` root, but they are distinct:
`dim P_i=4`, `dim I_j=3`.  The lost datum is the path `u c` in
`soc(P_i)/e_i*Omega`.  The bowtie supplies the cyclic exposed control: both of
its isolated edges again have singleton projective-injective active loci.
""",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
