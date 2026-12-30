"""Scale test of the n=3 escape-pattern conjecture ladder (C1-C3) and the
tree-component census of the semibrick graph, over the sb_zoo_sweep corpus.

Thread: wide-sperner campaign. Reads the algebra bodies recorded in
data/wide-sperner/sb_zoo_sweep_v1.json, re-runs each through the applet,
and analyzes:
  - semibrick graph Gamma (V = bricks, E = 2-element semibricks):
    components, tree components (deficient), hermits (isolated vertices);
  - v=3 cases: hermit homes (coatoms containing the hermit), their type
    (Serre/mixed/deep), 2-step peel test via exact dimension vectors
    (walk-word parsing), peel-pair orthogonality (deep-pair test),
    hermit -> deep-pair injectivity/bijectivity, deep-pair-graph
    (Delta) component excess;
  - v>=4 cases: hermit counts, udeg distribution, home-type distribution
    (exploratory data for the general-n merge theorem).

Conventions: wide(Λ) by inclusion; hermit = brick in no 2-element
semibrick; peel of M = SES with factors {brick B, simple S}, detected as
(M in Filt(B,S) and dim M = dim B + e_S); deep coatom (n=3) = rank-2 wide
whose semibrick has no simple member.
"""

from __future__ import annotations

import json
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

from subcat.paths import REPO_ROOT

BASE = "http://127.0.0.1:8080/api"
CID = "wsp-pattern-study"


def post(path, body):
    req = urllib.request.Request(f"{BASE}{path}?client_id={CID}",
                                 data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.status, r.read().decode()


def get_raw(path):
    with urllib.request.urlopen(f"{BASE}{path}?client_id={CID}", timeout=120) as r:
        return r.status, r.read().decode()


def get(path):
    st, body = get_raw(path)
    return json.loads(body)


def dim_vector(name, arrows, nverts):
    """Exact dimension vector of a string module from its walk-word name.

    arrows: {label: (from, to)} with 1-based string vertex names.
    Simple modules are named by their vertex. Walks: tokens joined by '*',
    token 'x' = arrow x traversed forward, '!x' = backward.
    """
    dv = [0] * nverts
    if "*" not in name and name not in arrows and not name.startswith("!"):
        # simple module named by vertex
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


def components(vertices, edges):
    par = {v: v for v in vertices}

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for a, b in edges:
        ra, rb = find(a), find(b)
        if ra != rb:
            par[ra] = rb
    comp = defaultdict(lambda: [0, 0])  # root -> [nv, ne]
    for v in vertices:
        comp[find(v)][0] += 1
    for a, b in edges:
        comp[find(a)][1] += 1
    return list(comp.values())


def analyze_case(body, nverts):
    post("/algebra", body)
    st, _ = get_raw("/rf-algebra")
    if st != 201:
        return {"skip": "rejected"}
    arrows = {a["label"]: (a["from"], a["to"])
              for a in body["quiver"]["arrows"]}
    bricks = get("/indec/brick")
    sbricks = [frozenset(s) for s in get("/module/sbrick")]
    simples = frozenset(get("/indec/simple"))
    pairs = [tuple(sorted(s)) for s in sbricks if len(s) == 2]
    deg = Counter()
    for p in pairs:
        for x in p:
            deg[x] += 1
    hermits = [b for b in bricks if deg[b] == 0]
    comps = components(bricks, pairs)
    trees = [c for c in comps if c[1] == c[0] - 1]
    big_trees = [c for c in trees if c[0] >= 2]
    out = {
        "n_bricks": len(bricks), "n_pairs": len(pairs),
        "n_hermits": len(hermits),
        "tree_comps": len(trees), "big_tree_comps": len(big_trees),
        "big_tree_sizes": [c[0] for c in big_trees],
        "excess_comps": len([c for c in comps if c[1] > c[0]]),
    }
    if not hermits:
        return out
    dims = {}
    try:
        for b in bricks:
            dims[b] = dim_vector(b, arrows, nverts)
    except ValueError as e:
        out["dim_parse_error"] = str(e)
        return out
    wides = [frozenset(w) for w in get("/subcat/wide")]
    n = len(wides)
    sb_of_wide = {}
    for s in sbricks:
        cands = [i for i in range(n) if s <= wides[i]]
        best = min(cands, key=lambda i: len(wides[i]))
        sb_of_wide.setdefault(best, s)
    pair_set = set(pairs)
    hermit_rows = []
    used_deep = Counter()
    for h in hermits:
        homes = []
        hd = dims[h]
        for i, s in sb_of_wide.items():
            if len(s) == 2 and h in wides[i]:
                nsimp = len(s & simples)
                kind = "Serre" if nsimp == 2 else ("mixed" if nsimp == 1
                                                   else "deep")
                # peel test: dim M = dim B + dim S with exactly one simple
                peel = False
                if kind == "mixed":
                    (b_,) = [x for x in s if x not in simples]
                    (s_,) = [x for x in s if x in simples]
                    peel = tuple(
                        x + y for x, y in zip(dims[b_], dims[s_])) == hd
                homes.append((kind, tuple(sorted(s)), peel))
        peel_bricks = tuple(sorted(
            next(x for x in s if x not in simples)
            for kind, s, peel in homes if kind == "mixed" and peel))
        peels_are_deep_pair = (len(peel_bricks) == 2
                               and peel_bricks in pair_set
                               and all(x not in simples for x in peel_bricks))
        if peels_are_deep_pair:
            used_deep[peel_bricks] += 1
        hermit_rows.append({
            "hermit": h, "udeg2": len(homes),
            "home_kinds": Counter(k for k, _, _ in homes),
            "all_homes_peel_mixed": all(k == "mixed" and p
                                        for k, _, p in homes),
            "n_peels": sum(1 for k, _, p in homes if p),
            "peel_bricks": peel_bricks,
            "peels_form_deep_pair": peels_are_deep_pair,
        })
    deep_pairs = [p for p in pairs
                  if all(x not in simples for x in p)]
    # Delta graph: vertices = bricks in deep pairs, edges = deep pairs
    dverts = sorted({x for p in deep_pairs for x in p})
    dcomps = components(dverts, deep_pairs)
    out.update({
        "hermit_rows": hermit_rows,
        "n_deep": len(deep_pairs),
        "hermit_to_deep_injective":
            all(v <= 1 for v in used_deep.values()),
        "hermit_to_deep_bijective":
            (len(used_deep) == len(deep_pairs)
             and all(v == 1 for v in used_deep.values())
             and len(hermits) == len(deep_pairs)),
        "delta_excess_comps": len([c for c in dcomps if c[1] > c[0]]),
    })
    return out


def main():
    src = Path(REPO_ROOT) / "data/wide-sperner/sb_zoo_sweep_v1.json"
    data = json.loads(src.read_text())
    LABELS = "abcdefghijklmnopqrstuvwxyz"
    cases = []
    for c in data["cases"]:
        if c["status"] != "checked":
            continue
        v = c["v"]
        body = {
            "quiver": {
                "vertices": [str(i + 1) for i in range(v)],
                "arrows": [
                    {"label": LABELS[t], "from": str(s + 1), "to": str(d + 1)}
                    for t, (s, d) in enumerate(c["arrows"])
                ],
            },
            "monoRelations": c["mono_relations"],
            "biRelations": [],
        }
        cases.append({"algebra": body})
    stats = Counter()
    viol = []
    v3_hermit_algebras = 0
    udeg_hist = Counter()
    for idx, c in enumerate(cases):
        body = c.get("algebra") or c.get("body") or c.get("algebra_body")
        v = len(body["quiver"]["vertices"])
        res = analyze_case(body, v)
        if "skip" in res:
            stats["skipped"] += 1
            continue
        stats["analyzed"] += 1
        stats[f"v{v}_analyzed"] += 1
        stats["hermits_total"] += res["n_hermits"]
        stats[f"v{v}_hermits"] += res["n_hermits"]
        if res["big_tree_comps"]:
            stats["cases_with_big_tree_comps"] += 1
            viol.append(("BIG_TREE", idx, res["big_tree_sizes"]))
        if res["excess_comps"]:
            stats["cases_with_excess_comps"] += 1
        if "hermit_rows" in res:
            if v == 3:
                v3_hermit_algebras += 1
                for hr in res["hermit_rows"]:
                    udeg_hist[hr["udeg2"]] += 1
                    if not hr["all_homes_peel_mixed"]:
                        viol.append(("NON_PEEL_HOME", idx, hr))
                    if not hr["peels_form_deep_pair"]:
                        viol.append(("PEELS_NOT_DEEP_PAIR", idx, hr))
                if not res["hermit_to_deep_injective"]:
                    viol.append(("NOT_INJECTIVE", idx, None))
                if not res["hermit_to_deep_bijective"]:
                    viol.append(("NOT_BIJECTIVE", idx,
                                 (res["n_hermits"], res["n_deep"])))
                if res["delta_excess_comps"]:
                    viol.append(("DELTA_EXCESS", idx, None))
            else:
                for hr in res["hermit_rows"]:
                    stats[f"v{v}_hermit_udeg_{hr['udeg2']}"] += 1
        if (idx + 1) % 100 == 0:
            print(f"...{idx+1}/{len(cases)}  {dict(stats)}", flush=True)
    print("\n=== SUMMARY ===")
    print(dict(stats))
    print("v3 algebras with hermits:", v3_hermit_algebras)
    print("v3 hermit udeg histogram:", dict(udeg_hist))
    print("violations:", len(viol))
    for v_ in viol[:40]:
        print("  ", v_)
    out = Path(REPO_ROOT) / "data/wide-sperner/hermit_pattern_study_v1.json"
    out.write_text(json.dumps({
        "date": "2026-07-11", "agent": "claude",
        "script": "experiments/wide-sperner/hermit_pattern_study.py",
        "source_corpus": "data/wide-sperner/sb_zoo_sweep_v1.json",
        "stats": dict(stats), "v3_udeg_hist": dict(udeg_hist),
        "violations": [(t, i, repr(x)[:400]) for t, i, x in viol],
    }, indent=1))
    print("written:", out)


if __name__ == "__main__":
    main()
