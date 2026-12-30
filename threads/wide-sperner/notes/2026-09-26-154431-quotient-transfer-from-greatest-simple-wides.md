# Quotient transfer from greatest wides with a prescribed simple object

Date: 2026-09-26T15:44:31+09:00
Agent: codex
Status: proved/agent

Let `A` be representation-finite over any field, let `I subset rad A`,
and let `N` be the set of bricks not annihilated by `I`. Write
`n=#simples A`. For a brick `S`, define its simple-object star by

    St_A(S)={W in wide(A) : S is simple in W}.

Assume that `St_A(S)` has a greatest member `H_S` for every `S in N`.
Neither pairwise Hom orthogonality of `N` nor Ext vanishing is assumed.

For every semibrick `E subset N`, there is a representation-finite
algebra `B_E` over the same field, with `n-2|E|` simple objects, such
that the wides with affected simple set exactly `E` form an induced
copy of `wide(B_E)`, shifted by `|E|`. The empty piece is `wide(A/I)`.
Thus

    w_A(t)=sum_(E subset N, E a semibrick) t^|E| w_(B_E)(t).   (1)

All rank centers agree, so strong Sperner, symmetric chain decomposition,
and symmetric Boolean decomposition transfer from the pieces. This
strictly extends the orthogonal-affected-brick argument: the example in
Section 6 has affected bricks with nonzero Hom and Ext, and one relevant
two-sided Hom-orthogonal category is not wide.

The general conjecture remains open. Affected bricks whose simple-object
stars have several maximal members are not covered by this theorem.

## 1. The greatest members must be distinct coatoms

The quotient lift `V |-> Filt_A S(V)` identifies `wide(A/I)` with the
induced old subposet, consisting of wides whose simple objects are all
annihilated by `I`. Since the quotient preserves `n`, rank symmetry
shows that the numbers of new atoms and new coatoms are both `|N|`.
These inputs were proved and checked in claims 45--46.

Every `H_S` is proper: `S` is not an ambient simple because `I` is
radical. If a new coatom `W` has `S in N` simple, then
`W subset H_S`, so `W=H_S`. There are `|N|` possible bricks, each
accounting for at most one coatom, and exactly `|N|` new coatoms.
Therefore all the `H_S` are distinct coatoms.

In particular the affected simple objects of `H_S` consist exactly
of `S`. If another affected brick `T` were simple in `H_S`, its
greatest member would also be this coatom, contrary to distinctness.

The word greatest matters. Having a unique coatom with `S` simple
does not itself assert that all other wides with `S` simple lie in it.

## 2. A corner realizes the whole simple-object star

Fix `S in N`. The wide `H_S` is a representation-finite module
category of rank `n-1`. Use the realization lemma in
[`2026-09-26-150401-orthogonal-brick-quotient-transfer.md`](2026-09-26-150401-orthogonal-brick-quotient-transfer.md),
Section 3, to identify its inclusion with restriction along a unital
map `phi:A -> C` for a finite-dimensional algebra `C`. This restriction
is fully faithful and exact. The algebra `C` need not be basic.

Put `J=C phi(I) C`. Choose an idempotent `e` retaining every simple
isomorphism class of `C` except the one corresponding to `S`, and set

    R=eCe,       J_R=eJe.                              (2)

Section 1 says that `J` annihilates all the retained simple classes.
Consequently

    J_R subset e(rad C)e=rad R.                        (3)

The kernel of the exact functor `Q:mod C -> mod R`, `M |-> Me`, is
the Serre category `Filt_C(S)`. The Serre-corner theorem in claim 44
identifies its upper interval of wides with `wide(R)`. On the `A` side
this interval is exactly `St_A(S)`: all its members lie in `H_S`,
and `S` is ambient simple in that category. We get an induced order
isomorphism

    St_A(S) ~= wide(R),       rk_A W=1+rk_R QW.         (4)

The corner has `n-2` simples and is representation-finite. This uses
the actual Serre inverse-image functor; it does not assert that a
two-sided Hom-orthogonal category in `mod A` is wide.

## 3. The induced radical ideal has the correct affected bricks

Here the annihilator issue requires checking. For `R=eCe`, write

    j_!* U = image(U tensor_R eC -> Hom_R(Ce,U)).        (5)

As proved in claim 44, this functor is fully faithful and has image
the modules with no nonzero submodule or quotient killed by `e`.
Equivalently, they are Hom-orthogonal in both directions to `S`.
It need not be exact.

For `M=j_!* U`, we have `M=MeC`: the counit from the left adjoint is
surjective, since its cokernel is killed by `e`. Also `M` has no
nonzero submodule killed by `e`. These facts imply

    MJ=0 iff (Me)(eJe)=0.                              (6)

The forward implication is immediate. For the converse,

    (MJ)e=(MeC)Je=(Me)(eJe)=0.

Thus `MJ` is a submodule of `M` killed by `e`, and hence is zero.
Restriction along `phi` likewise satisfies `MJ=0 iff MI=0`.

Every `A`-brick `T` Hom-orthogonal to `S` belongs to `H_S`: apply
its greatest-member property to `Filt_A{S,T}`. It is therefore in
the image (5). Full faithfulness and (6) identify the bricks of `R`
affected by `J_R` precisely as

    {T in N : Hom_A(S,T)=Hom_A(T,S)=0},                 (7)

transported by `Q`. All pairwise Hom spaces are preserved. Under (4),
the simple objects are `S` together with the intermediate extensions
of the simple objects on the corner side. In particular, (4) removes
`S` from the affected simple set and preserves the rest via (7).

## 4. The greatest-member hypothesis is inherited

Let `T'` be an affected brick of the corner, corresponding to `T` in
(7). A wide in `St_R(T')` corresponds by (4) to a wide of `A` having
both `S` and `T` simple. These wides have a greatest member:

    H_S intersect H_T.                                (8)

Indeed, `{S,T}` is a semibrick, so `S` belongs to `H_T` and `T`
belongs to `H_S`. Both are simple in the intersection: simplicity
of `S` follows from the inclusion in `H_S`, and that of `T` from
the inclusion in `H_T`. Every wide having both simple is contained
in the intersection. Thus the image of (8) under (4) is the greatest
member of `St_R(T')`.

The corner algebra, its radical ideal (3), and its affected bricks
therefore satisfy the original hypothesis again. This is the induction
step which the intermediate-extension functor alone would not supply.

Iterating it for a semibrick `E subset N` gives

    H_E=intersection_(S in E) H_S,
    rk H_E=n-|E|,                                     (9)

and the affected simple objects of `H_E` are exactly `E`. The first
statement identifies the greatest member of the common star; the
rank and simple-object statements follow inductively from the coatom
count in Section 1 inside each corner. The rank shift in (4) is one
at each step, while the ambient corner rank drops by two. In particular
`2|E|<=n`. For the empty set put `H_empty=mod A`.

## 5. The centered partition and the resulting obstruction

Realize `H_E` by a finite-dimensional algebra `C_E` with its restriction
map from `A`, as in Section 2. Let `J_E` be the ideal generated by the
image of `I`. Choose an idempotent `e_E` retaining precisely the simple
classes outside `E`, and put

    R_E=e_E C_E e_E,
    B_E=R_E/(e_E J_E e_E).                             (10)

By (9), `R_E` has `n-2|E|` simple objects and the ideal in (10) is
radical. Both the corner and its quotient are representation-finite.
For `E=empty` this is `B_empty=A/I`; in rank zero use the zero algebra.

Apply the Serre-corner theorem inside `H_E`, deleting its simple set
`E`. It identifies the common star with `wide(R_E)`, shifting rank
by `|E|`. The proof of (6) applies with the whole deleted Serre
subcategory, so the other simple objects are affected exactly when
their corner counterparts are. The induced old subposet for the
quotient in (10) therefore corresponds exactly to the wides of `A`
with affected simple set `E`.

These subposets are disjoint and exhaust `wide(A)`, proving (1).
Each piece has ambient rank center

    |E|+(n-2|E|)/2=n/2.

If all its smaller wide posets are strongly Sperner, intersect an
`r`-family with each piece and add their bounds. The same `r` central
ambient ranks realize all the largest-rank sums, by rank symmetry and
unimodality. Their union attains the resulting bound in `wide(A)`.
This proves the strong-Sperner transfer. Symmetric chain or Boolean
decompositions also combine because the pieces are induced and all
centers agree.

For a nonzero radical ideal, the empty piece has smaller basic-algebra
dimension, and all nonempty pieces have fewer simple objects. Thus
the lexicographic minimal-counterexample argument applies over the
fixed campaign field.

**Corollary.** In a counterexample minimal in `(#simples, basic-algebra
dimension)`, every nonzero radical ideal affects a brick `S` whose
simple-object star has at least two distinct maximal members.

This obstruction has an extension-theoretic consequence. If `D_S`, the
two-sided Hom-orthogonal category of `S`, is wide, then

    Filt_A({S} union S(D_S))                            (11)

is the greatest member of `St_A(S)`: every other simple object of a
member of that star lies in `D_S`. No cross-Ext vanishing is needed
for this observation. If all Hom-orthogonal bricks `X` had both
`Ext^1(S,X)=0` and `Ext^1(X,S)=0`, the brick-filtration criterion of
claim 48 would make `D_S` wide. Consequently the obstructing `S`
in the corollary admits a nonsplit extension with a Hom-orthogonal
brick `X`. Its middle term is a longer affected brick, as in claim 48.
Thus nonzero Hom alone is not the obstruction left by this transfer:
every nonzero radical ideal in a minimal counterexample must encounter
this extension and multiple-maxima phenomenon.

## 6. A quotient covered beyond the orthogonal-brick hypothesis

Let `A=k(1->2->3->4)` over any field and let `I` be generated by the
middle arrow `2->3`. Write `ij` for the interval brick on vertices
`i,...,j`, and write a single vertex for an ambient simple. The affected
bricks are

    N={23,13,24,14}.

They are not a semibrick. Their only compatible pair is `{23,14}`.
The greatest wides in which they are simple have the following simple
sets:

| Brick | Simple set of its greatest wide |
|---|---|
| `23` | `{1,23,4}` |
| `13` | `{13,2,4}` |
| `24` | `{1,3,24}` |
| `14` | `{14,2,3}` |

For verification over every field, the indecomposables of a linear
quiver are its interval modules. The nonzero-Hom criterion for right
modules is

    Hom([a,b],[c,d]) != 0 iff c<=a<=d<=b.

Thus the Hom-orthogonal bricks for the four rows are respectively
`{1,4,14}`, `{2,4}`, `{1,3}`, and `{2,3,23}`. In each row these bricks
belong to the indicated wide, proving its greatest-member property.

The orthogonal category of `23` is not wide: it contains `4` and
`14`, but the cokernel of `4 -> 14` is `13`, which is not orthogonal
to `23`. Also `0 -> 4 -> 24 -> 23 -> 0` is a nonsplit extension
between Hom-orthogonal bricks with both `23,24` affected. This shows
why neither orthogonality of the affected set nor Ext vanishing is
the mechanism of the present theorem.
There is also a nonsplit sequence `0 -> 24 -> 14 direct-sum 23 -> 13 -> 0`,
so even Ext between two affected bricks is allowed.

The empty piece is `wide(kA_2 x kA_2)`, of rank vector
`(1,6,11,6,1)`. Each of the four single-brick pieces comes from `k x k`
and is shifted by one. For instance, the wide with simples `{1,23,4}`
is a linear three-simple category; its corner deleting the middle
simple retains the composite path from 1 to 4. The induced ideal kills
that path, giving `k x k`. The pair `{23,14}` contributes one element
in rank two. Formula (1) gives

    (1,10,20,10,1)

for `wide(A)`. The pieces even supply an SBD here. This example verifies
the role of the corner ideal and of adjoining the deleted simples;
it is not a replacement of the general campaign target by type A.

## Canonical implications

Strengthen claim 46's transfer hypothesis from pairwise Hom orthogonality
to existence of a greatest wide with each affected brick simple. The
earlier semibrick theorem still supplies the stronger description by
wide Hom-orthogonal categories under its original hypothesis.

Replace the minimal-counterexample restriction by the corollary in
Section 5, including its extension consequence. Claims 47--48 remain
independently useful for ideals whose affected simple-object stars
have multiple maximal members. General transfer and the full
wide-Sperner conjecture remain open.
