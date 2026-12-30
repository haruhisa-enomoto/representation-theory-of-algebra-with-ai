"""Lambda-mu scan: for every indecomposable N over each scanned algebra,
compute lambda(N) = #lazy maximal submodules (K maximal with N not in
Fac K) and mu(N) = #copoints at N, and test:

  (a) lambda(N) <= mu(N)              [Proposition, note 0720 - proved]
  (b) lambda <= 1  ==>  mu = 1        [June lazy-maximal conjecture]
  (c) mu >= 2 <==> lambda >= 2        [observed pattern]

GF(2) conventions: maximal submodules = kernels of nonzero homs N -> S
(distinct homs give distinct kernels over F2); laziness of K tested by
whether the vertex-wise spans of all hom-images K -> N fill N (trace
absorbs powers). mu from the Horn closed family.

Run from repo root:
    uv run python experiments/bh-campaign/lambda_mu_scan.py [tags...]
Writes data/bh-campaign/lambda_mu_scan_v1.json; summary in
results/bh-campaign/lambda_mu_scan_v1.md.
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

_LAMBDA_GAP = "\n".join([
    "simps := SimpleModules(A);",
    "for m in [1..n] do",
    "  N := mods[m];",
    "  lam := 0; nmax := 0;",
    "  for S in simps do",
    "    basis := HomOverAlgebra(N, S);",
    "    d := Length(basis);",
    "    combos := [];",
    "    if d > 0 then",
    "      for cvec in Tuples(GF(2), d) do",
    "        if not IsZero(cvec) then",
    "          f := cvec[1] * basis[1];",
    "          for i in [2..d] do f := f + cvec[i] * basis[i]; od;",
    "          Add(combos, f);",
    "        fi;",
    "      od;",
    "    fi;",
    "    for f in combos do",
    "      if not IsZero(f) then",
    "        nmax := nmax + 1;",
    "        K := Kernel(f);",
    "        if Dimension(K) = 0 then",
    "          lam := lam + 1;",       # K = 0: trace is 0 <> N (N simple)
    "        else",
    "          gh := HomOverAlgebra(K, N);",
    "          dv := DimensionVector(N);",
    "          full := true;",
    "          for v in [1..Length(dv)] do",
    "            if dv[v] > 0 then",
    "              rows := [];",
    "              for g in gh do",
    "                mats := MatricesOfPathAlgebraMatModuleHomomorphism(g);",
    "                if DimensionVector(K)[v] > 0 then",
    "                  Append(rows, mats[v]);",
    "                fi;",
    "              od;",
    "              if Length(rows) = 0 or RankMat(rows) < dv[v] then",
    "                full := false; break;",
    "              fi;",
    "            fi;",
    "          od;",
    "          if not full then lam := lam + 1; fi;",
    "        fi;",
    "      fi;",
    "    od;",
    "  od;",
    '  Print("LAMBDA ", m, " ", lam, " ", nmax, "\\n");',
    "od;",
])


def lambda_counts(cfg, timeout=580):
    program = gap_program(cfg).replace("\nQUIT;", "\n" + _LAMBDA_GAP + "\nQUIT;")
    status, out = run_gap_program(program, timeout)
    out = out.replace("\\\n", "")
    if "CAPPED" in out or "LAMBDA" not in out:
        raise RuntimeError(f"GAP fail: {status} {out[-300:]}")
    lam, nmax = {}, {}
    for line in out.splitlines():
        p = line.split()
        if p and p[0] == "LAMBDA":
            lam[int(p[1]) - 1] = int(p[2])
            nmax[int(p[1]) - 1] = int(p[3])
    return lam, nmax


def mu_counts(cfg, tag):
    with tempfile.TemporaryDirectory() as wd:
        n, fac, sub = horn_closed_family(cfg, tag, wd)
    mus = {}
    for w in range(n):
        avoiding = [c for c in fac if not c >> w & 1]
        mus[w] = sum(1 for c in avoiding
                     if not any(d != c and d & c == c for d in avoiding))
    return n, mus


def main():
    bat = json.loads((REPO / "data/op-invariance/ladder_law_full_verification_v1.json").read_text())
    CONFIGS = {t: {k: [tuple(x) if isinstance(x, list) else x for x in v]
                   for k, v in bat['algebra_configs'][t].items()}
               for t in ('A3_fork', 'D4_star', 'comm_square', 'A4_mixed',
                         'loop_two_exits', 'lollipop_dual', 'nak2c3', 'crossing')}
    CONFIGS['lollipop3'] = {'vertices': ['1', '2'],
                            'arrows': [('a', '1', '2'), ('x', '2', '2')],
                            'mono': [['a', 'x'], ['x', 'x', 'x']], 'bi': []}
    CONFIGS['algB'] = {'vertices': ['1', '2'],
        'arrows': [('r', '1', '2'), ('l', '2', '2')],
        'mono': [['l', 'l']], 'bi': []}
    CONFIGS['d4_out12'] = {'vertices': ['1', '2', '3', '4'],
        'arrows': [('a', '1', '2'), ('b', '2', '3'), ('c', '2', '4')],
        'mono': [], 'bi': []}
    CONFIGS['a4_branch'] = {'vertices': ['1', '2', '3', '4'],
        'arrows': [('a', '1', '2'), ('b', '1', '3'), ('c', '3', '4')],
        'mono': [], 'bi': []}
    CONFIGS['a5_line'] = {'vertices': ['1', '2', '3', '4', '5'],
        'arrows': [('a', '1', '2'), ('b', '2', '3'), ('c', '3', '4'),
                   ('d', '4', '5')], 'mono': [], 'bi': []}
    CONFIGS['sb_mix'] = {'vertices': ['1', '2', '3'],
        'arrows': [('x', '1', '1'), ('a', '1', '2'), ('b', '2', '3')],
        'mono': [['x', 'x'], ['x', 'a'], ['a', 'b']], 'bi': []}
    CONFIGS['loop_fork'] = {'vertices': ['1', '2', '3'],
        'arrows': [('x', '1', '1'), ('a', '1', '2'), ('b', '1', '3')],
        'mono': [['x', 'x'], ['x', 'a'], ['x', 'b']], 'bi': []}
    CONFIGS['v2_bislack'] = {'vertices': ['1', '2'],
        'arrows': [('x', '1', '1'), ('a', '1', '2'), ('b', '2', '2')],
        'mono': [['x', 'x'], ['b', 'b']],
        'bi': [[['x', 'a'], ['a', 'b']]]}
    CONFIGS['nak3c5'] = {'vertices': ['1', '2', '3'],
        'arrows': [('a', '1', '2'), ('b', '2', '3'), ('c', '3', '1')],
        'mono': [['a', 'b', 'c', 'a', 'b'], ['b', 'c', 'a', 'b', 'c'],
                 ['c', 'a', 'b', 'c', 'a']], 'bi': []}
    CONFIGS['comm_square_tail'] = {'vertices': ['1', '2', '3', '4', '5'],
        'arrows': [('a', '1', '2'), ('b', '1', '3'), ('c', '2', '4'),
                   ('d', '3', '4'), ('e', '4', '5')],
        'mono': [], 'bi': [[['a', 'c'], ['b', 'd']]]}
    CONFIGS['preproj_a3'] = {'vertices': ['1', '2', '3'],
        'arrows': [('a1', '1', '2'), ('a1s', '2', '1'),
                   ('a2', '2', '3'), ('a2s', '3', '2')],
        'mono': [['a1', 'a1s'], ['a2s', 'a2']],
        'bi': [[['a1s', 'a1'], ['a2', 'a2s']]]}
    tags = sys.argv[1:] or list(CONFIGS)
    records, viol = {}, []
    for tag in tags:
        cfg = CONFIGS[tag]
        try:
            n, mus = mu_counts(cfg, tag)
            lams, nmaxs = lambda_counts(cfg)
        except Exception as exc:  # noqa: BLE001
            print(f"{tag:ipsum14s} ERROR {exc}"[:120])
            continue
        rows = []
        for w in range(n):
            lam, mu = lams.get(w), mus[w]
            rows.append({"module": w, "lambda": lam, "mu": mu,
                         "n_maximals": nmaxs.get(w)})
            for name, bad in (("a:lam<=mu", lam > mu),
                              ("b:lam<=1=>mu=1", lam <= 1 and mu >= 2),
                              ("c:mu>=2<=>lam>=2", (mu >= 2) != (lam >= 2))):
                if bad:
                    viol.append((tag, w, name, lam, mu))
                    print(f"  VIOLATION {name}: {tag} module {w} "
                          f"lambda={lam} mu={mu}")
        records[tag] = rows
        pairs = sorted({(r['lambda'], r['mu']) for r in rows})
        print(f"{tag:14s} n={n:3d} (lambda,mu) pairs: {pairs}")
    out = REPO / "data/bh-campaign/lambda_mu_scan_v1.json"
    out.write_text(json.dumps(
        {"name": "lambda_mu_scan_v1",
         "script": "experiments/bh-campaign/lambda_mu_scan.py",
         "conventions": "GF(2); lambda = #lazy maximal submodules (kernels "
                        "of nonzero homs to simples; lazy iff hom-image "
                        "spans don't fill N); mu = #copoints from Horn "
                        "family; module indices = knitting order",
         "records": records, "violations": viol}, indent=1))
    print("wrote", out, f"| violations: {len(viol)}")


if __name__ == "__main__":
    main()
