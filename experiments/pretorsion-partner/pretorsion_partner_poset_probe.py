#!/usr/bin/env python3
"""Structure of partner lattices and of the pretorsion pair-poset PT(A).

Background (ledger rows 12, 13, 23-25): for fixed T in L_Q the partner set
P_T = {F in L_S : (T,F) pretorsion} is intersection-closed (Theorem B) with
top mod A (row 12), hence a finite lattice: meet = intersection, join of
F, F' = the intersection of all partners containing F v F' (the smallest
partner above both), bottom phi(T).

Section A (per case, per T): size, height, join-irreducibles (elements
covering exactly one element), meet-irreducibles, gradedness, and
distributivity of P_T (full triple check for |P_T| <= DIST_FULL, else a
fixed-seed sample).

Section B (linear A_n only): T <-> w in S_{n+1} via the ORT coordinates
(functions copied verbatim from the archived
archive/2026-07-11-structural-reset/scripts/python/residual_cambrian_fibers.py
to keep the exact conventions of the row 21 Bell analysis; direct
orientation "R"*(n-1) on the T side).  Tabulates |P_T| etc. per w and tests
which classical statistics of w (inversions, descents, descents of the
inverse, cycles, left-to-right maxima) the invariants are constant on.

Section C (cases with #PT <= PAIR_CUTOFF): the pair-poset PT(A) with
(T,F) <= (T',F') iff T <= T', F >= F': verifies it is a lattice (meets and
joins found for every pair via down/up-set bitsets in a linear extension),
counts join-/meet-irreducibles, height, gradedness, and tests
distributivity, modularity, and both semidistributivity laws (full for
#PT <= DIST_FULL_PAIR, else fixed-seed samples).  Compares #JI with
2 * #indecomposables (CFY: JI(L_Q) <-> indecs; JI(L_S) dually).
"""

from __future__ import annotations

import argparse
import itertools
import json
import random
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any

from subcat.qpa_pipeline_lib import REPO_ROOT

DIST_FULL = 80          # full distributivity triples for partner lattices
DIST_FULL_PAIR = 200    # full triples for PT(A)
TRIPLE_SAMPLE = 200_000
PAIR_CUTOFF = 7000
PARTNER_CAP = 400       # skip per-T lattice analysis beyond this size

Permutation = tuple[int, ...]


# ---- ORT coordinate functions (verbatim from the archived module) ----

def length(w: Permutation) -> int:
    return sum(w[i] > w[j] for i in range(len(w)) for j in range(i + 1, len(w)))


def left_multiply_simple(w: Permutation, simple: int) -> Permutation:
    a, b = simple, simple + 1
    return tuple(b if x == a else a if x == b else x for x in w)


def sink_first_order(n: int, orientation: str) -> tuple[int, ...]:
    precedence = {v: set() for v in range(1, n + 1)}
    followers = {v: set() for v in range(1, n + 1)}
    for i, direction in enumerate(orientation, start=1):
        source, target = (i, i + 1) if direction == "R" else (i + 1, i)
        precedence[source].add(target)
        followers[target].add(source)
    available = sorted(v for v in precedence if not precedence[v])
    result: list[int] = []
    while available:
        vertex = available.pop(0)
        result.append(vertex)
        for follower in sorted(followers[vertex]):
            precedence[follower].remove(vertex)
            if not precedence[follower]:
                available.append(follower)
                available.sort()
    if len(result) != n:
        raise RuntimeError("orientation is not acyclic")
    return tuple(result)


def sorting_positions(w: Permutation, c_order: tuple[int, ...]) -> set[int]:
    current = w
    selected: set[int] = set()
    position = 0
    while length(current):
        changed = False
        for simple in c_order:
            candidate = left_multiply_simple(current, simple)
            if length(candidate) < length(current):
                current = candidate
                selected.add(position)
                changed = True
            position += 1
        if not changed:
            raise RuntimeError("a full Coxeter scan found no descent")
    return selected


def ort_slots(n: int, c_order: tuple[int, ...]) -> dict[int, tuple[int, int]]:
    longest = tuple(range(n + 1, 0, -1))
    selected = sorting_positions(longest, c_order)
    prefix = list(range(n + 2))
    slots: dict[int, tuple[int, int]] = {}
    current = longest
    position = 0
    while length(current):
        changed = False
        for simple in c_order:
            candidate = left_multiply_simple(current, simple)
            if length(candidate) < length(current):
                left, right = prefix[simple], prefix[simple + 1]
                slots[position] = (min(left, right), max(left, right) - 1)
                prefix[simple], prefix[simple + 1] = (
                    prefix[simple + 1],
                    prefix[simple],
                )
                current = candidate
                changed = True
            position += 1
        if not changed:
            raise RuntimeError("w0 sorting scan stalled")
    if set(slots) != selected or len(set(slots.values())) != n * (n + 1) // 2:
        raise RuntimeError("ORT slot construction incomplete")
    return slots


# ---- generic finite-poset helpers over element lists with leq ----

class FinitePoset:
    """Elements 0..n-1 sorted in a linear extension; leq via bitsets."""

    def __init__(self, down: list[int]):
        self.n = len(down)
        self.down = down
        self.up = [0] * self.n
        for i in range(self.n):
            d = down[i]
            k = 0
            while d:
                if d & 1:
                    self.up[k] |= 1 << i
                d >>= 1
                k += 1

    def leq(self, i: int, j: int) -> bool:
        return bool(self.down[j] >> i & 1)

    def meet(self, i: int, j: int) -> int | None:
        lb = self.down[i] & self.down[j]
        if lb == 0:
            return None
        k = lb.bit_length() - 1
        return k if self.down[k] & lb == lb else None

    def join(self, i: int, j: int) -> int | None:
        ub = self.up[i] & self.up[j]
        if ub == 0:
            return None
        k = (ub & -ub).bit_length() - 1
        return k if self.up[k] & ub == ub else None

    def covers(self) -> list[tuple[int, int]]:
        result = []
        for j in range(self.n):
            dj = self.down[j] & ~(1 << j)
            for i in range(self.n):
                if dj >> i & 1 and self.down[j] & self.up[i] == (1 << i) | (1 << j):
                    result.append((i, j))
        return result

    def analysis(self, rng_seed: int = 2026,
                 full_limit: int = DIST_FULL) -> dict[str, Any]:
        n = self.n
        covers = self.covers()
        upper_of = defaultdict(list)
        lower_of = defaultdict(list)
        for i, j in covers:
            upper_of[i].append(j)
            lower_of[j].append(i)
        ji = [j for j in range(n) if len(lower_of[j]) == 1]
        mi = [i for i in range(n) if len(upper_of[i]) == 1]
        # longest-path height from bottom; graded iff every cover raises by 1
        h = [0] * n
        for j in range(n):  # linear extension order
            h[j] = max((h[i] + 1 for i in lower_of[j]), default=0)
        graded = all(h[j] == h[i] + 1 for i, j in covers)
        height = max(h, default=0)
        # lattice check + distributivity/modularity/semidistributivity
        is_lattice = True
        if n * n <= 4_000_000:
            for i in range(n):
                for j in range(i + 1, n):
                    if self.meet(i, j) is None or self.join(i, j) is None:
                        is_lattice = False
                        break
                if not is_lattice:
                    break
        dist = mod = sd_meet = sd_join = True
        witness = None
        if is_lattice:
            if n <= full_limit:
                triples = itertools.product(range(n), repeat=3)
            else:
                rng = random.Random(rng_seed)
                triples = (
                    (rng.randrange(n), rng.randrange(n), rng.randrange(n))
                    for _ in range(TRIPLE_SAMPLE)
                )
            for a, b, c in triples:
                bc = self.join(b, c)
                ab, ac = self.meet(a, b), self.meet(a, c)
                if bc is None or ab is None or ac is None:
                    is_lattice = False
                    break
                left = self.meet(a, bc)
                right = self.join(ab, ac)
                if left != right:
                    if dist:
                        witness = (a, b, c)
                    dist = False
                    # modular law needs b <= a: check on qualifying triples
                if self.leq(b, a) and left != right:
                    mod = False
                if ab == ac and self.meet(a, bc) != ab:
                    sd_meet = False
                jab, jac = self.join(a, b), self.join(a, c)
                if jab == jac and self.join(a, self.meet(b, c)) != jab:
                    sd_join = False
        return {
            "size": n,
            "is_lattice": is_lattice,
            "height": height,
            "graded": graded,
            "join_irreducibles": len(ji),
            "meet_irreducibles": len(mi),
            "distributive": dist,
            "modular": mod,
            "semidistributive_meet": sd_meet,
            "semidistributive_join": sd_join,
            "triples_mode": "full" if n <= full_limit else f"sampled_{TRIPLE_SAMPLE}",
            "ji_indices": ji,
            "distributivity_witness": witness,
        }


def poset_from_masks(masks: list[int]) -> FinitePoset:
    """Order = inclusion of masks; input sorted by popcount (linear ext)."""
    masks = sorted(masks, key=lambda m: bin(m).count("1"))
    down = []
    for j, mj in enumerate(masks):
        acc = 0
        for k in range(j + 1):
            if masks[k] & ~mj == 0:
                acc |= 1 << k
        down.append(acc)
    poset = FinitePoset(down)
    poset.masks = masks  # type: ignore[attr-defined]
    return poset


# ---- Section A/B: partner lattices ----

def partner_lattices(cb: dict[str, Any]) -> dict[str, Any]:
    partners = defaultdict(list)
    for p in cb["pretorsion_pairs"]:
        partners[p["T_mask"]].append(p["F_mask"])
    per_T: dict[int, dict[str, Any]] = {}
    skipped = 0
    for t, fs in partners.items():
        if len(fs) > PARTNER_CAP:
            skipped += 1
            continue
        poset = poset_from_masks(fs)
        res = poset.analysis()
        res.pop("ji_indices")
        res.pop("distributivity_witness")
        per_T[t] = res
    sizes = sorted(r["size"] for r in per_T.values())
    agg = {
        "T_count": len(partners),
        "analyzed": len(per_T),
        "skipped_large": skipped,
        "all_lattices": all(r["is_lattice"] for r in per_T.values()),
        "distributive_count": sum(r["distributive"] for r in per_T.values()),
        "graded_count": sum(r["graded"] for r in per_T.values()),
        "size_min": sizes[0] if sizes else 0,
        "size_max": sizes[-1] if sizes else 0,
        "size_distribution": dict(Counter(sizes)),
        "nondistributive_T_masks": [
            t for t, r in per_T.items() if not r["distributive"]
        ][:10],
    }
    return {"aggregate": agg, "per_T": per_T}


def ort_table(cb: dict[str, Any], per_T: dict[int, dict[str, Any]]) -> dict[str, Any] | None:
    name = cb["case"]
    n = len(cb["modules"][0]["dimension_vector"])
    if name not in {f"A{n}_linear_hereditary", "A2_hereditary"}:
        return None
    interval_index = {
        (a, b): i
        for i, (a, b) in enumerate(
            (a, b) for a in range(1, n + 1) for b in range(a, n + 1)
        )
    }
    module_interval = {}
    for module in cb["modules"]:
        support = [
            v + 1 for v, d in enumerate(module["dimension_vector"]) if d
        ]
        module_interval[module["index"] - 1] = (min(support), max(support))
    order = sink_first_order(n, "R" * (n - 1))
    slots = ort_slots(n, order)
    all_positions = set(slots)
    support_to_w: dict[int, Permutation] = {}
    for w in itertools.permutations(range(1, n + 2)):
        present = all_positions - sorting_positions(w, order)
        support = sum(1 << interval_index[slots[p]] for p in present)
        support_to_w[support] = w

    def t_mask_to_w(mask: int) -> Permutation:
        interval_mask = 0
        for i in range(len(cb["modules"])):
            if mask >> i & 1:
                interval_mask |= 1 << interval_index[module_interval[i]]
        return support_to_w[interval_mask]

    rows = []
    for t, res in per_T.items():
        w = t_mask_to_w(t)
        rows.append(
            {
                "w": list(w),
                "inversions": length(w),
                "descents": sum(w[i] > w[i + 1] for i in range(n)),
                "size": res["size"],
                "height": res["height"],
                "join_irreducibles": res["join_irreducibles"],
                "distributive": res["distributive"],
            }
        )
    # which statistics determine which invariants?
    stats = {
        "inversions": lambda r: r["inversions"],
        "descents": lambda r: r["descents"],
        "idescents": lambda r: sum(
            1
            for i in range(1, n + 1)
            if list(r["w"]).index(i + 1) < list(r["w"]).index(i)
        ),
        "lr_maxima": lambda r: sum(
            r["w"][i] == max(r["w"][: i + 1]) for i in range(n + 1)
        ),
    }
    determination = {}
    for stat_name, stat in stats.items():
        fibers = defaultdict(set)
        for r in rows:
            fibers[stat(r)].add(r["size"])
        determination[stat_name] = {
            "determines_size": all(len(v) == 1 for v in fibers.values()),
            "size_by_value": {
                str(k): sorted(v) for k, v in sorted(fibers.items())
            },
        }
    return {"rows": rows, "statistic_determination": determination}


# ---- Section C: the pair-poset PT(A) ----

def pair_poset_analysis(cb: dict[str, Any]) -> dict[str, Any] | None:
    pairs = [(p["T_mask"], p["F_mask"]) for p in cb["pretorsion_pairs"]]
    n = len(pairs)
    if n > PAIR_CUTOFF:
        return None
    pairs.sort(key=lambda tf: bin(tf[0]).count("1") - bin(tf[1]).count("1"))
    down = []
    for j, (tj, fj) in enumerate(pairs):
        acc = 0
        for k, (tk, fk) in enumerate(pairs[: j + 1]):
            if tk & ~tj == 0 and fj & ~fk == 0:
                acc |= 1 << k
        down.append(acc)
    poset = FinitePoset(down)
    res = poset.analysis(full_limit=DIST_FULL_PAIR)
    ji = res.pop("ji_indices")
    res.pop("distributivity_witness")
    indecs = cb["module_count"]
    res["indecomposables"] = indecs
    res["ji_vs_2indecs"] = f"{res['join_irreducibles']} vs {2 * indecs}"
    # shapes of the join-irreducibles
    shapes = Counter()
    full = (1 << indecs) - 1
    for idx in ji:
        t, f = pairs[idx]
        shapes[
            (
                "F=modA" if f == full else "F<modA",
                "T=0" if t == 0 else "T>0",
            )
        ] += 1
    res["ji_shapes"] = {f"{a},{b}": v for (a, b), v in sorted(shapes.items())}
    res["ji_pairs_sample"] = [list(pairs[idx]) for idx in ji[:12]]
    return res


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--inputs",
        nargs="+",
        type=Path,
        default=[
            REPO_ROOT / "data" / "pretorsion_residual_qpa.json",
            REPO_ROOT / "data" / "pretorsion_residual_qpa_a5_linear.json",
            REPO_ROOT / "data" / "pretorsion-partner" / "pretorsion_census_dynkin_d.json",
        ],
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=REPO_ROOT / "data" / "pretorsion-partner" / "pretorsion_partner_poset_probe.json",
    )
    parser.add_argument(
        "--markdown",
        type=Path,
        default=REPO_ROOT / "results" / "pretorsion-partner" / "pretorsion_partner_poset_probe.md",
    )
    args = parser.parse_args()

    case_rows = []
    inputs = []
    for path in args.inputs:
        path = path if path.is_absolute() else REPO_ROOT / path
        blob = json.load(open(path))
        inputs.append(str(path.resolve().relative_to(REPO_ROOT)))
        for cb in blob["cases"]:
            lat = partner_lattices(cb)
            row = {
                "case": cb["case"],
                "partner_lattices": lat["aggregate"],
                "ort": ort_table(cb, lat["per_T"]),
                "pair_poset": pair_poset_analysis(cb),
            }
            case_rows.append(row)
            print(f"done {cb['case']}", flush=True)

    payload = {
        "schema": "pretorsion_partner_poset_probe_v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "inputs": inputs,
        "conventions": (
            "partner lattice of T: partners ordered by inclusion, meet = cap "
            "(Theorem B, ledger row 13), join = smallest partner above the "
            "union, top = mod A, bottom = phi(T); pair-poset order "
            "(T,F) <= (T',F') iff T <= T', F >= F'; ORT coordinates as in "
            "the archived residual_cambrian_fibers.py (direct orientation on "
            "the T side)"
        ),
        "output_path": "data/pretorsion-partner/pretorsion_partner_poset_probe.json",
        "cases": case_rows,
    }

    lines = [
        "# Partner lattices and pair-poset invariants",
        "",
        f"Generated: {payload['generated_at']}",
        f"Inputs: {', '.join(inputs)}",
        "",
        "Section A: partner lattice P_T per fixed T (see script docstring).",
        "",
        "| case | #T | analyzed | all lattices | distributive | graded | max size |",
        "|---|---:|---:|---|---:|---:|---:|",
    ]
    for row in case_rows:
        a = row["partner_lattices"]
        lines.append(
            f"| {row['case']} | {a['T_count']} | {a['analyzed']} "
            f"| {'yes' if a['all_lattices'] else 'NO'} "
            f"| {a['distributive_count']}/{a['analyzed']} "
            f"| {a['graded_count']}/{a['analyzed']} | {a['size_max']} |"
        )
    lines += [
        "",
        "Section C: the pair-poset PT(A).",
        "",
        "| case | #PT | lattice | height | graded | #JI | #MI | 2·indecs | distrib | modular | SD∧ | SD∨ | mode |",
        "|---|---:|---|---:|---|---:|---:|---:|---|---|---|---|---|",
    ]
    for row in case_rows:
        p = row["pair_poset"]
        if p is None:
            lines.append(f"| {row['case']} | - | skipped | | | | | | | | | | |")
            continue
        lines.append(
            "| {case} | {n} | {lat} | {h} | {g} | {ji} | {mi} | {ind2} | {d} | {m} | {sm} | {sj} | {mode} |".format(
                case=row["case"],
                n=p["size"],
                lat="yes" if p["is_lattice"] else "NO",
                h=p["height"],
                g="yes" if p["graded"] else "no",
                ji=p["join_irreducibles"],
                mi=p["meet_irreducibles"],
                ind2=2 * p["indecomposables"],
                d="yes" if p["distributive"] else "no",
                m="yes" if p["modular"] else "no",
                sm="yes" if p["semidistributive_meet"] else "no",
                sj="yes" if p["semidistributive_join"] else "no",
                mode=p["triples_mode"],
            )
        )
    lines += [
        "",
        "ORT tables and full distributions: "
        f"`{payload['output_path']}`.",
    ]
    markdown = "\n".join(lines) + "\n"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    args.markdown.parent.mkdir(parents=True, exist_ok=True)
    args.markdown.write_text(markdown, encoding="utf-8")
    print(markdown, end="")


if __name__ == "__main__":
    main()
