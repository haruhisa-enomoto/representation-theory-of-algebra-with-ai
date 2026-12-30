# The canonical kernel is spanned by flat squares

Date: 2026-07-28T00:55:21+09:00
Agent: claude
Thread: op-invariance
Depends on: claim 23 and
`notes/2026-07-28-005002-bull-closed-exactly-census-complete.md`.
Scratch: `.research-scratch/op-invariance/zero-hecke-reversal-20260727/`
(inline probes; commands in Section 4).

## 1. The law

Call a **square** a quadruple of automaton states obtained from a base
state by two commuting elementary moves, each either *adding* a small
root or *exchanging* one small root for another:

```text
add+add:   S,  S+b,      S+g,  S+b+g        (b, g not in S)
swap+add:  S,  S-a+b,    S+c,  S-a+b+c      (a in S; b, c not in S)
```

with all four sets genuinely automaton states.  Its vector is the double
difference `e_1 - e_2 - e_3 + e_4`.  Call the square **flat** when this
vector is annihilated by every single-component character `Pi_o` of the
pair-transport system (an exact test: every component profile row kills
it).

Measured mod p at a generic specialization, with `K0` the canonical
common kernel `cap_o ker Pi_o` of claim 23:

| graph | dim K0 | flat add+add | flat swap+add | span of flat squares |
|---|---:|---:|---:|---:|
| paw | 4 | 4 | 0 | 4 = K0 |
| diamond | 4 | 4 | 4 | 4 = K0 |
| K4 | 8 | 0 | 24 | 8 = K0 |
| bull | 28 | 28 | 0 | 28 = K0 |
| affine A2 | 0 | 0 of 3 rectangles | - | 0 |
| C4 | 0 | 0 of 100 rectangles | - | 0 |

**On every census graph the canonical kernel is exactly the span of the
flat squares.**  On paw the four flat squares are literally the four
exact kernel vectors of the closure run (bases {1,6}, {2,8}, {0,1,7},
{0,2,9}, directions pairing root 3 with one leaf root); on K4 the
kernel vectors are swap+add squares such as
`(e_{04} - e_{047}) - (e_{02} - e_{027})` (swap 4<->2, add 7).  Only a
selected subset of squares is flat (34 candidates on paw, 4 flat; 270 on
bull, 28 flat), so flatness is a genuine selection rule, not a generic
property of squares.

## 2. Why this matters

The reversal-defect analysis of claims 20-23 now has a fully
combinatorial core: the defect of the automaton representation
concentrates on `ker J` of the generic character, which is the flat
square span (plus one extra pencil degeneration on bull), an invariant
subspace defined without any generic coefficients.  The stage
representation is thus a "square dynamics": `B_s` moves whole squares by
reflecting their four states.  The census chains close on this space at
depth at most 2 everywhere.

## 2b. The transparency dichotomy and tower bad-sets (measured on paw)

For each flat square and EVERY row state `x`, the `(+,-,-,+)`
cancellation happens by directional edge-transparency: either both
`beta`-edges of the square have equal `(component, potential)` seen from
`x`, or both `gamma`-edges do (mostly both).  No row ever needs the
diagonal pairing and no row fails — measured over all 60 rows of all 4
paw squares.  So flatness is exactly: `Bad_beta cap Bad_gamma = empty`,
where `Bad_rho` is the set of rows at which the `rho`-direction is not
transparent.

The bad sets are structured: on paw each `Bad_rho` is the up-set of
states containing a specific **root tower** — a chain climbing from a
simple root to a root dominating the added root `rho` by simple-root
increments.  Examples (roots in the `alpha_0..alpha_3` basis, triangle
012 with pendant 3 at 0):

```text
square {alpha_1, alpha_0+alpha_1} + (alpha_1+alpha_2) + (alpha_0+alpha_1+alpha_3):
  Bad_beta  = states containing {alpha_2, alpha_1+alpha_2}
  Bad_gamma = states containing {alpha_3, alpha_0+alpha_3, alpha_0+alpha_1+alpha_3}
```

with the tower's starting simple selected by the square's base (the
mirror square with base on the `alpha_2` side uses the
`{alpha_1, alpha_1+alpha_2}` tower).  For the direction adding
`alpha_0+alpha_1`, the bad set is a union over towers to ALL small roots
dominating it (both `alpha_0+alpha_1` and `alpha_0+alpha_1+alpha_3`).
Disjointness — hence flatness — holds because no automaton state
contains both directions' towers simultaneously; the needed
unrealizability looks like a biconvexity/smallness constraint on
inversion sets, which is the natural target for a general proof.

## 3. Proof obligations for the general theorem

1. **Flatness criterion.**  Derive from the transport relations which
   squares are flat.  Expected mechanism: for each row state `x`, at
   least one of the two square directions is transport-transparent
   (same component and potential on both of its parallel edges), giving
   the `(+,-,-,+)` cancellation rowwise.
2. **Spanning.**  Prove `K0` = flat-square span on every graph.
3. **The bull gap.**  Understand the single extra degeneration of the
   generic member beyond `K0` (a determinantal identity of the pencil).
4. **Stage duality.**  Prove the square-dynamics representation is
   self-dual (its own transport/character theory); with 1-3 this would
   give chain termination on every graph, closing the termination half
   of O2 in general.  Consistency of transport components is the
   independent other half.

## 4. Reproduction

Inline probes against `exact_closure2.build` and `pair_groupoid
.components`; the flat-square census command is recorded in the session
transcript and takes ~15 s for all six graphs.  Key ingredients:
component profile rows `u_{x,o}[y] = [xy in o] (-q)^{pot}` mod p,
`rref_kernel` from `bull_exact.py`, and enumeration of add/swap squares
over `coxlib.automaton` states.
