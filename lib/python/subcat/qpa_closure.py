"""QPA-backed exact closure machinery over GF(p), shared by OP experiments.

Provides:
  - gap_program(nv, arrows, mono, want_ar=False, p=2, bi=()): a GAP/QPA
    program enumerating ind A by AR knitting for A = GF(p)Q / <mono, bi>,
    emitting DV (dimension vectors), ISPROJ, optional AR data (TAU/MID/RADP)
    and IMG (hom-image rows, one per hom basis element per source basis
    vector, integer coefficients 0..p-1);
  - parse_gap(out): dict-structured parse of the above;
  - closure_families(n, dims, img): GF(2)-only fast enumeration of the
    quotient-closed (trace/Gen criterion, direct sums) and submodule-closed
    (joint-kernel criterion) families, as sets of frozensets;
  - Basis / minimal_masks / horn_profiles: exact GF(p) linear algebra and
    Horn-rule profile computation valid over ANY prime field.  The S side
    uses the dual-pairing reformulation: joint kernel of all homs z -> S
    is zero iff the hom COLUMN spaces jointly span F^(dim z).

History: extracted 2026-07-13 (claude independent OP campaign) from
experiments/op-invariance/{dqf_folded_interval_control, gfp_exact_op_probe}
after a third experiment needed them.  The GF(2) bit-packed census engine
(nonsb_op_test) remains the fast path for large GF(2) runs; THIS module is
the correctness path for odd characteristic and for family enumeration.

WARNING kept from the incident that motivated this module: never feed
GF(p>2) GAP output into GF(2) bit-packed linear algebra — the resulting
profiles are garbage and can even violate the D-duality identity
R_S(A) = R_Q(A^op).
"""
from __future__ import annotations

from collections import deque


# ------------------------------------------------------------------ GAP side


def gap_program(nv, arrows, mono, want_ar=False, p=2, bi=(), cap=60,
                want_rad=False):
    """arrows: list of (label, src, tgt) with 1-based vertex ints or names
    mapped by position; mono: list of arrow-label words (left-to-right
    composition, QPA's a*b); bi: list of (word_a, word_b) meaning
    word_a - word_b = 0."""
    arrow_spec = ",".join(f'[{s},{t},"{l}"]' for (l, s, t) in arrows)
    aidx = {l: nv + 1 + k for k, (l, s, t) in enumerate(arrows)}

    def elem(word):
        return "*".join(f"g[{aidx[x]}]" for x in word)

    rels = [elem(w) for w in mono]
    rels += [f"{elem(a)} - {elem(b)}" for (a, b) in bi]
    L = [
        f'Q := Quiver({nv}, [{arrow_spec}]);;',
        f"KQ := PathAlgebra(GF({p}), Q);;",
        "g := GeneratorsOfAlgebra(KQ);;",
    ]
    if rels:
        L += [
            f"rels := [{', '.join(rels)}];;",
            "gb := GBNPGroebnerBasis(rels, KQ);;",
            "I := Ideal(KQ, gb);;",
            "GroebnerBasis(I, gb);;",
            "A := KQ/I;;",
        ]
    else:
        L += ["A := KQ;;"]
    L += [
        "mods := ShallowCopy(IndecProjectiveModules(A));;",
        "addnew := function(N)",
        "  if Dimension(N) = 0 then return false; fi;",
        "  if ForAny(mods, X -> DimensionVector(X) = DimensionVector(N)",
        "        and IsomorphicModules(X, N)) then return false; fi;",
        "  Add(mods, N); return true;",
        "end;;",
        "for N in IndecInjectiveModules(A) do addnew(N); od;",
        "for N in SimpleModules(A) do addnew(N); od;",
        "changed := true;;",
        f"while changed and Length(mods) < {cap} do",
        "  changed := false;",
        "  k := 1;",
        f"  while k <= Length(mods) and Length(mods) < {cap} do",
        "    M := mods[k];",
        "    if not IsProjectiveModule(M) then",
        "      ass := AlmostSplitSequence(M);",
        "      if addnew(Source(ass[1])) then changed := true; fi;",
        "      for N in DecomposeModule(Range(ass[1])) do",
        "        if addnew(N) then changed := true; fi;",
        "      od;",
        "    fi;",
        "    if not IsInjectiveModule(M) then",
        "      if addnew(TrD(M)) then changed := true; fi;",
        "    fi;",
        "    k := k + 1;",
        "  od;",
        "od;",
        f'if Length(mods) >= {cap} then Print("CAPPED\\n"); fi;',
        'Print("NMOD ", Length(mods), "\\n");',
        "n := Length(mods);;",
        "dvs := List(mods, DimensionVector);;",
        "for m in [1..n] do",
        '  Print("DV ", m, " ",',
        '    JoinStringsWithSeparator(List(dvs[m], String), " "), "\\n");',
        "od;",
        "for m in [1..n] do",
        '  if IsProjectiveModule(mods[m]) then Print("ISPROJ ", m, "\\n"); fi;',
        "od;",
    ]
    if want_rad:
        L += [
            "for m in [1..n] do",
            "  r := RadicalOfModule(mods[m]);",
            "  if Dimension(r) > 0 then",
            "    h := RadicalOfModuleInclusion(mods[m]);",
            "    hm := MatricesOfPathAlgebraMatModuleHomomorphism(h);",
            "    dr := DimensionVector(Source(h)); dm := DimensionVector(mods[m]);",
            "    tot := Sum(dm); offs := []; acc := 0;",
            "    for i in [1..Length(dm)] do Add(offs, acc); acc := acc + dm[i]; od;",
            "    for i in [1..Length(dr)] do",
            "      if dr[i] > 0 then",
            "        for t in [1..dr[i]] do",
            "          vec := ListWithIdenticalEntries(tot, 0);",
            "          if dm[i] > 0 then for c in [1..dm[i]] do",
            "            vec[offs[i]+c] := IntFFE(hm[i][t][c]); od; fi;",
            '          Print("RADV ", m, " ",',
            '            JoinStringsWithSeparator(List(vec, String), " "), "\\n");',
            "        od; fi; od;",
            "  fi;",
            "od;",
        ]
    if want_ar:
        L += [
            "for m in [1..n] do",
            "  if not IsProjectiveModule(mods[m]) then",
            "    ass := AlmostSplitSequence(mods[m]);",
            "    tv := DimensionVector(Source(ass[1]));",
            '    Print("TAU ", m, " ",',
            '      JoinStringsWithSeparator(List(tv, String), " "), "\\n");',
            "    for N in DecomposeModule(Range(ass[1])) do",
            '      Print("MID ", m, " ",',
            '        JoinStringsWithSeparator(List(DimensionVector(N), String), " "), "\\n");',
            "    od;",
            "  else",
            "    r := RadicalOfModule(mods[m]);",
            "    if Dimension(r) > 0 then",
            "      for N in DecomposeModule(r) do",
            '        Print("RADP ", m, " ",',
            '          JoinStringsWithSeparator(List(DimensionVector(N), String), " "), "\\n");',
            "      od;",
            "    fi;",
            "  fi;",
            "od;",
        ]
    L += [
        "for m in [1..n] do for z in [1..n] do",
        "  for h in HomOverAlgebra(mods[m], mods[z]) do",
        "    hm := MatricesOfPathAlgebraMatModuleHomomorphism(h);",
        "    dm := dvs[m]; dz := dvs[z]; tot := Sum(dz);",
        "    offs := []; acc := 0;",
        "    for i in [1..Length(dz)] do Add(offs, acc); acc := acc + dz[i]; od;",
        "    for i in [1..Length(dm)] do",
        "      if dm[i] > 0 then",
        "        for t in [1..dm[i]] do",
        "          vec := ListWithIdenticalEntries(tot, 0);",
        "          if dz[i] > 0 then for c in [1..dz[i]] do",
        "            vec[offs[i]+c] := IntFFE(hm[i][t][c]); od; fi;",
        '          Print("IMG ", m, " ", z, " ",',
        '            JoinStringsWithSeparator(List(vec, String), " "), "\\n");',
        "        od; fi; od; od; od; od;",
    ]
    return 'LoadPackage("qpa");;\n' + "\n".join(L) + "\nQUIT;"


def gap_program_cfg(cfg, want_ar=False, p=2, cap=60, want_rad=False):
    """Adapter for nonsb_op_test-style cfg dicts (named vertices)."""
    verts = cfg["vertices"]
    vidx = {v: k + 1 for k, v in enumerate(verts)}
    arrows = [(l, vidx[s], vidx[t]) for (l, s, t) in cfg["arrows"]]
    return gap_program(len(verts), arrows, cfg.get("mono", []),
                       want_ar=want_ar, p=p, bi=cfg.get("bi", []), cap=cap,
                       want_rad=want_rad)


def parse_gap(out):
    """Return (dvs, isproj, tau, mid, radp, img); indices 0-based."""
    dvs, isproj, tau, mid, radp = {}, set(), {}, [], []
    img = {}
    for line in out.splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "DV":
            dvs[int(parts[1]) - 1] = tuple(int(x) for x in parts[2:])
        elif parts[0] == "ISPROJ":
            isproj.add(int(parts[1]) - 1)
        elif parts[0] == "TAU":
            tau[int(parts[1]) - 1] = tuple(int(x) for x in parts[2:])
        elif parts[0] == "MID":
            mid.append((int(parts[1]) - 1, tuple(int(x) for x in parts[2:])))
        elif parts[0] == "RADP":
            radp.append((int(parts[1]) - 1, tuple(int(x) for x in parts[2:])))
        elif parts[0] == "IMG":
            key = (int(parts[1]) - 1, int(parts[2]) - 1)
            img.setdefault(key, []).append(tuple(int(x) for x in parts[3:]))
    return dvs, isproj, tau, mid, radp, img


def parse_radv(out):
    """Radical bases emitted under want_rad=True: dict module -> rows
    (each row = a basis vector of rad M in M's stacked coordinates).
    Separate from parse_gap to keep its 6-tuple API stable (other live
    sessions consume it)."""
    radv = {}
    for line in out.splitlines():
        parts = line.split()
        if parts and parts[0] == "RADV":
            radv.setdefault(int(parts[1]) - 1, []).append(
                tuple(int(x) for x in parts[2:]))
    return radv


# ------------------------------------------------- GF(2) family enumeration


def _row_space_gf2(rows):
    basis = []
    for r in rows:
        x = 0
        for j, v in enumerate(r):
            if v % 2:
                x |= 1 << j
        for b in basis:
            x = min(x, x ^ b)
        if x:
            basis.append(x)
            basis.sort(reverse=True)
    return basis


def closure_families(n, dims, img):
    """GF(2) only.  Return (LQ, LS) as sets of frozensets of module indices."""

    def cl_Q(C):
        C = set(C)
        changed = True
        while changed:
            changed = False
            for z in range(n):
                if z in C:
                    continue
                rows = []
                for m in C:
                    rows.extend(img.get((m, z), []))
                if len(_row_space_gf2(rows)) == dims[z]:
                    C.add(z)
                    changed = True
        return frozenset(C)

    def cl_S(C):
        C = set(C)
        changed = True
        while changed:
            changed = False
            for z in range(n):
                if z in C:
                    continue
                mats = []
                for m in C:
                    rows = img.get((z, m), [])
                    nh = len(rows) // dims[z] if dims[z] else 0
                    for h in range(nh):
                        mats.append(rows[h * dims[z]:(h + 1) * dims[z]])
                if not mats:
                    continue
                stacked = []
                for i in range(dims[z]):
                    row = []
                    for mat in mats:
                        row.extend(mat[i])
                    stacked.append(row)
                if len(_row_space_gf2(stacked)) == dims[z]:
                    C.add(z)
                    changed = True
        return frozenset(C)

    def family(cl):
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
        return fam

    return family(cl_Q), family(cl_S)


# ------------------------------------------------------ exact GF(p) algebra


class Basis:
    """Row-echelon basis over GF(p); each stored row has zeros before its
    pivot and leading coefficient 1; new vectors are reduced against pivots
    in increasing order."""

    def __init__(self, p, width):
        self.p = p
        self.width = width
        self.rows = {}

    def reduce(self, vec):
        p = self.p
        v = list(vec)
        for piv, row in sorted(self.rows.items()):
            c = v[piv] % p
            if c:
                v = [(a - c * b) % p for a, b in zip(v, row)]
        return v

    def add(self, vec):
        p = self.p
        v = self.reduce(vec)
        for i, c in enumerate(v):
            if c % p:
                inv = pow(c, p - 2, p)
                self.rows[i] = tuple((a * inv) % p for a in v)
                return True
        return False

    def rank(self):
        return len(self.rows)


def span_rank(p, width, row_lists):
    b = Basis(p, width)
    for rows in row_lists:
        for r in rows:
            b.add(r)
    return b.rank()


def minimal_masks(p, width, contribs):
    """contribs: list of (index, rows).  Minimal index-sets (bitmasks) whose
    combined rows span F^width.  In a minimal cover every element strictly
    increases the prefix span (else it is redundant), so DFS with strict
    rank increase finds all minimal covers; spanning-but-non-minimal leaves
    are rejected by the necessity check."""
    items = [(i, rows) for (i, rows) in contribs if rows]
    if span_rank(p, width, [rows for _, rows in items]) < width:
        return []
    masks = []
    n_items = len(items)

    def rec(start, chosen, acc_rows, rank):
        if rank == width:
            for i in list(chosen):
                others = [rows for (j, rows) in items if j in chosen and j != i]
                if span_rank(p, width, others) == width:
                    return
            mask = 0
            for i in chosen:
                mask |= 1 << i
            masks.append(mask)
            return
        for k in range(start, n_items):
            idx, rows = items[k]
            new_rows = acc_rows + list(rows)
            new_rank = span_rank(p, width, [new_rows])
            if new_rank > rank:
                rec(k + 1, chosen + [idx], new_rows, new_rank)

    rec(0, [], [], 0)
    return [m for m in masks
            if not any(o != m and (o & m) == o for o in masks)]


def horn_profiles(p, img, dims):
    """Exact GF(p) triple-profile core: returns (profile_Q, profile_S)."""
    n = len(dims)

    def transpose_cols(rows, dimz):
        cols = []
        nh = len(rows) // dimz if dimz else 0
        for h in range(nh):
            block = rows[h * dimz:(h + 1) * dimz]
            width_m = len(block[0]) if block else 0
            for c in range(width_m):
                cols.append([block[t][c] for t in range(dimz)])
        return cols

    fac_rules, sub_rules = {}, {}
    for z in range(n):
        contribs_q, contribs_s = [], []
        for m in range(n):
            if m == z:
                continue
            contribs_q.append((m, img.get((m, z), [])))
            contribs_s.append((m, transpose_cols(img.get((z, m), []), dims[z])))
        fac_rules[z] = minimal_masks(p, dims[z], contribs_q)
        sub_rules[z] = minimal_masks(p, dims[z], contribs_s)

    def close_fn(rules):
        def close(C):
            changed = True
            while changed:
                changed = False
                for z in range(n):
                    if C & (1 << z):
                        continue
                    for mask in rules[z]:
                        if (mask & C) == mask:
                            C |= 1 << z
                            changed = True
                            break
            return C
        return close

    def family_profile(close):
        bot = close(0)
        fam = {bot}
        dq = deque([bot])
        while dq:
            C = dq.popleft()
            for z in range(n):
                if C & (1 << z):
                    continue
                D = close(C | (1 << z))
                if D not in fam:
                    fam.add(D)
                    dq.append(D)
        poly = [0] * (n + 1)
        for C in fam:
            poly[C.bit_count()] += 1
        return poly

    return family_profile(close_fn(fac_rules)), family_profile(close_fn(sub_rules))
