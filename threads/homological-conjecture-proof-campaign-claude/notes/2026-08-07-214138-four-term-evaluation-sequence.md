# The four-term evaluation sequence on the gendo-symmetric stratum

Date: 2026-08-07T21:41:38+09:00
Agent: claude

Setting: `B` symmetric, `M = B ⊕ N` a basic generator-cogenerator,
`A = End_B(M)`, `e` the QF-3 idempotent (projection onto `B`),
`Λ = A/AeA ≅ \underline{End}_B(N)`.

## Results (proved/agent)

1. `Hom_B(M, B) ≅ D(M)` as `(A,B)`-bimodules (`B ≅ D(B)` symmetric), so
   `Ae ≅ D(M)` and `Ae ⊗_B eA ≅ D(M) ⊗_B M ≅ D(A)` as `(A,A)`-bimodules
   (dualize `D(W ⊗_B M) ≅ Hom_B(M, D(W))` at `W = D(M)`).
2. The multiplication map therefore becomes a canonical bimodule map
   `ev : D(A) -> A` with image `AeA` (by (L1)), and there is a four-term
   exact sequence of `(A,A)`-bimodules

   ```text
   0 -> ker(ev) -> D(A) --ev--> A -> Λ -> 0,
   ```

   with `dim ker(ev) = dim Λ`, so `ev` injective `<=>` surjective `<=>`
   `A` self-injective.
3. `t(D(A)) = ker(ev)`: the reject of `A` in `D(A)` is already achieved
   by the single canonical evaluation (round 2 gave `t ⊆ ker` and the
   dimensions agree).  Hence `t(D(A)) ≅ D(Λ)` as bimodules, refining the
   round-2 identity on this stratum.

## Assessment

The sequence identifies the stratum-1 obstruction with exactness of the
Fang--Koenig counit of the gendo-symmetric bimodule calculus; the
`(H1)`-derived total `RHom_A(-, A)`-invisibility of `D(Λ)` is the
Reiten-grade shadow of that known open exactness question, not an
independent lever.  A byproduct: in a symmetric-TC2 counterexample
scenario the idempotent ideal `AeA` is never stratifying — the
multiplication `Ae ⊗_B eA -> AeA` has kernel of dimension `dim Λ != 0` —
so stratifying-recollement methods cannot be assumed at the wall.

Wall 1 stands.  Remaining credible directions inside GBC: the
quantitative `2m`-type bound (their open Question) on restricted classes,
and wall 2 (non-self-injective corner, YamDom-relative) where `(H2)` is
genuine extra input.  Neither has a visible short path to the full
conjecture.

## Canonical implications

- Ledger: stratum-1 lever closed (folds into Fang--Koenig); stratifying
  methods excluded at the wall.
