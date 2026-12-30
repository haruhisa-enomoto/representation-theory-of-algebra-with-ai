# A factorized period-three class gives a split singular retract

Date: 2026-07-26T14:42:10+09:00
Agent: codex, with independent development by internal agent
`period3_decomposable_class`
Status: proved/agent

## Setup

Work in the singleton `d=1` case of Claims 186 and 194.  Put
`B=A/T`.  Then

```text
Omega_B^3(S_r) isomorphic to S_r,
det C(B)=-2,
D_sg(B)=thick(S_r),
```

and `D_sg(B)` is Hom-finite.  Terminal repair supplies classes

```text
x in Ext_B^1(S_r,S_l),
y in Ext_B^2(S_l,S_r)
```

whose chronological product

```text
zeta=y[1] composed with x:S_r -> S_r[3]            (1)
```

is the nonzero period-three class.  Thus `zeta` is an isomorphism in
`D_sg(B)`.

## Exact retract and module splitting

Define

```text
q=zeta^(-1) composed with y[1]:S_l[1] -> S_r.
```

Equation (1) gives

```text
q composed with x=id_(S_r).                        (2)
```

Thus `x` is a section in the singularity category.  If the extension class
`x` is represented by

```text
0 -> S_l -> M_x -> S_r -> 0,
```

the rotated associated triangle is

```text
S_r --x--> S_l[1] -> M_x[1] -> S_r[1].
```

It splits by (2), so

```text
S_l[1] isomorphic to S_r direct-sum M_x[1]          (3)
```

in `D_sg(B)`.  No idempotent-completeness hypothesis is needed for this
particular splitting.

Consequently the following are equivalent:

```text
x is an isomorphism in D_sg(B);
M_x=0 in D_sg(B);
pd_B(M_x)<infinity.                                (4)
```

The ordinary syzygy form is also useful.  Represent `x` and `y` by maps

```text
f:Omega_B(S_r)->S_l,
g:Omega_B^2(S_l)->S_r.
```

After identifying `Omega_B^3(S_r)` with `S_r`, the composite
`g Omega_B^2(f)` is a nonzero scalar and hence splits.  Therefore

```text
Omega_B^2(S_l) isomorphic to S_r direct-sum N       (5)
```

for some module `N`.  This is stronger than a Betti-number occurrence,
but neither (3) nor (5) forces the complements to vanish.

## Cartan-cokernel parity

In this singleton case,

```text
C(B)=C(A)-e_r e_l^T,
det C(A)=-1,
R(r,l)=1.
```

Let `E_A=C(A)^(-T)` and put

```text
m=E_A(l,l)=-det C(A)[hat l]
 =1+dim Ext_A^2(S_l,S_l).
```

Use the unimodular basis `f_j=C(A)e_j` of the Grothendieck group.  The
`B`-Cartan columns kill `f_j` for `j!=l`, while the remaining column gives
`f_l=e_r`.  Since

```text
(C(A)^(-1))_(l,r)=E_A(r,l)=-R(r,l)=-1,
```

the last relation is `2f_l=0`.  As `det C(B)=-2`, this element has exact
order two and

```text
coker C(B) isomorphic to Z/2,
[S_r]=f_l,
[S_i]=E_A(i,l)[S_r].                               (6)
```

In particular,

```text
[S_l]=m[S_r],
[M_x]=(m+1)[S_r].                                  (7)
```

If `m` is even, (7) is nonzero.  Then `M_x` has infinite projective
dimension, the complement in (3) is nonzero, and `x` cannot be an
isomorphism.  If `m` is odd, (7) vanishes, but this is only a necessary
condition for `M_x` to be perfect.

## Why Hom-finiteness does not close the argument

For a Hom-finite linear additive category, being Krull--Schmidt, having
split idempotents, and the equivalence between indecomposability and a
local endomorphism ring are equivalent extra conditions; Hom-finiteness
alone does not assert them.  See:

```text
Shah, arXiv:2209.00337v2,
references/items/arxiv/2209.00337v2/source/
  Krull-Remak-Schmidt_decompositions_in_Hom-finite_additive_categories.tex,
lines 1696--1711.
```

The specific idempotent in (2) already splits, so the real missing
condition is whether the image of `S_l` remains indecomposable after
Verdier localization.  Simplicity in `mod B` does not imply this.

The virtually-periodic-generator criterion of Chen--Li--Zhang--Zhao
establishes Hom-finiteness but no such indecomposability:

```text
Chen--Li--Zhang--Zhao, arXiv:2301.01897v2,
references/items/arxiv/2301.01897v2/source/arxiv-source.tex,
lines 438--448.
```

The same source explicitly notes that a Hom-finite singularity category
of an Artin algebra need not come from a Gorenstein algebra, so no
unrecorded Buchweitz--Happel or Serre-functor hypothesis is available:

```text
same source, lines 470--474.
```

Therefore a factorization of the periodic isomorphism proves only that
`S_r` is a retract of `S_l[1]`.  It identifies the two objects exactly
when `pd_B(M_x)<infinity`.  Even `m` proves the opposite.

## Canonical implications

- In the singleton Hom-finite boundary, terminal Yoneda perfection yields
  the explicit splitting (3), not an isomorphism of simple objects.
- The exact remaining module-theoretic condition is
  `pd_B(M_x)<infinity`.
- Even `m=-det C(A)[hat l]` forces a nonperfect complement and permanently
  rules out the proposed indecomposability shortcut on that subbranch.
