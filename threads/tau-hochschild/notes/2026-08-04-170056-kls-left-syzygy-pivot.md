# KLS candidate: left-syzygy pivot and finite-field structural checkpoint

Date: 2026-08-04T17:00:56+09:00
Agent: codex

## Standing outcome

The Kong--Liu--Shen Han counterexample remains a genuine `tauHan` candidate;
its infinite `+` global dimension has not been decided.  The investigation
produced a reusable explicit construction over `GF(41)`, but also exposed and
corrected an orientation error in the first attack: right `A`-simple
resolutions computed through `Hom_Lambda(M,-)` are opposite/co-plus-side data.
The clean direct test of `+` uses left `A`-simple syzygies.

## New literature input

Armenta, *Protected corners and a trichotomy for Han's conjecture*,
arXiv:2607.20849v1, proves the following exact tools.

- For an elementary algebra, infinite `+` global dimension is equivalent to
  the existence of a vertex `x` for which the `x`-component of
  `Omega^n(S_x)` is nonzero in infinitely many degrees (TeX lines 142--160).
  This is dimension return, strictly weaker than infinite diagonal Ext.
- Infinite `+` and infinite global dimension reduce to strongly connected
  component corners; in particular SCCs of size at most two cannot support a
  Gap-A failure (lines 217--265).
- If the corner `e_x A e_x` is nontrivial and every external in-neighbour of
  `x` has dead return Peirce component, then diagonal Ext is nonzero in every
  positive degree, hence `A` is infinite `+` (lines 747--771).
- More generally, over characteristic zero, finite Hochschild homological
  dimension forces the Hochschild Euler characteristic to equal the number of
  vertices (lines 313--365).  Since KLS has zero positive Hochschild homology,
  this proves `dim HH_0(A)=26`; the Lenzing-boundary condition is automatic and
  cannot distinguish its `+` verdict.

The source was audited against its stated conventions and proofs; these are
`proved/literature` at the displayed scope.

## Explicit KLS construction

The experiment
[`../../../experiments/tau-hochschild/kls-instance/build.py`](../../../experiments/tau-hochschild/kls-instance/build.py)
constructs a valid finite-field representative using

```text
Gamma = End(O,O(E_1),...,O(E_10),O(H),O(2H)),
Lambda = Gamma tensor k[epsilon]/(epsilon^2),
M = Lambda + Fold(O) + sum Fold(D_i) + Fold(F) + Fold(2F).
```

The selected twist is `G=-18H+5 sum E_i`; it minimizes the largest fold among
the symmetric twists tested.  The exact computation record, commands,
conventions, engine commit and finite-field scope are in
[`../../../results/tau-hochschild/kls-gf41-structural-audit.md`](../../../results/tau-hochschild/kls-gf41-structural-audit.md).

Two structural facts materially affect the route.

1. Every obvious projective-vertex epsilon endomorphism lies in `rad^2` of the
   full endomorphism algebra.  Thus singular one-periodicity does not appear as
   a Gabriel-quiver loop; it is mediated through the folded exceptional
   summands.
2. On the right-`A` side the `q` simple begins with the unique irreducible map
   `Fold(F)->P_q`; its kernel has a small ordinary Lambda syzygy supported at
   `o`.  This is useful opposite-side evidence, not the `+` verdict.

For the required left side, dualize the 26 summands.  Then
`End_{Lambda^op}(DM) ~= A^op`, so the same right-approximation machinery
resolves left `A`-simples.  At `q`, `D Fold(O)` kills the apparent
`D Fold(F)->D P_q` arrow.  The next quotient
`Irr(D Fold(O),D P_q)` has ambient dimension three and is the first unresolved
load-bearing calculation.

The underlying `Gamma` resolution gives a more economical description: all
three `P_q` copies of `Fold(O)` occur in degree zero, with no adjacent-degree
`P_q` terms.  The three-map coevaluation `P_q->Fold(O)^3` has equal
60-dimensional kernel and image and a 1,752-dimensional cokernel, with exact
vectors recorded in the result file.  The exceptional-order/homotopy model
suggests that later folds cannot reduce the three-dimensional quotient, but
that assertion still needs a clean chain-level audit before canonical use.

## Precise obstruction and next move

Generic QPA `add(M)` approximations construct enormous redundant direct sums,
and generic radicals of the 400--600 dimensional folded modules dominate even
when the final quotient has dimension at most three.  Direct composition-span
rank calculations remove most of this overhead, but cross-fold Hom bases remain
large.

The next useful route is not another global approximation.  Work on the
dual/left side and compute only the diagonal-return data required by Armenta's
criterion:

1. express the three-dimensional `D Fold(O)->D P_q` quotient in the folded
   complex/homotopy model, where stable endomorphism of each exceptional fold
   is `k` and null-homotopies are explicit;
2. decompose the recorded coevaluation cokernel analytically modulo `add(M)`
   and recover the first non-add kernel and its `q`-component;
3. use one-periodicity only after the actual relative tail is identified;
4. use SCC and protected-corner tests as early exits once the relevant part of
   the basic quiver is available.

Do not combine computations made with different tilting twists: they define
different legitimate KLS algebras, and `+` is not a derived invariant.

## Canonical implications

- Replace the old pairwise-Tor search description by the left-simple
  diagonal-syzygy-return criterion.
- Preserve right-simple KLS computations as co-plus/opposite-side evidence
  unless a Peirce argument explicitly converts them.
- Record `dim HH_0(A)=26` as a proved consequence of the chi-law, not as a
  remaining computation.
- Treat the full `D Fold(O)->D P_q` quotient, not the already-killed
  `D Fold(F)` arrow, as the current KLS discriminator.
