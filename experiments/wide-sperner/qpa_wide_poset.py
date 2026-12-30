"""QPA wide-subcategory Sperner pipeline for representation-finite algebras.

Thread: wide-sperner (compute engineer, campaign 2026-07-11). This EXTENDS the
refute arm of the wide(Lambda) strongly-Sperner conjecture beyond special
biserial algebras: it takes an arbitrary REPRESENTATION-FINITE bound quiver
algebra (given by a quiver + relations over GF(2)), enumerates every
indecomposable by AR-knitting in QPA, finds the bricks and semibricks, builds
the poset wide(Lambda) of wide subcategories ordered by inclusion, and hands
it to the repo's exact strongly-Sperner checker (subcat.sperner).

Conventions
-----------
* wide(Lambda) is ordered by inclusion of indecomposable sets.
* bricks = indecomposable M whose endomorphism algebra is a division ring;
  over a finite field End(M) is local so this is
  Dimension(RadicalOfAlgebra(EndOverAlgebra(M))) = 0.
* semibrick = a set of pairwise Hom-orthogonal bricks
  (Hom(X,Y)=Hom(Y,X)=0 for X!=Y in the set), size <= #simples.
* Wide subcategory of a semibrick S (Asai's bijection; valid because
  rep-finite => brick-finite => tau-tilting-finite):
      Wide(S) = T(S) cap F(S),
  the smallest torsion class containing S intersected with the smallest
  torsion-free class containing S. Both are computed via the brick-perp
  identity used by the pre-reset code ("fd_style_semibrick_wides"):
      RB(S) = { brick B : Hom(S, B) = 0 }               (S^perp cap bricks)
      T(S)  = { indec M : Hom(M, B) = 0  for all B in RB(S) }
      LB(S) = { brick B : Hom(B, S) = 0 }               (^perp S cap bricks)
      F(S)  = { indec M : Hom(B, M) = 0  for all B in LB(S) }
      Wide(S) = T(S) cap F(S).
  A torsion(-free) class is detected by the bricks it contains, so RB/LB
  suffice; this reproduces the gate values verbatim (see module docstring
  of the gate runner). The map S -> Wide(S) is a bijection onto wides, so
  each wide has a well-defined rank |S|; gradedness of the inclusion poset
  with rank(Wide(S)) = |S| is asserted.
* rep-finiteness is CERTIFIED by AR-knitting termination below the cap; a
  case that hits the cap is reported ABORTED_LIMIT and skipped.

Not imported anywhere: this is a one-off experiment driver (per AGENTS.md).
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from dataclasses import dataclass, field
from itertools import combinations, product
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))

from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402
from subcat import sperner  # noqa: E402

WIDE_POSET_G = REPO_ROOT / "lib" / "gap" / "wide_poset.g"
DATA_DIR = REPO_ROOT / "data" / "wide-sperner"
RESULTS_DIR = REPO_ROOT / "results" / "wide-sperner"


# ---------------------------------------------------------------------------
# algebra configuration
# ---------------------------------------------------------------------------

@dataclass
class Algebra:
    case: str
    vertices: int
    arrows: list[tuple[int, int, str]]           # (source, target, label), 1-based
    mono: list[list[str]] = field(default_factory=list)   # monomial relations
    bi: list[tuple[list[str], list[str]]] = field(default_factory=list)  # binomial
    cap: int = 400

    def arrow_labels(self) -> list[str]:
        return [label for (_s, _t, label) in self.arrows]

    def label_key(self) -> str:
        arr = ",".join(f"{s}->{t}:{lab}" for (s, t, lab) in self.arrows)
        rel = ";".join("".join(w) for w in self.mono)
        rel += "|" + ";".join("".join(a) + "=" + "".join(b) for (a, b) in self.bi)
        return f"V{self.vertices} [{arr}] rel[{rel}]"


def gap_program(alg: Algebra) -> str:
    nv = alg.vertices
    arrow_spec = ",".join(
        f'[{s},{t},"{lab}"]' for (s, t, lab) in alg.arrows
    )
    # QPA GeneratorsOfAlgebra(KQ): the nv trivial paths (vertices) first, then
    # the arrows in order; mirror nonsb_op_test.gap_program exactly.
    aidx = {lab: nv + 1 + k for k, (_s, _t, lab) in enumerate(alg.arrows)}

    def elem(word: list[str]) -> str:
        return "*".join(f"g[{aidx[x]}]" for x in word)

    rels = [elem(w) for w in alg.mono]
    rels += [f"{elem(a)} - {elem(b)}" for (a, b) in alg.bi]

    lines = [
        'LoadPackage("qpa");;',
        # widen the output so GAP does not wrap emitted lines (belt-and-braces;
        # the emitter also keeps every line short by design)
        "SizeScreen([4096, 40]);;",
        f'Read("{WIDE_POSET_G}");;',
        f"Q := Quiver({nv}, [{arrow_spec}]);;",
        "KQ := PathAlgebra(GF(2), Q);;",
        "g := GeneratorsOfAlgebra(KQ);;",
    ]
    if rels:
        lines += [
            f"rels := [{', '.join(rels)}];;",
            "gb := GBNPGroebnerBasis(rels, KQ);;",
            "I := Ideal(KQ, gb);;",
            "GroebnerBasis(I, gb);;",
            "A := KQ/I;;",
        ]
    else:
        lines += ["A := KQ;;"]
    lines += [
        "if not IsFiniteDimensional(A) then",
        '  Print("NOTFD\\n");',
        "else",
        f'  EmitWidePosetData(A, "{alg.case}", {alg.cap});',
        "fi;",
        "QUIT;",
    ]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# GAP output parsing
# ---------------------------------------------------------------------------

@dataclass
class KnitResult:
    module_count: int
    dim_vectors: list[list[int]]
    is_brick: list[bool]
    hom_nonzero: list[set[int]]   # hom_nonzero[i] = { j : Hom(mod_i, mod_j) != 0 }
    capped: bool
    not_finite_dimensional: bool


def parse_gap(text: str) -> KnitResult:
    if "NOTFD" in text:
        return KnitResult(0, [], [], [], False, True)
    n = None
    dim_vectors: dict[int, list[int]] = {}
    is_brick: dict[int, bool] = {}
    hom: dict[int, set[int]] = {}
    capped = False
    for raw in text.splitlines():
        line = raw.rstrip("\n")
        if not line:
            continue
        parts = line.split("\t")
        tag = parts[0]
        if tag == "CAPPED":
            capped = True
        elif tag == "NMOD":
            n = int(parts[1])
        elif tag == "DV":
            i = int(parts[1])
            dim_vectors[i] = [int(x) for x in parts[2].split(",")] if parts[2] else []
        elif tag == "BRICK":
            is_brick[int(parts[1])] = parts[2] == "1"
        elif tag == "HOM":
            i = int(parts[1])
            j = int(parts[2])
            hom.setdefault(i, set()).add(j - 1)  # store 0-based columns
    if n is None:
        raise ValueError(f"GAP output missing NMOD; tail:\n{text[-800:]}")
    dvs = [dim_vectors[i] for i in range(1, n + 1)]
    bricks = [is_brick[i] for i in range(1, n + 1)]
    homs = [hom.get(i, set()) for i in range(1, n + 1)]
    return KnitResult(n, dvs, bricks, homs, capped, False)


# ---------------------------------------------------------------------------
# semibricks, wide closure, poset
# ---------------------------------------------------------------------------

def enumerate_semibricks(bricks: list[int], hom_nonzero: list[set[int]],
                         max_size: int) -> list[tuple[int, ...]]:
    """All pairwise Hom-orthogonal subsets of the brick set, size 0..max_size."""
    def orthogonal(a: int, b: int) -> bool:
        return (b not in hom_nonzero[a]) and (a not in hom_nonzero[b])

    adj = {b: {c for c in bricks if c != b and orthogonal(b, c)} for b in bricks}
    result: list[tuple[int, ...]] = [()]
    # recursive clique growth over bricks sorted ascending
    order = sorted(bricks)

    def grow(current: tuple[int, ...], candidates: list[int]) -> None:
        for idx, v in enumerate(candidates):
            new_clique = current + (v,)
            result.append(new_clique)
            if len(new_clique) < max_size:
                nxt = [w for w in candidates[idx + 1:] if w in adj[v]]
                grow(new_clique, nxt)

    grow((), order)
    return result


def wide_of_semibrick(semibrick: tuple[int, ...], n_ind: int,
                      bricks: list[int], hom_nonzero: list[set[int]]) -> int:
    """Bitmask over indecs of Wide(S) = T(S) cap F(S) via brick-perp closures."""
    S = set(semibrick)
    # RB(S) = { brick B : Hom(x, B) = 0 for all x in S }
    rb = [b for b in bricks if all(b not in hom_nonzero[x] for x in S)]
    # T(S) = { M : Hom(M, B) = 0 for all B in RB }
    rb_set = set(rb)
    tor = 0
    for m in range(n_ind):
        if not (hom_nonzero[m] & rb_set):
            tor |= 1 << m
    # LB(S) = { brick B : Hom(B, x) = 0 for all x in S }
    lb = [b for b in bricks if all(x not in hom_nonzero[b] for x in S)]
    # F(S) = { M : Hom(B, M) = 0 for all B in LB }
    torf = 0
    for m in range(n_ind):
        if all(m not in hom_nonzero[b] for b in lb):
            torf |= 1 << m
    return tor & torf


def bitmask_to_indices(mask: int) -> list[int]:
    out = []
    i = 0
    while mask:
        if mask & 1:
            out.append(i)
        mask >>= 1
        i += 1
    return out


@dataclass
class Poset:
    n: int                              # number of wides
    masks: list[int]                    # indec-set bitmask per wide node
    rank: list[int]                     # semibrick size per wide node
    semibricks: list[tuple[int, ...]]   # generating semibrick per wide node
    relations: list[tuple[int, int]]    # strict inclusions (a<b)


def build_poset(semibrick_wides: list[tuple[tuple[int, ...], int]]) -> Poset:
    """semibrick_wides: list of (semibrick, wide_mask). Assert the map is a
    bijection, then order wides by inclusion of indec-sets."""
    mask_to_node: dict[int, int] = {}
    masks: list[int] = []
    ranks: list[int] = []
    sbs: list[tuple[int, ...]] = []
    for sb, mask in semibrick_wides:
        if mask in mask_to_node:
            prior = mask_to_node[mask]
            raise AssertionError(
                f"two semibricks share a wide (Asai bijection violated): "
                f"{sbs[prior]} and {sb} -> mask {mask}"
            )
        mask_to_node[mask] = len(masks)
        masks.append(mask)
        ranks.append(len(sb))
        sbs.append(sb)
    n = len(masks)
    relations: list[tuple[int, int]] = []
    for a in range(n):
        for b in range(n):
            if a != b and (masks[a] & ~masks[b]) == 0:  # W_a subset W_b
                relations.append((a, b))
    return Poset(n, masks, ranks, sbs, relations)


# ---------------------------------------------------------------------------
# atom / coatom bipartite matching (for the n=3 matching criterion, G3)
# ---------------------------------------------------------------------------

def atoms_coatoms(poset: Poset) -> tuple[list[int], list[int], int, int]:
    """Return (atom nodes, coatom nodes, top rank) and max bipartite matching
    of the atom-coatom containment graph (atom subset coatom)."""
    max_rank = max(poset.rank) if poset.rank else 0
    atoms = [i for i in range(poset.n) if poset.rank[i] == 1]
    coatoms = [i for i in range(poset.n) if poset.rank[i] == max_rank - 1]
    # bipartite adjacency: atom a ~ coatom c iff W_a subset W_c
    adj: list[list[int]] = [[] for _ in range(len(atoms))]
    for ai, a in enumerate(atoms):
        for ci, c in enumerate(coatoms):
            if (poset.masks[a] & ~poset.masks[c]) == 0:
                adj[ai].append(ci)
    match_c = [-1] * len(coatoms)

    def try_aug(a: int, seen: list[bool]) -> bool:
        for c in adj[a]:
            if not seen[c]:
                seen[c] = True
                if match_c[c] == -1 or try_aug(match_c[c], seen):
                    match_c[c] = a
                    return True
        return False

    matching = 0
    for a in range(len(atoms)):
        seen = [False] * len(coatoms)
        if try_aug(a, seen):
            matching += 1
    return atoms, coatoms, len(atoms), matching


# ---------------------------------------------------------------------------
# main analysis of one algebra
# ---------------------------------------------------------------------------

def analyze(alg: Algebra, timeout_seconds: int = 400,
            verbose: bool = False) -> dict:
    t0 = time.perf_counter()
    program = gap_program(alg)
    status, out = run_gap_program(program, timeout_seconds)
    gap_secs = time.perf_counter() - t0
    if status != "ok":
        return {
            "case": alg.case, "algebra_key": alg.label_key(),
            "status": status.upper(), "gap_status": status,
            "gap_tail": out[-800:], "gap_seconds": round(gap_secs, 2),
        }
    kr = parse_gap(out)
    if kr.not_finite_dimensional:
        return {"case": alg.case, "algebra_key": alg.label_key(),
                "status": "NOT_FINITE_DIMENSIONAL"}
    if kr.capped:
        return {"case": alg.case, "algebra_key": alg.label_key(),
                "status": "ABORTED_LIMIT", "cap": alg.cap,
                "module_count_at_cap": kr.module_count}

    n_ind = kr.module_count
    bricks = [i for i in range(n_ind) if kr.is_brick[i]]
    brick_dim_vectors = [kr.dim_vectors[i] for i in bricks]

    # sanity: every simple must be a brick
    simple_indices = [i for i in range(n_ind) if sum(kr.dim_vectors[i]) == 1]
    simples_all_bricks = all(kr.is_brick[i] for i in simple_indices)

    semibricks = enumerate_semibricks(bricks, kr.hom_nonzero, alg.vertices)
    sb_wides: list[tuple[tuple[int, ...], int]] = []
    for sb in semibricks:
        mask = wide_of_semibrick(sb, n_ind, bricks, kr.hom_nonzero)
        sb_wides.append((sb, mask))

    poset = build_poset(sb_wides)
    report = sperner.strongly_sperner_report(poset.n, poset.relations)

    # rank of Wide(S) in the inclusion poset must equal |S|
    rank_by_path, whitney, graded = sperner.ranks_and_whitney(
        poset.n, sperner.normalize_relations(poset.n, poset.relations))
    rank_matches_semibrick = all(
        rank_by_path[i] == poset.rank[i] for i in range(poset.n))
    whitney_by_sb = [0] * (max(poset.rank) + 1 if poset.rank else 1)
    for r in poset.rank:
        whitney_by_sb[r] += 1
    whitney_symmetric = whitney_by_sb == whitney_by_sb[::-1]

    atoms, coatoms, n_atoms, max_matching = atoms_coatoms(poset)

    total_secs = time.perf_counter() - t0
    result = {
        "case": alg.case,
        "algebra_key": alg.label_key(),
        "status": "OK",
        "vertices": alg.vertices,
        "arrows": [{"source": s, "target": t, "name": lab}
                   for (s, t, lab) in alg.arrows],
        "monomial_relations": ["".join(w) for w in alg.mono],
        "binomial_relations": ["".join(a) + "=" + "".join(b) for (a, b) in alg.bi],
        "rep_finite_certified": True,
        "cap": alg.cap,
        "indec_count": n_ind,
        "brick_count": len(bricks),
        "brick_indices": bricks,
        "brick_dim_vectors": brick_dim_vectors,
        "simples_all_bricks": simples_all_bricks,
        "semibrick_count": len(semibricks),
        "semibricks": [list(sb) for sb in semibricks],
        "wide_count": poset.n,
        "wides_as_indec_sets": [bitmask_to_indices(m) for m in poset.masks],
        "wide_ranks": poset.rank,
        "whitney_by_semibrick_rank": whitney_by_sb,
        "whitney_from_poset": whitney,
        "whitney_symmetric": whitney_symmetric,
        "poset_graded": graded,
        "rank_equals_semibrick_size": rank_matches_semibrick,
        "strongly_sperner": report["strongly_sperner"],
        "sperner_rows": report["rows"],
        "sperner_failures": report["failures"],
        "n_atoms": n_atoms,
        "n_coatoms": len(coatoms),
        "atom_coatom_max_matching": max_matching,
        "atom_coatom_perfect_matching": (n_atoms == len(coatoms) == max_matching),
        "gap_seconds": round(gap_secs, 2),
        "total_seconds": round(total_secs, 2),
    }
    if verbose:
        print(f"[{alg.case}] indecs={n_ind} bricks={len(bricks)} "
              f"wides={poset.n} whitney={whitney_by_sb} "
              f"sperner={report['strongly_sperner']} "
              f"graded={graded} rank_ok={rank_matches_semibrick} "
              f"match={max_matching}/{n_atoms}v{len(coatoms)} "
              f"({total_secs:.1f}s)", file=sys.stderr)
    return result


# ---------------------------------------------------------------------------
# gate algebras
# ---------------------------------------------------------------------------

def rad2_relations(arrows: list[tuple[int, int, str]]) -> list[list[str]]:
    """All length-2 composable paths -> monomial relations (rad^2 = 0)."""
    rels = []
    for (s1, t1, l1) in arrows:
        for (s2, t2, l2) in arrows:
            if t1 == s2:
                rels.append([l1, l2])
    return rels


def gate_algebras() -> list[Algebra]:
    gates: list[Algebra] = []
    # G1: hereditary A3 linear 1->2->3
    gates.append(Algebra(
        case="G1_A3_linear",
        vertices=3,
        arrows=[(1, 2, "a"), (2, 3, "b")],
    ))
    # G2: hereditary D4, star with source at center (4->1,4->2,4->3)
    gates.append(Algebra(
        case="G2_D4_star",
        vertices=4,
        arrows=[(4, 1, "a"), (4, 2, "b"), (4, 3, "c")],
    ))
    # G3: rad^2-zero worked example: arrows 1->2,2->1,2->3,3->2,3->1, rad^2=0
    g3_arrows = [(1, 2, "a"), (2, 1, "b"), (2, 3, "c"), (3, 2, "d"), (3, 1, "e")]
    gates.append(Algebra(
        case="G3_rad2_worked",
        vertices=3,
        arrows=g3_arrows,
        mono=rad2_relations(g3_arrows),
    ))
    # G4: non-SB non-hereditary rep-finite smoke test:
    # 1->2,1->3,1->4, 2->5 with relation (1->2->5)=0.
    g4_arrows = [(1, 2, "a"), (1, 3, "b"), (1, 4, "c"), (2, 5, "d")]
    gates.append(Algebra(
        case="G4_star_tail_rel",
        vertices=5,
        arrows=g4_arrows,
        mono=[["a", "d"]],
    ))
    return gates


def run_gates(verbose: bool = True) -> list[dict]:
    results = []
    for alg in gate_algebras():
        results.append(analyze(alg, verbose=verbose))
    return results


# ---------------------------------------------------------------------------
# rad^2-zero sweep generation
# ---------------------------------------------------------------------------

def separated_quiver_dynkin(vertices: int,
                            arrows: list[tuple[int, int, str]]) -> tuple[bool, str]:
    """rep-finite rad^2-zero iff the separated quiver is a disjoint union of
    Dynkin diagrams. Separated quiver: vertices {1..v} cup {1'..v'}; an arrow
    i->j becomes an (undirected) edge i -- j'. Rep-finite (radical square zero)
    iff the UNDERLYING GRAPH of this bipartite quiver is a disjoint union of
    ADE Dynkin diagrams (Gabriel / Auslander-Reiten-Smalo). Multiple edges or
    any cycle => not Dynkin."""
    # bipartite undirected graph on 2*vertices nodes: left i (0..v-1),
    # right j' (v..2v-1); edge for each arrow i->j : left(i)--right(j)
    v = vertices
    edges: list[tuple[int, int]] = []
    for (s, t, _l) in arrows:
        edges.append((s - 1, v + (t - 1)))
    return graph_is_disjoint_dynkin(2 * v, edges)


def graph_is_disjoint_dynkin(n: int, edges: list[tuple[int, int]]) -> tuple[bool, str]:
    """Test whether the simple undirected multigraph on n nodes is a disjoint
    union of ADE Dynkin diagrams (ignoring isolated vertices)."""
    from collections import Counter
    multi = Counter(frozenset(e) if e[0] != e[1] else None for e in edges)
    if None in multi:
        return False, "loop"
    for e, c in multi.items():
        if c >= 2:
            return False, "multi_edge"
    adj: dict[int, list[int]] = {i: [] for i in range(n)}
    for (a, b) in edges:
        adj[a].append(b)
        adj[b].append(a)
    seen = [False] * n
    for start in range(n):
        if seen[start] or not adj[start]:
            seen[start] = True
            continue
        # BFS component
        comp = []
        stack = [start]
        seen[start] = True
        edge_count = 0
        while stack:
            u = stack.pop()
            comp.append(u)
            for w in adj[u]:
                edge_count += 1
                if not seen[w]:
                    seen[w] = True
                    stack.append(w)
        edge_count //= 2
        ok, why = component_is_dynkin(comp, adj, edge_count)
        if not ok:
            return False, why
    return True, "disjoint_dynkin"


def component_is_dynkin(comp: list[int], adj: dict[int, list[int]],
                        edge_count: int) -> tuple[bool, str]:
    m = len(comp)
    if edge_count != m - 1:
        return False, "has_cycle"          # tree iff edges = nodes-1
    degs = sorted(len(adj[u]) for u in comp)
    max_deg = degs[-1]
    if max_deg > 3:
        return False, "degree_gt_3"        # no ADE vertex has degree > 3
    branch = sum(1 for u in comp if len(adj[u]) == 3)
    if branch == 0:
        return True, "A_n"                 # path
    if branch > 1:
        return False, "two_branch_nodes"   # not D/E (single branch node)
    # exactly one degree-3 node: D_n or E_6/7/8 => three legs off the node
    node = next(u for u in comp if len(adj[u]) == 3)
    leg_lengths = sorted(_leg_length(node, w, adj) for w in adj[node])
    a, b, c = leg_lengths
    if a == 1 and b == 1:
        return True, f"D_{m}"              # two legs of length 1 => D_n
    # E-type: legs (1,2,2)=E6, (1,2,3)=E7, (1,2,4)=E8
    if (a, b, c) in {(1, 2, 2), (1, 2, 3), (1, 2, 4)}:
        return True, {(1, 2, 2): "E_6", (1, 2, 3): "E_7", (1, 2, 4): "E_8"}[(a, b, c)]
    return False, f"legs_{a}_{b}_{c}"


def _leg_length(node: int, first: int, adj: dict[int, list[int]]) -> int:
    """Length (in edges) of the leg starting node->first in a tree with one
    branch node."""
    length = 1
    prev = node
    cur = first
    while True:
        nxt = [w for w in adj[cur] if w != prev]
        if len(nxt) != 1:
            break
        prev, cur = cur, nxt[0]
        length += 1
    return length


def canonical_arrow_multiset_key(vertices: int,
                                 arrows: list[tuple[int, int, str]]) -> tuple:
    """Isomorphism-invariant key: multiset of (source,target) up to relabeling
    the vertices. Brute force over permutations (vertices <= 4)."""
    from itertools import permutations
    base = [(s, t) for (s, t, _l) in arrows]
    best = None
    for perm in permutations(range(1, vertices + 1)):
        pm = {i + 1: perm[i] for i in range(vertices)}
        relabeled = tuple(sorted((pm[s], pm[t]) for (s, t) in base))
        if best is None or relabeled < best:
            best = relabeled
    return best


def is_connected_quiver(vertices: int,
                        arrows: list[tuple[int, int, str]]) -> bool:
    if vertices <= 1:
        return True
    adj: dict[int, set[int]] = {i: set() for i in range(1, vertices + 1)}
    for (s, t, _l) in arrows:
        adj[s].add(t)
        adj[t].add(s)
    seen = {1}
    stack = [1]
    while stack:
        u = stack.pop()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return len(seen) == vertices


def generate_rad2zero_quivers(vertices: int, max_arrows: int,
                              allow_loops: bool = False) -> list[Algebra]:
    """All connected rad^2-zero quivers on `vertices` vertices with between 1
    and max_arrows arrows, no parallel arrows (breaks tau-tf), loops excluded
    by default, deduped up to iso, pre-filtered to rep-finite by the separated
    -quiver Dynkin test."""
    # candidate directed edges (ordered pairs), excluding parallel/loops
    pairs = []
    for s in range(1, vertices + 1):
        for t in range(1, vertices + 1):
            if s == t and not allow_loops:
                continue
            pairs.append((s, t))
    seen_keys: set[tuple] = set()
    algebras: list[Algebra] = []
    for k in range(1, max_arrows + 1):
        for chosen in combinations(pairs, k):
            arrows = [(s, t, f"a{i}") for i, (s, t) in enumerate(chosen)]
            if not is_connected_quiver(vertices, arrows):
                continue
            key = canonical_arrow_multiset_key(vertices, arrows)
            if key in seen_keys:
                continue
            seen_keys.add(key)
            dynkin_ok, why = separated_quiver_dynkin(vertices, arrows)
            if not dynkin_ok:
                continue
            mono = rad2_relations(arrows)
            case = f"rad2_v{vertices}_" + "_".join(f"{s}{t}" for (s, t, _l) in arrows)
            algebras.append(Algebra(case=case, vertices=vertices,
                                    arrows=arrows, mono=mono))
    return algebras


# ---------------------------------------------------------------------------
# Dynkin-quiver quotient sweep (targeted non-special-biserial arm)
# ---------------------------------------------------------------------------

DYNKIN_TREES: dict[str, tuple[int, list[tuple[int, int]]]] = {
    # Fixed labelled trees.  We enumerate every orientation and every subset
    # of its oriented length-two paths as monomial zero relations.  These are
    # quotients of hereditary Dynkin algebras, hence representation-finite;
    # QPA termination is retained as an independent run-time certificate.
    "D4": (4, [(1, 2), (2, 3), (2, 4)]),
    "D5": (5, [(1, 2), (2, 3), (3, 4), (3, 5)]),
    "E6": (6, [(1, 2), (2, 3), (3, 4), (4, 5), (3, 6)]),
}


def generate_dynkin_quotients(types: list[str]) -> list[tuple[Algebra, dict]]:
    """All labelled orientation/length-two-zero-relation choices.

    We intentionally do not quotient by diagram automorphisms: the scope is a
    transparent exhaustive presentation list, and duplicate isomorphism types
    are harmless regression checks.
    """
    generated: list[tuple[Algebra, dict]] = []
    for dtype in types:
        vertices, tree_edges = DYNKIN_TREES[dtype]
        for orientation in product((0, 1), repeat=len(tree_edges)):
            arrows: list[tuple[int, int, str]] = []
            for idx, ((u, v), bit) in enumerate(zip(tree_edges, orientation)):
                source, target = (u, v) if bit == 0 else (v, u)
                arrows.append((source, target, f"a{idx}"))
            paths = [
                [left_label, right_label]
                for (_ls, lt, left_label) in arrows
                for (rs, _rt, right_label) in arrows
                if lt == rs
            ]
            for relation_bits in product((0, 1), repeat=len(paths)):
                relations = [
                    path for path, chosen in zip(paths, relation_bits) if chosen
                ]
                ocode = "".join(str(bit) for bit in orientation)
                rcode = "".join(str(bit) for bit in relation_bits) or "none"
                case = f"dynq_{dtype}_o{ocode}_r{rcode}"
                indeg = [0] * (vertices + 1)
                outdeg = [0] * (vertices + 1)
                for source, target, _label in arrows:
                    outdeg[source] += 1
                    indeg[target] += 1
                degree_condition = all(
                    indeg[v] <= 2 and outdeg[v] <= 2
                    for v in range(1, vertices + 1)
                )
                alg = Algebra(
                    case=case,
                    vertices=vertices,
                    arrows=arrows,
                    mono=relations,
                    cap=500,
                )
                meta = {
                    "dynkin_type": dtype,
                    "orientation_bits": ocode,
                    "oriented_length2_paths": ["".join(path) for path in paths],
                    "relation_bits": rcode,
                    "non_special_biserial_by_degree": not degree_condition,
                }
                generated.append((alg, meta))
    return generated


def run_dynkin_quotient_sweep(types: list[str], per_timeout: int = 400,
                               time_budget_seconds: float = 3300.0,
                               non_sb_only: bool = False) -> dict:
    t_start = time.perf_counter()
    cases = generate_dynkin_quotients(types)
    if non_sb_only:
        cases = [
            (alg, meta) for alg, meta in cases
            if meta["non_special_biserial_by_degree"]
        ]
    results: list[dict] = []
    for idx, (alg, meta) in enumerate(cases, start=1):
        if time.perf_counter() - t_start > time_budget_seconds:
            print(f"[dynkin-quotients] budget exhausted at {idx}/{len(cases)}",
                  file=sys.stderr)
            break
        result = analyze(alg, timeout_seconds=per_timeout, verbose=True)
        result.update(meta)
        results.append(result)
        if result.get("status") == "OK" and result.get("strongly_sperner") is False:
            ce_path = DATA_DIR / f"COUNTEREXAMPLE_CANDIDATE_{alg.case}.json"
            ce_path.write_text(json.dumps(result, indent=2) + "\n")
            print(f"[dynkin-quotients] *** candidate -> {ce_path}", file=sys.stderr)
    ok = [r for r in results if r.get("status") == "OK"]
    return {
        "mode": "dynkin-quotients",
        "conventions": (
            "wide(Lambda) by inclusion over GF(2); every presentation is a "
            "quotient of a fixed labelled hereditary Dynkin quiver, with an "
            "arbitrary orientation and an arbitrary subset of oriented "
            "length-two paths imposed as monomial zero relations. Hence each "
            "algebra is representation-finite; QPA AR-knitting termination "
            "below cap 500 independently certifies the enumerated module list. "
            "Wide posets and exact strong-Sperner checks use the same conventions "
            "and two-algorithm cross-check as the rad^2-zero sweep."
        ),
        "dynkin_types": types,
        "non_sb_only": non_sb_only,
        "generated_presentation_count": len(cases),
        "run_count": len(results),
        "ok_count": len(ok),
        "non_sb_by_degree_count": sum(
            bool(r.get("non_special_biserial_by_degree")) for r in ok
        ),
        "counterexample_count": sum(
            r.get("strongly_sperner") is False for r in ok
        ),
        "total_seconds": round(time.perf_counter() - t_start, 1),
        "results": results,
    }


def summarize_dynkin_quotient_md(payload: dict) -> str:
    ok = [r for r in payload["results"] if r.get("status") == "OK"]
    failures = [r for r in ok if r.get("strongly_sperner") is False]
    non_sb = [r for r in ok if r.get("non_special_biserial_by_degree")]
    lines = [
        "# Dynkin-quiver quotient wide(Lambda) strong-Sperner sweep",
        "",
        "Thread: wide-sperner. Date: 2026-07-11. Script: "
        "`experiments/wide-sperner/qpa_wide_poset.py`.",
        "",
        "## Conventions",
        "",
        payload["conventions"],
        "",
        "## Scope and verdict",
        "",
        f"- Dynkin types: {', '.join(payload['dynkin_types'])}.",
        f"- Non-special-biserial-by-degree filter: {payload['non_sb_only']}.",
        f"- Labelled orientation/relation presentations generated: "
        f"{payload['generated_presentation_count']}; run: {payload['run_count']}; "
        f"QPA-complete: {payload['ok_count']}.",
        f"- Presentations non-special-biserial already by the in/out-degree "
        f"condition: {len(non_sb)}.",
        f"- Strongly Sperner passes: {len(ok) - len(failures)}; failures: "
        f"{len(failures)}; total time: {payload['total_seconds']} s.",
        "",
        "The list is exhaustive as labelled presentations in the stated scope; "
        "diagram-isomorphic duplicates were deliberately retained as independent "
        "regression checks.",
        "",
        "## Per-case table",
        "",
        "| case | non-SB degree | indecs | bricks | wides | Whitney | strong Sperner | seconds |",
        "|---|---:|---:|---:|---:|---|---:|---:|",
    ]
    for result in payload["results"]:
        if result.get("status") != "OK":
            lines.append(f"| {result['case']} | | | | | | **{result['status']}** | |")
            continue
        whitney = ",".join(str(x) for x in result["whitney_by_semibrick_rank"])
        lines.append(
            f"| {result['case']} | {result['non_special_biserial_by_degree']} | "
            f"{result['indec_count']} | {result['brick_count']} | "
            f"{result['wide_count']} | [{whitney}] | "
            f"{result['strongly_sperner']} | {result['total_seconds']} |"
        )
    lines.append("")
    if failures:
        lines.extend(["## Candidate counterexamples", ""])
        for result in failures:
            lines.append(f"- `{result['case']}`: {result['sperner_failures']}")
        lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

CONVENTIONS_BLOCK = (
    "wide(Lambda) by inclusion; bricks = indec M with End local semisimple "
    "(division) over GF(2), i.e. Dimension(RadicalOfAlgebra(EndOverAlgebra(M)))=0; "
    "rep-finite certified by AR-knitting termination below the cap; rad^2-zero "
    "scope; separated-quiver Dynkin pre-filter (rad^2-zero rep-finite iff "
    "separated quiver is a disjoint union of ADE Dynkin diagrams). Wide(S) = "
    "T(S) cap F(S) via brick-perp closures (Asai semibrick<->wide bijection, "
    "valid since rep-finite => brick-finite => tau-tilting-finite). Strongly "
    "Sperner decided exactly by subcat.sperner (Greene-Kleitman d_k vs Whitney "
    "bound, two independent algorithms cross-checked)."
)


def run_sweep(seed: int = 20260711, per_timeout: int = 400,
              time_budget_seconds: float = 3300.0,
              subsample_v4: int | None = None) -> dict:
    import random
    t_start = time.perf_counter()
    v3 = generate_rad2zero_quivers(3, max_arrows=6)
    v4 = generate_rad2zero_quivers(4, max_arrows=5)
    v4_selected = v4
    subsampled = False
    if subsample_v4 is not None and subsample_v4 < len(v4):
        rng = random.Random(seed)
        idx = sorted(rng.sample(range(len(v4)), subsample_v4))
        v4_selected = [v4[i] for i in idx]
        subsampled = True
    algebras = v3 + v4_selected
    results: list[dict] = []
    counterexamples: list[dict] = []
    checkpoint_path = DATA_DIR / "qpa_rad2zero_sweep_v1.checkpoint.json"
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for i, alg in enumerate(algebras, start=1):
        elapsed = time.perf_counter() - t_start
        if elapsed > time_budget_seconds:
            print(f"[sweep] time budget {time_budget_seconds}s exceeded at "
                  f"case {i}/{len(algebras)}; stopping early", file=sys.stderr)
            break
        r = analyze(alg, timeout_seconds=per_timeout, verbose=True)
        results.append(r)
        if r.get("status") == "OK" and r.get("strongly_sperner") is False:
            counterexamples.append(r)
            idx = len(counterexamples)
            ce_path = DATA_DIR / f"COUNTEREXAMPLE_CANDIDATE_QPA_{idx}.json"
            ce_path.write_text(json.dumps(r, indent=2) + "\n")
            print(f"[sweep] *** COUNTEREXAMPLE CANDIDATE at {alg.case} -> {ce_path}",
                  file=sys.stderr)
        if i % 10 == 0:
            checkpoint_path.write_text(json.dumps(
                {"completed": i, "total": len(algebras), "results": results},
                indent=2) + "\n")
            print(f"[sweep] checkpoint {i}/{len(algebras)} "
                  f"({elapsed:.0f}s elapsed)", file=sys.stderr)
    total_secs = time.perf_counter() - t_start
    return {
        "mode": "sweep",
        "conventions": CONVENTIONS_BLOCK,
        "seed": seed,
        "subsampled_v4": subsampled,
        "n_v3": len(v3),
        "n_v4_generated": len(v4),
        "n_v4_run": len(v4_selected),
        "n_cases_run": len(results),
        "n_cases_total": len(algebras),
        "counterexample_count": len(counterexamples),
        "total_seconds": round(total_secs, 1),
        "results": results,
    }


def summarize_sweep_md(payload: dict) -> str:
    lines = []
    lines.append("# rad^2-zero wide(Lambda) strongly-Sperner sweep v1 (QPA)")
    lines.append("")
    lines.append(f"Thread: wide-sperner. Date: 2026-07-11. "
                 f"Script: experiments/wide-sperner/qpa_wide_poset.py")
    lines.append("Command: `uv run python experiments/wide-sperner/qpa_wide_poset.py "
                 "sweep --out data/wide-sperner/qpa_rad2zero_sweep_v1.json`")
    lines.append("")
    lines.append("## Conventions")
    lines.append("")
    lines.append(payload["conventions"])
    lines.append("")
    lines.append("## Scope")
    lines.append("")
    lines.append(f"- 3-vertex rad^2-zero connected quivers (<=6 arrows, no parallel "
                 f"arrows, no loops), rep-finite by Dynkin pre-filter: "
                 f"{payload['n_v3']}")
    lines.append(f"- 4-vertex rad^2-zero connected quivers (<=5 arrows), rep-finite "
                 f"by Dynkin pre-filter: {payload['n_v4_generated']} "
                 f"(run: {payload['n_v4_run']}"
                 f"{', subsampled seed ' + str(payload['seed']) if payload['subsampled_v4'] else ''})")
    lines.append(f"- cases run: {payload['n_cases_run']}/{payload['n_cases_total']}; "
                 f"total compute {payload['total_seconds']}s")
    lines.append("")
    ok = [r for r in payload["results"] if r.get("status") == "OK"]
    aborted = [r for r in payload["results"] if r.get("status") == "ABORTED_LIMIT"]
    other = [r for r in payload["results"]
             if r.get("status") not in ("OK", "ABORTED_LIMIT")]
    ss_true = [r for r in ok if r.get("strongly_sperner") is True]
    ss_false = [r for r in ok if r.get("strongly_sperner") is False]
    lines.append("## Verdicts")
    lines.append("")
    lines.append(f"- analyzed OK: {len(ok)}")
    lines.append(f"- strongly Sperner TRUE: {len(ss_true)}")
    lines.append(f"- strongly Sperner FALSE (counterexamples): {len(ss_false)}")
    lines.append(f"- ABORTED_LIMIT (hit cap): {len(aborted)}")
    lines.append(f"- other status: {len(other)}")
    graded_all = all(r.get("poset_graded") for r in ok)
    ranks_all = all(r.get("rank_equals_semibrick_size") for r in ok)
    sym_all = all(r.get("whitney_symmetric") for r in ok)
    match_all = all(r.get("atom_coatom_perfect_matching") for r in ok)
    simples_all = all(r.get("simples_all_bricks") for r in ok)
    lines.append(f"- all posets graded: {graded_all}; rank==|S| all: {ranks_all}; "
                 f"Whitney symmetric all: {sym_all}")
    lines.append(f"- atom-coatom perfect matching all: {match_all}; "
                 f"simples-are-bricks all: {simples_all}")
    lines.append("")
    lines.append("## Per-case table")
    lines.append("")
    lines.append("| case | V | arrows | indecs | bricks | wides | Whitney | "
                 "graded | rank=|S| | strong Sperner | match |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for r in payload["results"]:
        if r.get("status") != "OK":
            lines.append(f"| {r['case']} | | | | | | | | | **{r['status']}** | |")
            continue
        arrows = ";".join(f"{a['source']}->{a['target']}" for a in r["arrows"])
        wh = ",".join(str(x) for x in r["whitney_by_semibrick_rank"])
        match = f"{r['atom_coatom_max_matching']}/{r['n_atoms']}"
        lines.append(
            f"| {r['case']} | {r['vertices']} | {arrows} | {r['indec_count']} | "
            f"{r['brick_count']} | {r['wide_count']} | [{wh}] | "
            f"{r['poset_graded']} | {r['rank_equals_semibrick_size']} | "
            f"{r['strongly_sperner']} | {match} |")
    lines.append("")
    if ss_false:
        lines.append("## Counterexamples")
        lines.append("")
        for r in ss_false:
            lines.append(f"### {r['case']}")
            lines.append(f"- Whitney {r['whitney_by_semibrick_rank']}, "
                         f"wides {r['wide_count']}")
            lines.append(f"- failures: {json.dumps(r['sperner_failures'])}")
            lines.append("")
    return "\n".join(lines) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "mode",
        choices=["gates", "sweep", "list-sweep", "dynkin-quotients"],
    )
    ap.add_argument("--out", type=str, default=None)
    ap.add_argument("--timeout", type=int, default=400)
    ap.add_argument("--budget", type=float, default=3300.0)
    ap.add_argument("--subsample-v4", type=int, default=None)
    ap.add_argument(
        "--dynkin-types",
        type=str,
        default="D4,D5",
        help="comma-separated subset of D4,D5,E6 for dynkin-quotients",
    )
    ap.add_argument(
        "--non-sb-only",
        action="store_true",
        help="for dynkin-quotients, retain only degree-obstructed non-SB cases",
    )
    args = ap.parse_args()

    if args.mode == "gates":
        results = run_gates(verbose=True)
        payload = {"mode": "gates", "results": results}
        out = args.out or str(DATA_DIR / "qpa_gates_v1.json")
        Path(out).parent.mkdir(parents=True, exist_ok=True)
        Path(out).write_text(json.dumps(payload, indent=2) + "\n")
        print(f"wrote {out}", file=sys.stderr)
    elif args.mode == "sweep":
        payload = run_sweep(per_timeout=args.timeout, time_budget_seconds=args.budget,
                            subsample_v4=args.subsample_v4)
        out = args.out or str(DATA_DIR / "qpa_rad2zero_sweep_v1.json")
        Path(out).parent.mkdir(parents=True, exist_ok=True)
        Path(out).write_text(json.dumps(payload, indent=2) + "\n")
        md_out = RESULTS_DIR / "qpa_rad2zero_sweep_v1.md"
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        md_out.write_text(summarize_sweep_md(payload))
        print(f"wrote {out} and {md_out}", file=sys.stderr)
        print(f"counterexamples: {payload['counterexample_count']}", file=sys.stderr)
    elif args.mode == "list-sweep":
        v3 = generate_rad2zero_quivers(3, max_arrows=6)
        v4 = generate_rad2zero_quivers(4, max_arrows=5)
        print(f"3-vertex rad2zero rep-finite quivers: {len(v3)}")
        for a in v3:
            print("  ", a.case, a.label_key())
        print(f"4-vertex rad2zero rep-finite quivers: {len(v4)}")
        for a in v4:
            print("  ", a.case, a.label_key())
    elif args.mode == "dynkin-quotients":
        types = [item.strip() for item in args.dynkin_types.split(",") if item.strip()]
        unknown = sorted(set(types) - set(DYNKIN_TREES))
        if unknown:
            ap.error(f"unknown Dynkin types: {', '.join(unknown)}")
        payload = run_dynkin_quotient_sweep(
            types,
            per_timeout=args.timeout,
            time_budget_seconds=args.budget,
            non_sb_only=args.non_sb_only,
        )
        out = args.out or str(DATA_DIR / "qpa_dynkin_quotient_sweep_v1.json")
        Path(out).parent.mkdir(parents=True, exist_ok=True)
        Path(out).write_text(json.dumps(payload, indent=2) + "\n")
        md_out = RESULTS_DIR / (Path(out).stem + ".md")
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        md_out.write_text(summarize_dynkin_quotient_md(payload) + "\n")
        print(f"wrote {out} and {md_out}", file=sys.stderr)
        print(f"counterexamples: {payload['counterexample_count']}", file=sys.stderr)


if __name__ == "__main__":
    main()
