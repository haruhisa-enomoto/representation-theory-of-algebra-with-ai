#!/usr/bin/env python3
"""Exact lattice-property audit for fibers with one fixed pretorsion middle.

The inputs already contain every pretorsion pair in each case.  This script
groups pairs by Z = T intersect F, computes their internal and ambient lattice
operations, checks standard finite-lattice laws, and tests the rectangle lemma
on every comparable pair in a fiber.  It performs no new module enumeration.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from datetime import datetime

from subcat.qpa_pipeline_lib import REPO_ROOT


ROOT = REPO_ROOT
PATHS = [
    ROOT / "data/pretorsion_residual_qpa.json",
    ROOT / "data/pretorsion_residual_qpa_a5_linear.json",
    ROOT / "data/pretorsion-partner/pretorsion_census_dynkin_d.json",
]
OUTPUT = ROOT / "data/pretorsion-partner/pretorsion_fixed_middle_lattice_probe.json"
MARKDOWN = ROOT / "results/pretorsion-partner/pretorsion_fixed_middle_lattice_probe.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/pretorsion-partner/pretorsion_fixed_middle_lattice_probe.py"
)


def pc(x: int) -> int:
    return x.bit_count()


def leq(p: tuple[int, int], q: tuple[int, int]) -> bool:
    # (T,F) <= (T',F') iff T <= T' and F >= F'.
    return p[0] & ~q[0] == 0 and q[1] & ~p[1] == 0


class Case:
    def __init__(self, b: dict):
        self.name = b["case"]
        self.mods = b["modules"]
        self.nmod = b["module_count"]
        self.full = (1 << self.nmod) - 1
        self.pairs = [(p["T_mask"], p["F_mask"]) for p in b["pretorsion_pairs"]]
        self.pairset = set(self.pairs)
        self.LQ = sorted(int(x) for x in b["partner_relation"]["phi_masks"])
        self.LS = sorted(int(x) for x in b["partner_relation"]["psi_masks"])
        self.pT = defaultdict(list)
        self.pF = defaultdict(list)
        self.fibers = defaultdict(list)
        for p in self.pairs:
            self.pT[p[0]].append(p[1])
            self.pF[p[1]].append(p[0])
            self.fibers[p[0] & p[1]].append(p)
        self._jq = {}
        self._js = {}

    def joinQ(self, union: int) -> int:
        # Intersection of all quotient-closed masks containing union.
        if union in self._jq:
            return self._jq[union]
        out = self.full
        for q in self.LQ:
            if q & union == union:
                out &= q
        self._jq[union] = out
        return out

    def joinS(self, union: int) -> int:
        # Intersection of all submodule-closed masks containing union.
        if union in self._js:
            return self._js[union]
        out = self.full
        for s in self.LS:
            if s & union == union:
                out &= s
        self._js[union] = out
        return out

    def ambient_meet(self, p, q):
        t = p[0] & q[0]
        g = self.joinS(p[1] | q[1])
        fs = [f for f in self.pT[t] if f & g == g]
        if not fs:
            return None
        f = self.full
        for x in fs:
            f &= x
        return (t, f) if (t, f) in self.pairset else None

    def ambient_join(self, p, q):
        f = p[1] & q[1]
        base = self.joinQ(p[0] | q[0])
        ts = [t for t in self.pF[f] if t & base == base]
        if not ts:
            return None
        # Fixed-F partner poset is ordered by inclusion; least common upper
        # bound is the intersection of all partner T's containing the base.
        t = self.full
        for x in ts:
            t &= x
        return (t, f) if (t, f) in self.pairset else None

    def fmt_mask(self, m):
        bits = []
        for i, x in enumerate(self.mods):
            if m >> i & 1:
                dv = "".join(str(a) for a in x["dimension_vector"])
                bits.append(f"M{i+1}[{dv}]")
        return "{" + ",".join(bits) + "}"

    def fmt_pair(self, p):
        return {"masks": list(p), "T": self.fmt_mask(p[0]), "F": self.fmt_mask(p[1])}


def unique_extrema(elems):
    mins = [p for p in elems if not any(q != p and leq(q, p) for q in elems)]
    maxs = [p for p in elems if not any(q != p and leq(p, q) for q in elems)]
    return mins, maxs


def internal_meet_join(elems, p, q):
    lbs = [x for x in elems if leq(x, p) and leq(x, q)]
    ubs = [x for x in elems if leq(p, x) and leq(q, x)]
    glb = [x for x in lbs if all(not leq(x, y) or x == y for y in lbs)]
    lub = [x for x in ubs if all(not leq(y, x) or x == y for y in ubs)]
    return (glb[0] if len(glb) == 1 else None, lub[0] if len(lub) == 1 else None)


def covers_and_grading(elems):
    elems = sorted(elems, key=lambda p: (pc(p[0]) - pc(p[1]), p))
    ix = {p: i for i, p in enumerate(elems)}
    lower = defaultdict(list)
    covers = []
    for j, q in enumerate(elems):
        candidates = [p for p in elems[:j] if leq(p, q)]
        cov = [p for p in candidates if not any(p != r != q and leq(p, r) and leq(r, q) for r in candidates)]
        for p in cov:
            covers.append((p, q))
            lower[q].append(p)
    hmin, hmax = {}, {}
    for p in elems:
        if not lower[p]:
            hmin[p] = hmax[p] = 0
        else:
            hmin[p] = min(hmin[x] + 1 for x in lower[p])
            hmax[p] = max(hmax[x] + 1 for x in lower[p])
    graded = all(hmin[p] == hmax[p] for p in elems)
    return covers, graded, max(hmax.values(), default=0), hmin, hmax


def analyze_case(b):
    c = Case(b)
    counts = Counter()
    size_dist = Counter()
    first = {}
    lattice_type_counts = Counter()
    profile_mismatch_count = 0
    bad_z = defaultdict(list)
    all_interval_extras = 0
    comparable_distinct = outer_cross_pt = inner_cross_pt = 0
    outer_cross_strict_middle = 0
    max_size = 0
    max_fiber = None

    for z, es in sorted(c.fibers.items(), key=lambda kv: (pc(kv[0]), kv[0])):
        size_dist[len(es)] += 1
        if len(es) > max_size:
            max_size, max_fiber = len(es), z
        mins, maxs = unique_extrema(es)
        bounded = len(mins) == len(maxs) == 1
        counts["bounded"] += bounded
        if not bounded and "unbounded" not in first:
            first["unbounded"] = {"z": z, "elements": [c.fmt_pair(x) for x in es]}

        # Exact ambient interval check, cheap in aggregate for small cases but
        # potentially ~3.6e8 tests for A5.  First look only at cross-box PT
        # pairs; abort at first extra per fiber.
        interval = False
        extra = None
        if bounded:
            lo, hi = mins[0], maxs[0]
            if lo != hi:
                eset = set(es)
                for r in c.pairs:
                    if leq(lo, r) and leq(r, hi) and r not in eset:
                        extra = r
                        break
            interval = extra is None
        counts["interval"] += interval
        if extra is not None:
            all_interval_extras += 1
            if "noninterval" not in first:
                first["noninterval"] = {
                    "z_mask": z, "z": c.fmt_mask(z),
                    "bottom": c.fmt_pair(mins[0]), "top": c.fmt_pair(maxs[0]),
                    "extra": c.fmt_pair(extra),
                    "extra_z": c.fmt_mask(extra[0] & extra[1]),
                }

        is_lattice = True
        ambient_closed = True
        product_closed = True
        dist = modular = sdmeet = sdjoin = True
        bad_lattice = bad_ambient = bad_product = bad_dist = bad_mod = bad_sdm = bad_sdj = None
        meet = {}
        join = {}
        for i, p in enumerate(es):
            for q in es[i:]:
                if p != q and (leq(p, q) or leq(q, p)):
                    a, bb = (p, q) if leq(p, q) else (q, p)
                    comparable_distinct += 1
                    outer = (bb[0], a[1])
                    inner = (a[0], bb[1])
                    if outer in c.pairset:
                        outer_cross_pt += 1
                        outer_cross_strict_middle += (outer[0] & outer[1]) != z
                    if inner in c.pairset:
                        inner_cross_pt += 1
                m, j = internal_meet_join(es, p, q)
                meet[p, q] = meet[q, p] = m
                join[p, q] = join[q, p] = j
                if m is None or j is None:
                    is_lattice = False
                    bad_lattice = bad_lattice or (p, q, m, j)
                am, aj = c.ambient_meet(p, q), c.ambient_join(p, q)
                if am not in es or aj not in es:
                    ambient_closed = False
                    bad_ambient = bad_ambient or (p, q, am, aj)
                pm = (p[0] & q[0], c.joinS(p[1] | q[1]))
                pj = (c.joinQ(p[0] | q[0]), p[1] & q[1])
                if pm not in es or pj not in es:
                    product_closed = False
                    bad_product = bad_product or (p, q, pm, pj)
        if is_lattice:
            for a in es:
                for bb in es:
                    for d in es:
                        lhs = meet[a, join[bb, d]]
                        rhs = join[meet[a, bb], meet[a, d]]
                        if lhs != rhs:
                            dist = False
                            bad_dist = bad_dist or (a, bb, d, lhs, rhs)
                        if leq(bb, a) and lhs != join[bb, meet[a, d]]:
                            # modular: b <= a => a meet (b join d) = b join (a meet d)
                            modular = False
                            bad_mod = bad_mod or (a, bb, d)
                        if meet[a, bb] == meet[a, d] and meet[a, join[bb, d]] != meet[a, bb]:
                            sdmeet = False
                            bad_sdm = bad_sdm or (a, bb, d)
                        if join[a, bb] == join[a, d] and join[a, meet[bb, d]] != join[a, bb]:
                            sdjoin = False
                            bad_sdj = bad_sdj or (a, bb, d)
        else:
            dist = modular = sdmeet = sdjoin = False

        covers, graded, height, hmin, hmax = covers_and_grading(es)
        props = {
            "lattice": is_lattice, "ambient_sublattice": ambient_closed,
            "componentwise_sublattice": product_closed, "graded": graded,
            "distributive": dist, "modular": modular,
            "sd_meet": sdmeet, "sd_join": sdjoin,
        }
        for k, v in props.items():
            counts[k] += v
            if not v and k not in first:
                bad = {
                    "lattice": bad_lattice, "ambient_sublattice": bad_ambient,
                    "componentwise_sublattice": bad_product,
                    "distributive": bad_dist, "modular": bad_mod,
                    "sd_meet": bad_sdm, "sd_join": bad_sdj,
                }.get(k)
                first[k] = {
                    "z_mask": z, "z": c.fmt_mask(z), "size": len(es),
                    "elements": [c.fmt_pair(x) for x in es],
                    "witness": None if bad is None else [c.fmt_pair(x) if isinstance(x, tuple) and len(x) == 2 and all(isinstance(y, int) for y in x) else x for x in bad],
                    "height": height,
                }
            if not v:
                bad_z[k].append((z, len(es)))
        profile_mismatch_count += len(
            {product_closed, graded, dist, modular}
        ) != 1
        lattice_type_counts[
            (is_lattice, product_closed, graded, dist, modular, sdmeet, sdjoin)
        ] += 1

    return {
        "case": c.name,
        "module_count": c.nmod,
        "pretorsion_count": len(c.pairs),
        "fiber_count": len(c.fibers),
        "fiber_size_distribution": dict(sorted(size_dist.items())),
        "max_fiber_size": max_size,
        "max_fiber_z": max_fiber,
        "property_true_fiber_counts": dict(counts),
        "cross_pair_counts": {
            "comparable_distinct": comparable_distinct,
            "outer_cross_pretorsion": outer_cross_pt,
            "outer_cross_strict_middle": outer_cross_strict_middle,
            "inner_cross_pretorsion": inner_cross_pt,
        },
        "first_failures": first,
        "profile_mismatch_count": profile_mismatch_count,
        "lattice_type_counts": {str(k): v for k, v in lattice_type_counts.items()},
        "first_bad_z_masks": {k: v[:20] for k, v in bad_z.items()},
    }


def validate(a: dict) -> None:
    p = a["property_true_fiber_counts"]
    x = a["cross_pair_counts"]
    fibers = a["fiber_count"]
    singleton = int(a["fiber_size_distribution"].get(1, 0))
    universal = (
        "bounded",
        "lattice",
        "ambient_sublattice",
        "sd_meet",
        "sd_join",
    )
    if any(p[name] != fibers for name in universal):
        raise RuntimeError(f"universal fiber property failed in {a['case']}")
    if p["interval"] != singleton:
        raise RuntimeError(f"interval/singleton mismatch in {a['case']}")
    correlated = (
        p["componentwise_sublattice"],
        p["graded"],
        p["distributive"],
        p["modular"],
    )
    if len(set(correlated)) != 1:
        raise RuntimeError(f"two-type correlation failed in {a['case']}")
    if a["profile_mismatch_count"] != 0:
        raise RuntimeError(f"per-fiber profile mismatch in {a['case']}")
    if not (
        x["outer_cross_pretorsion"]
        == x["outer_cross_strict_middle"]
        == x["comparable_distinct"]
    ):
        raise RuntimeError(f"outer rectangle check failed in {a['case']}")
    if x["inner_cross_pretorsion"] != 0:
        raise RuntimeError(f"inner rectangle check failed in {a['case']}")


def render(payload: dict) -> str:
    lines = [
        "# Fixed-middle lattice audit",
        "",
        f"Generated: {payload['generated_at']}",
        "",
        "Exact command:",
        f"`{payload['command']}`",
        "",
        "Every stored complete pretorsion relation is checked exactly. A fiber",
        "consists of all pairs with one fixed overlap `Z = T intersect F`.",
        "The ambient operations use the proved candidate meet/join formulas.",
        "",
        "| case | fibers | singleton = interval | lattice = ambient sublattice = SD both | componentwise = distributive = graded = modular | comparable rectangles |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for a in payload["cases"]:
        p = a["property_true_fiber_counts"]
        x = a["cross_pair_counts"]
        lines.append(
            f"| {a['case']} | {a['fiber_count']} | {p['interval']} | "
            f"{p['lattice']} | {p['distributive']} | "
            f"{x['outer_cross_pretorsion']} |"
        )
    lines.extend(
        [
            "",
            "All fibers are lattices, ambient sublattices, and meet- and",
            "join-semidistributive. Exactly two property profiles occur:",
            "distributive/modular/graded with componentwise operations, or",
            "non-distributive/nonmodular/non-graded without those operations.",
            "A fiber is an ambient interval exactly when it is a singleton.",
            "",
            "Smallest negative witness: for `A2_hereditary` and `Z = 0`, the",
            "five torsion pairs form `N5`. The componentwise join of pairs",
            "with masks `(1,2)` and `(2,5)` is `(3,0)`, which is not",
            "pretorsion; their actual join is `(7,0)`.",
            "",
            f"Total distinct comparable same-middle pairs: {payload['total_comparable_rectangles']}.",
            "Every outer cross is pretorsion with strictly larger middle; no",
            "inner cross is pretorsion for a distinct same-middle pair.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    stored_cases = []
    for path in PATHS:
        stored_cases.extend(json.loads(path.read_text(encoding="utf-8"))["cases"])

    analyses = []
    for stored in stored_cases:
        print(f"checking {stored['case']}", flush=True)
        a = analyze_case(stored)
        validate(a)
        a.pop("first_failures", None)
        a.pop("first_bad_z_masks", None)
        analyses.append(a)

    payload = {
        "schema": "pretorsion_fixed_middle_lattice_probe_v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "conventions": {
            "field": "GF(2) in every stored QPA case",
            "pair_order": "(T,F) <= (T',F') iff T subset T' and F superset F'",
            "fiber": "all pretorsion pairs with fixed overlap Z = T intersect F",
            "scope": "all pairs and all fibers in every listed complete stored relation",
        },
        "inputs": [str(path.relative_to(ROOT)) for path in PATHS],
        "cases": analyses,
        "total_comparable_rectangles": sum(
            a["cross_pair_counts"]["comparable_distinct"] for a in analyses
        ),
        "smallest_witness": {
            "case": "A2_hereditary",
            "Z_mask": 0,
            "fiber_pair_masks": [[0, 7], [1, 2], [2, 5], [6, 1], [7, 0]],
            "lattice": "N5",
            "naive_join_inputs": [[1, 2], [2, 5]],
            "naive_join_mask": [3, 0],
            "actual_join_mask": [7, 0],
        },
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    MARKDOWN.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    summary = render(payload)
    MARKDOWN.write_text(summary, encoding="utf-8")
    print(summary, end="")


if __name__ == "__main__":
    main()
