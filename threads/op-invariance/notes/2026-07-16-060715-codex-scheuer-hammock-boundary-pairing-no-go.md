Date: 2026-07-16T06:07:15+09:00
Agent: codex
Type: computation
Campaign: representation-directed-op-algebraically-closed
Strand: hammocks
Related strands: common-core-operators, acyclic-branch-interaction

# Scheuer's hammock boundary isomorphism is not the cross-shore pairing

## Outcome

Scheuer's canonical projective-to-injective boundary isomorphism for a
representation-directed hammock was checked against the published paper and
reconstructed exactly on the crossing, hereditary D5, and commutative-square
controls.  Used directly as coefficients for the representation-labelled
common-core operator, it gives the zero operator.  Even using it only to
transport the intermediate object gives total filtered ranks

    crossing:          5/19,
    hereditary D5:    20/41,
    commutative square: 7/13.

Thus the boundary-object permutation cannot supply the missing universal
linear channel.  A viable hammock construction must retain Scheuer's
vector-space categories, restriction adjunctions, and natural maps before
passing to the boundary posets.

This is a route no-go, not a counterexample to OP and not a failure of
Scheuer's theorem.

## 1. Exact literature input

Tobias Scheuer, *The Canonical Decomposition of the Poset of a Hammock*,
J. London Math. Soc. (2) 49 (1994), 232--243, works with right modules over a
representation-directed algebra.  For every ordinary quiver vertex `a`, the
paper defines the hammock on indecomposables `X` with `X_a != 0`, its
projective boundary poset

    S(A,a)={X : X_a != 0=(tau X)_a, X != P(a)},

and its dual injective boundary poset using `tau^-` and `I(a)`.  The order is
detected by Hom modulo maps whose component at `a` is zero.  The source also
proves:

- every boundary object has `dim X_a=1`;
- `S(A,a)` decomposes into a coideal coming from a one-point extension and an
  ideal coming from a one-point coextension;
- there is a canonical isomorphism
  `gamma_a:S(A,a)->S'(A,a)`, characterized as the unique order isomorphism
  for which the component-Hom from `X` to `gamma_a(X)` is zero; and
- this isomorphism respects the extension/coextension decomposition.

Checkable permanent sources:

- extracted text:
  `references/derived/text/scheuer-canonical-decomposition-hammock-layout-check.txt`;
- provenance and page map:
  `references/derived/text/scheuer-canonical-decomposition-hammock-layout-check.metadata.json`;
- definition and conventions: lines 17--39;
- Theorem 1.1 and the dual boundary: lines 47--64;
- one-dimensional boundary lemma: lines 168--176;
- vector-space-category projective/injective boundaries and the uniqueness
  characterization: lines 265--320;
- compatibility with the canonical decomposition: lines 325--341;
- restriction/adjunction realization: lines 347--429.

Because the scan's formula glyphs are imperfect in extracted text, the
load-bearing pages were also rendered permanently for visual verification:

- `references/derived/pages/the-canonical-decomposition-of-the-poset-of-a-hammock_p1.png`;
- `references/derived/pages/the-canonical-decomposition-of-the-poset-of-a-hammock_p6.png`;
- `references/derived/pages/the-canonical-decomposition-of-the-poset-of-a-hammock_p7.png`.

The theorem above is recorded at `proved/literature` in its exact stated
scope.  No OP statement is attributed to Scheuer.

## 2. Exact reconstruction on the controls

For each original quiver vertex `a`, the permanent script reconstructs the
two boundary sets from the exact QPA dimension vectors and `tau,tau^-` data,
omitting `P(a),I(a)`.  It verifies `dim X_a=1`.  For boundary objects `X,Y`, it
computes whether some exact Hom basis map has a nonzero `a`-component; this is
Scheuer's quotient-Hom order.  It enumerates all order isomorphisms and retains
those with zero component-Hom from `X` to its image.

For every vertex of all three directed controls, exactly one isomorphism
survives.  The JSON records all pairs.  Hence the implementation is not using
an arbitrary matching: it reconstructs the literature characterization.

The loop-with-two-exits control is deliberately omitted because it is not
representation-directed and Scheuer's theorem does not apply.

## 3. Three direct coefficient candidates

Write the linear channel domain as

    (L_A J_x)(s,m) tensor (J_y R_B)(n,t).

Let `G(u,v)` be the number of original vertices `a` for which
`gamma_a(u)=v`.  Three direct decategorifications were tested rank by rank:

1. keep `n=m` and use coefficient `G(x,y)G(s,t)`;
2. transport the middle and use
   `G(m,n)G(x,y)G(s,t)`; and
3. transport only the middle, using coefficient `G(m,n)` and summing all
   channel/source/target labels with coefficient one.

The exact total filtered ranks are:

| control | relative dimension | fixed middle, all labels | transported, all labels | transported middle only |
|---|---:|---:|---:|---:|
| crossing `7961` | 19 | 0 | 0 | 5 |
| hereditary D5 `519186` | 41 | 0 | 0 | 20 |
| commutative square `1934` | 13 | 0 | 0 | 7 |

These are exact integer matrices; the ranks are computed by modular row
reduction over `F_1000003`.  In particular none can satisfy the filtered
partial-inverse equations.

The zero ranks of the first two candidates are conceptually consistent with
Scheuer's characterization: `gamma_a` is defined by a **zero** component-Hom
condition.  It identifies the projective and injective boundary posets; it is
not a nondegenerate bilinear pairing between their component maps.

## 4. Pivot within the hammock route

The paper contains strictly richer data before `gamma_a` is decategorified:
restriction to a convex idempotent has left and right adjoints, natural
surjection/injection maps, and vector-space-category realizations of the
one-point extension and coextension pieces.  Those maps are the remaining
literature-supported candidate for coupling the relative exterior-cross-effect
complexes from
`2026-07-16-055637-codex-exterior-cross-effect-fork-complex-and-three-branch-control.md`.

The next legitimate discriminator is therefore:

1. build the Q and S prefix/suffix channel spaces as restricted
   vector-space-category objects;
2. apply the actual adjunction unit/counit maps before taking component
   dimensions or the boundary-poset isomorphism;
3. take the square-free exterior cross-effects of those maps; and
4. test whether the resulting chain pairing has the full crossing rank and is
   compatible with source insertion.

Repeating boundary permutations, even with the canonical `gamma_a`, is now a
closed route.

## Reproduction

- Script:
  `experiments/op-invariance/representation_labelled_tensor_channel_operator.py`
- Command:
  `bash tools/uv-run python experiments/op-invariance/representation_labelled_tensor_channel_operator.py`
- Certificate:
  `data/op-invariance/representation_labelled_tensor_channel_operator.json`
- Summary:
  `results/op-invariance/representation_labelled_tensor_channel_operator.md`
- Recorded run: `2026-07-16T06:06:53+09:00`.

## Proposed ledger changes

1. Add Scheuer's canonical hammock decomposition and boundary isomorphism at
   `proved/literature`, with the permanent source and line locators above.
2. Record at `verified-computationally` that every direct object-level
   Scheuer-gamma coefficient candidate has the displayed deficient ranks on
   the three exact directed controls.
3. Close the boundary-permutation version of P2 and refocus it on the full
   restriction/adjunction vector-space functors and their natural maps.
4. Keep the exterior-cross-effect P1 route active; the missing datum is now a
   natural cross-shore chain pairing, not the fork object's normalization.
