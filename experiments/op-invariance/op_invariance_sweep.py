"""Secondary target: op-invariance of the rank profile.

CONJECTURE (OP): for rep-finite A, the rank profile of L_Q(A) equals that of
L_Q(A^op) - equivalently #(sub-closed of size k) = #(quotient-closed of size k)
over A itself. June evidence: 8/8 (opposites had identical polynomials).

Sweep: paired profiles for zoo algebras and their opposites. Opposite config:
arrows reversed, every relation word reversed (both sides of binomials).
Pipeline per algebra: applet gives indec walk-names and projectives; QPA builds
the algebra (Groebner idiom), projectives natively, walk modules (validated),
and hom-image data; python does BFS closure enumeration of Fac-closed families.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict, deque
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from subcat.qpa_pipeline_lib import run_gap_program
from fd_config_sanitizer import sanitize_fd_config
from selfinjective_palindromy_sweep import call, gap_block
import rank_cube_attack as RCA


def op_config(cfg):
    cfg, _ = sanitize_fd_config(cfg)
    arrows = [{"label": a["label"], "from": a["to"], "to": a["from"]}
              for a in cfg["quiver"]["arrows"]]
    mono = [list(reversed(r if isinstance(r, list) else r.get("path", [])))
            for r in cfg.get("monoRelations", [])]
    bi = [{"first": list(reversed(b["first"])),
           "second": list(reversed(b["second"]))}
          for b in cfg.get("biRelations", [])]
    return {"quiver": {"vertices": cfg["quiver"]["vertices"], "arrows": arrows},
            "monoRelations": mono, "biRelations": bi}


def profile_of(cfg, cid, tag):
    cfg, _ = sanitize_fd_config(cfg)
    call("POST", "/api/algebra", cid, cfg)
    call("GET", "/api/rf-algebra", cid)
    inds = list(map(str, call("GET", "/api/indec/all", cid)))
    projs = set(map(str, call("GET", "/api/indec/proj", cid)))
    bricks = set(map(str, call("GET", "/api/indec/brick", cid)))
    walk_names = [m for m in inds if m not in projs]
    arrows = {a["label"]: (a["from"], a["to"]) for a in cfg["quiver"]["arrows"]}
    block = gap_block(0, cfg, walk_names, arrows, bricks)
    status, out = run_gap_program(
        'LoadPackage("qpa");;\nSetPrintFormattingStatus("*stdout*", false);;\n'
        + block + "\nQUIT;", 280)
    out = out.replace("\\\n", "")
    if "IMG" not in out:
        return None, f"GAP fail ({status})"
    IMG = defaultdict(list)
    DIMS = []
    endbad = False
    modulebad = []
    for line in out.splitlines():
        p = line.split()
        if not p:
            continue
        if p[0] == "IMG":
            IMG[(int(p[2]), int(p[3]))].append(tuple(Fraction(t) for t in p[4:]))
        elif p[0] == "DIMS":
            DIMS = [int(x) for x in p[2:]]
        elif p[0] == "ENDCHK" and p[3] != "1":
            endbad = True
        elif p[0] == "ISO":
            modulebad.append((int(p[2]), int(p[3])))
        elif p[0] == "NOTINDEC":
            modulebad.append((int(p[2]), "not-indec"))
    if endbad:
        return None, "END anchor failed"
    if modulebad:
        return None, f"module list validation failed: {modulebad[:4]}"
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
    poly = [0] * (n + 1)
    for C in fam:
        poly[len(C)] += 1
    return poly, None


def main():
    FILES = ["data/wide_3simple_fd_backend_matching.json",
             "data/wide_3simple_fd_long_relation_matching.json"]
    WANT = ["fd_monomial_00022", "fd_monomial_00032", "fd_monomial_00097",
            "fd_monomial_00185", "fd_monomial_00329", "fd_monomial_00381",
            "fd_monomial_00131", "fd_monomial_00051"]
    seen, targets = set(), []
    for path in FILES:
        for row in json.load(open(path)).get("rows", []):
            cfg = row.get("config", {})
            if "bricks" not in row:
                continue
            key = json.dumps(cfg, sort_keys=True)
            if key in seen:
                continue
            seen.add(key)
            if row["case"] in WANT:
                targets.append(row)
            elif row["case"].startswith("fd_long_mono_") and len(targets) < 24 \
                    and 8 <= row.get("num_bricks", 0) <= 11:
                targets.append(row)
    print(f"paired op-sweep on {len(targets)} algebras")
    tot = defaultdict(int)
    for k, row in enumerate(targets):
        cfg = row["config"]
        pA, eA = profile_of(cfg, f"op_{k}_A", "A")
        pO, eO = profile_of(op_config(cfg), f"op_{k}_O", "op")
        if pA is None or pO is None:
            tot["errors"] += 1
            print(f"{row['case']}: ERROR {eA or ''} {eO or ''}")
            continue
        same = (pA == pO)
        tot["pairs"] += 1
        tot["MATCH" if same else "MISMATCH"] += 1
        sym = pA == pA[::-1]
        print(f"{row['case']}: {'MATCH' if same else '*** MISMATCH ***'} "
              f"(sym={sym}) A={pA}" + ("" if same else f" OP={pO}"))
    print("\nTOTALS:", dict(tot))


if __name__ == "__main__":
    main()
