# Kernel--cokernel charge anchors and factor order

Date: 2026-08-29T19:00:09+09:00
Agent: Codex (GPT-5.6)

## Scope

Continue in Claim 30's terminal representation-finite module category.  For
an irreducible epimorphism `g:M->N`, call `K=ker(g)` its epi charge.  For an
irreducible monomorphism `f:M->N`, call `C=coker(f)` its mono charge.  Both
charges are indecomposable.  This follows from the standard irreducible-map
factorization criterion; it is also stated in Auslander--Reiten--Smalø,
Chapter V, Propositions 5.6--5.7.

This note isolates two further cover-free properties of these charges.  They
substantially restrict the capacity lemma left open by Claim 30, but do not
prove it.

## 1. Every nonsimple charge has a one-arm anchor

Let `g:M->N` be an irreducible epi between indecomposables and put
`K=ker(g)`.  The module `K` is noninjective, since an injective kernel would
split its inclusion into the indecomposable `M`.  If

```text
0 -> K -> M -> N -> 0                                    (1)
```

is almost split, its middle term is the indecomposable `M`, so the
almost-split sequence starting at `K` has one indecomposable middle summand.
If `(1)` is not almost split, Krause's theorem applies because both `M` and
`N` are
indecomposable.  It gives the same conclusion whenever `K` is nonsimple:

```text
K nonsimple  =>  alpha(tau^(-1)K)=1.                    (2)
```

Dually, the cokernel of an irreducible mono is nonprojective, and if
`f:M->N` has nonsimple cokernel `C`, then

```text
C nonsimple  =>  alpha(C)=1.                             (3)
```

Thus a nonsimple epi charge `K` has a canonical occurrence as the epi arm of
the unique one-arm sequence starting at `K`, and a nonsimple mono charge `C`
has a canonical occurrence as the mono arm of the one-arm sequence ending at
`C`.  This is an anchor with the same raw kernel or cokernel; connectivity of
every other occurrence to that anchor through only two-arm smoothings is a
separate assertion and is not assumed.

## 2. The only nonanchored case is simple and boundary-factorized

Suppose in `(1)` that the almost-split sequence starting at `K` has more than
one indecomposable middle summand.  Then `(1)` is not almost split.  Krause's
theorem makes `K` simple, and Corollary 3.4 reduces to its case (i), because
`N` is indecomposable.  Consequently

```text
K is simple and torsionless,
the inclusion K->M factors through a projective module.  (4)
```

The dual statement for an irreducible mono is

```text
C is simple and cotorsionless,
the projection N->C factors through an injective module.  (5)
```

Here `cotorsionless` means a quotient of an injective.  Statements `(4)` and
`(5)` are boundary factorizations, not yet actual bijections with the AR
arrows at the projective and injective boundaries.  In particular, it would
be incorrect at this stage to identify every simple exceptional charge with
one boundary strand.

## 3. Occurrences of one fixed charge are factor-ordered

Fix an indecomposable module `K`.  Consider all nonsplit exact sequences

```text
0 -> K --i_s--> M_s -> N_s -> 0                          (6)
```

in which the last map is irreducible.  Krause's Proposition 1.1, applied to
`i_s` and `i_t`, says that one of the two kernel inclusions factors through
the other.  Hence their equivalence classes are totally ordered by
factorization.  Mutual factorization gives equivalence: if

```text
i_t=h i_s,                 i_s=h' i_t,
```

then `(1-h'h)i_s=0`.  If `h'h` were a nonunit in the local ring
`End(M_s)`, then `1-h'h` would be invertible, contradicting `i_s!=0`.
Thus `h` is a split mono and, since `M_t` is indecomposable, an isomorphism.

Dually, for a fixed indecomposable `C`, the quotient maps in all nonsplit
sequences

```text
0 -> K_s -> M_s --pi_s--> C -> 0                         (7)
```

whose first map is irreducible are totally ordered by factorization, up to
isomorphism.  This is the dual of Proposition 1.1, equivalently
Auslander--Reiten--Smalø, Proposition 5.6.

At a two-arm mesh, Claim 30's pullback--pushout square exhibits the two
opposite fixed-charge occurrences as comparable elements of these orders.
Liu's degree drop makes the corresponding smoothing strict and prevents a
closed chain.

## 4. Exact remaining order problem

The missing capacity lemma has now been localized further.  It would be
enough to prove both of the following intrinsic statements.

1. For every anchored charge not assigned to the boundary in item 2, all its
   occurrences form one interval in the factor order, two-arm smoothings join
   consecutive elements, and a three-arm incidence can occur only at an
   endpoint of that interval.  This would give at most two three-arm
   endpoints per such charge.
2. The simple projective/injective factorizations in `(4)`--`(5)` pair the
   boundary occurrences with exactly `ell` one-arm charge labels, while at
   least three of the six occurrences at every three-arm mesh have distinct
   labels among the remaining `E_1-ell` anchors.

Together these statements give the empirically observed inequality

```text
3E_3 <= 2(E_1-ell),                                      (8)
```

which is stronger than the required `E_1>=ell+E_3`.  Neither item, and hence
not `(8)`, is proved here.  Total comparability alone does not imply that a
three-arm occurrence is order-extremal, so it cannot be used as a silent
substitute for item 1.

## Source locators

- Henning Krause, *The kernel of an irreducible map*, Proc. Amer. Math. Soc.
  121 (1994), 57--66: main theorem on printed page 57; Proposition 1.1 on
  printed pages 58--59; proof of the theorem and Corollary 3.4 on printed
  pages 63--64.  The theorem and corollary were visually checked against the
  source images.  Local derivative:
  `references/derived/text/krause-kernel-irreducible-map.ocr.txt`, PDF pages
  1, 2--3, and 7--8.
- Auslander--Reiten--Smalø, *Representation Theory of Artin Algebras*,
  Chapter V, Lemma 5.1 and Propositions 5.6--5.7, local derivative
  `references/derived/text/auslander-reiten-smalo-middle-term-v.ocr.txt`,
  derivative pages 176 and 180--182.

Both arguments are internal module-category arguments and use no covering
theory.

## Canonical implications

- Record `(2)`--`(7)` as Claim 31.
- Replace the vague charge-normalization issue by the two exact order and
  simple-boundary problems in Section 4.
- Do not record `(8)` as proved.
