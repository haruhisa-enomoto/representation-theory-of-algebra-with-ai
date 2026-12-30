# The AR mesh reconstructs a graded Auslander corner, not the filtered algebra

Date: 2026-08-25T21:16:00+09:00
Agent: codex
Status: proved/literature, with elementary corner identifications

## Result

Let `A` be a basic finite-dimensional representation-finite algebra over the
algebraically closed field `k`. Choose one representative of every
indecomposable `A`-module, let `M` be their direct sum, and choose the
opposite convention in the Auslander algebra

```text
Γ = End_A(M)ᵒᵖ
```

so that `Hom_A(M,-)` identifies `mod A` with `proj Γ`. Let `e∈Γ` be the
idempotent belonging to the summand `A` of `M`. With this convention

```text
eΓe ≅ A.                                             (132.1)
```

Put `J=rad Γ` and define a filtration of the distinguished corner by

```text
FⁿA = eJⁿe.                                          (132.2)
```

Then:

1. `mod A` is a finite strict `τ`-category.
2. Its associated completely graded category for the categorical radical is
   equivalent to the complete mesh category of its Auslander--Reiten
   `τ`-species.
3. Under `mod A≃proj Γ`, restriction to the objects corresponding to the
   indecomposable projective `A`-modules identifies

   ```text
   gr_F A = ⊕ₙ eJⁿe/eJⁿ⁺¹e
   ```

   with the corresponding full idempotent corner of that mesh category.
4. The ladder recursion computes every layer `FⁿA(x,y)/Fⁿ⁺¹A(x,y)` from the
   AR `τ`-species. Since the radical is nilpotent here, the recursion also
   computes every Hom length by a finite sum.

Thus the AR data supplies a canonical graded multiplication table for a
distinguished corner whose ungraded algebra is `A`. It does **not** by itself
split the filtration `(132.2)` or recover the multiplication of `A` from its
leading terms.

## Iyama's exact input

For a right `τ`-category `C`, Iyama's Radical Layers Theorem gives exact
sequences for all powers and layers of its categorical radical. In the local
derivative of *τ-Categories I: Ladders*, the theorem is stated at lines
849--863. The ladder recursion at lines 1365--1386 computes its terms from
the AR quiver. The actual reconstruction statement is Theorem 9.2 at lines
1722--1803:

```text
Gr(C) ≃ M̂(Â(C)),
```

where the right side is the complete mesh category of the AR `τ`-species.
The species, rather than merely its underlying translation quiver, retains
the division rings, irreducible bimodules, and mesh pairings.

The applicability to module categories is explicit: `mod A` is a strict
`τ`-category, with almost split sequences in the interior and the usual
projective and injective boundary sequences. A modern exact statement is in
Iyama--Nakaoka--Palu, local TeX lines 2396--2405. Their lines 3726--3736 give
the useful layer formula

```text
(C/rad C)(-,θᵢX) ≅ (radⁱC/radⁱ⁺¹C)(-,X),           (132.3)
```

and, when the radical intersection is zero, the Hom length is the sum of the
multiplicities of `Y` in the objects `θᵢX`. Their reconstruction statement is
at lines 4039--4047.

The Auslander bridge is also explicit in Iyama's paper *The relationship
between homological properties and representation theoretic realization of
artin algebras*. Local TeX lines 297--300 recall that a representation-finite
algebra `A` has an Auslander algebra `Γ` with `mod A≃proj Γ`; lines 677--699
characterize this realization intrinsically.

These statements are independent of the BGRS normalization and form
theorems.

## The corner identification

The equivalence `mod A≃proj Γ` sends the summand `A⊂M` to the projective
`Γe`. Its endomorphism algebra is the corresponding corner. With the chosen
opposites this is `(132.1)`.

The categorical radical between projective `Γ`-modules is the matrix ideal
of maps represented by `J`. A composite of `n` categorical-radical maps is
therefore represented by `Jⁿ`. Restricting source and target to the summands
of `Γe` gives exactly `eJⁿe`; restricting the graded mesh equivalence gives
assertion 3.

Because `A` is representation-finite, `mod A` has only finitely many
indecomposable objects and its radical is nilpotent. Hence the products in
Iyama's complete grading are finite and no convergence issue remains.

## The filtration guard

Although

```text
F¹A = rad A,
```

one must not replace `(132.2)` silently by the ordinary Loewy filtration.
For `n≥2`, `FⁿA` permits factorizations through all `A`-modules, whereas
`(rad A)ⁿ` permits only the intermediate projective objects occurring in the
corner `A`.

The smallest example is `A=k[ε]/(ε²)`. In `mod A`, multiplication by `ε` on
the regular module factors as

```text
A → A/(ε) → A,
```

the quotient followed by the socle inclusion. Both maps are radical, so
`ε∈F²A`; but `(rad A)²=0`. Thus

```text
(rad A)ⁿ ⊆ FⁿA
```

can be strict even for a representation-finite Nakayama algebra.

This is the precise reason that mesh reconstruction does not settle the
campaign automatically. It gives the graded Auslander or AR filtration and
all of its compositions. The normed-basis theorem still has to choose
compatible lifts in the distinguished corner, compare that filtration with
the path/ray filtration, and remove the resulting filtered deformation
classes. The order-two cubic mark is exactly the kind of higher correction
which an associated-graded theorem alone cannot normalize.

## Campaign use

The theorem supplies three safe uses of Iyama theory.

1. Radical-layer dimensions and vanishings needed in a local carrier can be
   obtained by the finite `θᵢ` recursion instead of separate path counts.
2. A proposed extra composite can be rejected whenever it would create a
   graded Hom class absent from the mesh corner.
3. Exact computation may construct the finite AR `τ`-species and its mesh
   corner, leaving only the filtered lifting problem for human analysis.

It does not authorize the inference `AR quiver ⇒ A`, nor does it make a
filtered splitting or a normed multiplicative basis formal.

## Canonical implications

- Admit the AR mesh corner `(132.1)`--`(132.3)` as an independently sourced
  graded skeleton available to the campaign.
- Keep the distinction between `eJ(Γ)ⁿe` and `(rad A)ⁿ` explicit in every
  application.
- Treat Iyama reconstruction as a tool for Hom and graded-composition
  exhaustion, not as the missing filtered normalization theorem.
