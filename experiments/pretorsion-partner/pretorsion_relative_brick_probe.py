#!/usr/bin/env python3
"""Relative brick labeling of fixed-middle fibers: computational test.

CONJECTURE (session claude-20260712-irreducible-architecture): for an
image-closed middle Z in representation-finite type, the completely
join-irreducible elements of the fiber PT_Z(A) -- the surviving single-module
lift classes [M] of ledger row 43 -- are labeled by Z-BRICKS:

  M is a Z-brick :<=>  M not in Z  and  End(M)/[Z](M,M) is a division algebra
                  <=>  [Z](M,M) = rad End(M)   (M indecomposable),

and the tests are:
  (T1)  every surviving class [M] contains at least one Z-brick;
  (T2') the minimal-length member of a surviving class is unique;
  (T3)  every minimal-length member is a Z-brick;
  (T4') CONVERSE -- a Z-brick member outside the fiber bottom forces
        survival: FALSE, certified witnesses on D4_2in (kept as data);
  (T7)  claim (*): the minimal-length member M0 is itself a label
        candidate, t_{K_M}(M0) in Z (the single open input of the
        conditional label theorem, note 2026-07-12-2010);
  (T8)  the unique label Z-brick IS the minimal-length member;
  (T6') among the label candidates B in ind(P_M) \ ind(K_M) with
        t_{K_M}(B) in Z (all of which lie in the class -- proved), there is
        a UNIQUE Z-brick: the relative brick label of the cover j_M > K_M.
At Z = 0 this recovers the classical brick labeling of covers in tors A.

Fiber machinery (rows 37, 43): alpha_Z(T) = {Y : t_T(Y) in Z},
beta_Z(F) = {X : X/r_F(X) in Z}; fiber concepts = {(T, alpha_Z(T)) :
Gen Z <= T <= T+(Z), beta_Z(alpha_Z(T)) = T}; j_M = lift of
A_M = Gen(Z u {M}); K_M = join of strictly smaller lifts; survival:
M not in first half of K_M.

GAP supplies: trace decompositions per (qclosed class, X), reject-quotient
decompositions per (sclosed class, X), simple-socle quotients, End(M) bases
and the factor-through-W subspaces [W](M,M).  Everything else is mask work.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

from datetime import datetime

from subcat.qpa_pipeline_lib import REPO_ROOT, run_gap_program

OUTPUT = REPO_ROOT / "data/pretorsion-partner/pretorsion_relative_brick_probe.json"
MARKDOWN = REPO_ROOT / "results/pretorsion-partner/pretorsion_relative_brick_probe.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/pretorsion-partner/pretorsion_relative_brick_probe.py"
)

sys.path.insert(0, str(REPO_ROOT / "experiments/pretorsion-partner"))
from pretorsion_residual_qpa import CASES  # noqa: E402

STORED = {}
for path in [
    REPO_ROOT / "data/pretorsion_residual_qpa.json",
    REPO_ROOT / "data/pretorsion_residual_qpa_a5_linear.json",
    REPO_ROOT / "data/pretorsion-partner/pretorsion_census_dynkin_d.json",
]:
    for case in json.loads(path.read_text())["cases"]:
        STORED[case["case"]] = case

D4_ARROWS = {
    "D4_0in_hereditary": ((4, 1), (4, 2), (4, 3)),
    "D4_1in_hereditary": ((1, 4), (4, 2), (4, 3)),
    "D4_2in_hereditary": ((1, 4), (2, 4), (4, 3)),
    "D4_3in_hereditary": ((1, 4), (2, 4), (3, 4)),
}


def gap_case_program(name, vertices, arrows, relations, binomials):
    arrow_code = ",".join(
        f'[{s},{t},"a{i}"]' for i, (s, t) in enumerate(arrows, start=1)
    )

    def path_code(word):
        factors = ",".join(str(vertices + idx) for idx in word)
        return f"Product(g{{[{factors}]}})"

    rel_codes = [path_code(w) for w in relations]
    rel_codes.extend(f"{path_code(a)}-{path_code(b)}" for a, b in binomials)
    rels = ",".join(rel_codes)
    return f'''
Read("lib/gap/residual_bridge_dynamics.g");
SizeScreen([1000000,1000000]);
F := GF(2);
Q := Quiver({vertices}, [{arrow_code}]);
KQ := PathAlgebra(F,Q);
g := GeneratorsOfAlgebra(KQ);
relations := [{rels}];
if IsEmpty(relations) then
  A := KQ;
else
  gb := GBNPGroebnerBasis(relations,KQ);
  I := Ideal(KQ,gb);
  GroebnerBasis(I,gb);
  A := KQ/I;
fi;

modules := EnumerateIndecsByARBFS(A);
SortModulesCanonical(modules);
n := Length(modules);
Print("CASE|name|{name}|modules|",n,"\\n");
for i in [1..n] do
  Print("MODULE|index|",i,
    "|dim|",JoinStringsWithSeparator(List(DimensionVector(modules[i]),String),","),
    "|top|",JoinStringsWithSeparator(List(DimensionVector(TopOfModule(modules[i])),String),","),
    "|soc|",JoinStringsWithSeparator(List(DimensionVector(SocleOfModule(modules[i])),String),","),
    "|len|",Dimension(modules[i]),
    "\\n");
od;

DecompString := function(M)
  local dec, parts, k, pos;
  if Dimension(M) = 0 then
    return "-";
  fi;
  dec := DecomposeModuleWithMultiplicities(M);
  parts := [];
  for k in [1..Length(dec[1])] do
    pos := PositionProperty(modules, X -> IsomorphicModules(X, dec[1][k]));
    if pos = fail then Error("summand missing"); fi;
    Add(parts, Concatenation(String(pos), ":", String(dec[2][k])));
  od;
  return JoinStringsWithSeparator(parts, ",");
end;

qclosed := AllClosedSupportsByExpansion(A,modules,QClosureSupport);
for C in qclosed do
  tgen := SupportSum(A,modules,C);
  cmask := Sum(C, i -> 2^(i-1));
  for i in [1..n] do
    TX := Source(TraceOfModule(tgen, modules[i]));
    Print("TRACE|class|",cmask,"|X|",i,"|decomp|",DecompString(TX),"\\n");
  od;
od;

sclosed := AllClosedSupportsByExpansion(A,modules,SClosureSupport);
for D in sclosed do
  fgen := SupportSum(A,modules,D);
  dmask := Sum(D, i -> 2^(i-1));
  for i in [1..n] do
    rj := RejectOfModule(modules[i],fgen);
    FX := Range(CoKernelProjection(rj));
    Print("REJECTQ|class|",dmask,"|X|",i,"|decomp|",DecompString(FX),"\\n");
  od;
od;

# flatten a module homomorphism to a GF(2)-coordinate vector
FlattenHom := function(h)
  local mats, out, mat, row, x;
  mats := MatricesOfPathAlgebraMatModuleHomomorphism(h);
  out := [];
  for mat in mats do
    for row in mat do
      for x in row do
        Add(out, x);
      od;
    od;
  od;
  return out;
end;

for i in [1..n] do
  endbase := HomOverAlgebra(modules[i], modules[i]);
  ebvecs := List(endbase, FlattenHom);
  Print("ENDDIM|X|",i,"|dim|",Length(endbase),"\\n");
  # radical of End: non-isomorphisms (End local since indec)
  for k in [1..Length(endbase)] do
    Print("ENDEL|X|",i,"|k|",k,"|iso|",
      IsIsomorphism(endbase[k]),"\\n");
  od;
  for w in [1..n] do
    if w <> i then
      mw := HomOverAlgebra(modules[i], modules[w]);
      wm := HomOverAlgebra(modules[w], modules[i]);
      for f in mw do
        for gg in wm do
          comp := f*gg;   # QPA composes left-to-right: X -> W -> X
          coeffs := SolutionMat(ebvecs, FlattenHom(comp));
          if coeffs = fail then Error("composite outside End basis"); fi;
          Print("FACTOR|X|",i,"|W|",w,"|coeffs|",
            JoinStringsWithSeparator(List(coeffs, x -> String(IntFFE(x))), ","),
            "\\n");
        od;
      od;
    fi;
  od;
od;

XM := 0;;
for i in [1..n] do
  XM := modules[i];
  socinc := SocleOfModuleInclusion(XM);
  socmod := Source(socinc);
  socbas := BasisVectors(Basis(socmod));
  m := Length(socbas);
  seen := [];
  for c in [1..2^m-1] do
    v := Zero(socmod);
    for k in [1..m] do
      if QuoInt(c, 2^(k-1)) mod 2 = 1 then
        v := v + socbas[k];
      fi;
    od;
    w := ImageElm(socinc, v);
    inc := SubRepresentationInclusion(XM, [w]);
    if Dimension(Source(inc)) = 1 then
      quot := Range(CoKernelProjection(inc));
      d := DecompString(quot);
      if not d in seen then
        Add(seen, d);
        Print("SIMPLEQUOT|X|",i,"|quot|",d,"\\n");
      fi;
    fi;
  od;
od;
QUIT;
'''


def fields(line):
    parts = line.strip().split("|")
    return dict(zip(parts[1::2], parts[2::2]))


def parse_decomp(value):
    if value == "-":
        return frozenset()
    return frozenset(int(p.split(":")[0]) - 1 for p in value.split(","))


class Fiber:
    """Concept-lattice machinery for one case from oracle tables."""

    def __init__(self, name, oracle, stored):
        self.name = name
        self.n = oracle["n"]
        self.full = (1 << self.n) - 1
        self.lens = oracle["lens"]
        self.trace = oracle["trace"]       # (qmask, x) -> summand frozenset
        self.rejectq = oracle["rejectq"]   # (smask, x) -> summand frozenset
        self.enddim = oracle["enddim"]
        self.radbasis = oracle["radbasis"]  # x -> list of GF(2) int-vectors (rad End coords)
        self.factor = oracle["factor"]      # (x, w) -> list of int-vectors
        self.LQ = sorted(
            int(k) for k in stored["partner_relation"]["phi_masks"]
        )
        self.LS = sorted(
            int(k) for k in stored["partner_relation"]["psi_masks"]
        )
        self.pairs = {(p["T_mask"], p["F_mask"]) for p in stored["pretorsion_pairs"]}
        self.middles = sorted({t & f for t, f in self.pairs})

    def joinQ(self, u):
        out = self.full
        for q in self.LQ:
            if q & u == u:
                out &= q
        return out

    def alpha(self, z, tmask):
        out = 0
        for x in range(self.n):
            if self.trace[(tmask, x)] <= set_bits(z):
                out |= 1 << x
        return out

    def beta(self, z, fmask):
        out = 0
        for x in range(self.n):
            if self.rejectq[(fmask, x)] <= set_bits(z):
                out |= 1 << x
        return out

    def is_zbrick(self, z, x):
        if z >> x & 1:
            return False
        # [Z](M,M) spanned by factor-through-W spaces, W in ind Z, plus
        # (if M in Gen/Cogen overlap...) never includes identity since M not in Z
        vecs = []
        for w in range(self.n):
            if z >> w & 1:
                vecs.extend(self.factor.get((x, w), []))
        span = gf2_span(vecs)
        rad = gf2_span(self.radbasis[x])
        # Z-brick <=> span([Z]) == span(rad End)  (subspace equality)
        return span == rad


def set_bits(mask):
    return {i for i in range(mask.bit_length()) if mask >> i & 1}


def gf2_span(vecs):
    basis = []
    for v in vecs:
        v = int(v)
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    # reduce to canonical form
    out = []
    for b in sorted(basis, reverse=True):
        for c in out:
            b = min(b, b ^ c)
        if b:
            out.append(b)
    return frozenset(out)


def run_case(name):
    stored = STORED[name]
    if name in D4_ARROWS:
        vertices, arrows, relations, binomials = 4, D4_ARROWS[name], (), ()
    else:
        c = CASES[name]
        vertices, arrows, relations, binomials = (
            c.vertices, c.arrows, c.relations, c.binomial_relations,
        )
    status, output = run_gap_program(
        gap_case_program(name, vertices, arrows, relations, binomials), 3000
    )
    if status != "ok":
        raise RuntimeError(f"{name}: GAP {status}\n{output[-3000:]}")

    n = None
    mods = []
    lens = []
    trace = {}
    rejectq = {}
    enddim = {}
    endiso = {}
    factor = {}
    simplequot = {}
    for line in output.splitlines():
        if line.startswith("CASE|"):
            n = int(fields(line)["modules"])
        elif line.startswith("MODULE|"):
            row = fields(line)
            mods.append((row["dim"], row["top"], row["soc"]))
            lens.append(int(row["len"]))
        elif line.startswith("TRACE|"):
            row = fields(line)
            trace[(int(row["class"]), int(row["X"]) - 1)] = parse_decomp(row["decomp"])
        elif line.startswith("REJECTQ|"):
            row = fields(line)
            rejectq[(int(row["class"]), int(row["X"]) - 1)] = parse_decomp(row["decomp"])
        elif line.startswith("ENDDIM|"):
            row = fields(line)
            enddim[int(row["X"]) - 1] = int(row["dim"])
        elif line.startswith("ENDEL|"):
            row = fields(line)
            endiso.setdefault(int(row["X"]) - 1, []).append(row["iso"] == "true")
        elif line.startswith("FACTOR|"):
            row = fields(line)
            key = (int(row["X"]) - 1, int(row["W"]) - 1)
            vec = 0
            for pos, c in enumerate(row["coeffs"].split(",")):
                if c.strip() == "1":
                    vec |= 1 << pos
            factor.setdefault(key, []).append(vec)
        elif line.startswith("SIMPLEQUOT|"):
            row = fields(line)
            simplequot.setdefault(int(row["X"]) - 1, []).append(parse_decomp(row["quot"]))

    for k, sm in enumerate(stored["modules"]):
        sig = (
            ",".join(str(a) for a in sm["dimension_vector"]),
            ",".join(str(a) for a in sm["top_vector"]),
            ",".join(str(a) for a in sm["socle_vector"]),
        )
        assert mods[k] == sig, f"{name}: module {k+1} signature mismatch"

    # radical basis of End(M): non-iso basis elements do NOT in general span
    # rad, but over GF(2) with local End: rad = set of non-iso ELEMENTS.
    # Compute rad basis by listing all GF(2) combinations of the End basis and
    # keeping the non-isos as a subspace.  Small dims make this exact: a
    # combination is iso iff ... we cannot compose in python, so instead use:
    # rad End = non-isos form an ideal = subspace of codim k (k = deg of
    # residue division algebra).  We only have iso flags for BASIS elements.
    # Safe exact route: enumerate subspace of non-isos as the span of non-iso
    # basis elements PLUS combinations -- needs multiplication.  Instead GAP
    # already tells us dim End and iso flags; we use the standard fact that
    # for indec M over GF(2) rad has codim k and the identity is a basis
    # element of HomOverAlgebra?  Not guaranteed.  To stay exact we handle
    # only the decidable cases and flag the rest:
    radbasis = {}
    undecided = []
    for x in range(n):
        flags = endiso[x]
        noniso = [k for k, ok in enumerate(flags) if not ok]
        if len(noniso) == enddim[x] - 1:
            # residue field GF(2); rad = span of non-iso basis elements iff
            # that span excludes all isos; codim-1 subspace: exact.
            radbasis[x] = [1 << k for k in noniso]
        else:
            undecided.append(x)
            radbasis[x] = None
    oracle = {
        "n": n, "lens": lens, "trace": trace, "rejectq": rejectq,
        "enddim": enddim, "factor": factor,
    }
    oracle["radbasis"] = radbasis
    fib = Fiber(name, oracle, stored)

    report = {
        "case": name, "n": n, "middles": len(fib.middles),
        "undecided_rad": [x + 1 for x in undecided],
        "fibers_checked": 0,
        "T1_fail": [], "T2_fail": [], "T3_fail": [], "T4_fail": [], "T6_fail": [], "T7_fail": [], "T8_fail": [],
        "survivor_classes": 0, "zbricks": 0,
    }

    fibers = {}
    for t, f in fib.pairs:
        fibers.setdefault(t & f, []).append((t, f))

    ls_set = set(fib.LS)
    for z, elems in sorted(fibers.items()):
        # the fiber is bounded (row 38); T+ = first half of its top
        tops = [p for p in elems
                if not any(q != p and p[0] & ~q[0] == 0 and q[1] & ~p[1] == 0
                           for q in elems)]
        bots = [p for p in elems
                if not any(q != p and q[0] & ~p[0] == 0 and p[1] & ~q[1] == 0
                           for q in elems)]
        assert len(tops) == 1 and len(bots) == 1, (name, z)
        tplus = tops[0][0]
        tminus = bots[0][0]
        cset = {t for t, _ in elems}
        report["fibers_checked"] += 1

        # single-module lifts j_M for M in ind(T+) \ ind(Z)
        lift = {}
        for m in range(n):
            if z >> m & 1 or not (tplus >> m & 1):
                continue
            am = fib.joinQ(z | (1 << m))
            assert am & ~tplus == 0, (name, z, m)
            fm = fib.alpha(z, am)
            assert fm in ls_set, (name, z, m)
            pm = fib.beta(z, fm)
            assert pm in cset, (name, z, m)
            lift[m] = (pm, fm)
        # classes: equal lifts
        classes = {}
        for m, lm in lift.items():
            classes.setdefault(lm, []).append(m)
        # survival: M not in K_M = join of strictly smaller lifts
        for lm, members in classes.items():
            pm, fm = lm
            smaller = [lift[nn][0] for nn in lift
                       if lift[nn] != lm and lift[nn][0] & ~pm == 0]
            u = z
            for s in smaller:
                u |= s
            # join of concepts: beta(alpha(joinQ(u)))  (first halves)
            ku = fib.joinQ(u)
            kf = fib.alpha(z, ku)
            km = fib.beta(z, kf)
            surviving = all(not (km >> m & 1) for m in members)
            # NB: survival is class-wide (M in K_M iff class regenerated);
            # check members agree:
            member_flags = {bool(km >> m & 1) for m in members}
            assert len(member_flags) == 1, (name, z, members)
            bricks = [m for m in members
                      if radbasis[m] is not None and fib.is_zbrick(z, m)]
            und = [m for m in members if radbasis[m] is None]
            if surviving:
                report["survivor_classes"] += 1
                if len(bricks) < 1 and not und:
                    report["T1_fail"].append({"z": z, "members": [m+1 for m in members]})
                minlen = min(fib.lens[m] for m in members)
                minmem = [m for m in members if fib.lens[m] == minlen]
                if len(minmem) > 1:
                    report["T2_fail"].append({"z": z, "members": [m+1 for m in members],
                                              "minlen_members": [m+1 for m in minmem]})
                # T7: claim (*) -- the minimal-length member is itself a
                # label candidate: t_{K_M}(M0) in Z
                for m0 in minmem:
                    if not fib.trace[(km, m0)] <= set_bits(z):
                        report["T7_fail"].append(
                            {"z": z, "members": [m+1 for m in members],
                             "minmem": m0 + 1,
                             "tK": sorted(q+1 for q in fib.trace[(km, m0)])})
                if not und and not all(m in bricks for m in minmem):
                    report["T3_fail"].append({"z": z, "members": [m+1 for m in members],
                                              "bricks": [b+1 for b in bricks],
                                              "lens": [fib.lens[m] for m in members]})
                # T6: relative brick label of the cover j_M > K_M:
                # among the candidates B in ind(P_M) \ ind(K_M) with
                # t_{K_M}(B) in Z there is a UNIQUE Z-brick, and every
                # candidate lies in the class (the latter is proved).
                labels = [b for b in range(n)
                          if (pm >> b & 1) and not (km >> b & 1)
                          and fib.trace[(km, b)] <= set_bits(z)]
                assert all(b in members for b in labels), (name, z, labels)
                if any(radbasis[b] is None for b in labels):
                    report["T6_fail"].append(
                        {"z": z, "members": [m+1 for m in members],
                         "undecided_labels": [b+1 for b in labels]})
                else:
                    label_bricks = [b for b in labels if fib.is_zbrick(z, b)]
                    if len(label_bricks) != 1:
                        report["T6_fail"].append(
                            {"z": z, "members": [m+1 for m in members],
                             "candidates": [b+1 for b in labels],
                             "candidate_zbricks": [b+1 for b in label_bricks]})
                    elif label_bricks != minmem:
                        report["T8_fail"].append(
                            {"z": z, "members": [m+1 for m in members],
                             "label": label_bricks[0] + 1,
                             "minmem": [m+1 for m in minmem]})
            else:
                # T4': a Z-brick member outside the fiber bottom should
                # imply survival
                outside = [b for b in bricks if not (tminus >> b & 1)]
                if outside:
                    report["T4_fail"].append({"z": z, "members": [m+1 for m in members],
                                              "bricks_outside_bottom": [b+1 for b in outside]})
        report["zbricks"] += sum(
            1 for m in range(n)
            if radbasis[m] is not None and fib.is_zbrick(z, m)
        )
    return report


def main():
    names = list(STORED)
    if len(sys.argv) > 1:
        names = sys.argv[1:]
    results = []
    for name in names:
        r = run_case(name)
        results.append(r)
        print(f"== {r['case']}: {r['fibers_checked']} fibers, "
              f"{r['survivor_classes']} survivor classes, {r['zbricks']} (Z,brick) pairs, "
              f"T1fail={len(r['T1_fail'])} T2fail={len(r['T2_fail'])} "
              f"T3fail={len(r['T3_fail'])} T4fail={len(r['T4_fail'])} T6fail={len(r['T6_fail'])} "
              f"undecided_rad={r['undecided_rad']}", flush=True)
        for key in ("T1_fail", "T2_fail", "T3_fail", "T4_fail", "T6_fail"):
            for w in r[key][:3]:
                print(f"   {key}: {w}")
    payload = {
        "schema": "pretorsion_relative_brick_probe_v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "conventions": {
            "field": "GF(2), QPA, SortModulesCanonical order matching the stored censuses",
            "zbrick": "M not in Z and [Z](M,M) = rad End(M) (End local, M indec)",
            "fiber": "all stored pretorsion pairs with fixed middle Z; lifts per row 43",
            "scope": "every fiber of every listed case",
        },
        "cases": results,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    MARKDOWN.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n")
    lines = [
        "# Relative brick labels in fixed-middle fibers: exact test",
        "",
        f"Generated: {payload['generated_at']}",
        "",
        f"Exact command: `{COMMAND}`",
        "",
        "| case | fibers | survivor classes | (Z,brick) pairs | T1 | T2' | T3 | T4' (converse; may fail) | T6' | T7 (*) | T8 |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in results:
        lines.append(
            f"| {r['case']} | {r['fibers_checked']} | {r['survivor_classes']} | "
            f"{r['zbricks']} | {len(r['T1_fail'])} | {len(r['T2_fail'])} | "
            f"{len(r['T3_fail'])} | {len(r['T4_fail'])} | {len(r['T6_fail'])} | "
            f"{len(r['T7_fail'])} | {len(r['T8_fail'])} |")
    for r in results:
        if (r["T1_fail"] or r["T2_fail"] or r["T3_fail"] or r["T6_fail"]
                or r["T7_fail"] or r["T8_fail"]):
            raise RuntimeError(f"labeling-direction failure in {r['case']}")
    lines += ["", "T1/T2'/T3/T6' (the labeling direction) must be and are 0",
              "everywhere.  T4' is the false converse: its witnesses",
              "(D4_2in, z masks 4 and 6, module 10) certify that a Z-brick",
              "outside the fiber bottom need not generate a surviving class.",
              "Details in the note of 2026-07-12 19:30."]
    MARKDOWN.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
