"""Trace-maximality scan (lambda = mu drill-down): for every
indecomposable N and every copoint K-hat at N, compute the trace
V = tr_{K-hat}(N) (vertex-wise spans of all hom-images X -> N over
X in K-hat) and test:

  MAX : dim V = dim N - 1      (trace is a maximal submodule
                                <=> lambda = mu, note 0830)
  RAD : rad N <= V             (radical absorption, condition (b)
                                of note 0900)

Two-phase per algebra: (1) Horn family -> copoints per module (python);
(2) one GAP run with the copoint data embedded, all linear algebra done
matrix-level over GF(2).

Run from repo root:
    uv run python experiments/bh-campaign/trace_maximality_scan.py [tags...]
Writes data/bh-campaign/trace_maximality_scan_v1.json; summary in
results/bh-campaign/trace_maximality_scan_v1.md.
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "lib" / "python"))

from subcat.nonsb_op_test import gap_program  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402
from subcat.hornlat import horn_closed_family  # noqa: E402


def gap_trace_block(copoints_by_module):
    """copoints_by_module: {module_index(0-based): [ [members...], ... ]}"""
    entries = []
    for m, cps in sorted(copoints_by_module.items()):
        lists = ", ".join("[" + ", ".join(str(x + 1) for x in cp) + "]"
                          for cp in cps)
        entries.append(f"[{m + 1}, [{lists}]]")
    data = "COPS := [" + ", ".join(entries) + "];"
    body = "\n".join([
        data,
        "for entry in COPS do",
        "  m := entry[1]; N := mods[m];",
        "  dvN := DimensionVector(N);",
        "  nv := Length(dvN);",
        "  radinc := RadicalOfModuleInclusion(N);",
        "  radmats := MatricesOfPathAlgebraMatModuleHomomorphism(radinc);",
        "  dvR := DimensionVector(Source(radinc));",
        "  allx := [];",
        "  for cp in entry[2] do UniteSet(allx, cp); od;",
        "  matcache := rec();",
        "  for x in allx do",
        "    XM := mods[x];",
        "    lists := List([1..nv], v -> []);",
        "    for g in HomOverAlgebra(XM, N) do",
        "      mats := MatricesOfPathAlgebraMatModuleHomomorphism(g);",
        "      for v in [1..nv] do",
        "        if DimensionVector(XM)[v] > 0 and dvN[v] > 0 then",
        "          Append(lists[v], mats[v]);",
        "        fi;",
        "      od;",
        "    od;",
        "    matcache.(String(x)) := lists;",
        "  od;",
        "  ci := 0;",
        "  for cp in entry[2] do",
        "    ci := ci + 1;",
        "    dimV := 0; dimVR := 0;",
        "    for v in [1..nv] do",
        "      rows := [];",
        "      for x in cp do",
        "        Append(rows, matcache.(String(x))[v]);",
        "      od;",
        "      rk := 0;",
        "      if Length(rows) > 0 then rk := RankMat(rows); fi;",
        "      dimV := dimV + rk;",
        "      if dvR[v] > 0 and dvN[v] > 0 then",
        "        Append(rows, radmats[v]);",
        "      fi;",
        "      rk2 := 0;",
        "      if Length(rows) > 0 then rk2 := RankMat(rows); fi;",
        "      dimVR := dimVR + rk2;",
        "    od;",
        '    Print("TRACE ", m, " ", ci, " ", dimV, " ", dimVR, " ",',
        "          Sum(dvN), \"\\n\");",
        "  od;",
        "od;",
    ])
    return body


def main():
    bat = json.loads((REPO / "data/op-invariance/ladder_law_full_verification_v1.json").read_text())
    CONFIGS = {t: {k: [tuple(x) if isinstance(x, list) else x for x in v]
                   for k, v in bat['algebra_configs'][t].items()}
               for t in ('A3_fork', 'D4_star', 'comm_square', 'A4_mixed',
                         'loop_two_exits', 'crossing')}
    CONFIGS['lollipop3'] = {'vertices': ['1', '2'],
                            'arrows': [('a', '1', '2'), ('x', '2', '2')],
                            'mono': [['a', 'x'], ['x', 'x', 'x']], 'bi': []}
    CONFIGS['preproj_a3'] = {'vertices': ['1', '2', '3'],
        'arrows': [('a1', '1', '2'), ('a1s', '2', '1'),
                   ('a2', '2', '3'), ('a2s', '3', '2')],
        'mono': [['a1', 'a1s'], ['a2s', 'a2']],
        'bi': [[['a1s', 'a1'], ['a2', 'a2s']]]}
    tags = sys.argv[1:] or list(CONFIGS)
    records, viol = {}, []
    for tag in tags:
        cfg = CONFIGS[tag]
        with tempfile.TemporaryDirectory() as wd:
            n, fac, sub = horn_closed_family(cfg, tag, wd)
        cops = {}
        for w in range(n):
            avoiding = [c for c in fac if not c >> w & 1]
            cps = [c for c in avoiding
                   if not any(d != c and d & c == c for d in avoiding)]
            cops[w] = [[i for i in range(n) if c >> i & 1] for c in cps]
        program = gap_program(cfg).replace(
            "\nQUIT;", "\n" + gap_trace_block(cops) + "\nQUIT;")
        status, out = run_gap_program(program, 580)
        out = out.replace("\\\n", "")
        rows = []
        for line in out.splitlines():
            p = line.split()
            if p and p[0] == "TRACE":
                m, ci, dimV, dimVR, dimN = (int(x) for x in p[1:6])
                mx = dimV == dimN - 1
                rad_ok = dimVR == dimV
                rows.append({"module": m - 1, "copoint": ci, "dimV": dimV,
                             "dimN": dimN, "maximal": mx, "rad_in_V": rad_ok})
                if not mx:
                    viol.append((tag, m - 1, ci, dimV, dimN, rad_ok))
                    print(f"  NON-MAXIMAL TRACE: {tag} module {m-1} "
                          f"copoint {ci}: dimV={dimV} dimN={dimN} "
                          f"rad_in_V={rad_ok}")
        records[tag] = rows
        nmax = sum(r["maximal"] for r in rows)
        print(f"{tag:14s} traces={len(rows):3d} maximal={nmax:3d} "
              f"rad-absorbed={sum(r['rad_in_V'] for r in rows):3d}")
    out_p = REPO / "data/bh-campaign/trace_maximality_scan_v1.json"
    out_p.write_text(json.dumps(
        {"name": "trace_maximality_scan_v1",
         "script": "experiments/bh-campaign/trace_maximality_scan.py",
         "conventions": "GF(2); V = copoint trace via vertex-wise hom-image "
                        "spans; MAX test dimV = dimN - 1; RAD test "
                        "dim(V + rad N) = dim V; knitting-order indices",
         "records": records, "violations": viol}, indent=1))
    print("wrote", out_p, f"| non-maximal traces: {len(viol)}")


if __name__ == "__main__":
    main()
