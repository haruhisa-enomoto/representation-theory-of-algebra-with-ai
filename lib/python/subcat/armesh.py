"""AR-mesh extraction and chain-stratum statistics for rep-finite algebras.

Mesh dict layout (0-based QPA knitting order):
  n, lens (total k-dimension), proj/inj (bool), tau (nonproj -> module),
  mid (nonproj -> summands of AR middle E(m), multiplicity as repetition),
  radp (proj -> summands of rad P).

Chain-transport coordinates (bh-campaign notes 2026-07-12-2000/-2135):
chord-free chains (P; y->z) <-> triples (P, u, m) with u a noninjective
summand of rad P, AR-arrow u->m, m noninjective, m not a summand of rad P.
Strata: bad (m == P), pp (m projective != P), int_epi/int_mono (m
nonprojective, split by length comparison).
"""
from __future__ import annotations

from .nonsb_op_test import gap_program
from .qpa_pipeline_lib import run_gap_program

_MESH_GAP_EXTRA = "\n".join([
    "for m in [1..n] do",
    '  Print("LEN ", m, " ", Dimension(mods[m]), "\\n");',
    '  Print("TOPS ", m, " ", DimensionVector(TopOfModule(mods[m])), "\\n");',
    '  rrm := RadicalOfModule(mods[m]);',
    '  if Dimension(rrm) > 0 then',
    '    Print("RADTOPS ", m, " ", DimensionVector(TopOfModule(rrm)), "\\n");',
    '  else',
    '    Print("RADTOPS ", m, " 0vec\\n");',
    '  fi;',
    '  Print("PROJ ", m, " ", IsProjectiveModule(mods[m]), "\\n");',
    '  Print("INJ ", m, " ", IsInjectiveModule(mods[m]), "\\n");',
    "  if not IsProjectiveModule(mods[m]) then",
    "    ass := AlmostSplitSequence(mods[m]);",
    "    src := Source(ass[1]);",
    "    for t in [1..n] do",
    "      if DimensionVector(mods[t]) = DimensionVector(src)",
    "         and IsomorphicModules(mods[t], src) then",
    '        Print("TAU ", m, " ", t, "\\n"); break;',
    "      fi;",
    "    od;",
    '    Print("MID ", m);',
    "    for N in DecomposeModule(Range(ass[1])) do",
    "      for t in [1..n] do",
    "        if DimensionVector(mods[t]) = DimensionVector(N)",
    "           and IsomorphicModules(mods[t], N) then",
    '          Print(" ", t); break;',
    "        fi;",
    "      od;",
    "    od;",
    '    Print("\\n");',
    "  else",
    "    rr := RadicalOfModule(mods[m]);",
    '    Print("RADP ", m);',
    "    if Dimension(rr) > 0 then",
    "      for N in DecomposeModule(rr) do",
    "        for t in [1..n] do",
    "          if DimensionVector(mods[t]) = DimensionVector(N)",
    "             and IsomorphicModules(mods[t], N) then",
    '            Print(" ", t); break;',
    "          fi;",
    "        od;",
    "      od;",
    "    fi;",
    '    Print("\\n");',
    "  fi;",
    "od;",
])


def _parse_dimvec(text):
    """Parse GAP-printed dimension vector like '[ 1, 0, 2 ]' (or '0vec')."""
    if "0vec" in text:
        return []
    return [int(t) for t in text.replace("[", " ").replace("]", " ")
            .replace(",", " ").split()]


def mesh_gap_program(cfg) -> str:
    return gap_program(cfg).replace("\nQUIT;", "\n" + _MESH_GAP_EXTRA + "\nQUIT;")


def extract_mesh(cfg, timeout: int = 400):
    """Run GAP/QPA; return mesh dict, or None if CAPPED (rep-infinite)."""
    status, out = run_gap_program(mesh_gap_program(cfg), timeout)
    out = out.replace("\\\n", "")
    if "CAPPED" in out:
        return None
    if "NMOD" not in out:
        raise RuntimeError(f"GAP fail: {status} {out[-300:]}")
    n = None
    lens, proj, inj, tau, mid, radp = {}, {}, {}, {}, {}, {}
    tops, radtops = {}, {}
    for line in out.splitlines():
        p = line.split()
        if not p:
            continue
        if p[0] == "NMOD":
            n = int(p[1])
        elif p[0] == "LEN":
            lens[int(p[1]) - 1] = int(p[2])
        elif p[0] == "TOPS":
            tops[int(p[1]) - 1] = _parse_dimvec(" ".join(p[2:]))
        elif p[0] == "RADTOPS":
            radtops[int(p[1]) - 1] = _parse_dimvec(" ".join(p[2:]))
        elif p[0] == "PROJ":
            proj[int(p[1]) - 1] = p[2] == "true"
        elif p[0] == "INJ":
            inj[int(p[1]) - 1] = p[2] == "true"
        elif p[0] == "TAU":
            tau[int(p[1]) - 1] = int(p[2]) - 1
        elif p[0] == "MID":
            mid[int(p[1]) - 1] = [int(x) - 1 for x in p[2:]]
        elif p[0] == "RADP":
            radp[int(p[1]) - 1] = [int(x) - 1 for x in p[2:]]
    assert n is not None and len(lens) == n
    return {"n": n, "lens": lens, "proj": proj, "inj": inj, "tau": tau,
            "mid": mid, "radp": radp, "tops": tops, "radtops": radtops}


def chain_strata(mesh):
    """Transport-triple strata from a mesh dict.

    Returns dict with triple lists 'bad', 'pp', 'int_epi', 'int_mono' and
    the budget statistics d_y (per nonprojective), d_P (per projective).
    """
    n, proj, inj, lens = mesh["n"], mesh["proj"], mesh["inj"], mesh["lens"]
    in_nb = {v: set(mesh["radp"][v]) if proj[v] else set(mesh["mid"][v])
             for v in range(n)}
    out_nb = {v: set() for v in range(n)}
    for y, us in in_nb.items():
        for u in us:
            out_nb[u].add(y)
    strata = {"bad": [], "pp": [], "int_epi": [], "int_mono": []}
    for P in range(n):
        if not proj[P]:
            continue
        for u in in_nb[P]:
            if inj[u]:
                continue
            for m in out_nb[u]:
                if inj[m] or (m in in_nb[P]):
                    continue
                if m == P:
                    key = "bad"
                elif proj[m]:
                    key = "pp"
                else:
                    key = "int_epi" if lens[u] > lens[m] else "int_mono"
                strata[key].append((P, u, m))
    d_y = {y: sum(1 for q in in_nb[y] if proj[q])
           for y in range(n) if not proj[y]}
    d_P = {P: sum(1 for y in out_nb[P] if not proj[y])
           for P in range(n) if proj[P]}
    strata["d_y"], strata["d_P"] = d_y, d_P
    strata["in_nb"], strata["out_nb"] = in_nb, out_nb
    return strata
