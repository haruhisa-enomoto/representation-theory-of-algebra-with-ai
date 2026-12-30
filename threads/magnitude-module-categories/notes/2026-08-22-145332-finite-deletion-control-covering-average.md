# Finite deletion control and the covering average

Date: 2026-08-22T14:53:32+09:00
Agent: Codex (GPT-5)

## Purpose

This note makes the locality step in the short covering proof explicit.  It
replaces the earlier radius language by a finite control package determined
by maps and relative source/sink resolutions.  No uniform radical-nilpotence
bound on the infinite universal cover is asserted or needed.

Write

```text
S(A)=chi(A-mod)-rank(A)=2E(A)-A_1(A),
```

where `E(A)` and `A_1(A)` are the numbers of meshes and arrows in the finite
Auslander--Reiten quiver.

## 1. Finite deletion-control lemma

Let `C` be a locally bounded, locally representation-finite category such
that `C-mod` is directed and every finite object set lies in a finite convex
full subcategory.  (These hypotheses hold for the universal mesh cover and
the intermediate quotients below.)  Let `x` be an object, and let

```text
C_x=C/(x),
H_x={X in ind C | X(x) != 0}.                            (1)
```

Then there is a finite set `W_x` of indecomposable `C`-modules with the
following property.  The vertices, irreducible arrows, almost-split meshes,
and projectivity flags changed by `C -> C_x` are determined by the full
module-and-map data on `W_x`.  Moreover, there is a finite convex full object
subcategory `D` of `C` containing `x` such that

```text
S(C)-S(C_x) locally = S(D)-S(D/(x)).                     (2)
```

The left side means the finite change of the local density

```text
s(X)=2*[X is nonprojective]-indeg(X).                    (3)
```

### Proof

The set `H_x` is finite by local representation-finiteness.  If an
indecomposable `Y` admits a nonzero map to or from a member `X` of `H_x`,
then `Y` is nonzero at some object in the finite support of `X`.  Only
finitely many indecomposables are nonzero at any fixed object, so the whole
two-sided Hom-neighbourhood of `H_x` is finite.

The modules over `C_x` form the full exact subcategory of `C-mod` consisting
of modules which vanish at `x`.  The inclusion has the maximal
`C_x`-quotient and maximal `C_x`-submodule as adjoints.  Iyama's rejective
resolution construction says that every relative source or sink map is the
minimal adjoint image of the corresponding ambient map.  It follows that:

- the removed vertices are exactly `H_x`;
- an old source or sink resolution can change only if one of its terms lies
  in `H_x`;
- every new middle term is an indecomposable summand of an adjoint image of
  one of those finitely many boundary terms; and
- every changed projective is an indecomposable summand of the maximal
  `C_x`-quotient of a projective in `H_x`.

This is a finite list of finite-length modules, hence has only finitely many
indecomposable summands.  Call the resulting finite set `W_x^0`.

Enlarge it once to

```text
W_x=W_x^0 union
    {Y | Hom_C(Y,W_x^0) != 0 or Hom_C(W_x^0,Y) != 0}.    (4)
```

It is still finite by the support argument above.  The enlargement detects
all possible factorizations of maps between affected terms: any middle
object of a nontrivial factorization has a nonzero map to or from an object
of `W_x^0`, hence belongs to `W_x`.  Therefore minimality, irreducibility,
and the projectivity flags entering (3) are determined inside this package.

Take the union of the supports of `W_x` and of the finitely many source and
sink terms just used.  It is contained in a finite convex full object
subcategory `D`; finite convex enlargement is Bretscher--Gabriel, Lemma 2.7.
Extension by zero identifies `D-mod` with the modules supported in `D`.
Because `D` contains the full factorization package, the relevant ambient
and relative source/sink maps and projectivity flags agree in `D-mod` and
`C-mod`.  Summing (3) over the affected vertices proves (2).  QED

## 2. Uniformity under earlier orbit deletions

The finite cover deletes the lifts of one primitive idempotent successively.
Before a given lift is deleted, some other lift-orbits may already have been
killed.  The lemma remains uniform through these intermediate categories.

Indeed, every intermediate module category is a full exact subcategory of
`C-mod`: its indecomposables are precisely the ambient indecomposables which
vanish on the already deleted objects.  For a fixed translate of `x`, its
composition hammock and its two-sided Hom-neighbourhood are therefore
subsets of the corresponding finite ambient sets.  More explicitly, start
with `U_0=H_x` and define three successive two-sided Hom-neighbourhoods

```text
U_(i+1)=U_i union
 {Y | Hom_C(Y,U_i) != 0 or Hom_C(U_i,Y) != 0}.           (5)
```

Every `U_i` is finite.  Ambient boundary terms lie in `U_1`; an
indecomposable summand produced by a rejection adjoint has a nonzero
inclusion into or quotient map from such a term and lies in `U_2`; and every
object through which a map between affected terms can factor lies in
`U_3`.  Earlier deletions only discard members or change which of these
adjoint summands occur.  Thus all local patterns live inside the fixed
finite set `U_3`.  Taking the union of their packages (4) gives one finite
set `W` that controls every intermediate pattern.

This observation is the reason a numerical radius is unnecessary.  Earlier
deletions can change which members of `W` survive and how an adjoint image
decomposes, but they cannot introduce a module outside the fixed finite
ambient Hom package into the local calculation.

## 3. Separating the translates

Let `Abar=Atilde/G` be the standard form of a connected
representation-finite algebra, with `Atilde` its universal mesh cover.  The
group `G` is free, and `Atilde-mod` is directed.  Fix a lift `x` of a
primitive idempotent of `Abar` and the finite uniform control package `W`
from Section 2.

Only finitely many `g in G-{1}` make `gW` meet `W` or admit a nonzero map to
or from `W`.  This follows again from the finite supports of the modules in
`W` and local boundedness.  Since free groups are residually finite, choose
a finite-index normal subgroup `N` avoiding all those elements.  Then
distinct `N`-translates of every local package are disjoint and have no maps
between them.

Put `m=[G:N]`, choose coset representatives `g_1,...,g_m`, and set

```text
C_0=Atilde,
C_j=C_(j-1)/(N g_j x),
A_j=C_j/N.                                                (6)
```

At the `j`-th step, the deletion of the simple `g_jx` in `A_(j-1)` lifts to
the mutually independent deletions of its `N`-translates in `C_(j-1)`.
Choose one finite convex category `D_j` containing its control package.  The
finite deletion-control lemma gives the exact identity

```text
S(A_(j-1))-S(A_j)
   =S(D_j)-S(D_j/(g_jx)).                                 (7)
```

Every `D_j` is representation-directed because it is a finite convex
subcategory of the directed category `C_(j-1)`.

## 4. The average

Gabriel's covering theorem identifies the Auslander--Reiten quiver of a
quotient by a freely acting subgroup with the corresponding translation-
quiver quotient and preserves arrow multiplicities and almost-split
sequences.  Hence all counts defining `S` scale by the covering degree:

```text
S(A_0)=m S(Abar),
S(A_m)=m S(Abar/Abar e Abar).                             (8)
```

Telescoping (7) and using (8) yields

```text
S(Abar)-S(Abar/Abar e Abar)
  =(1/m) sum_(j=1)^m
       (S(D_j)-S(D_j/(g_jx))).                            (9)
```

This is the finite-local covering average.  Each term on the right is a
primitive-deletion difference for a finite representation-directed algebra,
so directed deletion monotonicity makes every term nonnegative.

The standard-form guard is essential: the construction covers the deletion
of `e` in `Abar`, not necessarily the corresponding deletion in a
nonstandard characteristic-two presentation.  Since a representation-finite
algebra and its standard form have the same AR quiver, they have the same
rank, surplus, and `beta`; induction through the standard form is exactly
what the magnitude theorem needs.

## 5. Equality

If `S(Abar)=0`, lower-rank nonnegativity forces the quotient in (9) to have
surplus zero.  Thus every nonnegative summand in (9) vanishes.  Taking the
first lift to be an arbitrary `x`, the directed deletion identity forces the
thin-peak excess of `H_x` to vanish.  The category `D_1` was chosen to
contain all of `H_x`, so the thin-peak equality criterion says

```text
[X:S_x]=1
```

for every indecomposable universal-cover module containing `S_x`.  Varying
`x`, every indecomposable universal-cover module is composition-
multiplicity-free.  The remaining biseriality argument in the short proof
then applies.

## Source locators

- Bongartz--Gabriel, height function and directed universal cover:
  derivative lines 478--502 and 1394--1408.
- Bretscher--Gabriel, finite convex enlargement and standard form:
  derivative lines 711--737 and 892--960.
- Gabriel, push-down and preservation of almost-split sequences:
  derivative lines 902--1120 and 1184--1247.
- Iyama II, minimal rejective resolution: Lemma 6.3.1, derivative lines
  1590--1725.

## Canonical implications

- Claim 20's covering identity needs no asserted deletion radius or uniform
  radical-nilpotence bound on the universal cover.
- The exact local datum is the finite deletion-control package (4), enlarged
  enough to detect every factorization involving an affected term.
- Together with the connecting-map boundary proof, this leaves the short
  covering proof with two explicit conceptual mechanisms and no unresolved
  proof seam.
