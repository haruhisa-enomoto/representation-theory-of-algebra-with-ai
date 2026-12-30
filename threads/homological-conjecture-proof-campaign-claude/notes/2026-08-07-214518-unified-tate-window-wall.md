# The unified Tate-window wall on the Morita stratum

Date: 2026-08-07T21:45:18+09:00
Agent: claude

Setting: `B` self-injective (not necessarily symmetric), `ν` its Nakayama
equivalence, `M' = Ae` the Mueller generator-cogenerator, `A = End_B(M')`
a Morita algebra, `N` the non-projective part of `M'`.

## (H2) collapses to a twisted orthogonality (proved/agent modulo G2)

On this stratum `D(Ae)` is projective-injective as a right `A`-module
(`Hom_B(Ae, D(B)) ≅ D(Ae)` and `D(B) ∈ add B`), so in the round-4
adjunction the inner `RHom_A(D(Ae), A)` is concentrated in degree 0 and
equals `W := Hom_A(D(Ae), A) ≅ (Ae)^σ` for the twist `σ` with
`D(Ae) ≅ (eA)^σ`.  Hence, under `(H1)`,

```text
Ext_A^i(D(A), A) ≅ Ext_B^i(M', (M')^σ) for all i >= 1.
```

Gap G2 (to verify next session): `σ` agrees with the Nakayama twist,
i.e. `(M')^σ ≅ ν M'`.  For symmetric `B` both twists are trivial and the
statement is consistent with (H2) being automatic there.

## Unification via twisted Serre duality

Over self-injective `B` the stable category has Serre functor `ν ∘ Ω`,
giving `\widehat{Ext}^i(N, νN) ≅ D \widehat{Ext}^{-i-1}(N, N)`.  Thus:

- `(H1)`: `\widehat{Ext}^{>=1}(N, N) = 0`;
- `(H2)` (via the collapse and G2): `\widehat{Ext}^{>=1}(N, νN) = 0`,
  equivalently `\widehat{Ext}^{<=-2}(N, N) = 0`.

The two GBC hypotheses are exactly the two halves of the Serre-duality
pair.  Wall 1 in final unified form, for every self-injective corner:

```text
(W) No self-injective algebra B admits a non-projective module N whose
    stable self-extension algebra is concentrated in Tate degrees {-1,0}.
```

For such an `N` (indecomposable WLOG), `\widehat{Ext}^*(N,N)` is the
graded algebra `Λ ⋉ D(Λ)[1]` with `Λ = \underline{End}(N)` local — a
graded trivial extension.  For symmetric `B` this is the classical TC2
wall; the unification shows GBC's stratum 1 adds no second independent
problem, and conversely that proving `(W)` settles the entire Morita
stratum of GBC in one stroke.

Campaign state after round 8: `GBC_all` = `(W)` (stratum 1, modulo G2)
+ wall 2 (`pd_B D(B) = infinity` corners, Yamagata-relative), with
stratum 2 settled vacuously.

## Canonical implications

- Ledger updated: wall 1 restated as the Tate-window statement `(W)`;
  G2 recorded as the first task of the next session.
