"""Empirical census of deviant cores and their escape structure for the
4- and 5-vertex representation-finite string algebras of sb_zoo_sweep_v1,
mirroring the n=3 T1-stuck analysis (note 2026-07-11-2250, section 3).

Thread: wide-sperner campaign.  Corpus: data/wide-sperner/sb_zoo_sweep_v1.json,
cases with status "checked" and v in {4,5} (654 + 183).  Each algebra body is
rebuilt exactly as in experiments/wide-sperner/hermit_pattern_study.py and
re-run through the owner's FD-applet (http://127.0.0.1:8080/api).

CONVENTIONS (n = v = #vertices; all definitions used by every table below):
- Per algebra we fetch /indec/brick, /module/sbrick (ALL semibricks, all
  sizes), /indec/simple, /subcat/wide, /pair/2_smc.
- dim vectors of bricks from walk-word names (dim_vector below, copied from
  hermit_pattern_study.py); supp(B) = vertices with nonzero dim; for a
  semibrick S, supp(S) = union of member supports.
- Each semibrick S is matched to its wide W(S) = the minimum-cardinality wide
  containing all members (sanity gate: this matching must be a bijection
  semibricks <-> wides); rk(S) = |S|.
- A simple member S_i of S is FREE in S iff i is not in supp(B) for every
  other member B of S.  S is a CORE iff it has no free simples.  The empty
  semibrick (trivially a core, delta = 0) is EXCLUDED from the core census.
- DEVIATION delta(S) = rk(S) - |supp(S)|/2 for a core S; DEVIANT iff
  delta < 0; DOUBLY DEVIANT iff delta <= -1.
- A core S is T1-STUCK iff NO simple S_i (i = 1..n, S_i not a member of S)
  is compatible with S, where compatible means S u {S_i} is again a
  semibrick, equivalently {S_i, B} is Hom-orthogonal for every member B
  (tested as: the 2-element set {S_i, B} is in the semibrick list for all
  B in S; cross-checked against membership of S u {S_i} itself).
- The 2-SMC map phi: from /pair/2_smc entries {first, second},
  phi(frozenset(first)) = frozenset(second); phi^{-1}(S) = all firsts whose
  second equals S.
- LAW 3 under test (n>=4 analogue of the verified n=3 law): for every
  T1-stuck deviant core S, phi(S) or phi^{-1}(S) contains no simple member.
- P2 mirror check: per case and per support class F, the multiset
  {rk(C) : C core, supp(C) = F} is symmetric about |F|/2.
- Simple partner of a non-simple brick B: a simple S_v with {B, S_v} a
  2-element semibrick.  Formula under test: #partners = n - |top-supp(B) u
  soc-supp(B)|, where a walk vertex is a top (peak) iff no adjacent
  walk-arrow points into it and a socle (valley) iff none points out of it
  (simples: top = soc = the vertex).

Outputs: data/wide-sperner/n4n5_deviant_core_census_v1.json and
results/wide-sperner/n4n5_deviant_core_census_v1.md.  Checkpoints (partial
JSON) every 50 cases.  If the projected runtime exceeds the budget, all of
v=4 is processed and a deterministic (seed 20260711) subsample of v=5.

Run: cd <local-path> && \
     uv run python experiments/wide-sperner/n4n5_deviant_core_census.py
"""

from __future__ import annotations

import json
import random
import time
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

from subcat.paths import REPO_ROOT

BASE = "http://127.0.0.1:8080/api"
CID = "wsp-n4census"
SEED = 20260711
BUDGET_S = 45 * 60  # planning budget (task cap ~50 min)
LABELS = "abcdefghij"
DATE = "2026-07-11"
JSON_OUT = Path(REPO_ROOT) / "data/wide-sperner/n4n5_deviant_core_census_v1.json"
MD_OUT = Path(REPO_ROOT) / "results/wide-sperner/n4n5_deviant_core_census_v1.md"
RERUN = ("cd <local-path> && "
         "uv run python experiments/wide-sperner/n4n5_deviant_core_census.py")


# ---------------------------------------------------------------- applet io

def post(path, body):
    for attempt in range(3):
        try:
            req = urllib.request.Request(
                f"{BASE}{path}?client_id={CID}",
                data=json.dumps(body).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=300) as r:
                return r.status, r.read().decode()
        except Exception:
            if attempt == 2:
                raise
            time.sleep(2.0)


def get_raw(path):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(f"{BASE}{path}?client_id={CID}",
                                        timeout=300) as r:
                return r.status, r.read().decode()
        except Exception:
            if attempt == 2:
                raise
            time.sleep(2.0)


def get(path):
    _, body = get_raw(path)
    return json.loads(body)


# ------------------------------------------------------- walk-word parsing

def dim_vector(name, arrows, nverts):
    """Exact dimension vector of a string module from its walk-word name.

    Copied verbatim from experiments/wide-sperner/hermit_pattern_study.py
    (experiments must not be imported).  arrows: {label: (from, to)} with
    1-based string vertex names.  Simple modules are named by their vertex.
    Walks: tokens joined by '*', token 'x' = arrow x forward, '!x' = back.
    """
    dv = [0] * nverts
    if "*" not in name and name not in arrows and not name.startswith("!"):
        dv[int(name) - 1] = 1
        return tuple(dv)
    tokens = name.split("*")
    verts = []
    for i, tok in enumerate(tokens):
        inv = tok.startswith("!")
        lab = tok[1:] if inv else tok
        f, t = arrows[lab]
        a, b = (t, f) if inv else (f, t)
        if i == 0:
            verts.append(a)
        else:
            if verts[-1] != a:
                raise ValueError(f"walk break in {name} at {tok}")
        verts.append(b)
    for v in verts:
        dv[int(v) - 1] += 1
    return tuple(dv)


def walk_top_soc(name, arrows):
    """(top-support, socle-support) of a string module from its walk word.

    Walk positions 0..k; token i connects positions i and i+1.  A forward
    token x (arrow f->t) has quiver head at position i+1 and tail at i; an
    inverse token !x has head at position i and tail at i+1.  Position j is
    a top (peak) iff no adjacent walk-arrow points into it; a socle (valley)
    iff none points out of it.  Simples: top = soc = {vertex}.
    """
    if "*" not in name and name not in arrows and not name.startswith("!"):
        v = int(name)
        return frozenset([v]), frozenset([v])
    tokens = name.split("*")
    verts = []
    heads, tails = [], []
    for i, tok in enumerate(tokens):
        inv = tok.startswith("!")
        lab = tok[1:] if inv else tok
        f, t = arrows[lab]
        a, b = (t, f) if inv else (f, t)
        if i == 0:
            verts.append(a)
        else:
            if verts[-1] != a:
                raise ValueError(f"walk break in {name} at {tok}")
        verts.append(b)
        if inv:
            heads.append(i)
            tails.append(i + 1)
        else:
            heads.append(i + 1)
            tails.append(i)
    k = len(verts)
    incoming = [False] * k
    outgoing = [False] * k
    for h in heads:
        incoming[h] = True
    for t in tails:
        outgoing[t] = True
    top = frozenset(int(verts[j]) for j in range(k) if not incoming[j])
    soc = frozenset(int(verts[j]) for j in range(k) if not outgoing[j])
    return top, soc


def d2s(d2):
    """Pretty half-integer from 2*delta."""
    return str(d2 // 2) if d2 % 2 == 0 else f"{d2}/2"


# ------------------------------------------------------------ case analysis

def build_body(case):
    v = case["v"]
    return {
        "quiver": {
            "vertices": [str(i + 1) for i in range(v)],
            "arrows": [
                {"label": LABELS[t], "from": str(s + 1), "to": str(d + 1)}
                for t, (s, d) in enumerate(case["arrows"])
            ],
        },
        "monoRelations": case["mono_relations"],
        "biRelations": [],
    }


def analyze_case(case):
    t0 = time.time()
    n = case["v"]
    body = build_body(case)
    post("/algebra", body)
    st, _ = get_raw("/rf-algebra")
    if st != 201:
        return {"idx": case["idx"], "v": n, "skip": f"rf-algebra {st}"}
    arrows = {a["label"]: (a["from"], a["to"])
              for a in body["quiver"]["arrows"]}
    bricks = get("/indec/brick")
    simple_set = frozenset(get("/indec/simple"))
    simples = sorted(simple_set)
    sbricks = [frozenset(s) for s in get("/module/sbrick")]
    sbset = set(sbricks)
    wides = [frozenset(w) for w in get("/subcat/wide")]
    smc = get("/pair/2_smc")

    rec = {"idx": case["idx"], "v": n, "key": case.get("key"),
           "n_sb": len(sbricks),
           "sb_count_mismatch": len(sbricks) != case.get("n_wides"),
           "anomalies": Counter()}

    # dim vectors / supports (lazy for names outside /indec/brick)
    supp = {}

    def supp_of(m):
        if m not in supp:
            dv = dim_vector(m, arrows, n)
            supp[m] = frozenset(i + 1 for i, x in enumerate(dv) if x)
        return supp[m]

    try:
        for b in bricks:
            supp_of(b)
    except ValueError as e:
        rec["skip"] = f"dim parse: {e}"
        return rec

    # --- semibrick -> wide matching (min-cardinality trick), bijection gate
    order = sorted(range(len(wides)), key=lambda i: len(wides[i]))

    def min_wide(S):
        for i in order:
            if S <= wides[i]:
                return i
        return None

    match = [min_wide(S) for S in sbricks]
    rec["wide_bij_ok"] = (None not in match
                          and len(set(match)) == len(sbricks) == len(wides))
    if not rec["wide_bij_ok"]:
        rec["anomalies"]["wide_bij_fail"] += 1

    # --- 2-SMC map
    phi = {}
    phi_inv = defaultdict(list)
    for e in smc:
        f, s = frozenset(e["first"]), frozenset(e["second"])
        if f in phi:
            rec["anomalies"]["smc_dup_first"] += 1
        phi[f] = s
        phi_inv[s].append(f)
        if len(f) + len(s) != n:
            rec["anomalies"]["smc_len_viol"] += 1
        if f not in sbset:
            rec["anomalies"]["smc_first_not_sb"] += 1
        if s not in sbset:
            rec["anomalies"]["smc_second_not_sb"] += 1
    if len(smc) != len(sbricks):
        rec["anomalies"]["smc_count_mismatch"] += 1
    if any(len(v_) > 1 for v_ in phi_inv.values()):
        rec["anomalies"]["smc_dup_second"] += 1

    # --- semibrick classification helpers
    def free_simples(S):
        out = []
        for m in S:
            if m not in simple_set:
                continue
            i = int(m)
            if all(i not in supp_of(B) for B in S if B != m):
                out.append(m)
        return out

    def sb_profile(S):
        rk = len(S)
        sup = frozenset().union(*(supp_of(B) for B in S)) if S else frozenset()
        return rk, sup, 2 * rk - len(sup)   # d2 = 2*delta

    def compatible_simples(S):
        out = []
        for si in simples:
            if si in S:
                continue
            ok_pairs = all(frozenset((si, B)) in sbset for B in S)
            ok_union = (S | {si}) in sbset
            if ok_pairs != ok_union:
                rec["anomalies"]["pairwise_vs_union_mismatch"] += 1
            if ok_pairs:
                out.append(si)
        return out

    # --- core census
    core_rk_supp = Counter()
    deviant_by_d2 = Counter()
    doubly = []
    stuck_dev = []
    stuck_nondev = 0
    by_supp = defaultdict(Counter)
    n_cores = 0
    for S in sbricks:
        if not S:
            continue                      # empty semibrick excluded
        if free_simples(S):
            continue                      # not a core
        n_cores += 1
        rk, sup, dd2 = sb_profile(S)
        core_rk_supp[(rk, len(sup))] += 1
        by_supp[sup][rk] += 1
        deviant = dd2 < 0
        if deviant:
            deviant_by_d2[dd2] += 1
            if dd2 <= -2:
                doubly.append({"case_idx": case["idx"], "v": n,
                               "key": case.get("key"), "S": sorted(S),
                               "rk": rk, "supp": sorted(sup),
                               "delta": d2s(dd2)})
        stuck = not compatible_simples(S)
        if stuck and not deviant:
            stuck_nondev += 1
        if stuck and deviant:
            ph = phi.get(S)
            inv = phi_inv.get(S, [])
            entry = {"case_idx": case["idx"], "v": n, "key": case.get("key"),
                     "S": sorted(S), "rk": rk, "supp": sorted(sup),
                     "delta": d2s(dd2), "phi_missing": ph is None,
                     "n_inv": len(inv), "inv": [sorted(t) for t in inv],
                     "inv_simple_members": [sorted(t & simple_set)
                                            for t in inv]}
            if ph is not None:
                prk, psup, pd2 = sb_profile(ph)
                entry.update({
                    "phi": sorted(ph),
                    "phi_len_ok": len(ph) == n - rk,
                    "phi_in_sblist": ph in sbset,
                    "phi_simple_members": sorted(ph & simple_set),
                    "phi_is_core": (not free_simples(ph)) and bool(ph),
                    "phi_rk": prk, "phi_supp": sorted(psup),
                    "phi_delta": d2s(pd2),
                })
            law_ok = ((ph is not None and not (ph & simple_set))
                      or any(not (t & simple_set) for t in inv))
            entry["law_ok"] = law_ok
            if not law_ok:
                entry["algebra_body"] = body
            if ph is None:
                rec["anomalies"]["stuck_phi_missing"] += 1
            stuck_dev.append(entry)

    # --- P2 mirror check per support class
    p2_viol = []
    for F, cnt in by_supp.items():
        m = len(F)
        ok = (all(k <= m for k in cnt)
              and all(cnt[k] == cnt[m - k] for k in range(m + 1)))
        if not ok:
            p2_viol.append({"case_idx": case["idx"], "v": n,
                            "key": case.get("key"), "F": sorted(F),
                            "ranks": sorted(cnt.elements())})
    rec["p2_classes"] = len(by_supp)

    # --- simple-partner census for non-simple bricks
    partner_hist = Counter()
    partner_bad = []
    partner_ok = 0
    for B in bricks:
        if B in simple_set:
            continue
        partners = [s for s in simples if frozenset((B, s)) in sbset]
        top, soc = walk_top_soc(B, arrows)
        expected = n - len(top | soc)
        partner_hist[len(partners)] += 1
        if len(partners) == expected:
            partner_ok += 1
        else:
            partner_bad.append({"case_idx": case["idx"], "v": n,
                                "key": case.get("key"), "brick": B,
                                "partners": partners,
                                "top": sorted(top), "soc": sorted(soc),
                                "expected": expected})

    rec.update({
        "n_cores": n_cores, "core_rk_supp": core_rk_supp,
        "deviant_by_d2": deviant_by_d2, "doubly": doubly,
        "stuck_dev": stuck_dev, "stuck_nondev": stuck_nondev,
        "p2_viol": p2_viol,
        "partner_hist": partner_hist, "partner_ok": partner_ok,
        "partner_bad": partner_bad,
        "ms": int(1000 * (time.time() - t0)),
    })
    return rec


# ------------------------------------------------------------- aggregation

def aggregate(records):
    per_n = {}
    for n in (4, 5):
        recs = [r for r in records if r["v"] == n and "skip" not in r]
        agg = {
            "cases": len(recs),
            "skipped": len([r for r in records
                            if r["v"] == n and "skip" in r]),
            "n_sbricks": sum(r["n_sb"] for r in recs),
            "n_cores": sum(r["n_cores"] for r in recs),
            "core_rk_supp": dict(Counter()),
            "deviant_by_delta": {},
            "n_deviant": 0,
            "doubly_deviant": sum(len(r["doubly"]) for r in recs),
            "stuck_deviant": sum(len(r["stuck_dev"]) for r in recs),
            "stuck_nondeviant": sum(r["stuck_nondev"] for r in recs),
            "cases_with_stuck_deviant":
                len([r for r in recs if r["stuck_dev"]]),
            "p2_classes": sum(r["p2_classes"] for r in recs),
            "p2_violations": sum(len(r["p2_viol"]) for r in recs),
            "partner_formula_ok": sum(r["partner_ok"] for r in recs),
            "partner_formula_bad": sum(len(r["partner_bad"]) for r in recs),
        }
        crs = Counter()
        dbd = Counter()
        ph = Counter()
        stuck_rk = Counter()
        stuck_prof = Counter()
        law = Counter()
        law_rk = Counter()
        cross = Counter()
        phi_delta_hist = Counter()
        phi_stats = Counter()
        anom = Counter()
        for r in recs:
            crs.update(r["core_rk_supp"])
            dbd.update(r["deviant_by_d2"])
            ph.update(r["partner_hist"])
            anom.update(r["anomalies"])
            for e in r["stuck_dev"]:
                stuck_rk[e["rk"]] += 1
                stuck_prof[(e["rk"], len(e["supp"]), e["delta"])] += 1
                verdict = "sat" if e["law_ok"] else "viol"
                law[verdict] += 1
                law_rk[(e["rk"], verdict)] += 1
                phi_clean = (not e["phi_missing"]
                             and not e.get("phi_simple_members"))
                inv_clean = any(not x for x in e["inv_simple_members"])
                cross[("phi_clean" if phi_clean else "phi_simple",
                       "inv_clean" if inv_clean else "inv_simple")] += 1
                phi_delta_hist[e.get("phi_delta")] += 1
                if not e["phi_missing"]:
                    phi_stats["phi_len_ok" if e["phi_len_ok"]
                              else "phi_len_bad"] += 1
                    phi_stats["phi_has_simple" if e["phi_simple_members"]
                              else "phi_no_simple"] += 1
                    phi_stats["phi_is_core" if e["phi_is_core"]
                              else "phi_not_core"] += 1
                phi_stats[f"n_inv_{e['n_inv']}"] += 1
        agg["core_rk_supp"] = {f"({k[0]},{k[1]})": v
                               for k, v in sorted(crs.items())}
        agg["deviant_by_delta"] = {d2s(k): v for k, v in sorted(dbd.items())}
        agg["n_deviant"] = sum(dbd.values())
        agg["stuck_deviant_by_rank"] = {str(k): v
                                        for k, v in sorted(stuck_rk.items())}
        agg["stuck_deviant_profiles"] = {
            f"(rk={k[0]},|supp|={k[1]},delta={k[2]})": v
            for k, v in sorted(stuck_prof.items())}
        agg["law3"] = {"satisfied": law["sat"], "violated": law["viol"]}
        agg["law3_by_rank"] = {f"rk{k[0]}_{k[1]}": v
                               for k, v in sorted(law_rk.items())}
        agg["law3_crosstab"] = {f"{k[0]}&{k[1]}": v
                                for k, v in sorted(cross.items())}
        agg["phi_delta_hist"] = {str(k): v
                                 for k, v in sorted(phi_delta_hist.items(),
                                                    key=lambda x: str(x[0]))}
        agg["phi_stats"] = dict(phi_stats)
        agg["partner_hist"] = {str(k): v for k, v in sorted(ph.items())}
        agg["partner_max"] = max(ph) if ph else None
        agg["anomalies"] = dict(anom)
        per_n[str(n)] = agg
    return per_n


def build_output(records, scope, partial, elapsed):
    per_n = aggregate(records)
    ok = [r for r in records if "skip" not in r]
    flagged = {
        "doubly_deviant": [d for r in ok for d in r["doubly"]],
        "stuck_deviant_cores": [e for r in ok for e in r["stuck_dev"]],
        "law3_violations": [e for r in ok for e in r["stuck_dev"]
                            if not e["law_ok"]],
        "p2_violations": [p for r in ok for p in r["p2_viol"]],
        "partner_formula_mismatches": [p for r in ok for p in r["partner_bad"]],
        "wide_bijection_failures": [r["idx"] for r in ok
                                    if not r["wide_bij_ok"]],
        "sb_count_mismatches": [r["idx"] for r in ok
                                if r["sb_count_mismatch"]],
        "skipped_cases": [{"idx": r["idx"], "v": r["v"], "skip": r["skip"]}
                          for r in records if "skip" in r],
    }
    per_case = [
        {"idx": r["idx"], "v": r["v"], "sb": r["n_sb"],
         "cores": r["n_cores"],
         "deviant": sum(r["deviant_by_d2"].values()),
         "stuck_dev": len(r["stuck_dev"]),
         "law3_viol": len([e for e in r["stuck_dev"] if not e["law_ok"]]),
         "p2_viol": len(r["p2_viol"]),
         "anom": sum(r["anomalies"].values()), "ms": r["ms"]}
        if "skip" not in r else
        {"idx": r["idx"], "v": r["v"], "skip": r["skip"]}
        for r in records
    ]
    return {
        "date": DATE, "agent": "claude", "thread": "wide-sperner",
        "script": "experiments/wide-sperner/n4n5_deviant_core_census.py",
        "command": RERUN,
        "source_corpus": "data/wide-sperner/sb_zoo_sweep_v1.json",
        "applet": BASE, "client_id": CID,
        "conventions": CONVENTIONS,
        "scope": scope, "partial": partial,
        "elapsed_s": round(elapsed, 1),
        "aggregates": per_n,
        "flagged": flagged,
        "per_case": per_case,
    }


CONVENTIONS = {
    "corpus": "sb_zoo_sweep_v1.json cases with status=checked, v in {4,5}; "
              "algebra bodies rebuilt as in hermit_pattern_study.py "
              "(vertices '1'..'v', arrow labels abcdefghij in corpus order, "
              "monoRelations = case mono_relations, no biRelations)",
    "fetch": "/indec/brick, /module/sbrick (all semibricks, all sizes), "
             "/indec/simple, /subcat/wide, /pair/2_smc",
    "supp": "supp(B) = vertices with nonzero dim (walk-word dim vector); "
            "supp(S) = union of member supports",
    "wide_match": "W(S) = minimum-cardinality wide containing all members "
                  "of S (sanity gate: matching is a bijection); rk(S) = |S|",
    "core": "simple member S_i of S is FREE iff i not in supp(B) for every "
            "other member B; CORE = semibrick with no free simples; the "
            "empty semibrick is excluded from the census",
    "deviation": "delta(S) = rk(S) - |supp(S)|/2; DEVIANT iff delta < 0; "
                 "doubly deviant iff delta <= -1",
    "t1_stuck": "core S is T1-STUCK iff no simple S_i (S_i not in S) is "
                "compatible, i.e. {S_i, B} is a 2-element semibrick for "
                "every member B (equivalently S u {S_i} is a semibrick; "
                "both tests run and cross-checked)",
    "phi": "phi(frozenset(first)) = frozenset(second) over /pair/2_smc "
           "entries; phi^{-1}(S) = all firsts with second = S",
    "law3": "for every T1-stuck deviant core S, phi(S) or phi^{-1}(S) "
            "contains no simple member",
    "p2": "per support class F, multiset {rk(C) : C core, supp(C)=F} is "
          "symmetric about |F|/2",
    "partners": "simple partner of non-simple brick B = simple S_v with "
                "{B, S_v} a semibrick; formula under test: #partners = "
                "n - |top-supp(B) u soc-supp(B)|, top = walk peaks (no "
                "adjacent walk-arrow in), soc = walk valleys (none out)",
}


# ------------------------------------------------------------------ report

def md_matrix(crs_dict, n):
    """rk x |supp| count matrix from {'(rk,supp)': count}."""
    cells = {}
    for k, v in crs_dict.items():
        rk, sup = k.strip("()").split(",")
        cells[(int(rk), int(sup))] = v
    lines = ["| rk \\ supp | " + " | ".join(str(s) for s in range(1, n + 1))
             + " |",
             "|---" * (n + 1) + "|"]
    for rk in range(1, n + 1):
        row = [f"| {rk} "]
        for s in range(1, n + 1):
            c = cells.get((rk, s), 0)
            mark = "*" if 2 * rk < s and c else ""
            row.append(f"| {c}{mark} ")
        lines.append("".join(row) + "|")
    return "\n".join(lines)


def write_md(out):
    a4, a5 = out["aggregates"]["4"], out["aggregates"]["5"]
    fl = out["flagged"]
    L = []
    L.append("# n=4,5 deviant-core census (v1)\n")
    L.append(f"- Date: {out['date']}  Agent: {out['agent']}  "
             f"Thread: {out['thread']}")
    L.append(f"- Script: `{out['script']}`")
    L.append(f"- Command: `{out['command']}`")
    L.append(f"- Corpus: `{out['source_corpus']}` (status=checked, v in "
             f"{{4,5}}); applet {out['applet']} (client {out['client_id']})")
    sc = out["scope"]
    L.append(f"- Scope: v=4 {sc['v4_processed']}/{sc['v4_total']} cases; "
             f"v=5 {sc['v5_processed']}/{sc['v5_total']} cases"
             + (f" (deterministic subsample, seed {SEED})"
                if sc["v5_subsampled"] else " (full)")
             + f"; elapsed {out['elapsed_s']} s")
    L.append("")
    L.append("## Conventions\n")
    for k, v in out["conventions"].items():
        L.append(f"- **{k}**: {v}")
    L.append("")
    L.append("## 1. Core census: (rk, |supp|) distribution "
             "(cores only; deviant cells marked *)\n")
    for n, a in (("4", a4), ("5", a5)):
        L.append(f"### n={n}  ({a['cases']} cases, {a['n_sbricks']} "
                 f"semibricks, {a['n_cores']} cores)\n")
        L.append(md_matrix(a["core_rk_supp"], int(n)))
        L.append("")
        L.append(f"Deviant cores by delta: {a['deviant_by_delta']}  "
                 f"(total {a['n_deviant']}; doubly deviant "
                 f"{a['doubly_deviant']})\n")
    if fl["doubly_deviant"]:
        L.append(f"**DOUBLY DEVIANT cores (delta <= -1): "
                 f"{len(fl['doubly_deviant'])}** — first 20 shown; all in "
                 "the JSON.\n")
        for d in fl["doubly_deviant"][:20]:
            L.append(f"- case {d['case_idx']} (v={d['v']}, {d['key']}): "
                     f"S={d['S']} rk={d['rk']} supp={d['supp']} "
                     f"delta={d['delta']}")
        L.append("")
    else:
        L.append("No doubly deviant cores (delta <= -1) anywhere.\n")
    L.append("## 2. T1-stuck deviant cores\n")
    L.append("| n | stuck deviant cores | cases with >=1 | by rank | "
             "profiles (rk,|supp|,delta) | stuck NON-deviant cores |")
    L.append("|---|---|---|---|---|---|")
    for n, a in (("4", a4), ("5", a5)):
        L.append(f"| {n} | {a['stuck_deviant']} | "
                 f"{a['cases_with_stuck_deviant']} | "
                 f"{a['stuck_deviant_by_rank']} | "
                 f"{a['stuck_deviant_profiles']} | "
                 f"{a['stuck_nondeviant']} |")
    L.append("")
    L.append("## 3. Law 3: phi(S) or phi^{-1}(S) has no simple member "
             "(T1-stuck deviant cores)\n")
    L.append("| n | satisfied | violated | phi len ok (=n-rk) | "
             "phi has simple | phi no simple | phi is core | phi stats |")
    L.append("|---|---|---|---|---|---|---|---|")
    for n, a in (("4", a4), ("5", a5)):
        p = a["phi_stats"]
        L.append(f"| {n} | {a['law3']['satisfied']} | "
                 f"{a['law3']['violated']} | {p.get('phi_len_ok', 0)} | "
                 f"{p.get('phi_has_simple', 0)} | "
                 f"{p.get('phi_no_simple', 0)} | "
                 f"{p.get('phi_is_core', 0)} | {p} |")
    L.append("")
    L.append("Per-rank law verdicts and (phi, phi^-1) simple-membership "
             "crosstab (neither clean = violated):\n")
    for n, a in (("4", a4), ("5", a5)):
        L.append(f"- n={n}: by rank {a['law3_by_rank']}; crosstab "
                 f"{a['law3_crosstab']}; phi(S) delta histogram "
                 f"{a['phi_delta_hist']}")
    L.append("")
    if fl["law3_violations"]:
        L.append(f"**LAW-3 VIOLATIONS: {len(fl['law3_violations'])}** — "
                 "full detail in the JSON (`flagged.law3_violations`).\n")
        for e in fl["law3_violations"][:10]:
            L.append(f"- case {e['case_idx']} (v={e['v']}, {e['key']}): "
                     f"S={e['S']} phi={e.get('phi')} "
                     f"phi_simples={e.get('phi_simple_members')} "
                     f"inv_simples={e['inv_simple_members']}")
        L.append("")
    else:
        L.append("No violations: the law holds for every T1-stuck deviant "
                 "core in scope.\n")
    L.append("## 4. P2 mirror check (rank multiset per support class "
             "symmetric about |F|/2)\n")
    L.append("| n | support classes checked | violations |")
    L.append("|---|---|---|")
    for n, a in (("4", a4), ("5", a5)):
        L.append(f"| {n} | {a['p2_classes']} | {a['p2_violations']} |")
    L.append("")
    if fl["p2_violations"]:
        L.append(f"**P2 VIOLATIONS: {len(fl['p2_violations'])}**\n")
        for p in fl["p2_violations"][:20]:
            L.append(f"- case {p['case_idx']} (v={p['v']}): F={p['F']} "
                     f"ranks={p['ranks']}")
        L.append("")
    L.append("## 5. Simple partners of non-simple bricks\n")
    L.append("| n | #partners histogram | max | formula matches "
             "(= n - |top u soc|) | mismatches |")
    L.append("|---|---|---|---|---|")
    for n, a in (("4", a4), ("5", a5)):
        L.append(f"| {n} | {a['partner_hist']} | {a['partner_max']} | "
                 f"{a['partner_formula_ok']} | {a['partner_formula_bad']} |")
    L.append("")
    if fl["partner_formula_mismatches"]:
        L.append(f"**FORMULA MISMATCHES: "
                 f"{len(fl['partner_formula_mismatches'])}**\n")
        for p in fl["partner_formula_mismatches"][:20]:
            L.append(f"- case {p['case_idx']} (v={p['v']}): {p['brick']} "
                     f"partners={p['partners']} top={p['top']} "
                     f"soc={p['soc']} expected={p['expected']}")
        L.append("")
    L.append("## 6. Sanity gates and anomalies\n")
    for n, a in (("4", a4), ("5", a5)):
        L.append(f"- n={n}: anomaly counters {a['anomalies'] or '{}'}; "
                 f"skipped cases {a['skipped']}")
    L.append(f"- wide-matching bijection failures: "
             f"{fl['wide_bijection_failures'] or 'none'}")
    L.append(f"- semibrick-count vs corpus n_wides mismatches: "
             f"{fl['sb_count_mismatches'] or 'none'}")
    L.append(f"- skipped cases: {fl['skipped_cases'] or 'none'}")
    L.append("")
    L.append("## 7. Independent cross-checks (companion script)\n")
    L.append("`experiments/wide-sperner/n4n5_law3_refutation_check.py` "
             "re-verifies (a) the first law-3 violation witness (case 1060) "
             "end-to-end through the applet HOM CALCULATOR instead of the "
             "semibrick list — brick, sincere, T1-stuck, and both phi(S) "
             "and phi^-1(S) containing a simple — and (b) the n=3 control: "
             "the identical pipeline on the 231 checked v=3 cases "
             "reproduces the verified n=3 law exactly (370 T1-stuck "
             "deviant cores, all rank 1, 0 law-3 violations).\n")
    L.append(f"Data: `data/wide-sperner/n4n5_deviant_core_census_v1.json`")
    MD_OUT.parent.mkdir(parents=True, exist_ok=True)
    MD_OUT.write_text("\n".join(L) + "\n")


# -------------------------------------------------------------------- main

def main():
    t0 = time.time()
    src = Path(REPO_ROOT) / "data/wide-sperner/sb_zoo_sweep_v1.json"
    data = json.loads(src.read_text())
    v4 = [c for c in data["cases"]
          if c["status"] == "checked" and c["v"] == 4]
    v5 = [c for c in data["cases"]
          if c["status"] == "checked" and c["v"] == 5]
    print(f"corpus: {len(v4)} v=4 + {len(v5)} v=5 checked cases")
    records = []
    scope = {"v4_total": len(v4), "v5_total": len(v5),
             "v4_processed": 0, "v5_processed": 0,
             "v5_subsampled": False, "seed": SEED}

    def checkpoint(partial=True):
        out = build_output(records, scope, partial, time.time() - t0)
        JSON_OUT.parent.mkdir(parents=True, exist_ok=True)
        JSON_OUT.write_text(json.dumps(out, indent=1))
        return out

    done = 0

    def run_block(cases, label):
        nonlocal done
        for c in cases:
            records.append(analyze_case(c))
            done += 1
            if done % 25 == 0:
                stuck = sum(len(r.get("stuck_dev", [])) for r in records)
                print(f"...{done} cases ({label}), elapsed "
                      f"{time.time() - t0:.0f}s, stuck-deviant so far "
                      f"{stuck}", flush=True)
            if done % 50 == 0:
                checkpoint()

    run_block(v4, "v4")
    scope["v4_processed"] = len([r for r in records if r["v"] == 4])
    checkpoint()
    elapsed = time.time() - t0
    rate4 = elapsed / max(1, len(v4))
    # pilot v5 to estimate cost
    pilot = v5[:8]
    tp = time.time()
    run_block(pilot, "v5-pilot")
    rate5 = (time.time() - tp) / max(1, len(pilot))
    remaining = BUDGET_S - (time.time() - t0)
    rest = v5[8:]
    if rate5 * len(rest) > remaining:
        keep = max(0, int(remaining / rate5 * 0.9))
        rng = random.Random(SEED)
        chosen_idx = sorted(rng.sample(range(len(v5)),
                                       min(len(v5), keep + len(pilot))))
        chosen_keys = {v5[i]["idx"] for i in chosen_idx}
        done_keys = {r["idx"] for r in records}
        rest = [c for c in v5 if c["idx"] in chosen_keys
                and c["idx"] not in done_keys]
        scope["v5_subsampled"] = True
        print(f"BUDGET: subsampling v=5 (seed {SEED}): pilot 8 + "
              f"{len(rest)} sampled of {len(v5)} "
              f"(rate {rate5:.2f}s/case, v4 rate {rate4:.2f})", flush=True)
    run_block(rest, "v5")
    scope["v5_processed"] = len([r for r in records if r["v"] == 5])

    out = checkpoint(partial=False)
    write_md(out)
    print(f"\nwritten: {JSON_OUT}\nwritten: {MD_OUT}")

    # console summary (with conventions per repo rule)
    print("\n=== CONVENTIONS ===")
    for k, v in CONVENTIONS.items():
        print(f"  {k}: {v}")
    print("\n=== SUMMARY ===")
    for n in ("4", "5"):
        a = out["aggregates"][n]
        print(f"n={n}: cases {a['cases']} cores {a['n_cores']} "
              f"deviant {a['n_deviant']} by-delta {a['deviant_by_delta']} "
              f"doubly {a['doubly_deviant']}")
        print(f"     stuck-deviant {a['stuck_deviant']} by-rank "
              f"{a['stuck_deviant_by_rank']} profiles "
              f"{a['stuck_deviant_profiles']}")
        print(f"     law3 {a['law3']} phi {a['phi_stats']}")
        print(f"     P2 {a['p2_classes']} classes, {a['p2_violations']} "
              f"violations; partners {a['partner_hist']} "
              f"max {a['partner_max']} formula-ok "
              f"{a['partner_formula_ok']} bad {a['partner_formula_bad']}")
        print(f"     anomalies {a['anomalies']}")


if __name__ == "__main__":
    main()
