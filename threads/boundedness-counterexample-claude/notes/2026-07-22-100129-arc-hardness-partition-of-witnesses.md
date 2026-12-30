# ARC-hardness partition of boundedness witnesses

Date: 2026-07-22T10:01:29+09:00
Agent: claude

Conventions: finitely generated right modules over an Artin algebra `A`,
Enomoto's boundedness setting (thread ledger).  `I = D(_A A)` is the basic
injective cogenerator of `mod-A`.  Recall the fixed-algebra arrow
`BC_R(A) => ARC_R(A)`
([`homological-implications:19`](../../homological-implications/CLAIMS.md#19-boundedness-projinj-and-maximal-self-orthogonal-branch)).
This note refines that arrow into a partition of the witness space, with
direct steering consequences.

## Lemma A (full-regular witnesses are ARC refutations)

Let `U = A_basic ⊕ N` be a basic self-orthogonal module containing every
indecomposable projective, `N != 0` with no projective summands.  Then `N`
is an ARC_R(A) counterexample, and conversely every ARC_R(A)
counterexample `N` gives the witness `basic(N ⊕ A)` with
`|N ⊕ A| >= |A| + 1`.

Proof.  Self-orthogonality of `U` includes `Ext^{>0}(N,N) = 0` and
`Ext^{>0}(N, P) = 0` for every indecomposable projective `P`, hence
`Ext^{>0}(N, A) = 0`; `N` is non-projective because it is nonzero without
projective summands.  That is exactly the ARC premise with a
non-projective conclusion witness.  Conversely `Ext^{>0}(A, -) = 0` and
`Ext^{>0}(N, N ⊕ A) = 0` make `N ⊕ A` self-orthogonal, and its basic
version has at least `|A| + 1` non-isomorphic summands.  ∎

## Lemma B (full-cogenerator witnesses are opposite-ARC refutations)

Let `U = I ⊕ N` be basic self-orthogonal containing every indecomposable
injective, `N != 0` with no injective summands.  Then `D(N)` is an
ARC_R(A^op) counterexample, and conversely.

Proof.  Apply the standard duality
`Ext^i_A(X,Y) ≅ Ext^i_{A^op}(DY, DX)`.  Self-orthogonality of `N` gives
self-orthogonality of `DN` over `A^op`.  The cross condition
`Ext^{>0}_A(I, N) = 0` translates, using `D(I) = _A A` = the regular
right `A^op`-module, into `Ext^{>0}_{A^op}(DN, A^op) = 0`.  The other
cross direction `Ext^{>0}_A(N, I) = 0` is automatic since `I` is
injective.  `DN` is non-projective over `A^op` because `N` has no
injective summands.  The converse composes Lemma A over `A^op` with the
duality.  ∎

## Corollary C (local dichotomy)

Over a local Artin algebra `A`, the indecomposable projective is `A` and
the indecomposable injective is `D(A)`.  Hence every BC witness over `A`
falls into exactly one of:

1. contains `A` as a summand — then it is an ARC_R(A) refutation
   (Lemma A);
2. contains `D(A)` as a summand — then it is an ARC_R(A^op) refutation
   (Lemma B);
3. all summands are non-projective and non-injective — the only
   BC-specific case.

In particular **every partner hunt for the self-orthogonal injective
cogenerator `D(Γ)` of claim 10 is an ARC_R(Γ^op)-refutation hunt**: any
success would refute the Auslander–Reiten conjecture at `Γ^op`.  This
strengthens the claim-10 identification (which had recorded only the
TC1-protection of the specific pair `(D(Γ), Γ)`): the entire
injective-pairing route, including the note's "Tor-design" and deeper
partner enumerations, is ARC-hard, which explains the uniform walls both
threads hit there.  Not an exclusion — refuting ARC would refute BC —
but the route inherits the difficulty of a much-attacked conjecture and
loses the a-priori advantage BC hunting has over ARC hunting.

## Corollary D (self-injective local collapse)

For a self-injective local Artin algebra `A`, the conditions `BC_R(A)`,
`ARC_R(A)`, and `TC2(A)` are equivalent.  Indeed `A` is then the unique
indecomposable projective and injective; a single self-orthogonal
non-projective indecomposable `N` yields the witness `N ⊕ A`
(`Ext^{>0}(N,A) = 0` by injectivity of `A`, `Ext^{>0}(A,N) = 0` by
projectivity), and conversely a witness must contain a self-orthogonal
non-projective summand, refuting `TC2(A)`.  Combined with the recorded
`ARC(A) <=> TC2(A)` for self-injective algebras, all three coincide.
So the self-injective local stratum (quantum complete intersections,
Liu–Schulz algebras, dihedral blocks) is exactly TC2-refutation and
should be treated as protected-hard, not as open BC hunting ground.

## Corollary E (host discipline for pair hunts)

Over a 2-simple host with projective-injective `E` (claim 8), a pair
`(W_1, W_2)` of non-projectives with `W_1` or `W_2` the non-projective
indecomposable injective `I_2` makes `E ⊕ W_1 ⊕ W_2` contain the full
cogenerator, hence lands in Lemma B: ARC_R(A^op)-hard.  Pair hunts
should therefore require both members non-projective **and**
non-injective to stay in the BC-specific region.  (Dually, a pair
member equal to the non-injective projective `P_2` lands in Lemma A.)

## Canonical implications

- The local axis of this thread is re-scoped: partner hunts for `D(Γ)`
  (claim 10's remaining gap, the Tor-design, deeper enumeration around
  the injective) are deprioritized as ARC-hard; BC-specific local
  hunting means pairs of non-projective non-injective self-orthogonal
  modules.
- Pair hunts over claim-8 hosts add the non-injectivity filter.
- Self-injective local bases are TC2-territory and are excluded from
  BC-specific search (they may still serve as corners of larger
  non-self-injective hosts).
