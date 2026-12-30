# GBC's difficulty floor is symmetric TC2; start of the (H2) translation

Date: 2026-08-07T21:31:40+09:00
Agent: claude

## Theorem (floor): GBC_all implies TC2 for symmetric algebras

Status: proved/agent.

Claim: if `GBC(A')` holds for every gendo-symmetric `A'`, then every
finitely generated self-orthogonal module over a symmetric algebra is
projective (Tachikawa's second conjecture restricted to symmetric
algebras, in full).

Proof.  Let `B` be symmetric and `N` self-orthogonal
(`Ext_B^{>=1}(N,N) = 0`).  Set `M := B ⊕ N`, a generator-cogenerator
(`D(B) ≅ B`), and `A' := End_B(M)`, a gendo-symmetric algebra.  Since `B`
is self-injective, `Ext_B^{>=1}(N, B) = 0` automatically, so
`Ext_B^{>=1}(M, M) = 0` and Mueller's theorem gives `domdim A' = ∞`;
`(H2)` holds for gendo-symmetric algebras with infinite dominant
dimension (Fang--Koenig; also via Cruz--Marczinzik's Corollary for
gendo-symmetric algebras, arXiv:2508.18398v1, TeX lines 1183 ff.), so `A'`
is Gorenstein projective as a bimodule.  `GBC(A')` then makes `A'`
self-injective.  For `A' = End_B(M)` with `M` a generator-cogenerator, the
functor `Hom_B(M,-)` sends `add D(B)` onto the projective-injective
`A'`-modules and `add M` onto all projectives; if `A'` is self-injective,
every projective `Hom_B(M, M')`, `M' ∈ add M`, is injective, which forces
`add M ⊆ add D(B) = add B`.  Hence `N` is projective.  ∎

Together with the elementary converse on that stratum (`A'` self-injective
forces `N ∈ add B` as above, and conversely `N` projective makes
`A' ≅ End_B(B^k)` Morita-symmetric), the gendo-symmetric stratum of
`GBC_all` is exactly symmetric `TC2_all`.  This sharpens the round-1
correction: the wall is not merely "generator-relative" TC2 — the
generator condition costs nothing over a self-injective base.

Strategic consequence: any full proof of `GBC_all` settles a 50-year-old
named problem.  This is the campaign's honest difficulty floor; all other
census sinks (`GPC`, `IGWTC`) contain the same or larger TC2 kernels.

## Reduction question (next target): is the QF-3 corner self-injective?

For gendo-symmetric `A` the corner `B = eAe` is symmetric.  Candidate
lemma (open): `(H1) + (H2)` force `B = eAe` to be self-injective.  If
true, `GBC_all` reduces exactly to TC2-for-generator-cogenerators over
self-injective algebras: `B` self-injective, `M` a generator-cogenerator
with `Ext_B^{>=1}(M, M) = 0` (Mueller form of (H1)) must be projective.
This would make the gendo-symmetric wall the only wall.

## Start of the (H2) translation to (B, M)

Setup: `A = End_B(M)`, `M = B ⊕ N` basic generator-cogenerator, right
modules, `f ∈ A` the idempotent projecting `M` onto `B`.

- `A ≅ D(M ⊗_B D(M))` and `D(A) ≅ M ⊗_B D(M)` as `(A,A)`-bimodules
  (tensor-hom duality; proved/agent, elementary).
- `_AM ≅ Af` is projective as a left `A`-module and `D(M) ≅ D(Af)` is the
  injective right `A`-module cogenerating the `f`-block.
- `Tor_j^B(M, D(M)) ≅ D Ext_B^j(M, M)`, so under `(H1)` the derived
  tensor `M ⊗^L_B D(M)` is concentrated in degree 0 and equals `D(A)`.
- Derived tensor-hom adjunction then gives, under `(H1)`:

```text
Ext_A^i(D(A), A) ≅ H^i RHom_B(M, RHom_A(D(Af), A)).
```

So `(H2)` is the acyclicity of `RHom_B(M, RHom_A(D(Af), A))` in positive
degrees — the same invariant with `D(A)` replaced by its `f`-block only.
A naive candidate `Ext_B^i(νM, M)` is refuted by calibration data: for the
Auslander algebra of `kA_2`, `Ext^1_B(νM, M) != 0` while the computed
Mueller range is 2 (first nonzero `Ext^i_A(D(A), A)` at `i = 2`).

## Canonical implications

- Ledger: hardness floor updated to full symmetric TC2; new reduction
  target (corner self-injectivity) recorded as the active route.
