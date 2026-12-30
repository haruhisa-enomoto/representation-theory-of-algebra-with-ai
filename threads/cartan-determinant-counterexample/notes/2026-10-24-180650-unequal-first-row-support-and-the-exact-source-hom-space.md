# Unequal first-row support and the exact source Hom space

Date: 2026-10-24T18:06:50+09:00
Agent: /root/geometric_orientation
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation, candidate construction, or module-family search is used.

The parent proposed changing the first-arrow support of the evaluation
kernel from equal rows to A contained in B. This note proves that the
vertex-0 compatibility gives exactly the proposed right-T submodule N,
with no further hidden constraint. It derives the resulting Cartan formula
and states the remaining negative-unit condition. It makes no claim about
global dimension of this unequal-row family.

The actual quotient-source Hom and basicness theorem for P1^m is the
constructing input in
[2026-10-24-180650-a-proper-coefficient-row-coupling-in-p1-squared.md](2026-10-24-180650-a-proper-coefficient-row-coupling-in-p1-squared.md),
Sections 3--4. The exact inverse row and determinant functional are the
constructing input of `/root/graded_realization` in
[2026-10-24-180650-source-returns-extension-ranks-and-the-full-row-coupling-boundary.md](2026-10-24-180650-source-returns-extension-ranks-and-the-full-row-coupling-boundary.md),
Section 1. The equal-row singularity theorem is a separate result in
[2026-10-24-180650-every-equal-first-row-kernel-in-the-specified-exterior-compiler-is-singular.md](2026-10-24-180650-every-equal-first-row-kernel-in-the-specified-exterior-compiler-is-singular.md); its
recurrence proof is not used or rechecked here.

## 1. Actual unequal-row submodules

Retain the exterior source over k=Q,

```text
T=k<x,y>/(x^2,y^2,xy+yx),  I=rad T,  z=xy,
```

and its ordinary right-R coefficient row J1=(T,T,T). Let m>=1 and
choose actual k-subspaces

```text
A contained in B contained in T^m,
C=B+Bx+By.
```

Define K as the right-R submodule of J1^m with vertex spaces

```text
K e0=A,  K e1=B,  K e2=C.
```

The arrows a and a' are the displayed inclusions. The arrows c,d are
right multiplication by x,y on B, with images in C. The arrow b and
the coefficient ideal of R act by zero. Thus this is an actual module
and an actual submodule of rad(P1^m). No T-stability of A or B is assumed.
Put delta=dim B-dim A.

The evaluation source is exactly

```text
V0=P1^m, D0=V0/K,
V=S tensor_k V0, D=S tensor_k D0,
M_K=Hom_S(D,K'),
B_K=R semidirect M_K.
```

Keep all five fixed coefficient modules Z_i and the inflated image module
Z=rad(P0/aP1). The cited compiler proves basicness and its Hom formula
for this actual K. The task here is to identify the Hom spaces entering
that formula.

## 2. The vertex-0 condition gives exactly N

Define

```text
N={t in B : tT is contained in B and tI is contained in A}.     (1)
```

Because A is contained in B and T=k direct_sum I, the condition tT
contained in B follows already from t in B and tI contained in A.
Both conditions in (1) are retained to show their separate roles in
the module-map equations.

The space N is a right-T submodule. For t in N and u in T, one has
tu in B because tT is contained in B. Furthermore

```text
(tu)T is contained in tT contained in B,
(tu)I=t(uI) is contained in tI contained in A,
```

since I is a two-sided ideal. Hence tu lies in N.

For the first two coefficient quotients, and uniformly using I^3=0,
the actual source modules have the descriptions

```text
X_i e0=I/I^(i+1),
X_i e1=X_i e2=T/I^i,
```

with a induced by inclusion, a' the identity, and c,d given by right
multiplication by x,y. For i=3,4 and for the fifth coefficient object T,
these spaces are the original X=(I,T,T).

Consider an R-map f:X_i->K. The a' equation identifies its vertex-2
map with the inclusion of its vertex-1 map. The c,d equations therefore
say that the vertex-1 map is right-T-linear with image in B. It is
uniquely determined by t=f_1(1), with

```text
tT contained in B,   t I^i=0.
```

The a equation now determines the vertex-0 map uniquely. It must send
the class of r in I to tr in A. Such a map exists if and only if tI
is contained in A. There are no extra maps supported in the kernel of
a on X_i: a:A->B is injective in K, so the a equation forces those
maps to vanish. The proposed map is well-defined on I/I^(i+1), because
tI^i=0 implies tI^(i+1)=0. All remaining arrow equations are automatic.

Consequently the full actual Hom space is

```text
Hom_R(X_i,K) = {t in N : t I^i=0},                 (2)
```

with the explicit maps

```text
f_1(r)=tr,  f_2(r)=tr,  f_0(r)=tr.
```

The last expression is interpreted in A, and the first two in B
and C, respectively. For i=3,4,5, formula (2) is simply N.

A map Z->K is determined by a vector t in B killed by x and y.
It has no vertex-0 component, so no further A condition occurs.
But tI=0 implies both conditions in (1). Thus

```text
Hom_R(Z,K)=soc_T N.                               (3)
```

These identifications depend on the actual inclusion A->B. They are
not obtained by treating the first two vertex spaces as equal.

## 3. Dimensions and the Cartan functional

Put

```text
h=dim N,
s=dim soc_T N,
a=dim image(N -> (T/I)^m).
```

Here a is the augmentation rank of the right-T submodule N, not the
arrow a. Right multiplication by z=xy on T^m takes a vector to its
augmentation vector times z. Thus its restriction to N has rank a.
Since I^2=kz, equations (2),(3) give precisely

```text
d=(dim Hom_R(X_i,K))_(i=1,...,5)=(s,h-a,h,h,h),
e=dim Hom_R(Z,K)=s.                               (4)
```

In particular the second coordinate is h-a, not an assumed radical
dimension. It is the kernel dimension of the actual multiplication
map by z.

The quotient-source compiler uses

```text
r=(1,3,4,4,4),
q=d-r delta,
q_Z=e-delta,
phi=(-15,21,27,-23,-18),
det Cartan=2-Phi,
Phi=phi q+11 q_Z.
```

The exact inverse row defining phi is the cited constructing result
of `/root/graded_realization`. Substituting (4), and using phi r=-8,
gives the actual unequal-row formula

```text
Phi=7h-21a-4s-3delta,
det Cartan End_(B_K)(G_K)=2-7h+21a+4s+3delta.      (5)
```

The basicness theorem applies because K is an actual submodule of
rad(P1^m). Formula (5) is therefore the integral Cartan determinant
of the specified ordinary endomorphism algebra, not merely a matrix
condition imposed independently of a source.

## 4. Splitting off the augmentation rank

The submodule N has a right-T decomposition

```text
N isomorphic to T^a direct_sum N0,
N0 contained in I T^(m-a).                        (6)
```

Here is a direct construction. Choose a elements of N whose augmentation
vectors are independent. Extend these vectors modulo I to a basis of
(T/I)^m, and choose arbitrary lifts of the additional basis vectors.
The resulting matrix is invertible modulo the nilpotent ideal I, hence
is invertible over T. It is a right-T basis of T^m whose first a vectors
belong to N. Their span is therefore a free direct summand T^a contained
in N. Subtracting its coordinate projections splits it from N. The
remaining component has augmentation zero, giving (6). This argument
does not require an assumed decomposition of A or B.

Let n=dim N0 and t=dim soc_T N0. The exterior algebra has dimension four
and one-dimensional socle, so

```text
h=4a+n,   s=a+t.
```

Since N0 is contained in I T^(m-a), it is annihilated by I^2. In
particular n-t is a nonnegative integer. Formula (5) becomes

```text
Phi=3(a+t-delta)+7(n-t).                          (7)
```

This is the same module decomposition as in the equal-row analysis,
with the additional term -3delta coming from the actual first-arrow
support. That term cannot be dropped when A is a proper subspace of B.

## 5. Precise remaining boundary

The negative-unit condition for the active target is Phi=3. Equation
(7) makes it equivalent to the following arithmetic requirements on
the actual subspaces and their actual module N:

```text
n-t=3r for an integer r>=0,
delta=a+t+7r-1.                                  (8)
```

For comparison, positive unit determinant would require Phi=1, equivalently

```text
n-t=3r+1,
delta=a+t+7r+2,   r>=0.
```

No realizability assertion for arbitrary numbers in (8) is made. The
spaces A,B and the module N are tied by tI contained in A, and by their
embedding into T^m. Their actual source approximations remain necessary.

When A=B, delta=0 and the previously established equal-row boundary
is recovered. For unequal rows, (8) does not force the same one-socle
or one-free-summand alternatives: the support deficit can offset the
other terms. This is the precise point beyond the equal-row theorem.
No new candidate is constructed, and no recurrence or finite-global-
dimension claim is inferred for this enlarged family.
