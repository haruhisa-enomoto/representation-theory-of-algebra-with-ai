# Crossing monotonicity: the class digraph is a DAG on every graph

Date: 2026-07-28T01:31:21+09:00
Agent: claude
Thread: op-invariance
Depends on: claims 22, 23 and
`notes/2026-07-28-005521-flat-square-law-for-the-canonical-kernel.md`.
Scratch: `.research-scratch/op-invariance/zero-hecke-reversal-20260727/`
(inline probes against `coxlib`; all runs seconds each).

Setting: simply laced Coxeter systems (all graphs of the covering
program).  States are Brink--Howlett small-root states `x = N(u^-1) cap
Sigma`; the pair-transport system of claim 22 has trade edges (T1, both
sides read `s`) and blocked crossings (T2/T3, one side reads while the
other holds `alpha_s`).  Write `x.s = {alpha_s} cup (s.x cap Sigma)`.

## 1. Two proved theorems

**Theorem 1 (cut-shift invariance).**  `c(x,y) = |x cap y|` is constant
on T1-classes.

*Proof.*  On a trade edge both sides are `s`-readable, so `alpha_s` lies
in neither `x` nor `y`.  Then `x.s cap y = s.x cap y` and
`x cap y.s = x cap s.y`, and `beta -> s.beta` is a bijection between
them (roots of `s.x` outside `Sigma` cannot lie in `y` because
`y <= Sigma`).  QED.

**Theorem 2 (crossing monotonicity).**  At every blocked crossing
`(x,y) -> (x.s, y)` (so `alpha_s in y`, `alpha_s not in x`),

```text
|x.s cap y|  >=  |x cap y| + 1 .
```

*Proof.*  `x.s cap y = {alpha_s} sqcup (s.x cap y)` (no `s.beta` can
equal `alpha_s`), and `|s.x cap y| = |x cap s.y|`, so it suffices to
inject `x cap y` into `x cap s.y`.  Fix `beta in x cap y` and let
`p = <alpha_s^vee, beta>`.

1. *Pairing bound:* `p >= -1`.  If `p <= -2`, then `{alpha_s, beta}`
   is the simple system of an infinite dihedral reflection subsystem
   (product of pairings `>= 4`), all of whose infinitely many positive
   roots are nonnegative combinations of `alpha_s` and `beta`.  Both
   lie in the finite inversion set `N(v^-1)` realizing `y`, and
   inversion sets are closed under nonnegative root combinations, so
   `N(v^-1)` would be infinite.  Contradiction.
2. *Case `p = -1`:* `s.beta = beta + alpha_s` is small (the
   Brink--Howlett height-increasing step) and lies in `N(v^-1)` by
   convexity, hence `s.beta in y`; map `beta -> beta in x cap s.y`.
3. *Case `p = 0`:* `s.beta = beta in y`; map `beta -> beta`.
4. *Case `p >= 1`:* first, `s.beta = beta - p alpha_s` is still small
   (*descent closure*): if not, `s.beta` dominates some positive
   `rho != s.beta`; by equivariance of dominance `beta` dominates
   `s.rho` whenever `s.rho > 0`, contradicting `beta` small, so
   `rho = alpha_s`; but `gamma dom alpha_s` forces
   `r_gamma(alpha_s) < 0`, i.e. `<gamma^vee, alpha_s> > 0`, while
   `<alpha_s^vee, s.beta> = -p < 0`.  Contradiction.  Next,
   `s.beta in N(u^-1)`: otherwise `beta = s.beta + p alpha_s` is a
   nonnegative combination of two roots outside `N(u^-1)` (note
   `alpha_s not in N(u^-1)` since `alpha_s` is small and not in `x`),
   and complements of inversion sets are also closed under nonnegative
   combinations.  So `s.beta in x`.  If `s.beta in y`, map
   `beta -> beta`; if `s.beta not in y`, map `beta -> s.beta`, which
   lies in `x cap s.y` because `s(s.beta) = beta in y`.

Images of the two kinds never collide (a collision `beta_1 = s.beta_2`
would force `s.beta_2 in y` against case 4), so the map is injective.
QED.

**Corollaries (every simply laced graph).**  The crossing digraph on
T1-classes is acyclic: no transport cycle has all crossings advancing;
there are no antiparallel class pairs; the crossing order terminates.
This strictly subsumes the claim-22 Section-3 sphericity instance (a
frozen-side cycle is an all-advance cycle) and kills the leading
inconsistency obstruction on all graphs at once, with no straightness
input.

## 2. Where consistency now lives

The crossing weight vanishes on trade edges, so consistency of a
component depends only on the T1-contracted multigraph: vertices =
cut-shift classes, edges = blocked crossings.  Pure-T1 cycles are
balanced for free — the paw survivors of the short-cell probe (25
irreducible weight-8 generators) decode as pure-T1 octagons built on
`U_s`-fiber collisions (two preimages of one state), all with letters
from one adjacent pair; they carry no crossing weight.

Exact census of the class structure (per graph, summed over all pair
components):

| graph | directed class edges | antiparallel | shortcut edges | class-graph cycle rank | 4-cycles | independent 4-cycles | unbalanced 4-cycles |
|---|---:|---:|---:|---:|---:|---:|---:|
| affine A2 | 68 | 0 | 0 | 9 | 54 | 9 | 0 |
| C4 | 3889 | 0 | 0 | 1440 | 9286 | 1440 | 0 |
| paw | 888 | 0 | 0 | 272 | 980 | 272 | 0 |
| diamond | 756 | 0 | 0 | 195 | 590 | 195 | 0 |
| K4 | 221 | 0 | 0 | 6 | 12 | 6 | 0 |
| bull | 13505 | 0 | 0 | 6383 | 40256 | 6383 | 0 |

A shortcut edge is a directed class edge parallel to a directed path of
length `>= 2`; none exists.  On every census graph the 4-cycles of the
simple class graph span its entire cycle space over GF(2), hence over
`Q` (0/1 vectors of full GF(2) rank inside the rational cycle space).

## 3. The remaining consistency reduction

Given Theorem 2 (DAG), a 4-cycle of the class graph can only carry
direction patterns 2-2 (balanced) or 3-1 (an edge parallel to a
directed 3-path, i.e. a shortcut).  Therefore, for every graph:

```text
consistency  <==  (no 3-1 shortcut squares)  +  (4-cycles span the
                   class-graph cycle space)
```

Both hold exactly on all six census graphs (table above).  The two
remaining general obligations:

1. **No-shortcut lemma.**  A crossing between classes `K -> L` never
   coexists with a directed crossing path `K -> ... -> L` of length
   `>= 2`.  By Theorem 1 the `c`-jump of a class edge is well defined
   and `>= 1`; a 3-1 square forces the direct edge to have `c`-jump
   `>= 3`, i.e. at least two extra gains `gamma in x setminus y`,
   `s.gamma in y` beyond the injection image.  The local analysis of
   such double-gain crossings is the target.
2. **Diamond spanning.**  The cycle space of the simple class graph is
   generated by its 4-cycles.  Candidate mechanism: cut-shift classes
   with two outgoing crossings behave like independent letter
   insertions at different cut positions, giving commuting squares; a
   normal-form/rewriting argument over insertion positions should
   produce the spanning cells.

## 4. Refutations recorded from this arc

- **Fiber-spectrum approach (dead).**  The proposed consistency proof
  via cover potential `l(a)+l(b)` with fiber-homogeneous length spectra
  is refuted: length spectra differ across every nontrivial `U_s`-fiber
  on every graph tested (e.g. spectra `{1}` versus `{2..}`), so no
  length-descent covering argument can define the potential.
- **Set-statistic and pairing potentials (dead, extended).**  Beyond
  the claim-22 refutations, an exact least-squares fit over all 3600
  paw pairs shows the transport potential is not of the form
  `K_comp + sum_{beta in x} a(beta) + sum_{gamma in y} b(gamma) +
  sum c(beta,gamma)` for ANY kernel `c` (residual 1.47), and adding
  within-`x`/within-`y` quadratic features does not help.  The
  potential is genuinely a winding invariant, not a pair statistic;
  `|x cap y|` is invariant but its crossing increment is 1 to 5, not
  identically 1 (increment distribution on bull:
  `{1: 49252, 2: 11452, 3: 3340, 4: 612, 5: 32}`).
- **Short cells alone do not span the pair graph.**  On affine A2,
  cycles of length `<= 6` span the full cycle space (352/352), but on
  paw they leave a 68-dimensional gap in the big component
  (8421/8489); the survivors are the pure-T1 fiber octagons (25 of
  reduced weight 8) plus longer hybrids.  Contracting T1 (Section 2)
  is the correct quotient: there the spanning cells are plain
  4-cycles on every census graph.

## 5. Reproduction

Inline probes recorded in the session transcript; each builds the pair
graph from `coxlib.automaton`, contracts T1 by union-find, and checks
the stated counts.  Key checks: crossing `Delta|x cap y|`
distributions (all `>= 1`, six graphs), zero small-root ejections from
`x cap y` at crossings (the `p <= -2` case never occurs: pairing
distribution inside states over the census is `{-1, 0, 1, 2}` only),
all L2 exits paired into `x` as Theorem 2 predicts, diamond spanning
and balance, and shortcut absence.
