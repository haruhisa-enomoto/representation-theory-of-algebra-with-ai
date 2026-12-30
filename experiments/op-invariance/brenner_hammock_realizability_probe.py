"""Brenner H1/H2, genuine translation quivers, and principal compression.

This fixed probe has two parts.

1. On the committed A3, D4, and lollipop AR meshes, recover the individual
   projective/injective hammock pairing from H=Phi^{-1}; verify the principal
   Schur identity on every vertex subset; and exhibit the loss of the ambient
   pairing under principal compression.
2. Generate finite acyclic unvalued translation quivers while preserving the
   defining translation-incidence axiom at every knitting step.  Test the
   exact Brenner H1/H2 condition and compare ladder profiles with reversal.

The generated sweep is a deterministic bounded diagnostic, not a proof or a
classification.  Brenner's theorem applies to the H1/H2 subfamily, but profile
symmetry for that family is precisely OP in representation-directed scope.

Run from the repository root:

    bash tools/uv-run python \
      experiments/op-invariance/brenner_hammock_realizability_probe.py
"""
from __future__ import annotations

import json
import random
from collections import defaultdict, deque
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
OUTPUT_JSON = ROOT / "data/op-invariance/brenner_hammock_realizability_probe.json"
OUTPUT_MD = ROOT / "results/op-invariance/brenner_hammock_realizability_probe.md"

SEED = 20260713
TRIALS = 30_000
CAP = 10
PROFILE_ALL_CAP = 8
CONTROL_TAGS = ("A3_fork", "D4_star", "lollipop_dual")


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def inverse(matrix):
    """Exact inverse over Q, or None when singular."""
    n = len(matrix)
    if n == 0:
        return []
    augmented = [
        [Fraction(x) for x in matrix[i]]
        + [Fraction(i == j) for j in range(n)]
        for i in range(n)
    ]
    for column in range(n):
        pivot = next(
            (row for row in range(column, n) if augmented[row][column]),
            None,
        )
        if pivot is None:
            return None
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        scale = augmented[column][column]
        augmented[column] = [x / scale for x in augmented[column]]
        for row in range(n):
            if row == column or not augmented[row][column]:
                continue
            scale = augmented[row][column]
            augmented[row] = [
                x - scale * y
                for x, y in zip(augmented[row], augmented[column])
            ]
    return [row[n:] for row in augmented]


def restrict(matrix, rows, columns=None):
    if columns is None:
        columns = rows
    return [[matrix[i][j] for j in columns] for i in rows]


def matrix_product(left, right):
    if not left:
        return []
    right_t = transpose(right)
    return [
        [sum(x * y for x, y in zip(row, column)) for column in right_t]
        for row in left
    ]


def row_product(vector, matrix):
    if not matrix:
        return []
    return [
        sum(vector[i] * matrix[i][j] for i in range(len(vector)))
        for j in range(len(matrix[0]))
    ]


def matrix_vector(matrix, vector):
    return [
        sum(matrix[i][j] * vector[j] for j in range(len(vector)))
        for i in range(len(matrix))
    ]


def integral(vector):
    return [int(x) if x.denominator == 1 else str(x) for x in vector]


def tq_from_mesh(mesh):
    n = mesh["n"]
    arrows = []
    for target in range(n):
        sources = (
            mesh["radp"][str(target)]
            if mesh["proj"][str(target)]
            else mesh["mid"][str(target)]
        )
        arrows.extend((source, target) for source in sources)
    return {
        "n": n,
        "arrows": arrows,
        "tau": {int(key): int(value) for key, value in mesh["tau"].items()},
    }


def ambient_phi(tq):
    n = tq["n"]
    incoming = defaultdict(list)
    for source, target in tq["arrows"]:
        incoming[target].append(source)
    phi = [[Fraction(i == j) for j in range(n)] for i in range(n)]
    for target in range(n):
        for source in incoming[target]:
            phi[source][target] -= 1
        if target in tq["tau"]:
            phi[tq["tau"][target]][target] += 1
    return phi


def wall_sets(tq):
    projectives = [vertex for vertex in range(tq["n"]) if vertex not in tq["tau"]]
    tau_image = set(tq["tau"].values())
    injectives = [vertex for vertex in range(tq["n"]) if vertex not in tau_image]
    return projectives, injectives


def translation_incidence(tq):
    """The defining unvalued axiom pred(x)=succ(tau x), with multiplicity."""
    arrows = tq["arrows"]
    if len(arrows) != len(set(arrows)) or any(a == b for a, b in arrows):
        return False
    if len(tq["tau"]) != len(set(tq["tau"].values())):
        return False
    incoming = defaultdict(list)
    outgoing = defaultdict(list)
    for source, target in arrows:
        incoming[target].append(source)
        outgoing[source].append(target)
    return all(
        incoming[target]
        and sorted(incoming[target]) == sorted(outgoing[translated])
        for target, translated in tq["tau"].items()
    )


def acyclic(tq):
    indegree = [0] * tq["n"]
    outgoing = defaultdict(list)
    for source, target in tq["arrows"]:
        outgoing[source].append(target)
        indegree[target] += 1
    queue = deque(i for i, degree in enumerate(indegree) if degree == 0)
    seen = 0
    while queue:
        vertex = queue.popleft()
        seen += 1
        for target in outgoing[vertex]:
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    return seen == tq["n"]


def hammock_pairing(tq):
    """Return Brenner H1/H2 verdict, a pairing, and H=Phi^{-1}.

    For finite F, H2's finiteness is automatic; its content is that every
    vertex lies in at least one projective hammock.  H1 is exact equality of
    a projective row and a paired injective column, plus nonnegativity.
    """
    hom = inverse(ambient_phi(tq))
    if hom is None:
        return False, None, None, False, False
    projectives, injectives = wall_sets(tq)
    allowed = {
        projective: [
            injective
            for injective in injectives
            if hom[projective]
            == [hom[vertex][injective] for vertex in range(tq["n"])]
            and all(
                value >= 0 and value.denominator == 1
                for value in hom[projective]
            )
        ]
        for projective in projectives
    }

    def match(position, used, pairs):
        if position == len(projectives):
            return dict(pairs)
        projective = projectives[position]
        for injective in allowed[projective]:
            if injective in used:
                continue
            pairs.append((projective, injective))
            answer = match(position + 1, used | {injective}, pairs)
            if answer is not None:
                return answer
            pairs.pop()
        return None

    pairing = match(0, set(), []) if len(projectives) == len(injectives) else None
    h1 = pairing is not None
    h2 = all(
        any(hom[projective][vertex] > 0 for projective in projectives)
        for vertex in range(tq["n"])
    )
    return h1 and h2, pairing, hom, h1, h2


def principal_vectors(phi, projectives, injectives, deleted):
    green = inverse(restrict(phi, deleted))
    if green is None:
        return None, None, None
    alpha = [Fraction(vertex in projectives) for vertex in deleted]
    beta = [Fraction(vertex in injectives) for vertex in deleted]
    return green, row_product(alpha, green), matrix_vector(green, beta)


def control_record(tag, tq):
    n = tq["n"]
    phi = ambient_phi(tq)
    verdict, pairing, hom, h1, h2 = hammock_pairing(tq)
    assert verdict and pairing is not None and hom is not None
    projectives, injectives = wall_sets(tq)
    vertices = list(range(n))
    alpha = [Fraction(vertex in projectives) for vertex in vertices]
    beta = [Fraction(vertex in injectives) for vertex in vertices]
    stats = {
        "subsets": 0,
        "singular": 0,
        "Q_only": 0,
        "S_only": 0,
        "both": 0,
        "neither": 0,
        "endpoint_balanced": 0,
        "endpoint_balanced_vector_mismatches": 0,
        "endpoint_balanced_verdict_mismatches": 0,
        "hammock_saturated": 0,
        "hammock_saturated_failures": 0,
        "schur_failures": 0,
        "endpoint_swap_verdict_mismatches": 0,
    }
    first_balanced = None
    first_nonnegative_old_pair_failure = None
    first_swap_failure = None
    for mask in range(1 << n):
        deleted = [vertex for vertex in vertices if mask >> vertex & 1]
        kept = [vertex for vertex in vertices if not (mask >> vertex & 1)]
        stats["subsets"] += 1
        green, q_vector, s_vector = principal_vectors(
            phi, projectives, injectives, deleted
        )
        if green is None:
            stats["singular"] += 1
            continue
        q_ok = all(value > 0 for value in q_vector)
        s_ok = all(value > 0 for value in s_vector)
        key = (
            "both"
            if q_ok and s_ok
            else "Q_only"
            if q_ok
            else "S_only"
            if s_ok
            else "neither"
        )
        stats[key] += 1

        balanced = all(
            (projective in deleted) == (injective in deleted)
            for projective, injective in pairing.items()
        )
        if balanced:
            stats["endpoint_balanced"] += 1
            if q_vector != s_vector:
                stats["endpoint_balanced_vector_mismatches"] += 1
            if q_ok != s_ok:
                stats["endpoint_balanced_verdict_mismatches"] += 1
                if first_balanced is None:
                    first_balanced = {
                        "D": deleted,
                        "green": [integral(row) for row in green],
                        "Q_vector": integral(q_vector),
                        "S_vector": integral(s_vector),
                        "Q": q_ok,
                        "S": s_ok,
                    }

        selected = [
            projective for projective, injective in pairing.items()
            if projective in deleted
        ]
        saturated = balanced and all(
            all(not hom[projective][vertex] or vertex in deleted for vertex in vertices)
            for projective in selected
        )
        if saturated:
            stats["hammock_saturated"] += 1
            if q_vector != s_vector or q_ok != s_ok:
                stats["hammock_saturated_failures"] += 1

        if deleted and all(value >= 0 for row in green for value in row):
            for projective, injective in pairing.items():
                if projective not in deleted or injective not in deleted:
                    continue
                p_index = deleted.index(projective)
                i_index = deleted.index(injective)
                row = green[p_index]
                column = [green[index][i_index] for index in range(len(deleted))]
                if row != column and first_nonnegative_old_pair_failure is None:
                    first_nonnegative_old_pair_failure = {
                        "D": deleted,
                        "pair": [projective, injective],
                        "row": integral(row),
                        "column": integral(column),
                        "Q": q_ok,
                        "S": s_ok,
                    }

        # Principal inverse = Schur complement of the complementary H block.
        h_kept_inverse = inverse(restrict(hom, kept))
        if h_kept_inverse is not None:
            schur = restrict(hom, deleted)
            if deleted and kept:
                correction = matrix_product(
                    matrix_product(restrict(hom, deleted, kept), h_kept_inverse),
                    restrict(hom, kept, deleted),
                )
                schur = [
                    [
                        schur[row][column] - correction[row][column]
                        for column in range(len(deleted))
                    ]
                    for row in range(len(deleted))
                ]
            if schur != green:
                stats["schur_failures"] += 1

    endpoint_swap = {vertex: vertex for vertex in vertices}
    for projective, injective in pairing.items():
        endpoint_swap[projective] = injective
        endpoint_swap[injective] = projective
    for mask in range(1 << n):
        deleted = [vertex for vertex in vertices if mask >> vertex & 1]
        swapped = sorted(endpoint_swap[vertex] for vertex in deleted)
        _, q_vector, _ = principal_vectors(phi, projectives, injectives, deleted)
        _, _, swapped_s = principal_vectors(phi, projectives, injectives, swapped)
        if q_vector is None or swapped_s is None:
            continue
        q_ok = all(value > 0 for value in q_vector)
        swapped_s_ok = all(value > 0 for value in swapped_s)
        if q_ok != swapped_s_ok:
            stats["endpoint_swap_verdict_mismatches"] += 1
            if first_swap_failure is None:
                first_swap_failure = {
                    "D": deleted,
                    "swapped_D": swapped,
                    "Q": q_ok,
                    "S_of_swapped": swapped_s_ok,
                }

    return {
        "tag": tag,
        "n": n,
        "acyclic": acyclic(tq),
        "translation_incidence": translation_incidence(tq),
        "projectives": projectives,
        "injectives": injectives,
        "hammock_pairing": {str(key): value for key, value in pairing.items()},
        "H1": h1,
        "H2": h2,
        "stats": stats,
        "first_endpoint_balanced_verdict_mismatch": first_balanced,
        "first_nonnegative_principal_old_pair_failure": first_nonnegative_old_pair_failure,
        "first_endpoint_swap_failure": first_swap_failure,
    }


def reverse_tq(tq):
    return {
        "n": tq["n"],
        "arrows": [(target, source) for source, target in tq["arrows"]],
        "tau": {target: source for source, target in tq["tau"].items()},
    }


def ladder_good(tq, deleted_mask):
    n = tq["n"]
    incoming = defaultdict(list)
    for source, target in tq["arrows"]:
        incoming[target].append(source)
    deleted = [vertex for vertex in range(n) if deleted_mask >> vertex & 1]
    deleted_set = set(deleted)
    index = {vertex: position for position, vertex in enumerate(deleted)}
    deleted_projectives = [
        index[vertex] for vertex in deleted if vertex not in tq["tau"]
    ]
    middles = []
    translations = []
    for vertex in deleted:
        internal = [index[source] for source in incoming[vertex] if source in deleted_set]
        middles.append(internal)
        translated = tq["tau"].get(vertex)
        translations.append(
            index[translated]
            if translated in deleted_set and internal
            else None
        )

    def theta(vector):
        output = [0] * len(deleted)
        for position, coefficient in enumerate(vector):
            for source in middles[position]:
                output[source] += coefficient
        return output

    def tau(vector):
        output = [0] * len(deleted)
        for position, coefficient in enumerate(vector):
            translated = translations[position]
            if translated is not None:
                output[translated] += coefficient
        return output

    for start in range(len(deleted)):
        if start in deleted_projectives:
            continue
        older = [int(position == start) for position in range(len(deleted))]
        current = theta(older)
        seen = set()
        while any(current) and not any(current[p] for p in deleted_projectives):
            state = (tuple(older), tuple(current))
            if state in seen:
                return False
            seen.add(state)
            following = [
                max(0, positive - negative)
                for positive, negative in zip(theta(current), tau(older))
            ]
            older, current = current, following
        if not any(current[p] for p in deleted_projectives):
            return False
    return True


def ladder_profile(tq):
    n = tq["n"]
    profile = [0] * (n + 1)
    for deleted_mask in range(1 << n):
        if ladder_good(tq, deleted_mask):
            profile[n - deleted_mask.bit_count()] += 1
    return profile


def generate_genuine_tq(rng):
    """Forward knitting with completed meshes frozen.

    All arrows point from an existing vertex to a new vertex, so the result is
    acyclic.  If tau^{-1}(y) has already been created, y is frozen as a mesh
    predecessor and may never acquire another successor.  This repairs the
    retroactive incidence failure in the superseded synthetic generator.
    """
    arrows = []
    tau = {}
    vertex_count = rng.randint(1, 3)
    active = list(range(vertex_count))
    while vertex_count < CAP and active:
        frozen = set(tau.values())
        outgoing = defaultdict(list)
        for source, target in arrows:
            outgoing[source].append(target)
        if rng.random() < 0.25:
            projective = vertex_count
            vertex_count += 1
            number = rng.randint(0, min(2, len(active)))
            for source in rng.sample(active, number):
                arrows.append((source, projective))
            active.append(projective)
            continue
        translated = rng.choice(active)
        successors = outgoing[translated]
        if (
            rng.random() < 0.25
            or not successors
            or any(successor in frozen for successor in successors)
        ):
            active.remove(translated)
            continue
        new_vertex = vertex_count
        vertex_count += 1
        tau[new_vertex] = translated
        for successor in successors:
            arrows.append((successor, new_vertex))
        active.remove(translated)
        active.append(new_vertex)
    tq = {"n": vertex_count, "arrows": arrows, "tau": tau}
    assert translation_incidence(tq)
    assert acyclic(tq)
    return tq


def canonical_labelled_key(tq):
    return (
        tq["n"],
        tuple(sorted(tq["arrows"])),
        tuple(sorted(tq["tau"].items())),
    )


def generated_sweep():
    rng = random.Random(SEED)
    seen = set()
    by_n = defaultdict(
        lambda: {
            "distinct_TQ": 0,
            "all_TQ_profiled": 0,
            "H1_H2": 0,
            "H1_H2_profiled": 0,
            "profile_asymmetries": 0,
        }
    )
    n_at_least_four_trials = 0
    first_tq_asymmetry = None
    first_hammock_asymmetry = None
    for _ in range(TRIALS):
        tq = generate_genuine_tq(rng)
        if tq["n"] < 4:
            continue
        n_at_least_four_trials += 1
        key = canonical_labelled_key(tq)
        if key in seen:
            continue
        seen.add(key)
        row = by_n[tq["n"]]
        row["distinct_TQ"] += 1
        hammock, pairing, hom, _, _ = hammock_pairing(tq)

        if tq["n"] <= PROFILE_ALL_CAP:
            row["all_TQ_profiled"] += 1
            profile = ladder_profile(tq)
            reverse_profile = ladder_profile(reverse_tq(tq))
            if profile != reverse_profile:
                row["profile_asymmetries"] += 1
                if first_tq_asymmetry is None:
                    first_tq_asymmetry = {
                        "tq": tq,
                        "profile": profile,
                        "reverse_profile": reverse_profile,
                        "H1_H2": hammock,
                    }

        if hammock:
            row["H1_H2"] += 1
            row["H1_H2_profiled"] += 1
            profile = ladder_profile(tq)
            reverse_profile = ladder_profile(reverse_tq(tq))
            if profile != reverse_profile:
                row["profile_asymmetries"] += 1
                if first_hammock_asymmetry is None:
                    first_hammock_asymmetry = {
                        "tq": tq,
                        "pairing": pairing,
                        "H": [integral(row) for row in hom],
                        "profile": profile,
                        "reverse_profile": reverse_profile,
                    }

    by_n = {str(n): by_n[n] for n in sorted(by_n)}
    totals = {
        key: sum(row[key] for row in by_n.values())
        for key in (
            "distinct_TQ",
            "all_TQ_profiled",
            "H1_H2",
            "H1_H2_profiled",
            "profile_asymmetries",
        )
    }
    totals["trials"] = TRIALS
    totals["trials_with_n_at_least_4"] = n_at_least_four_trials
    expected = {
        "distinct_TQ": 5691,
        "all_TQ_profiled": 1774,
        "H1_H2": 233,
        "H1_H2_profiled": 233,
        "profile_asymmetries": 0,
        "trials": 30000,
        "trials_with_n_at_least_4": 10197,
    }
    assert totals == expected, (totals, expected)
    assert first_tq_asymmetry is None
    assert first_hammock_asymmetry is None
    return {
        "seed": SEED,
        "trial_cap": TRIALS,
        "vertex_cap": CAP,
        "profile_all_TQ_through_n": PROFILE_ALL_CAP,
        "by_n": by_n,
        "totals": totals,
        "first_TQ_asymmetry": first_tq_asymmetry,
        "first_H1_H2_asymmetry": first_hammock_asymmetry,
    }


def write_results(payload):
    controls = payload["controls"]
    sweep = payload["generated_sweep"]
    lines = [
        "# Brenner hammock-realizability and principal-compression probe",
        "",
        f"Date: `{payload['date']}`",
        "",
        "Command:",
        "",
        "```bash",
        payload["command"],
        "```",
        "",
        "Conventions: unvalued translation quivers; `Phi=I-Theta+Tau` with",
        "columns indexed by mesh targets; `H=Phi^{-1}`.  H1 is exact equality",
        "of every projective row of `H` with its paired injective column, and",
        "H2 is nonempty projective-hammock coverage of every vertex.  The",
        "lollipop is a cyclic hostile control and is outside Brenner's acyclic",
        "realizability theorem.",
        "",
        "## Fixed AR-mesh controls",
        "",
        "| mesh | n | acyclic | subsets | endpoint-balanced verdict failures | saturated failures | Schur failures |",
        "|---|---:|:---:|---:|---:|---:|---:|",
    ]
    for tag in CONTROL_TAGS:
        row = controls[tag]
        stats = row["stats"]
        lines.append(
            f"| `{tag}` | {row['n']} | {'yes' if row['acyclic'] else 'no'} | "
            f"{stats['subsets']} | {stats['endpoint_balanced_verdict_mismatches']} | "
            f"{stats['hammock_saturated_failures']} | {stats['schur_failures']} |"
        )
    a3 = controls["A3_fork"]["first_endpoint_balanced_verdict_mismatch"]
    lines.extend(
        [
            "",
            "All controls have the expected ambient projective/injective hammock",
            "pairing.  It is not inherited by principal compression.  In A3,",
            f"`D={a3['D']}` contains the matched endpoint pairs `(0,3)` and `(1,4)`,",
            f"but its nonnegative principal Green matrix is `{a3['green']}`; the",
            f"old-wall vectors are `Q={a3['Q_vector']}` and `S={a3['S_vector']}`.",
            "Thus this endpoint-balanced state is Q-only.  Even swapping paired",
            "wall endpoints is not a Q/S map; the first failures are recorded in",
            "the JSON for every control.",
            "",
            "The exact principal inverse/Schur identity held on every nonsingular",
            "subset.  The zero-outside-support sufficient condition had no failures,",
            "but on these connected controls its nontrivial instances collapse to",
            "the full vertex set; it is not an OP mechanism.",
            "",
            "## Corrected genuine-translation-quiver sweep",
            "",
            f"Seed `{sweep['seed']}`, `{sweep['trial_cap']}` trials, vertex cap",
            f"`{sweep['vertex_cap']}`.  Every generated object satisfies the full",
            "translation-incidence equality by construction and assertion.",
            "",
            "| n | distinct labelled TQ | all TQ profiled | H1/H2 | H1/H2 profiled | asymmetries |",
            "|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for n, row in sweep["by_n"].items():
        lines.append(
            f"| {n} | {row['distinct_TQ']} | {row['all_TQ_profiled']} | "
            f"{row['H1_H2']} | {row['H1_H2_profiled']} | "
            f"{row['profile_asymmetries']} |"
        )
    totals = sweep["totals"]
    lines.extend(
        [
            "",
            f"There were `{totals['distinct_TQ']}` distinct labelled generated",
            f"translation quivers with `n>=4`.  All `{totals['all_TQ_profiled']}`",
            "with `n<=8` were profiled, and all",
            f"`{totals['H1_H2_profiled']}` H1/H2 cases through `n=10` were",
            "profiled.  No reversal asymmetry occurred in this fixed scope.",
            "This is bounded positive evidence only.  It is not a proof of OP for",
            "translation quivers or for Brenner-realizable quivers.",
        ]
    )
    OUTPUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    source = json.loads(INPUT.read_text(encoding="utf-8"))
    controls = {
        tag: control_record(tag, tq_from_mesh(source["mesh_data"][tag]))
        for tag in CONTROL_TAGS
    }
    assert all(row["translation_incidence"] for row in controls.values())
    assert controls["A3_fork"]["acyclic"]
    assert controls["D4_star"]["acyclic"]
    assert not controls["lollipop_dual"]["acyclic"]
    assert all(row["stats"]["schur_failures"] == 0 for row in controls.values())
    assert all(
        row["stats"]["hammock_saturated_failures"] == 0
        for row in controls.values()
    )
    sweep = generated_sweep()
    payload = {
        "date": "2026-07-13",
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/brenner_hammock_realizability_probe.py"
        ),
        "sources": {
            "brenner_text": (
                "references/derived/text/"
                "brenner-combinatorial-characterisation-finite-ar-quivers.txt"
            ),
            "H1_H2_lines": "860-907",
            "main_theorem_lines": "2968-2989",
            "translation_axiom_lines": "164-176",
            "correction_note": (
                "threads/op-invariance/notes/"
                "2026-07-13-0153-codex-synthetic-translation-quiver-axiom-correction.md"
            ),
        },
        "conventions": {
            "translation_quivers": "finite, acyclic, unvalued, loop-free, multiplicity-free",
            "translation_incidence": "pred(x) is nonempty and mult(y->x)=mult(tau(x)->y)",
            "phi": "I-Theta+Tau, columns are mesh targets",
            "H1": "projective row of Phi^-1 equals paired injective column and is nonnegative",
            "H2_finite_case": "every vertex has positive entry in at least one projective hammock row",
            "ladder_profile_grade": "kept-set cardinality",
        },
        "controls": controls,
        "generated_sweep": sweep,
        "scope_warning": (
            "The deterministic random sweep is not exhaustive and proves no OP theorem. "
            "Brenner H1/H2 realizes the generated acyclic quivers as AR quivers, so a "
            "general symmetry theorem at this tier would be OP for representation-directed algebras."
        ),
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    write_results(payload)
    print(json.dumps({
        "controls": {
            tag: {
                "balanced_verdict_mismatches": row["stats"]["endpoint_balanced_verdict_mismatches"],
                "schur_failures": row["stats"]["schur_failures"],
            }
            for tag, row in controls.items()
        },
        "generated_totals": sweep["totals"],
    }, indent=2))


if __name__ == "__main__":
    main()
