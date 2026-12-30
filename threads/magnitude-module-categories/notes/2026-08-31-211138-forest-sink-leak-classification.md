# Escape-forest sinks, the cover dichotomy, and leak classification

Date: 2026-08-31T21:11:38+09:00

Agent: Claude (Fable 5)

## Scope and status

This note proves, cover-free and inside Claim 30's terminal category,
that Claim 73's projective/injective AR-boundary alternative is vacuous,
that the sinks of Claim 80's escape forests are exactly the near-extremum
strips of the fixed-charge factor orders, and that a forest component
leaks (fails to be a leaf path) exactly when its sink charge is a simple
end of a monochromatic mesh.  All statements are `proved/agent` from
Claims 31, 33, 56, 72--75, 80, and 87 plus elementary splitting
arguments; the verification section reports a finite computational
check in its stated scope only.

Throughout, an occurrence of a mono-charge `C` is an irreducible
monomorphism `m: A -> N` between indecomposables with `coker(m) = C`,
recorded by its quotient `q: N -> C`; `N` is the source of the
occurrence.  Dually for epi charges and kernel inclusions.  Nearer
means dividing in the factor order, toward the canonical anchor.

## 1. Occurring charges avoid the boundary

**Lemma 1.** No occurring mono-charge is projective, and no occurring
epi charge is injective.

*Proof.* If `C = coker(m)` were projective, the quotient `q: N -> C`
would split; `N` is indecomposable and `C` nonzero, so `q` would be an
isomorphism and `A = ker(q) = 0`, contradicting that `m` is a
monomorphism from a nonzero module.  Dually, a kernel inclusion into an
indecomposable with injective kernel would split.  ∎

In particular the mesh ending at an occurring mono-charge and the mesh
starting at an occurring epi charge always exist.

**Lemma 2.** If the source `N` of a monic occurrence is
nonprojective, then `alpha(N) >= 2`; dually for epic occurrences with
noninjective targets.

*Proof.* The irreducible mono `m: A -> N` is isomorphic to a lower arm
of the almost-split sequence ending at `N`.  If `alpha(N) = 1`, the
unique arm `E -> N` has kernel `tau N != 0` and is epic, not monic.
So `alpha(N) >= 2`.  ∎

## 2. The cover dichotomy: no boundary covers

**Theorem 1.** Every fixed-charge factor-order cover in the terminal
category is one of exactly two kinds:

1. an opposite-arm two-middle smoothing (Claim 73), or
2. a cover registered at a three-middle mesh, carrying the two
   complementary actual escapes of Claims 74--75.

The projective/injective AR-boundary alternative of Claim 73's
trichotomy never occurs.

*Proof.* Monic side.  Let `q_0 = q_1 s` be a cover with nearer
occurrence `q_1: N_1 -> C`.  If `N_1` is projective, Claim 87 makes
`q_1` the far extremum of the order, but `q_0` is farther than `q_1`:
contradiction.  So `N_1` is nonprojective, and by Lemma 2's arm
argument `alpha(N_1) in {2, 3}` (Claim 30 caps `alpha` at `3`).  If
`alpha(N_1) = 2`, Claim 73 identifies the cover as the opposite-arm
smoothing.  If `alpha(N_1) = 3`, the cover is registered at the mesh
ending at `N_1`, and Claims 74--75 provide the two upper epic escape
ports together with the actual factorizations of `q_0` through the
mixed bridges.  The epi side is dual, using the dual of Claim 87.  ∎

This deletes the third alternative from Claim 73's consequence and the
"AR boundary termination" from Claim 74's transition list.  It matches
every corpus run: the verifier has never recorded a non-smoothing cover
without a three-mesh registration (`nonlocal_has_three {True: ...}`
across all 1,076 established states plus the seven-point stratum).

## 3. Sinks are exactly the near-extremum strips

Recall Claim 80's construction: strips are the maximal intervals of
consecutive two-middle-smoothing covers inside one fixed-charge order;
every non-smoothing cover separates two consecutive strips and
contributes one directed edge from the strip containing its far
occurrence to the escape strip selected by the injective selection
`sigma`; the resulting directed graph has indegree and outdegree at
most one and is acyclic, so its components are directed paths.

**Theorem 2.** In either complementary forest, a strip is a sink (has
no outgoing edge) if and only if it contains the near extremum of its
order.  Consequently the components of the forest are in bijection
with the occurring charges of both polarities: each component ends at
the near-extremum strip of exactly one fixed-charge order.

*Proof.* A strip's outgoing edge is the one attached to the cover at
its near boundary.  If the strip contains the order's near extremum,
no such cover exists and the strip is a sink.  Otherwise the
near-boundary cover exists and is not a smoothing (strips are maximal
smoothing intervals), so by Theorem 1 it is registered at a
three-middle mesh with actual escapes, and `sigma` selects one: the
strip has an outgoing edge.  Each order is a finite total order, so it
has exactly one near-extremum strip; each strip lies in exactly one
order; and a finite acyclic graph with indegree and outdegree at most
one has exactly one sink per component.  ∎

## 4. Anchors live only in sinks; leak classification

**Lemma 3.** For any occurring charge whose attached mesh (the mesh
ending at a mono-charge; the mesh starting at an epi charge) is
one-middle, the canonical one-mesh occurrence is the near extremum of
that charge's order.  Hence every canonical one-mesh occurrence lies
in a forest sink strip.

*Proof.* Monic side: let the mesh ending at `C` be
`0 -> tau C -> E -> C -> 0` with `E -> C` minimal right almost split.
Any occurrence `q: N -> C` has nonzero kernel, so it is not a split
epimorphism and factors through `E -> C`.  Thus the canonical
occurrence `(tau C -> E, E -> C)` divides every occurrence and is the
order's minimum.  The epi side factors kernel inclusions through the
minimal left almost-split map out of the kernel.  No simplicity
assumption on the charge is needed.  By Theorem 2 the strip containing
a near extremum is a sink.  ∎

**Theorem 3 (leak classification).** Let `pi` be a component of either
forest, and let `C` be the charge of its sink strip's order.  Then:

1. `pi` is a leaf path, that is, `pi` contains a canonical monic or
   epic occurrence at a one-middle mesh (Claim 80's set `L`), if and
   only if the mesh attached to `C` is one-middle.
2. Otherwise `C` is simple, and its attached mesh is monochromatic
   with `alpha in {2, 3}`: all-epic of type `(0,0)` when `C` is a
   mono-charge (`C` cotorsionless), all-monic of type `(alpha,alpha)`
   when `C` is an epi charge (`C` torsionless), by Claim 33.

*Proof.* Every canonical one-mesh occurrence is a near extremum (Lemma
3), so it lies only in sink strips.  A component has exactly one sink
strip (Theorem 2), and all occurrences of that strip carry the sink
order's charge.  So `pi` contains a canonical one-mesh occurrence iff
its sink strip does, iff that occurrence is the anchor of `C` at a
one-middle mesh, iff the mesh attached to `C` is one-middle.  When it
is not, the mesh still exists by Lemma 1, and Claim 33 forces the
monochromatic simple alternative.  ∎

**Corollary 4 (leak count).** Per forest, the number of components
equals the number of occurring charges of both kinds, the leaf
components are exactly those sinking at one-middle anchors, and

```text
#nonleaf components
  = #occurring simple mono-charges ending a type-(0,0) mesh
  + #occurring simple epi charges starting an all-monic mesh.
```

Leakage is therefore indexed by monochromatic meshes carrying a simple
end (epi side of the colour) or simple start (mono side): the same
monochromatic meshes that spawn one-middle meshes through Claim 85 and
anchor the extremality of Claim 72 also absorb every port cascade that
fails to reach a one-mesh anchor.  Mixed meshes never absorb leaks.

## Verification

`--leak-probe` in
[`verify_factor_order_escape_leaf_routing.py`](../../experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py)
walks every forest component from its source to its sink, records
`(is_leaf, kind, simple, alpha, mesh type)` of the sink charge in
`leak_profile`, and reports a failure whenever a nonleaf component
violates Theorem 3.2.  Scope and results (GF(2), right modules,
left-to-right composition, uncapped knitting):

```text
family                     leak_failures  nonleaf sinks (per polarity)
five-point incidence                   0  3 + 3 at alpha=2
six-point incidence                    0  24 + 24 at alpha=2, 1 + 1 at alpha=3
seven-point stratum (328)              0  106 + 106 at alpha=2, 6 + 6 at alpha=3
s5 layer                               0  none (1,000 components, all leaf)
realizable relation corpus             0  none (502 components, all leaf)
Dynkin D4--D8, all orient.             0  none (7,680 components, all leaf)
Dynkin E6--E8, all orient.             0  none (14,784 components, all leaf)
```

Every leaf sink in every run has attached mesh type `(1,0)`,
confirming the converse direction empirically as well.  Nonleaf
components occur only in the incidence families: on the `s5`,
relation-corpus, and Dynkin families every occurring charge has a
one-middle attached mesh, so the component count is exactly `2u`
there.  Nonleaf mono and epi counts agree family by family, as forced
by the self-duality of these corpora.

## Canonical implications

- Record Theorem 1 as a sharpening of Claims 73--74: the factor-order
  cover trichotomy is a dichotomy; boundary covers never occur.
- Record Theorems 2--3 and Corollary 4 as the claim that the forest's
  global geometry is fully classified: components biject with occurring
  charges, and the nonleaf components are exactly the simple ends of
  monochromatic meshes.
- The open quantitative question for the joint cut `(JH)` is now
  precise: bound, per three-middle mesh, how many of its six port
  cascades sink at monochromatic simple charges (observed: at most
  two), and control how many components a single monochromatic simple
  charge can absorb.
