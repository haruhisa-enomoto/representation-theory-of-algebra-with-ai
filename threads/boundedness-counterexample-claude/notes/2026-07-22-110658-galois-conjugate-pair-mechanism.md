# The Galois-conjugate-pair mechanism and the exotic-rigidity frontier

Date: 2026-07-22
Agent: claude
Engine: qpa-rust Python binding (`import qpa`), right modules, GF(2).

## 1. σ-symmetry dissolves the Ext-order wall (lemma)

Let `Λ` be a split GF(2)-algebra, `Λ₄ = Λ ⊗ GF(4)`, and `σ` the
semilinear Frobenius twist.  The twist functor is exact and preserves
projectives, so for all `Λ₄`-modules `X, Y` and all `i`:

```text
Ext^i(X^σ, Y^σ) ≅ Ext^i(X, Y)^σ,   hence
Ext^i(X^σ, X) ≅ Ext^i(X, X^σ)^σ.
```

Consequently for a Galois-conjugate pair `(X, X^σ)`, ONE-WAY all-degree
Ext-vanishing implies MUTUAL vanishing.  The directed-Ext-order wall
that blocked every measured pair hunt cannot exist on the
conjugate-pair stratum.  If `X` is self-orthogonal, `X ≇ X^σ`, and
`Ext^{>0}(X, X^σ) = 0`, then `M = res_{GF(4)/GF(2)} X` is an
indecomposable self-orthogonal `Λ`-module with End-residue GF(4), and
by claim 6, `M ⊗ M` over the LOCAL algebra `Λ ⊗ Λ` (for local split
`Λ`) is basic self-orthogonal with 2 non-isomorphic summands — a
boundedness counterexample.  `lib/tensor_words_qpa.py` verifies such a
candidate directly over the tensor algebra.  This complements claim 9
(odd-characteristic descent of σ-STABLE modules); here char 2 is fine
and the target is σ-MOVED modules.

## 2. Loewy-2 modules are never rigid over 2-generated locals (lemma)

Any module annihilated by rad² is a module over `Λ/rad²` (a Kronecker-
type radical-square-zero algebra), where it sits in the full pencil
family; a nonsplit extension over `Λ/rad²` stays nonsplit over `Λ`.
Hence every non-semisimple Loewy-length-2 module over a 2-loop local
algebra has `Ext¹ ≠ 0` — in particular ALL point modules, of every
degree.  This re-derives claim 7's tangent obstruction and shows exotic
RIGID modules need Loewy length ≥ 3, so GF(2)-dimension ≥ 6.

## 3. GF(4)-uniserial towers are never rigid (measured)

The natural Loewy-≥3 exotic candidates are towers with GF(4)-layer-dims
(1,1,...,1): x acts as identity shifts, y as `C^{a_k}` shifts
(`C` = companion of `t²+t+1`).  Two engine sweeps:

- Commuting ansatz: `Λ = GF(2)<x,y>/(x²+y²+xy, x²+y²+yx, words^L)`,
  slopes `(ω, ω, ...)`.
- Transversally pinned slopes: `Λ = GF(2)<x,y>/(xy+yx+y², x²+y², words^L)`,
  where the two bilinear layer-conditions have resultant `t²+t+1`, so
  the slope sequence is forced to alternate `(ω, ω², ω, ...)` — a
  DISCRETE conjugate set, no slope tangent.

Both give the identical Ext¹ pattern for the depth-ℓ tower over the
cutoff-L algebra (L = 3..6): `Ext¹ = 8..12` for ℓ < L and
`Ext¹ = 2` at full depth ℓ = L, End-residue GF(4) throughout, always
indecomposable, never projective.  The persistent 2-dimensional class
at full depth is the SELF-STACKING extension: socle-type = top-type
(both GF(4)-dim 1), so the tower extends itself GF(4)-linearly.  Slope
pinning cannot remove it.  A 3-generator variant `(I, C, C²)` with up
to all 7 admissible quadratic relations has Ext¹ = 6: more generators
add top-layer freedom faster than relations remove it.

Conclusion: uniserial-over-GF(4) shapes are structurally non-rigid.
Exotic rigid candidates must have NON-UNIFORM GF(4)-layer dimensions
(e.g. GF(2)-shapes (2,4), (4,2), (2,2,2)-non-tower), where
self-stacking is obstructed by top/socle type mismatch.  The
systematic sweep `exotic-rigid-local-hunt-python-qpa.py` (21
nonmonomial subspace algebras, cutoff 4, modules ≤ dim 6) covers
exactly this stratum; dims 8 remain for a second round.

## 4. Where this leaves the strata

- The tensor-word criterion scans (codex claim 20) cap EXACTLY at
  rank^t on every measured host: codex19 (2,4,8), trivext-K2-M0
  (3,9,27), B(2,1) and B(2,2) (2,4,8), and the mixed two-factor
  families (codex19 ⊗ K2-M0 = 6).  Each exact cap is a verified BC
  instance on the corresponding tensor power.
- One certified exotic-rigid local module remains the single most
  leveraged target: it finishes the campaign outright via claim 6.
