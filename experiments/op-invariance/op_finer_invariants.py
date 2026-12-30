"""Conjecture OP, theory hunt step (1): finer invariants across (A, A^op) pairs,
including the classic witnesses (bowtie, lollipop-3, loop-exit C, loop_x2).

Per side: rank profile; CONE-SIZE MULTISET {|cl({x})| : x in ind} (if these match,
an ORT-style module statistic exists); cover-edge count by rank; number of
meet-irreducibles (elements with exactly one upper cover).
"""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict, deque
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from subcat.qpa_pipeline_lib import run_gap_program
from fd_config_sanitizer import sanitize_fd_config
from selfinjective_palindromy_sweep import call, gap_block
from op_invariance_sweep import op_config
import rank_cube_attack as RCA


def family_of(cfg, cid):
    cfg, _ = sanitize_fd_config(cfg)
    call("POST", "/api/algebra", cid, cfg)
    call("GET", "/api/rf-algebra", cid)
    inds = list(map(str, call("GET", "/api/indec/all", cid)))
    projs = set(map(str, call("GET", "/api/indec/proj", cid)))
    bricks = set(map(str, call("GET", "/api/indec/brick", cid)))
    walk_names = [m for m in inds if m not in projs]
    arrows = {a["label"]: (a["from"], a["to"]) for a in cfg["quiver"]["arrows"]}
    block = gap_block(0, cfg, walk_names, arrows, bricks)
    status, out = run_gap_program('LoadPackage("qpa");;\n' + block + "\nQUIT;", 280)
    out = out.replace("\\\n", "")
    if "IMG" not in out:
        return None, f"GAP fail ({status}) {out[:120]}"
    IMG = defaultdict(list)
    DIMS = []
    for line in out.splitlines():
        p = line.split()
        if not p:
            continue
        if p[0] == "IMG":
            IMG[(int(p[2]), int(p[3]))].append(tuple(Fraction(t) for t in p[4:]))
        elif p[0] == "DIMS":
            DIMS = [int(x) for x in p[2:]]
        elif p[0] == "ENDCHK" and p[3] != "1":
            return None, "END anchor failed"
        elif p[0] == "ISO":
            return None, f"module list validation failed: duplicate {p[2]} {p[3]}"
        elif p[0] == "NOTINDEC":
            return None, f"module list validation failed: non-indec {p[2]}"
    n = len(DIMS)
    fc = {}

    def FAC(C, z):
        key = (C, z)
        if key not in fc:
            fc[key] = RCA.rank([v for m in C for v in IMG.get((m + 1, z + 1), [])]) == DIMS[z]
        return fc[key]

    def cl(X):
        C = set(X)
        ch = True
        while ch:
            ch = False
            for z in range(n):
                if z not in C and FAC(frozenset(C), z):
                    C.add(z)
                    ch = True
        return frozenset(C)

    bot = cl(frozenset())
    fam = {bot}
    dq = deque([bot])
    while dq:
        C = dq.popleft()
        for z in range(n):
            if z in C:
                continue
            D = cl(C | {z})
            if D not in fam:
                fam.add(D)
                dq.append(D)
    return (fam, cl, n), None


def invariants(pack, with_edges=True):
    fam, cl, n = pack
    prof = [0] * (n + 1)
    for C in fam:
        prof[len(C)] += 1
    cones = Counter(len(cl(frozenset({x}))) for x in range(n))
    edges_by_rank, mi = None, None
    if with_edges:
        famset = fam
        edges_by_rank = Counter()
        ucov = Counter()
        for C in fam:
            covers = set()
            for z in range(n):
                if z in C:
                    continue
                D = cl(C | {z})
                covers.add(D)
            # minimal ones
            mins = [D for D in covers
                    if not any(D2 < D for D2 in covers)]
            for D in mins:
                edges_by_rank[len(C)] += 1
            ucov[C] = len(mins)
        mi = sum(1 for C in fam if ucov[C] == 1)
    return prof, sorted(cones.items()), \
        (sorted(edges_by_rank.items()) if with_edges else None), mi


def main():
    CASES = {
        "bowtie": {"quiver": {"vertices": ["1", "2", "3"],
                              "arrows": [{"label": "a1", "from": "1", "to": "3"},
                                         {"label": "a2", "from": "2", "to": "3"},
                                         {"label": "a3", "from": "3", "to": "1"},
                                         {"label": "a4", "from": "3", "to": "2"}]},
                   "monoRelations": [["a1", "a4"], ["a2", "a3"],
                                     ["a3", "a1"], ["a4", "a2"]],
                   "biRelations": []},
        "lollipop3": {"quiver": {"vertices": ["1", "2"],
                                 "arrows": [{"label": "a", "from": "1", "to": "2"},
                                            {"label": "x", "from": "2", "to": "2"}]},
                      "monoRelations": [["a", "x"], ["x", "x", "x"]],
                      "biRelations": []},
        "loop_exit_C": {"quiver": {"vertices": ["1", "2"],
                                   "arrows": [{"label": "e", "from": "1", "to": "1"},
                                              {"label": "m", "from": "1", "to": "2"}]},
                        "monoRelations": [["e", "e", "e"], ["e", "e", "m"]],
                        "biRelations": []},
        "loop_x2_B": {"quiver": {"vertices": ["1", "2"],
                                 "arrows": [{"label": "r", "from": "1", "to": "2"},
                                            {"label": "l", "from": "2", "to": "2"}]},
                      "monoRelations": [["l", "l"]],
                      "biRelations": []},
        "fd_monomial_00097": None,
        "fd_monomial_00185": None,
    }
    # fill zoo configs
    for path in ["data/wide_3simple_fd_backend_matching.json"]:
        for row in json.load(open(path)).get("rows", []):
            if row.get("case") in CASES and CASES[row["case"]] is None:
                CASES[row["case"]] = row["config"]
    for name, cfg in CASES.items():
        if cfg is None:
            print(f"{name}: config not found")
            continue
        heavy = name.startswith("fd_")
        pa, ea = family_of(cfg, f"fin_{name}_A")
        po, eo = family_of(op_config(cfg), f"fin_{name}_O")
        if pa is None or po is None:
            print(f"{name}: ERROR {ea or ''} {eo or ''}")
            continue
        profA, conesA, edgesA, miA = invariants(pa, with_edges=not heavy)
        profO, conesO, edgesO, miO = invariants(po, with_edges=not heavy)
        print(f"== {name}: profile match {profA == profO}")
        print(f"   cones A {conesA}")
        print(f"   cones O {conesO}  MATCH {conesA == conesO}")
        if not heavy:
            print(f"   edges A {edgesA}")
            print(f"   edges O {edgesO}  MATCH {edgesA == edgesO}")
            print(f"   #meet-irred A {miA}  O {miO}  MATCH {miA == miO}")


if __name__ == "__main__":
    main()
