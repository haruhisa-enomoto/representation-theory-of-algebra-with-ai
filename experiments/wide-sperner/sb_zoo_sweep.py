"""Counterexample sweep: is wide(Lambda) strongly Sperner for rep-finite algebras?

Thread: wide-sperner (campaign 2026-07-11, rep-finite scope; STEERING directive).
Target: MAIN CONJECTURE (ledger row 31) restricted to a systematic zoo of
monomial special biserial (= string) bound quiver algebras on 3, 4, 5 vertices.
This sweep HUNTS COUNTEREXAMPLES; a clean pass is bounded evidence only and
does not complete the campaign.

Pipeline per algebra (owner's Kotlin FD-applet, ALREADY RUNNING; the
fd_applet_python / FDB-Applet fork is BANNED and never imported):
  POST /api/algebra  ->  GET /api/rf-algebra (2xx required; 4xx/5xx = rejected,
  e.g. infinite-dimensional -> skip + count)  ->  GET /api/algebra-info
  (require "Representation-finite" in className; else skip + count)  ->
  GET /api/subcat/wide (list of wides, each a list of module-name strings).
Then order the wides by inclusion of member sets and run the repo checker
subcat.sperner.strongly_sperner_report (Greene-Kleitman d_k via min-cost flow,
independent product-matching cross-check, explicit antichain-family
certificates on failure).

Generator: connected quivers on v vertices (v in {3,4,5}), total arrows a with
v-1 <= a <= v+2, at most 2 parallel arrows per ordered pair, at most 1 loop per
vertex, at most 2 arrows in and 2 out per vertex (special biserial). Relations:
monomial length-2 only. For each vertex j choose a partial matching between
incoming and outgoing arrows at j; matched pairs are the ALLOWED compositions,
every unmatched composable pair (x: i->j, y: j->k) becomes the relation
["x","y"] (path x then y). This yields exactly the monomial special biserial
(string) algebras with quadratic monomial relations. Dedup by canonical form:
lexicographically minimal encoding of (sorted arrows, sorted allowed pairs)
over all vertex permutations and parallel-arrow swaps.

Local pre-filter (exact, documented): with only length-2 monomial relations a
path is nonzero iff each adjacent arrow pair is allowed, so kQ/I is
finite-dimensional iff the allowed-composition digraph on arrows (edge x->y iff
xy allowed) is acyclic; it has in/out-degree <= 1 (matching), so this is a
cycle check on a partial function. Provably infinite-dimensional cases are
counted and never sent to the applet (the applet would reject them at
/rf-algebra anyway).

Selection (first bounded run): v=3 all cases; v=4 all cases with a <= 6,
deterministically subsampled to 1500 (seed 20260711) if the finite-dimensional
pool exceeds 3000; v=5 random sample of 400 (seed 20260711) from the
finite-dimensional pool, cut further if the projected total run time exceeds
the time budget (~90 min).

Usage (repo root):
  uv run python experiments/wide-sperner/sb_zoo_sweep.py --validate
  uv run python experiments/wide-sperner/sb_zoo_sweep.py --dry-run
  uv run python experiments/wide-sperner/sb_zoo_sweep.py --run [--resume]
      [--time-budget-min 90] [--limit N]
      [--out data/wide-sperner/sb_zoo_sweep_v1.json]
      [--result-out results/wide-sperner/sb_zoo_sweep_v1.md]

--run re-runs the validation gate first and aborts unless both gate cases pass.
"""

from __future__ import annotations

import argparse
import itertools
import json
import os
import random
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from subcat.paths import REPO_ROOT
from subcat.sperner import strongly_sperner_report

# ---------------------------------------------------------------------------
# constants and conventions
# ---------------------------------------------------------------------------

BASE = "http://127.0.0.1:8080/api"
CID = "wsp-zoo"
SEED = 20260711
DATE = "2026-07-11"
AGENT = "claude-subagent"
SCRIPT = "experiments/wide-sperner/sb_zoo_sweep.py"
LABELS = "abcdefghij"

CONVENTIONS = (
    "wide(Λ) ordered by inclusion; rank |semibrick|; strongly Sperner iff "
    "d_k <= sum of k largest Whitney numbers for all k, d_k = Greene-Kleitman "
    "max k-family via subcat.sperner; algebras: monomial special biserial "
    "(string), applet-certified Representation-finite; field = applet default"
)

DEFAULT_OUT = "data/wide-sperner/sb_zoo_sweep_v1.json"
DEFAULT_RESULT = "results/wide-sperner/sb_zoo_sweep_v1.md"


class ServerDead(Exception):
    """The applet server refuses connections repeatedly: stop, do not restart."""


class CaseError(Exception):
    """A retryable per-case failure (network hiccup, parse error, 5xx)."""


# ---------------------------------------------------------------------------
# HTTP client (owner's applet only)
# ---------------------------------------------------------------------------

_consecutive_refused = 0


def _request(path: str, data: bytes | None, timeout: float = 120.0) -> tuple[int, str]:
    global _consecutive_refused
    url = f"{BASE}{path}?client_id={CID}"
    req = urllib.request.Request(
        url, data=data,
        headers={"Content-Type": "application/json"} if data is not None else {})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            _consecutive_refused = 0
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:  # non-2xx with a live server
        _consecutive_refused = 0
        return e.code, e.read().decode(errors="replace")
    except urllib.error.URLError as e:
        if isinstance(getattr(e, "reason", None), ConnectionRefusedError):
            _consecutive_refused += 1
            if _consecutive_refused >= 3:
                raise ServerDead(f"connection refused x{_consecutive_refused} at {path}")
        raise CaseError(f"{path}: {e}") from e
    except OSError as e:  # timeouts, resets
        raise CaseError(f"{path}: {type(e).__name__}: {e}") from e


def http_post(path: str, body: dict | list) -> tuple[int, str]:
    return _request(path, json.dumps(body).encode())


def http_get(path: str) -> tuple[int, str]:
    return _request(path, None)


# ---------------------------------------------------------------------------
# generator: connected SB quivers + quadratic monomial (matching) relations
# ---------------------------------------------------------------------------

def _connected(v: int, arrows: tuple[tuple[int, int], ...]) -> bool:
    adj: list[set[int]] = [set() for _ in range(v)]
    for s, d in arrows:
        adj[s].add(d)
        adj[d].add(s)
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == v


def gen_raw_quivers(v: int) -> list[tuple[tuple[int, int], ...]]:
    """All connected arrow multisets: v-1 <= a <= v+2, <=2 parallel per ordered
    pair, <=1 loop per vertex, in/out degree <= 2 (special biserial caps)."""
    amin, amax = v - 1, v + 2
    # per-source rows: multiset of targets, size <= 2, loop multiplicity <= 1
    rows: list[list[tuple[int, ...]]] = []
    targets = list(range(v))
    out: list[tuple[tuple[int, int], ...]] = []

    def row_options(i: int) -> list[tuple[int, ...]]:
        opts: list[tuple[int, ...]] = [()]
        for j in targets:
            opts.append((j,))
        for j1 in targets:
            for j2 in targets:
                if j1 > j2:
                    continue
                if j1 == j2 == i:
                    continue  # loop cap 1
                if j1 == j2:
                    opts.append((j1, j2))  # parallel pair, cap 2
                else:
                    opts.append((j1, j2))
        return opts

    all_rows = [row_options(i) for i in range(v)]

    def rec(i: int, total: int, indeg: list[int], acc: list[tuple[int, int]]):
        if total > amax:
            return
        remaining_capacity = 2 * (v - i)
        if total + remaining_capacity < amin:
            return
        if i == v:
            if amin <= total <= amax:
                arrows = tuple(sorted(acc))
                if _connected(v, arrows):
                    out.append(arrows)
            return
        for row in all_rows[i]:
            if total + len(row) > amax:
                continue
            ok = True
            for j in row:
                indeg[j] += 1
                if indeg[j] > 2:
                    ok = False
            if ok:
                for j in row:
                    acc.append((i, j))
                rec(i + 1, total + len(row), indeg, acc)
                for _ in row:
                    acc.pop()
            for j in row:
                indeg[j] -= 1

    rec(0, 0, [0] * v, [])
    return out


def canon_quiver(v: int, arrows: tuple[tuple[int, int], ...]) -> tuple[tuple[int, int], ...]:
    best = None
    for perm in itertools.permutations(range(v)):
        rel = tuple(sorted((perm[s], perm[d]) for s, d in arrows))
        if best is None or rel < best:
            best = rel
    return best


def quiver_arrow_auts(v: int, arrows: tuple[tuple[int, int], ...]) -> list[tuple[int, ...]]:
    """All arrow-index permutations induced by vertex permutations fixing the
    arrow multiset, times all orderings within parallel-arrow groups."""
    n = len(arrows)
    groups: dict[tuple[int, int], list[int]] = {}
    for idx, sd in enumerate(arrows):
        groups.setdefault(sd, []).append(idx)
    gitems = sorted(groups.items())
    sigmas: set[tuple[int, ...]] = set()
    for perm in itertools.permutations(range(v)):
        mapped_ok = True
        per_group: list[tuple[list[int], list[tuple[int, ...]]]] = []
        for sd, idxs in gitems:
            sd2 = (perm[sd[0]], perm[sd[1]])
            tgt = groups.get(sd2)
            if tgt is None or len(tgt) != len(idxs):
                mapped_ok = False
                break
            per_group.append((idxs, list(itertools.permutations(tgt))))
        if not mapped_ok:
            continue
        for combo in itertools.product(*[pw for _, pw in per_group]):
            sigma = [0] * n
            for (idxs, _), assignment in zip(per_group, combo):
                for src_i, tgt_i in zip(idxs, assignment):
                    sigma[src_i] = tgt_i
            sigmas.add(tuple(sigma))
    return sorted(sigmas)


def gen_matchings(v: int, arrows: tuple[tuple[int, int], ...]):
    """All choices of a partial matching (incoming x outgoing) at each vertex.
    Yields frozensets of allowed composition pairs (i, k): arrow i then arrow k."""
    ins: list[list[int]] = [[] for _ in range(v)]
    outs: list[list[int]] = [[] for _ in range(v)]
    for idx, (s, d) in enumerate(arrows):
        outs[s].append(idx)
        ins[d].append(idx)
    per_vertex: list[list[tuple[tuple[int, int], ...]]] = []
    for j in range(v):
        I, O = ins[j], outs[j]
        opts: list[tuple[tuple[int, int], ...]] = []

        def rec(pos: int, used: set[int], cur: list[tuple[int, int]]):
            if pos == len(I):
                opts.append(tuple(cur))
                return
            rec(pos + 1, used, cur)  # leave I[pos] unmatched
            for o in O:
                if o not in used:
                    used.add(o)
                    cur.append((I[pos], o))
                    rec(pos + 1, used, cur)
                    cur.pop()
                    used.remove(o)

        rec(0, set(), [])
        per_vertex.append(opts)
    for combo in itertools.product(*per_vertex):
        yield frozenset(p for part in combo for p in part)


def canon_matching(auts: list[tuple[int, ...]], allowed: frozenset) -> tuple:
    return min(tuple(sorted((s[i], s[k]) for i, k in allowed)) for s in auts)


def is_finite_dimensional(n_arrows: int, allowed) -> bool:
    """Monomial length-2 relations: fd iff allowed-composition digraph (a
    partial function by the matching property) has no directed cycle."""
    succ = [-1] * n_arrows
    for i, k in allowed:
        succ[i] = k
    color = [0] * n_arrows  # 0 unseen, 1 on stack, 2 done
    for s0 in range(n_arrows):
        if color[s0]:
            continue
        path = []
        x = s0
        while x != -1 and color[x] == 0:
            color[x] = 1
            path.append(x)
            x = succ[x]
        if x != -1 and color[x] == 1:
            return False
        for y in path:
            color[y] = 2
    return True


def build_cases() -> tuple[list[dict], dict]:
    """Enumerate, dedup, FD-flag all cases; deterministic order and idx."""
    cases: list[dict] = []
    stats: dict[str, dict] = {}
    for v in (3, 4, 5):
        raw = gen_raw_quivers(v)
        canon_set: dict[tuple, None] = {}
        for q in raw:
            canon_set.setdefault(canon_quiver(v, q))
        quivers = sorted(canon_set.keys(), key=lambda q: (len(q), q))
        for arrows in quivers:
            a = len(arrows)
            key_va = f"v{v}a{a}"
            st = stats.setdefault(key_va, {
                "v": v, "a": a, "quivers": 0, "generated": 0, "infdim_local": 0,
                "fd_pool": 0})
            st["quivers"] += 1
            auts = quiver_arrow_auts(v, arrows)
            seen: set[tuple] = set()
            local: list[tuple] = []
            for allowed in gen_matchings(v, arrows):
                cm = canon_matching(auts, allowed)
                if cm in seen:
                    continue
                seen.add(cm)
                local.append(cm)
            for cm in sorted(local):
                fd = is_finite_dimensional(len(arrows), cm)
                st["generated"] += 1
                if fd:
                    st["fd_pool"] += 1
                else:
                    st["infdim_local"] += 1
                cases.append({
                    "v": v, "a": a, "arrows": arrows, "allowed": cm, "fd": fd,
                })
    for idx, c in enumerate(cases):
        c["idx"] = idx
        c["key"] = case_key(c)
    return cases, stats


def case_key(c: dict) -> str:
    arr = ",".join(f"{s}>{d}" for s, d in c["arrows"])
    alw = ",".join(f"{i}.{k}" for i, k in c["allowed"])
    return f"v{c['v']}|{arr}|allow={alw}"


def case_relations(c: dict) -> list[tuple[int, int]]:
    arrows = c["arrows"]
    allowed = set(c["allowed"])
    rels = []
    for i, (_, d1) in enumerate(arrows):
        for k, (s2, _) in enumerate(arrows):
            if d1 == s2 and (i, k) not in allowed:
                rels.append((i, k))
    return sorted(rels)


def case_body(c: dict) -> dict:
    v, arrows = c["v"], c["arrows"]
    return {
        "quiver": {
            "vertices": [str(i + 1) for i in range(v)],
            "arrows": [
                {"label": LABELS[t], "from": str(s + 1), "to": str(d + 1)}
                for t, (s, d) in enumerate(arrows)
            ],
        },
        "monoRelations": [[LABELS[i], LABELS[k]] for i, k in case_relations(c)],
        "biRelations": [],
    }


# ---------------------------------------------------------------------------
# applet protocol per algebra
# ---------------------------------------------------------------------------

def applet_run(body: dict) -> tuple[str, str | None, list | None, str | None]:
    """One attempt. Returns (status, className, wides, message).
    status in {ok, applet-rejected, not-rep-finite}; raises CaseError/ServerDead."""
    st, tx = http_post("/algebra", body)
    if st // 100 != 2:
        return "applet-rejected", None, None, f"POST /algebra -> {st}: {tx[:200]}"
    st, tx = http_get("/rf-algebra")
    if st // 100 != 2:
        # the applet rejects rep-infinite algebras here with a explicit message;
        # classify them as rep-infinite skips, everything else as rejected
        if "Not representation-finite" in tx:
            return "not-rep-finite", None, None, f"GET /rf-algebra -> {st}: {tx[:200]}"
        return "applet-rejected", None, None, f"GET /rf-algebra -> {st}: {tx[:200]}"
    st, tx = http_get("/algebra-info")
    if st // 100 != 2:
        raise CaseError(f"GET /algebra-info -> {st}: {tx[:200]}")
    info = json.loads(tx)
    cname = str(info.get("className", ""))
    if "Representation-finite" not in cname:
        return "not-rep-finite", cname, None, None
    st, tx = http_get("/subcat/wide")
    if st // 100 != 2:
        raise CaseError(f"GET /subcat/wide -> {st}: {tx[:200]}")
    wides_json = json.loads(tx)
    wides = [sorted(map(str, w)) for w in wides_json]
    return "ok", cname, wides, None


def applet_run_with_retry(body: dict):
    last = None
    for attempt in (1, 2):
        try:
            return applet_run(body)
        except ServerDead:
            raise
        except (CaseError, json.JSONDecodeError, ValueError) as e:
            last = f"attempt {attempt}: {e}"
            time.sleep(2.0)
    return "error", None, None, last


# ---------------------------------------------------------------------------
# checker
# ---------------------------------------------------------------------------

def check_wides(wides: list[list[str]]) -> tuple[dict, bool]:
    sets = [frozenset(w) for w in wides]
    dup = len(set(sets)) != len(sets)
    if dup:
        sets = sorted(set(sets), key=lambda s: (len(s), sorted(s)))
    n = len(sets)
    rels = [(i, j) for i in range(n) for j in range(n)
            if i != j and sets[i] < sets[j]]
    rep = strongly_sperner_report(n, rels)
    return rep, dup


# ---------------------------------------------------------------------------
# validation gate
# ---------------------------------------------------------------------------

GATE_CASES = [
    {
        "name": "out-fork witness k(1->2->{3,4})/rad^2 minus nothing (mono ab, ac)",
        "body": {
            "quiver": {
                "vertices": ["1", "2", "3", "4"],
                "arrows": [
                    {"label": "a", "from": "1", "to": "2"},
                    {"label": "b", "from": "2", "to": "3"},
                    {"label": "c", "from": "2", "to": "4"},
                ],
            },
            "monoRelations": [["a", "b"], ["a", "c"]],
            "biRelations": [],
        },
        "expect": {"n": 32, "whitney": [1, 8, 14, 8, 1],
                   "strongly_sperner": True, "dk": [14, 22, 30, 31, 32]},
    },
    {
        "name": "linear A4 hereditary 1->2->3->4 (no relations)",
        "body": {
            "quiver": {
                "vertices": ["1", "2", "3", "4"],
                "arrows": [
                    {"label": "a", "from": "1", "to": "2"},
                    {"label": "b", "from": "2", "to": "3"},
                    {"label": "c", "from": "3", "to": "4"},
                ],
            },
            "monoRelations": [],
            "biRelations": [],
        },
        "expect": {"n": 42, "whitney": [1, 10, 20, 10, 1],
                   "strongly_sperner": True, "dk": None},
    },
]


def run_validation_gate() -> tuple[bool, list[dict]]:
    results = []
    all_ok = True
    for gc in GATE_CASES:
        status, cname, wides, msg = applet_run_with_retry(gc["body"])
        entry = {"name": gc["name"], "applet_status": status, "className": cname,
                 "message": msg}
        if status != "ok":
            entry["pass"] = False
            all_ok = False
            results.append(entry)
            continue
        rep, dup = check_wides(wides)
        dks = [row["d_k"] for row in rep["rows"]]
        entry.update({
            "n_wides": rep["n"], "whitney": rep["whitney"], "graded": rep["graded"],
            "strongly_sperner": rep["strongly_sperner"], "d_k": dks,
            "duplicate_wides": dup,
        })
        exp = gc["expect"]
        ok = (rep["n"] == exp["n"] and rep["whitney"] == exp["whitney"]
              and rep["strongly_sperner"] == exp["strongly_sperner"]
              and rep["graded"] and not dup)
        if exp["dk"] is not None:
            ok = ok and dks == exp["dk"]
        entry["pass"] = ok
        all_ok = all_ok and ok
        results.append(entry)
    return all_ok, results


# ---------------------------------------------------------------------------
# selection policy
# ---------------------------------------------------------------------------

def select_cases(cases: list[dict]) -> tuple[list[dict], dict]:
    notes = {}
    selected: list[dict] = []
    for v in (3, 4, 5):
        pool = [c for c in cases if c["v"] == v and c["fd"]]
        if v == 3:
            sel = pool
            notes["v3"] = f"all {len(pool)} finite-dimensional cases"
        elif v == 4:
            if len(pool) > 3000:
                rng = random.Random(SEED)
                sel = sorted(rng.sample(pool, 1500), key=lambda c: c["idx"])
                notes["v4"] = (f"fd pool {len(pool)} > 3000 -> deterministic "
                               f"subsample to 1500 (seed {SEED})")
            else:
                sel = pool
                notes["v4"] = f"all {len(pool)} finite-dimensional cases (pool <= 3000)"
        else:
            rng = random.Random(SEED)
            k = min(400, len(pool))
            sel = sorted(rng.sample(pool, k), key=lambda c: c["idx"])
            notes["v5"] = (f"random sample of {k} from fd pool {len(pool)} "
                           f"(seed {SEED})")
        selected.extend(sel)
    return selected, notes


# ---------------------------------------------------------------------------
# outputs
# ---------------------------------------------------------------------------

def atomic_write(path: Path, text: str):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text)
    os.replace(tmp, path)


def render_md(state: dict) -> str:
    L = []
    L.append("# sb_zoo_sweep_v1 — strong-Sperner counterexample hunt over "
             "monomial special biserial (string) algebras")
    L.append("")
    L.append(f"Date: {state['date']}  ")
    L.append(f"Agent: {state['agent']}  ")
    L.append(f"Script: `{state['script']}`  ")
    L.append(f"Status: {'PARTIAL (checkpoint)' if state.get('partial') else 'complete'}")
    L.append("")
    L.append("Commands:")
    L.append("```")
    L.append("uv run python experiments/wide-sperner/sb_zoo_sweep.py --validate")
    L.append("uv run python experiments/wide-sperner/sb_zoo_sweep.py --run")
    L.append("```")
    L.append("")
    L.append("## Conventions")
    L.append("")
    L.append("```")
    L.append(state["conventions"])
    L.append("```")
    L.append("")
    L.append("## Validation gate (required before the sweep)")
    L.append("")
    for g in state.get("validation_gate", []):
        L.append(f"- **{g['name']}** -> pass={g.get('pass')}")
        if "n_wides" in g:
            L.append(f"  - #wides = {g['n_wides']}, whitney = {g['whitney']}, "
                     f"graded = {g['graded']}, strongly Sperner = {g['strongly_sperner']}")
            L.append(f"  - d_k = {g['d_k']}")
            L.append(f"  - className = {g.get('className')}")
        elif g.get("message"):
            L.append(f"  - {g['message']}")
    L.append("")
    L.append("## Generator")
    L.append("")
    gp = state["generator"]
    for k in sorted(gp):
        L.append(f"- {k}: {gp[k]}")
    L.append("")
    L.append("## Summary per (v, a)")
    L.append("")
    L.append("| v | a | quivers | generated | local-infdim | selected | "
             "applet-rejected | rep-infinite-skipped | errors | checked | "
             "strongly-Sperner | FAILURES | anomalies |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    tot = {k: 0 for k in ("quivers", "generated", "infdim_local", "selected",
                          "applet_rejected", "not_rep_finite", "errors",
                          "checked", "sperner_true", "failures", "anomalies")}
    for key in sorted(state["counts"], key=lambda s: (int(s[1]), int(s.split("a")[1]))):
        st = state["counts"][key]
        for k in tot:
            tot[k] += st.get(k, 0)
        L.append(
            f"| {st['v']} | {st['a']} | {st['quivers']} | {st['generated']} | "
            f"{st['infdim_local']} | {st.get('selected', 0)} | "
            f"{st.get('applet_rejected', 0)} | {st.get('not_rep_finite', 0)} | "
            f"{st.get('errors', 0)} | {st.get('checked', 0)} | "
            f"{st.get('sperner_true', 0)} | {st.get('failures', 0)} | "
            f"{st.get('anomalies', 0)} |")
    L.append(
        f"| **all** | | {tot['quivers']} | {tot['generated']} | "
        f"{tot['infdim_local']} | {tot['selected']} | {tot['applet_rejected']} | "
        f"{tot['not_rep_finite']} | {tot['errors']} | {tot['checked']} | "
        f"{tot['sperner_true']} | {tot['failures']} | {tot['anomalies']} |")
    L.append("")
    L.append("`generated` = deduped (canonical-form) cases; `local-infdim` = "
             "provably infinite-dimensional by the exact acyclicity pre-filter "
             "(never sent to the applet); `selected` = cases sent to the applet "
             "after the sampling policy; `rep-infinite-skipped` = applet says "
             "\"Not representation-finite\" at /rf-algebra, or className "
             "without \"Representation-finite\"; `applet-rejected` = any other "
             "4xx/5xx at POST /algebra or GET /rf-algebra.")
    L.append("")
    L.append("## Failures (counterexample candidates)")
    L.append("")
    if state["failures"]:
        for f in state["failures"]:
            L.append(f"- idx {f['idx']} (v={f['v']}, a={f['a']}): "
                     f"`data/wide-sperner/COUNTEREXAMPLE_CANDIDATE_{f['idx']}.json` "
                     f"— key `{f['key']}`")
    else:
        L.append("None. Every checked case is strongly Sperner.")
    L.append("")
    L.append("## Anomalies")
    L.append("")
    if state["anomalies"]:
        for f in state["anomalies"]:
            L.append(f"- idx {f['idx']} (v={f['v']}, a={f['a']}, type {f['type']}): "
                     f"{f.get('note','')} — key `{f['key']}`")
    else:
        L.append("None (every checked poset graded; no duplicate wides).")
    L.append("")
    L.append("## Errors")
    L.append("")
    if state["errors"]:
        for f in state["errors"]:
            L.append(f"- idx {f['idx']} (v={f['v']}, a={f['a']}): {f.get('message','')}")
    else:
        L.append("None.")
    L.append("")
    L.append("## Timing")
    L.append("")
    t = state.get("timing", {})
    for k in sorted(t):
        L.append(f"- {k}: {t[k]}")
    L.append("")
    return "\n".join(L)


# ---------------------------------------------------------------------------
# main sweep
# ---------------------------------------------------------------------------

def cmd_dry_run() -> int:
    t0 = time.monotonic()
    cases, stats = build_cases()
    selected, notes = select_cases(cases)
    dt = time.monotonic() - t0
    print(f"enumeration+dedup: {dt:.1f}s, total deduped cases {len(cases)}")
    print(f"{'v':>2} {'a':>2} {'quivers':>8} {'generated':>10} "
          f"{'local-infdim':>13} {'fd-pool':>8}")
    for key in sorted(stats, key=lambda s: (int(s[1]), int(s.split('a')[1]))):
        st = stats[key]
        print(f"{st['v']:>2} {st['a']:>2} {st['quivers']:>8} {st['generated']:>10} "
              f"{st['infdim_local']:>13} {st['fd_pool']:>8}")
    for v in (3, 4, 5):
        gen = sum(st["generated"] for st in stats.values() if st["v"] == v)
        fd = sum(st["fd_pool"] for st in stats.values() if st["v"] == v)
        print(f"v={v}: generated {gen}, fd pool {fd}")
    print("selection policy:")
    for k in sorted(notes):
        print(f"  {k}: {notes[k]}")
    print(f"selected total: {len(selected)}")
    return 0


def cmd_validate() -> int:
    ok, results = run_validation_gate()
    for g in results:
        print(json.dumps(g, indent=2))
    print(f"VALIDATION GATE: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


def cmd_run(args) -> int:
    out_path = REPO_ROOT / args.out
    result_path = REPO_ROOT / args.result_out
    out_path.parent.mkdir(parents=True, exist_ok=True)
    result_path.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.monotonic()

    print("== validation gate ==", flush=True)
    gate_ok, gate_results = run_validation_gate()
    for g in gate_results:
        print(f"  {g['name']}: pass={g.get('pass')} "
              f"n={g.get('n_wides')} whitney={g.get('whitney')} d_k={g.get('d_k')}",
              flush=True)
    if not gate_ok:
        print("VALIDATION GATE FAILED — aborting before the sweep.", flush=True)
        return 2

    print("== enumeration ==", flush=True)
    cases, stats = build_cases()
    selected, sel_notes = select_cases(cases)
    if args.limit is not None:
        selected = selected[: args.limit]
        sel_notes["limit"] = f"--limit {args.limit} (smoke run, not the recorded sweep)"
    print(f"deduped cases {len(cases)}; selected {len(selected)}", flush=True)
    for k in sorted(sel_notes):
        print(f"  {k}: {sel_notes[k]}", flush=True)

    counts = {k: dict(v) for k, v in stats.items()}
    for st in counts.values():
        st.update(selected=0, applet_rejected=0, not_rep_finite=0, errors=0,
                  checked=0, sperner_true=0, failures=0, anomalies=0)

    state = {
        "date": DATE,
        "agent": AGENT,
        "script": SCRIPT,
        "command": "uv run python " + " ".join([SCRIPT] + sys.argv[1:]),
        "conventions": CONVENTIONS,
        "generator": {
            "vertices": [3, 4, 5],
            "arrow_range": "v-1 <= a <= v+2",
            "parallel_cap": 2, "loop_cap": 1, "in_out_degree_cap": 2,
            "connectivity": "underlying undirected graph connected",
            "relations": ("monomial length-2 only; per-vertex partial matching "
                          "incoming x outgoing = allowed compositions; every "
                          "unmatched composable pair (x: i->j, y: j->k) becomes "
                          "the relation [x, y]"),
            "dedup": ("canonical form = lexicographic min over vertex "
                      "permutations x parallel-arrow swaps of (sorted arrows, "
                      "sorted allowed pairs)"),
            "local_infdim_prefilter": (
                "exact: with only length-2 monomial relations, fd iff the "
                "allowed-composition digraph on arrows is acyclic; cyclic "
                "cases counted as local-infdim and never sent to the applet"),
            "selection": sel_notes,
            "seed": SEED,
        },
        "validation_gate": gate_results,
        "counts": counts,
        "cases": [],
        "failures": [],
        "anomalies": [],
        "errors": [],
        "timing": {},
        "partial": True,
    }

    def flush_outputs():
        state["timing"]["elapsed_s"] = round(time.monotonic() - t0, 1)
        done = len(state["cases"])
        if done:
            state["timing"]["avg_s_per_selected_case"] = round(
                (time.monotonic() - t_sweep0) / done, 3)
        atomic_write(out_path, json.dumps(state, indent=1))
        atomic_write(result_path, render_md(state))

    resume_keys: dict[str, dict] = {}
    if args.resume and out_path.exists():
        try:
            old = json.loads(out_path.read_text())
            for rec in old.get("cases", []):
                resume_keys[rec["key"]] = rec
            print(f"resume: {len(resume_keys)} completed cases loaded", flush=True)
        except Exception as e:
            print(f"resume failed ({e}); starting fresh", flush=True)

    t_sweep0 = time.monotonic()
    budget_s = args.time_budget_min * 60.0
    # apply the time budget to the v=5 sample before starting it
    v5_cut_done = False
    processed = 0
    i = 0
    work = list(selected)
    try:
        while i < len(work):
            c = work[i]
            i += 1
            if c["v"] == 5 and not v5_cut_done:
                v5_cut_done = True
                elapsed = time.monotonic() - t0
                done = max(1, processed)
                avg = (time.monotonic() - t_sweep0) / done
                v5_all = [x for x in work if x["v"] == 5]
                fit = int(max(0.0, budget_s - elapsed) / max(avg, 1e-9))
                if fit < len(v5_all):
                    keep = set(x["idx"] for x in v5_all[:fit])
                    note = (f"time budget {args.time_budget_min} min: observed "
                            f"{avg:.2f}s/case after {done} cases -> v=5 sample cut "
                            f"from {len(v5_all)} to {fit}")
                    print(note, flush=True)
                    state["generator"]["selection"]["v5_budget_cut"] = note
                    work = [x for x in work if x["v"] != 5 or x["idx"] in keep]
                    if c["idx"] not in keep and c["v"] == 5:
                        continue
            key_va = f"v{c['v']}a{c['a']}"
            st = counts[key_va]
            st["selected"] += 1
            rec = resume_keys.get(c["key"])
            if rec is None:
                t_case = time.monotonic()
                status, cname, wides, msg = applet_run_with_retry(case_body(c))
                rec = {
                    "idx": c["idx"], "v": c["v"], "a": c["a"], "key": c["key"],
                    "arrows": [list(x) for x in c["arrows"]],
                    "mono_relations": case_body(c)["monoRelations"],
                    "status": status, "className": cname, "message": msg,
                }
                if status == "ok":
                    try:
                        rep, dup = check_wides(wides)
                        rec.update({
                            "status": "checked",
                            "n_wides": rep["n"],
                            "whitney": rep["whitney"],
                            "graded": rep["graded"],
                            "strongly_sperner": rep["strongly_sperner"],
                            "dk": [[r["k"], r["d_k"], r["bound"]] for r in rep["rows"]],
                        })
                        if dup:
                            rec["anomaly"] = "duplicate-wides"
                        if not rep["graded"]:
                            rec["anomaly"] = (rec.get("anomaly", "") +
                                              "+ungraded").lstrip("+")
                        if not rep["strongly_sperner"]:
                            rec["failure_report"] = rep["failures"]
                            dump = {
                                "date": DATE, "agent": AGENT, "script": SCRIPT,
                                "conventions": CONVENTIONS,
                                "idx": c["idx"], "v": c["v"], "a": c["a"],
                                "key": c["key"],
                                "algebra_body": case_body(c),
                                "className": cname,
                                "wides": wides,
                                "report": rep,
                            }
                            p = out_path.parent / f"COUNTEREXAMPLE_CANDIDATE_{c['idx']}.json"
                            atomic_write(p, json.dumps(dump, indent=1))
                            print(f"*** FAILURE at idx {c['idx']} -> {p}", flush=True)
                        if rec.get("anomaly"):
                            dump = {
                                "date": DATE, "agent": AGENT, "script": SCRIPT,
                                "conventions": CONVENTIONS,
                                "idx": c["idx"], "v": c["v"], "a": c["a"],
                                "key": c["key"],
                                "anomaly": rec["anomaly"],
                                "algebra_body": case_body(c),
                                "className": cname,
                                "wides": wides,
                                "report": rep,
                            }
                            p = out_path.parent / f"ANOMALY_{c['idx']}.json"
                            atomic_write(p, json.dumps(dump, indent=1))
                            print(f"*** ANOMALY ({rec['anomaly']}) at idx {c['idx']} -> {p}",
                                  flush=True)
                    except Exception as e:
                        rec["status"] = "error"
                        rec["message"] = f"checker: {type(e).__name__}: {e}"
                rec["ms"] = int(1000 * (time.monotonic() - t_case))
            # account
            state["cases"].append(rec)
            processed += 1
            s = rec["status"]
            if s == "checked":
                st["checked"] += 1
                if rec.get("strongly_sperner"):
                    st["sperner_true"] += 1
                else:
                    st["failures"] += 1
                    state["failures"].append({"idx": rec["idx"], "v": rec["v"],
                                              "a": rec["a"], "key": rec["key"]})
                if rec.get("anomaly"):
                    st["anomalies"] += 1
                    state["anomalies"].append({
                        "idx": rec["idx"], "v": rec["v"], "a": rec["a"],
                        "type": rec["anomaly"], "key": rec["key"],
                        "note": f"see data/wide-sperner/ANOMALY_{rec['idx']}.json"})
            elif s == "applet-rejected":
                st["applet_rejected"] += 1
            elif s == "not-rep-finite":
                st["not_rep_finite"] += 1
            else:
                st["errors"] += 1
                state["errors"].append({"idx": rec["idx"], "v": rec["v"],
                                        "a": rec["a"], "key": rec["key"],
                                        "message": rec.get("message")})
            if processed % 25 == 0:
                flush_outputs()
                el = time.monotonic() - t0
                print(f"[{processed}/{len(work)}] elapsed {el:.0f}s "
                      f"checked={sum(x['checked'] for x in counts.values())} "
                      f"failures={len(state['failures'])}", flush=True)
    except ServerDead as e:
        state["server_dead"] = str(e)
        flush_outputs()
        print(f"SERVER DEAD: {e} — stopping (do not restart it here). "
              f"Partial outputs written to {out_path}", flush=True)
        return 3

    state["partial"] = False
    state["timing"]["total_wall_s"] = round(time.monotonic() - t0, 1)
    state["timing"]["sweep_wall_s"] = round(time.monotonic() - t_sweep0, 1)
    state["timing"]["selected_processed"] = processed
    flush_outputs()
    n_fail = len(state["failures"])
    n_anom = len(state["anomalies"])
    print(f"DONE: {processed} selected cases; failures={n_fail}, "
          f"anomalies={n_anom}, errors={len(state['errors'])}", flush=True)
    print(f"data: {out_path}\nresults: {result_path}", flush=True)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--validate", action="store_true")
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--run", action="store_true")
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--time-budget-min", type=float, default=90.0)
    ap.add_argument("--out", default=DEFAULT_OUT)
    ap.add_argument("--result-out", default=DEFAULT_RESULT)
    args = ap.parse_args()
    if args.validate:
        return cmd_validate()
    if args.dry_run:
        return cmd_dry_run()
    return cmd_run(args)


if __name__ == "__main__":
    sys.exit(main())
