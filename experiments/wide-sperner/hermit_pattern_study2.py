"""Study v2 (n=3, corrected definitions): mu-uniqueness, full/deep counts,
and displacement depth of the canonical matching.

Corrected definitions (n=3): a non-simple brick B is FULL iff it has NO
simple partner (no simple S with {B,S} a semibrick); non-full non-simple
bricks have mu(B) = Filt(B, S_partner) (uniqueness tested here, not
assumed); HERMIT = brick with no partner at all (subset of fulls).

Metrics per case:
 - #simple-partners histogram over non-simple bricks (0/1/2+);
 - #deep coatoms vs #full bricks (Theorem-1 count check);
 - canonical partial matching: simples -> Serre (fixed SDR),
   non-full B -> mu(B); then Hopcroft-Karp augmentation for fulls over the
   FULL membership graph; record augmenting-path edge-lengths needed
   (displacement depth), and whether each hermit has a direct deep home.
"""

from __future__ import annotations

import json
import urllib.request
from collections import Counter
from pathlib import Path

from subcat.paths import REPO_ROOT

BASE = "http://127.0.0.1:8080/api"
CID = "wsp-pattern-study2"


def post(path, body):
    req = urllib.request.Request(f"{BASE}{path}?client_id={CID}",
                                 data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.status, r.read().decode()


def get(path):
    with urllib.request.urlopen(f"{BASE}{path}?client_id={CID}", timeout=120) as r:
        return json.loads(r.read().decode())


def get_status(path):
    with urllib.request.urlopen(f"{BASE}{path}?client_id={CID}", timeout=120) as r:
        return r.status


def augment_bfs(start, adjL, matchL, matchR):
    """BFS augmenting path from an unmatched left vertex.

    parentL[v] = (previous left vertex, right vertex between them); on
    success flips the path and returns its length in edges, else None.
    """
    from collections import deque
    parentL = {start: (None, None)}
    seenR = set()
    q = deque([start])
    while q:
        u = q.popleft()
        for w in adjL[u]:
            if w in seenR:
                continue
            seenR.add(w)
            v = matchR.get(w)
            if v is None:
                length = 1
                cu, cw = u, w
                while cu is not None:
                    matchL[cu] = cw
                    matchR[cw] = cu
                    pl, pw = parentL[cu]
                    cu, cw = pl, pw
                    if cu is not None:
                        length += 2
                return length
            if v not in parentL:
                parentL[v] = (u, w)
                q.append(v)
    return None


def analyze(body):
    post("/algebra", body)
    if get_status("/rf-algebra") != 201:
        return None
    bricks = get("/indec/brick")
    sbricks = [frozenset(s) for s in get("/module/sbrick")]
    simples = frozenset(get("/indec/simple"))
    wides = [frozenset(w) for w in get("/subcat/wide")]
    n = len(wides)
    sb_of_wide = {}
    for s in sbricks:
        cands = [i for i in range(n) if s <= wides[i]]
        best = min(cands, key=lambda i: len(wides[i]))
        sb_of_wide.setdefault(best, s)
    coatoms = [i for i in range(n) if len(sb_of_wide[i]) == 2]
    kind = {}
    for c in coatoms:
        s = sb_of_wide[c]
        ns = len(s & simples)
        kind[c] = "Serre" if ns == 2 else ("mixed" if ns == 1 else "deep")
    nonsimple = [b for b in bricks if b not in simples]
    # simple partners per non-simple brick
    partner_count = Counter()
    mu_home = {}
    pair_of = {tuple(sorted(sb_of_wide[c])): c for c in coatoms}
    for b in nonsimple:
        cnt = 0
        for c in coatoms:
            if kind[c] == "mixed" and b in sb_of_wide[c]:
                cnt += 1
                mu_home[b] = c
        partner_count[b] = cnt
    fulls = [b for b in nonsimple if partner_count[b] == 0]
    multi_mu = [b for b in nonsimple if partner_count[b] >= 2]
    deg_pairs = Counter()
    for c in coatoms:
        for x in sb_of_wide[c]:
            deg_pairs[x] += 1
    hermits = [b for b in bricks if deg_pairs[b] == 0]
    n_deep = sum(1 for c in coatoms if kind[c] == "deep")
    # canonical partial matching
    matchL, matchR = {}, {}
    serres = sorted([c for c in coatoms if kind[c] == "Serre"],
                    key=lambda c: tuple(sorted(sb_of_wide[c])))
    ss = sorted(simples)
    # SDR simples -> Serre: assign each simple a distinct Serre coatom
    # containing it (greedy works: 3 simples, 3 Serre, 2-regular incidence)
    used = set()
    for s in ss:
        for c in serres:
            if c not in used and s in sb_of_wide[c]:
                matchL[s] = c
                matchR[c] = s
                used.add(c)
                break
    for b in nonsimple:
        if partner_count[b] >= 1:
            c = mu_home[b]
            if matchR.get(c, -1) == -1 or c not in matchR:
                matchL[b] = c
                matchR[c] = b
    # membership adjacency for ALL bricks
    adjL = {b: [c for c in coatoms if b in wides[c]] for b in bricks}
    depth_hist = Counter()
    unmatched = [b for b in bricks if b not in matchL]
    for b in unmatched:
        ln = augment_bfs(b, adjL, matchL, matchR)
        depth_hist[ln if ln is not None else "FAIL"] += 1
    pm = len(matchL) == len(bricks) and "FAIL" not in depth_hist
    hermit_direct_deep = sum(
        1 for h in hermits
        if any(kind[c] == "deep" for c in adjL[h]))
    return {
        "n_bricks": len(bricks), "n_fulls": len(fulls),
        "n_hermits": len(hermits), "n_deep": n_deep,
        "deep_eq_full": n_deep == len(fulls),
        "multi_mu": len(multi_mu),
        "depth_hist": dict(depth_hist), "perfect": pm,
        "hermits_with_direct_deep": hermit_direct_deep,
    }


def main():
    src = Path(REPO_ROOT) / "data/wide-sperner/sb_zoo_sweep_v1.json"
    data = json.loads(src.read_text())
    LABELS = "abcdefghij"
    agg = Counter()
    depth_total = Counter()
    bad = []
    v3 = [c for c in data["cases"] if c["status"] == "checked" and c["v"] == 3]
    for i, c in enumerate(v3):
        body = {
            "quiver": {
                "vertices": [str(k + 1) for k in range(3)],
                "arrows": [
                    {"label": LABELS[t], "from": str(s + 1), "to": str(d + 1)}
                    for t, (s, d) in enumerate(c["arrows"])
                ],
            },
            "monoRelations": c["mono_relations"], "biRelations": [],
        }
        r = analyze(body)
        if r is None:
            continue
        agg["cases"] += 1
        agg["fulls"] += r["n_fulls"]
        agg["hermits"] += r["n_hermits"]
        agg["deep_eq_full"] += r["deep_eq_full"]
        agg["multi_mu_cases"] += (r["multi_mu"] > 0)
        agg["perfect"] += r["perfect"]
        agg["hermits_with_direct_deep"] += r["hermits_with_direct_deep"]
        for k, v in r["depth_hist"].items():
            depth_total[k] += v
        if not r["perfect"] or not r["deep_eq_full"] or r["multi_mu"]:
            bad.append((i, r))
        if (i + 1) % 50 == 0:
            print(f"...{i+1}/{len(v3)}", dict(agg), flush=True)
    print("\n=== SUMMARY (v=3, corrected definitions) ===")
    print(dict(agg))
    print("augmenting-path length histogram (edges):", dict(depth_total))
    print("anomalies:", len(bad))
    for b in bad[:20]:
        print("  ", b)
    out = Path(REPO_ROOT) / "data/wide-sperner/hermit_pattern_study_v2.json"
    out.write_text(json.dumps({
        "date": "2026-07-11", "agent": "claude",
        "script": "experiments/wide-sperner/hermit_pattern_study2.py",
        "aggregate": dict(agg), "depth_hist": dict(depth_total),
        "anomalies": [(i, r) for i, r in bad],
    }, indent=1))
    print("written:", out)


if __name__ == "__main__":
    main()
