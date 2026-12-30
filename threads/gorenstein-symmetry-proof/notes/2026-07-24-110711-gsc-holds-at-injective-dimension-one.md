# Stratum P-1: GSC holds when either self-injective dimension is at most one

Date: 2026-07-24T11:07:11+09:00
Agent: claude

## Theorem

Let `A` be a finite-dimensional algebra over an arbitrary field `k`. If
`id(_A A) <= 1` or `id(A_A) <= 1`, then both self-injective dimensions are
finite and equal (both `0` or both `1`). In particular `GSC(A)` holds for
every algebra with either self-injective dimension at most `1`.

Status: proved/agent over an arbitrary field, with the two classical
ingredients audited to primary sources below (Bongartz completion reproved
self-contained; summand count by Miyashita over artinian algebras; Zaks
equality already audited in the sibling thread).

## Proof

Both self-injective dimensions are Morita invariant, so assume `A` basic
with `n = n(A)` simple modules. By the audited duality translation
(sibling conventions), a length-`l` injective coresolution of `_A A`
dualizes under `D` to a length-`l` projective resolution of the right
module `T := D(A)_A` and conversely, so `pd T = id(_A A)`. For basic `A`,
`T = D(A e_1) ⊕ ... ⊕ D(A e_n)` is the direct sum of the `n` pairwise
nonisomorphic indecomposable injective right modules, one copy each.

Assume `id(_A A) <= 1`, so `pd T <= 1`. Duality gives self-orthogonality:
`Ext^i_{mod-A}(T, T) ≅ Ext^i_{A-mod}(A, A) = 0` for `i > 0`.

Step 1 (Bongartz completion; self-contained, field-free). Let
`d = dim_k Ext^1(T, A)`, let `e_1, ..., e_d` be a `k`-basis of
`Ext^1(T, A)`, and let `e ∈ Ext^1(T^d, A) = Ext^1(T, A)^d` be the class
with `i`-th component `e_i`, realized by a short exact sequence

```text
(*)   0 -> A -> E -> T^d -> 0.
```

Then `U := T ⊕ E` is a tilting module of projective dimension at most `1`
in the classical sense (`pd <= 1`, `Ext^1(U, U) = 0`, and condition (c):
a short exact sequence `0 -> A -> U' -> U'' -> 0` with `U', U'' ∈ add U`):

- `pd E <= 1`: for `i >= 2` the long exact sequence of `(*)` traps
  `Ext^i(E, M)` between `Ext^i(T^d, M) = 0` and `Ext^i(A, M) = 0`.
- `Ext^1(T, E) = 0`: apply `Hom(T, -)` to `(*)`; the connecting map
  `Hom(T, T^d) -> Ext^1(T, A)` sends the `i`-th coordinate injection
  `T -> T^d` to the pullback of `e` along it, which is `e_i` by
  construction, so it is surjective; and `Ext^1(T, T^d) = 0`.
- `Ext^1(E, T) = 0`: `Hom(-, T)` on `(*)` traps it between
  `Ext^1(T^d, T) = 0` and `Ext^1(A, T) = 0`.
- `Ext^1(E, E) = 0`: `Hom(-, E)` on `(*)` traps it between
  `Ext^1(T^d, E) = Ext^1(T, E)^d = 0` and `Ext^1(A, E) = 0`.
- Condition (c) is witnessed by `(*)` itself.

Step 2 (summand count). `B := End_A(U)` is a finite-dimensional
`k`-algebra. `Hom_A(U, -)` restricts to an additive equivalence
`add U -> proj B`; both sides are Krull--Schmidt, so isomorphism classes
of indecomposable summands of `U` correspond to indecomposable projective
`B`-modules, hence to simple `B`-modules. By Miyashita's Grothendieck
group isomorphism for tilting modules over artinian algebras (Theorem
1.19 and its Corollary 1, applied over `A^op` since his conventions use
left modules; the simple count is invariant under passing to the opposite
side), `B` and `A` have the same number of simple modules. Hence `U` has
exactly `n` isomorphism classes of indecomposable summands. `T` alone
already has `n` pairwise nonisomorphic indecomposable summands, so every
indecomposable summand of `E` is isomorphic to one of them:
`E ∈ add T`, that is, `E` is injective.

Step 3 (conclusion). `(*)` is now a coresolution of `A_A` by injective
right modules of length `1`: `id(A_A) <= 1`. With both sides finite,
Zaks's equality (audited `zaks-1969`) gives `id(A_A) = id(_A A)`; the
values are both `0` or both `1`. The mirrored orientation is the same
statement over `A^op`. QED

## Remarks and provenance

- Bongartz, *Tilted algebras*, LNM 903 (1981), works over an
  algebraically closed field with right modules. Section 2.1: the
  completion lemma ("Lemma. Let T ∈ modA satisfy pdim T <= 1 and
  Ext(T,T) = 0. Then there is some X ∈ modA such that T ⊕ X is a tilting
  module", derivative
  `references/derived/text/bongartz-tilted-algebras.txt` lines 798--801,
  proof lines 802--812) and the count theorem ("(a) <=> (b): T tilting iff
  pdim <= 1, Ext^1(T,T) = 0, and r = number of types of simple
  A-modules", lines 856--876). Step 1 above is his construction with the
  algebraically closed hypothesis observed to be unused; nothing beyond
  `k`-linear algebra and Krull--Schmidt enters.
- Miyashita, *Tilting modules of finite projective dimension*, Math. Z.
  193 (1986). Definition of tilting of `pd <= r` (derivative
  `references/derived/text/miyashita-tilting-finite-pd.txt` lines 14--30;
  his remark: `r = 1` recovers classical tilting), Theorem 1.19 (`Ext`
  gives `G_0(A) ≅ G_0(B)` for artinian algebras, lines 457--474),
  Corollary 1 (equal simple counts, lines 478--480), and the count
  sentence in Corollary 2's proof (lines 483--487). Arbitrary base field.
- Mantese--Reiten, *Wakamatsu tilting modules*, J. Algebra 278 (2004)
  (derivative `references/derived/text/mantese-reiten-wakamatsu-tilting.txt`):
  their Proposition 4.4 gives tilting-ness of a finite-`pd` Wakamatsu
  tilting `T` from `findim` finiteness or from `id` finiteness on the
  *same* side as the conclusion (lines 800--825); it does not give this
  stratum's cross-side statement. Recorded to prevent a side-confusion
  regression; compare the AR 6.10 correction in the sibling thread.
- The statement of this stratum is presumably classical, but no explicit
  source for "either `id <= 1` implies Gorenstein" surfaced in this
  session's targeted lookups; the proof above is complete and
  self-contained modulo the audited citations.

## The exact wall at `id = 2`

The universal extension handles only `Ext^1`. For `pd T = 2` the same
construction still kills `Ext^1(T, E)`, but condition (c) must become a
length-2 coresolution and the obstruction `Ext^2(T, -)` cannot be
absorbed by a single universal extension: this is exactly the open
completability problem for partial tilting modules of higher projective
dimension (equivalently the 3-term presilting wall of Normal form C).
Stratum P-2 must either use silting-theoretic completability input or the
cogenerator structure of `T`.

## Canonical implications

- New claim `gorenstein-symmetry-proof:1` (this theorem). The campaign
  frontier moves to `id = 2`.
- Sibling counterexample thread: any GSC counterexample must have its
  finite side at `id >= 2`, over every field; recorded as a new exclusion
  in its ledger citing this claim.
