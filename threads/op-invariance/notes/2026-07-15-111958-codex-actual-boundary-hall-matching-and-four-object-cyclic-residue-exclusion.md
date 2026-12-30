Date: 2026-07-15T11:19:58+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: signed-morse-matching, translation-quiver-realizability, marked-boundary-relay

# Actual boundary lengths, Hall wall matching, and four-object cyclic residue exclusion

## Outcome

This wave does not prove cyclic terminal wall-charge reversal.  It does add two
unbounded actual-AR constraints and an exact minimal-tier exclusion.

1. Composition length is not merely positive and additive on the internal
   meshes.  At every projective and injective wall vertex it has a strict,
   explicitly identified boundary defect: respectively the length of the top
   and the length of the socle.
2. Exact translation incidence and nonempty meshes imply a general Hall
   theorem: the projective wall can be perfectly matched to the injective wall
   so that each matched projective reaches its injective by a directed path.
3. The old abstract charge-`2` presentation violates both strict boundary
   inequalities by `-4`.  More generally, a tau-fixed vertex cannot be pinched
   by two-cycles to distinct projective and injective vertices.
4. An exact exhaustive discriminator on four labelled vertices finds precisely
   four isomorphism classes of nonzero cyclic terminal residue after the prior
   AR filters.  The pinch theorem excludes two, and elementary combinations of
   the mesh equalities and boundary inequalities exclude the other two.  The
   `36` labelled presentations surviving all tested necessary length conditions
   have zero charge on both shores and no reversal mismatch.

The terminal formulation is still of target strength, not a reduction of OP.
It nevertheless remains a legitimate active route: the strict boundary
defects and the reachability Hall matching are new tools visible in this
formulation.  What remains is to lift those wall-level tools to a signed
matching or transport of terminal packets in arbitrary cyclic actual AR
quivers.

## 1. The two-sided actual-AR boundary identity

Let `A` be a finite-dimensional algebra over an algebraically closed field and
let `Gamma` be its Auslander--Reiten quiver.  Write `m(Y,X)` for arrow
multiplicity and `ell(X)` for composition length.  The partial translation has
domain the nonprojective vertices and image the noninjective vertices.

For every nonprojective indecomposable `X`, its almost split sequence gives

```text
ell(X) + ell(tau X) = sum_(Y->X) m(Y,X) ell(Y).                 (1)
```

For every indecomposable projective `P` and indecomposable injective `I`, one
also has

```text
ell(P) - sum_(Y->P) m(Y,P) ell(Y) = ell(top P) > 0,            (2)
ell(I) - sum_(I->Y) m(I,Y) ell(Y) = ell(soc I) > 0.            (3)
```

Indeed, the minimal right almost split map into `P` is the inclusion
`rad P -> P`.  After decomposing `rad P` into indecomposables, its summands with
multiplicity are exactly the sources of the irreducible arrows into `P`.
Taking composition lengths proves (2).  Dually, the minimal left almost split
map out of `I` is the quotient `I -> I/soc I`; its indecomposable summands are
the targets, with multiplicity, of the irreducible arrows out of `I`.  This
proves (3).

The argument includes projective-injective vertices: (2) and (3) are then two
independent boundary identities at the same vertex.  It also includes the
zero-radical and zero-quotient cases.  If `rad P=0`, the incoming sum is empty
and `top P=P`; if `I/soc I=0`, the outgoing sum is empty and `soc I=I`.

Thus a positive solution of the internal mesh equations is a strictly weaker
test than actual composition length.

### The old charge-2 witness

For the presentation isolated in
`2026-07-15-103555-codex-cyclic-source-scc-positive-additive-terminal-obstruction.md`,

```text
tau: 0->3, 1->1, 3->2,
arrows: 0<->1, 0<->2, 1<->2, 1<->3, 0->3->2,
positive additive vector: (1,2,1,2),
P={2}, I={0}.
```

The projective defect at `2` and the injective defect at `0` are both

```text
1 - (1+2+2) = -4.
```

So this witness is excluded by (2)--(3), independently of its transitive
triangles and forbidden two-cycles.

## 2. A tau-fixed boundary pinch is impossible

**Lemma.**  Suppose `tau w=w`.  If `w` lies in a two-cycle with a projective
vertex `P` and in a two-cycle with an injective vertex `I`, with `P` and `I`
distinct, then the translation quiver is not the AR quiver of a
finite-dimensional algebra over an algebraically closed field.

**Proof.**  Since `w->P`, (2) gives `ell(P)>ell(w)`, even if there are further
arrows into `P`.  Since `I->w`, (3) gives `ell(I)>ell(w)`, even if there are
further arrows out of `I`.  The two reverse arrows `P->w` and `I->w` put both
distinct summands into the middle of the mesh ending at `w`.  Equation (1) and
`tau w=w` therefore give

```text
2 ell(w) = sum_(Y->w) m(Y,w)ell(Y)
         >= ell(P)+ell(I) > 2 ell(w),
```

a contradiction.  The distinctness hypothesis is essential to this proof; it
does not dispose of a common projective-injective neighbour.

## 3. A general reachability matching between the two walls

The source-SCC contact mechanism globalizes beyond the four-object screen.

**Theorem (wall reachability Hall theorem).**  Let `Gamma` be a finite exact
translation quiver whose translation is a bijection
`Gamma_0\P -> Gamma_0\I`, and suppose every translation-defined mesh is
nonempty.  Form a bipartite graph on `P` and `I`, joining `p` to `i` when a
directed path from `p` to `i` exists; a path of length zero is allowed.  This
bipartite graph has a perfect matching.

**Proof.**  Let `U` be successor-closed.  If `j` belongs to `U\I`, write
`j=tau x`.  The mesh ending at `x` is nonempty, so for some `y` exact incidence
gives

```text
j -> y -> x.
```

Successor closure puts both `y` and `x` in `U`; in particular,
`x in U\P`.  Hence

```text
tau^{-1}(U\I) is contained in U\P.
```

The translation is injective, so `|U\I| <= |U\P|`, equivalently
`|I intersect U| >= |P intersect U|`.  Now take any `S subset P` and let
`U=Reach(S)`.  It is successor-closed, and the neighbour set of `S` in the
bipartite graph is exactly `I intersect U`.  Therefore

```text
|N(S)| = |I intersect U| >= |P intersect U| >= |S|.
```

Moreover `|P|=|I|` because translation is a bijection between their
complements.  Hall's theorem gives a perfect matching.  QED.

For a source strongly connected component `K`, the local cardinality statement
behind the proof is

```text
tau(K\P) subset K,
J_K := K \ tau(K\P),
|J_K| = |P intersect K|.
```

Every member of `J_K` is either injective or has the form `tau x` for a unique
`x` outside `K`.  In the latter case, choose `y->x` in the nonempty mesh.  Exact
incidence gives `tau x->y`; if `y` is outside `K` this is an exit, while if `y`
is in `K`, the arrow `y->x` is an exit.  Thus a noninjective hole records a
directed continuation out of the source component, whereas an injective hole
terminates.

This theorem matches wall *vertices*.  It does not match terminal ideals or
their signs, and it does not imply terminal wall-charge reversal by itself.

## 4. Exact four-object cyclic discriminator

The permanent computation is

```text
uv run python experiments/op-invariance/terminal_actual_boundary_residue_obstruction.py
```

with paired artifacts

```text
data/op-invariance/terminal_actual_boundary_residue_obstruction.json
results/op-invariance/terminal_actual_boundary_residue_obstruction.md.
```

### Exact universe and filters

The script enumerates every partial injection `tau` on four labelled vertices
and every loop-free binary adjacency matrix satisfying exact translation
incidence

```text
a_(y,x) = a_(tau x,y)
```

for all translation-defined `x` and all `y`.  Equality orbits of adjacency
entries make this enumeration exhaustive in that precise universe.  It then
imposes, in order:

1. weak connectedness and a directed cycle;
2. a nonempty incoming mesh at every translation-defined vertex;
3. no transitive triangle;
4. every two-cycle has a tau-fixed endpoint, and neither endpoint pair is
   simultaneously projective or simultaneously injective;
5. no arrow has an alternate sectional path, decided on the finite ordered-pair
   state graph;
6. a positive rational solution to all internal mesh equalities;
7. termination of every factor ladder, for every packet and on both
   orientations.

Positivity is decided exactly: rational row reduction parametrizes the mesh
kernel, strict homogeneous inequalities are normalized to non-strict
inequalities with right side `1`, and rational Fourier--Motzkin elimination
decides feasibility.  The terminal charges and matchings are integer
calculations.  No floating-point decision enters the certificate.

The successive labelled counts are

| filter | count |
|---|---:|
| connected and directed-cyclic | 13,745 |
| nonempty meshes | 13,109 |
| no transitive triangle | 3,455 |
| permitted two-cycles | 1,427 |
| no sectional bypass | 1,274 |
| positive internal mesh-additive vector | 872 |
| all factor ladders terminate | 866 |
| nonzero full-characteristic residue before boundary lengths | 96 |

Those `96` labelled presentations comprise exactly four isomorphism classes,
each with `24` labellings and shore charges `1/1`.  Two are tau-fixed boundary
pinches and are excluded by the lemma above.  The other two have
`tau(0)=1, tau(1)=2` and are the following boundary zigzags.

### First boundary zigzag

```text
arrows: 0->1, 1->2, 1->3, 2->0, 3->0,
P={2,3}, I={0,3}.
```

Writing `l_j=ell(j)`, the two meshes give

```text
l_0+l_1=l_2+l_3,
l_1+l_2=l_0,
```

so `l_3=2l_1`.  The projective inequality at `2` gives `l_2>l_1`, while the
injective inequality at `3` gives `l_3>l_0`.  But

```text
l_0=l_1+l_2>2l_1=l_3,
```

a contradiction.

### Second boundary zigzag

```text
arrows: 0->1, 1->2, 2->0, 2->3, 3->1,
P={2,3}, I={0,3}.
```

The meshes give

```text
l_0+l_1=l_2,
l_1+l_2=l_0+l_3,
```

again implying `l_3=2l_1`.  The projective inequality at `3` gives
`l_3>l_2`, while the injective inequality at `0` gives `l_0>l_1`.  But

```text
l_2=l_0+l_1>2l_1=l_3,
```

again a contradiction.

After imposing both families of strict boundary inequalities, `36` labelled
presentations survive.  Every one has shore charges `0/0`, empty
full-characteristic critical residue, and zero reversal mismatches.

This is an exact four-object theorem only for loop-free binary/unvalued
presentations satisfying the listed filters.  It is a necessary-condition
overapproximation, not a realization theorem.  It does not cover five or more
vertices, arrow multiplicity or valuation, and it does not reduce an arbitrary
cyclic actual AR quiver to one of the four classes.

## 5. Mandatory actual controls and the failed bare total-translation rule

The same script verifies the QPA-derived two-cycle Nakayama, reversed
lollipop, and loop-with-two-exits controls.  Their exact composition-length
vectors are respectively

```text
nak2c3:          (3,3,1,1,2,2),
lollipop_dual:   (1,4,2,3,1,2,3),
loop_two_exits:  (4,1,1,2,2,2,1,5,3,3,3).
```

All internal mesh defects vanish, every projective and injective boundary
defect is positive with minimum `1`, all three satisfy the structural filters,
and their shore wall charges are `0/0` with perfect full-characteristic
matching.

The genuine QPA Nakayama bijections between the projective and injective walls
were used to extend `tau` to a total permutation.  Directly applying this bare
total translation to raw terminal terms hits only `2/4`, `1/6`, and `8/192`
terms in the three controls; the respective numbers of charge-preserving hits
are `2`, `1`, and `0`.  On the lollipop the one successful hit is the relay
`122(+1) -> 107(+1)`, which is evidence for a boundary-relay correction rather
than for bare transport.

For the two-cycle Nakayama control, an exhaustive check of all `6!`
permutations finds exactly two translation-quiver anti-isomorphisms to the
reverse, and both transport every terminal term with its charge.  One swaps
vertices `4,5` and fixes `0,1,2,3`; the other swaps `0,1` and `2,3` and fixes
`4,5`.  Neither should be confused with the canonical Nakayama extension,
which fixes the two projectives and transports only two raw terms.

Thus the universal rule “apply the canonical total translation to every raw
terminal term” is refuted by actual controls.  A canonical
Nakayama-plus-boundary-relay chain map remains viable.

## 6. Status and exact remaining gap

- Equations (1)--(3), the tau-fixed pinch exclusion, and the wall reachability
  Hall theorem are `proved/agent`.
- The complete four-object binary/unvalued discriminator and the three control
  checks are `verified-computationally` in the exact scope stated above.
- Bare canonical-total-translation transport of raw terminal families is
  refuted as a universal rule by the controls.
- Cyclic terminal wall-charge reversal for arbitrary actual AR quivers remains
  open.

The first unhandled combinatorial tier has at least five vertices or nonbinary
arrow data.  More conceptually, the remaining theorem must either show that
every nonzero full-characteristic critical residue contains a boundary
pinch/zigzag-type contradiction, or lift the reachability matching and strict
boundary lengths to a signed Morse matching or boundary-relay transport of
terminal packets.  The wall-vertex Hall matching alone does not control packet
signs, sink-SCC counts, or the kept/deleted grading.

## Proposed ledger changes

1. In row 70, add the actual boundary identities (2)--(3), the resulting
   exclusion of the old charge-`2` presentation, and the tau-fixed distinct-wall
   pinch lemma, all as `proved/agent`.
2. Add the wall reachability Hall theorem as `proved/agent`: exact incidence and
   nonempty meshes give a perfect matching `P -> I` by directed reachability,
   but this does not yet lift to terminal packet transport.
3. Record the exact four-object binary/unvalued result as
   `verified-computationally`: all `96` preboundary nonzero-residue
   presentations fall into four isomorphism classes excluded by actual
   boundary lengths; the `36` boundary-feasible survivors have zero residue and
   zero reversal mismatch.
4. In O10, replace bare total-translation transport by the sharper live target
   of a Nakayama-plus-boundary-relay signed chain map.  Retain the universal
   cyclic actual-AR statement as open, explicitly including the `n>=5`,
   multiplicity/valuation, and packet-sign lifting gaps.
