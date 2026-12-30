# A constrained pair has a finitely spaced quotient

Date: 2026-08-25T12:15:50+09:00
Agent: codex

## Purpose

Claim 36 produces only a finitely constrained pair `(M,L)`, so the ordinary
finitely spaced theorem cannot be applied to `M`. The genuinely new directions
are nevertheless ordinary finitely spaced: they form the quotient `M/L`.
This elementary observation restores the three-layer bound exactly where it
is needed.

## Quotient lemma

Let `M` be a module over a finite aggregate `𝒞`, let `L⊂M` be a submodule, and
put `Q=M/L`. Recall that `M^k_{ {L} }` consists of spaces `(V,f,X)` satisfying
`f⁻¹(L(X))=0`.

### Proposition 37

If `M^k_{ {L} }` has a finite spectroid, then `Q` is an ordinary finitely
spaced module.

**Status:** `proved/agent`.

### Proof

Projection defines a functor

`Π:M^k_{ {L} } → Q^k`,

`(V,f,X) ↦ (V,qf,X)`,

where `q:M→Q` is the quotient map.

First inspect an indecomposable `Q`-space `Z=(V,h,X)`. Choose a complement
`U` of `ker h` in `V`. Then

`Z ≅ (ker h,0,0) ⊕ (U,h|_U,X)`.

The first summand is a direct sum of copies of `(k,0,0)`. Consequently every
indecomposable `Q`-space other than `(k,0,0)` has injective structure map.

Now let `Z=(V,h,X)` be such an indecomposable. Since each
`M(X)→Q(X)` is a surjective map of vector spaces, choose a linear lift
`f:V→M(X)` of `h`. Then

`f⁻¹(L(X))=ker(qf)=ker h=0`,

so `Z` is the projection of the avoiding `M`-space
`Z̃=(V,f,X)`.

If `Z̃` decomposed, applying `Π` would decompose `Z`. An avoiding space whose
projection is the zero object is itself zero, so no nonzero summand can
disappear under `Π`. Hence `Z̃` is indecomposable. Likewise, isomorphic lifts
have isomorphic projections. Thus the isoclasses of indecomposable `Q`-spaces,
apart from the single object `(k,0,0)`, inject into the isoclasses of
indecomposable avoiding `M`-spaces. The latter set is finite, proving the
claim.

## Application to a minimal ideal

In Claim 36 put

`Q_A(X)=Ext¹_A(e,X)/Ext¹_Ā(e,X)`.

### Corollary 38

If `A` is representation-finite and `S` is a minimal ideal, then `Q_A` is
finitely spaced. After quotienting its annihilator, it has the rank-two
multiplicative action basis of Claim 33. Moreover,

`dim Q_A(X)≤3`

for every indecomposable `Ā`-module `X` with `Q_A(X)≠0`.

**Status:** `proved/agent`, using Claim 33 for the action basis and Claim 25
for the dimension bound.

### Proof

Claim 36 says that the spaces on `M=Ext¹_A(e,-)` avoiding
`L=Ext¹_Ā(e,-)` have a finite spectroid. Proposition 37 applies. Passing to
the annihilator quotient makes `Q_A` faithful and does not change its nonzero
values. The endomorphism ring of an indecomposable object remains local after
quotienting, so a nonzero-valued indecomposable remains a point of the quotient
spectroid. Claims 33 and 25 now give the assertions.

## Interpretation

The flag separates old and new extension directions:

- `L=Ext¹_Ā(e,-)` consists of extensions already present in the quotient
  algebra;
- `Q_A=M/L` measures precisely the extension directions created by restoring
  the minimal ideal `S`.

The new part is therefore no more complicated locally than an ordinary
finitely spaced module: it has at most three layers and admits a rank-two
partial-permutation action basis. The remaining problem is an extension/gluing
problem, not an unbounded local matrix problem:

1. describe the module extension `0→L→M→Q_A→0` in coordinates coming from a
   normed presentation of `Ā`;
2. normalize its lifts without destroying the quotient's multiplication; and
3. identify the unique possible characteristic-two failure with the
   loop-square base-law fold.

This is the constrained analogue of the same-basis gate in Claim 35.

## Canonical implications

- Claim 33 applies canonically to the quotient of the flagged problem, even
  though it does not apply to `M` itself.
- Any finite certified local analysis need only enumerate the new quotient
  values of dimensions `1`, `2`, and `3`; the old submodule `L` must be handled
  recursively rather than truncated.
- The next algebraic bridge is to identify the flag-extension class with the
  minimal-relation functional of Claim 4.
