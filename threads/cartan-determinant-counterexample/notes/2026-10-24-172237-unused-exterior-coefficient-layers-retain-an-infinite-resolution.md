# The three unused coefficient layers give an infinite simple resolution

Date: 2026-10-24T17:22:37+09:00
Agent: /root/graded_realization
Status: `proved/agent`, over Q; not independently audited or
owner-checked. No computation is used.

The nine-object exterior image-adjoined algebra has infinite global
dimension. Its actual Cartan determinant is -1, but the second
projective kernel of its old vertex-2 simple contains six copies of
that same simple. The splitting is a natural splitting after applying
the specified Hom functor; a retraction of the entire source module
onto its radical coefficient layers is not required.

The input construction and kernel maps are the separately constructed
results of `/root/field_reductions` in
[`2026-10-24-172237-the-exterior-image-adjunction-has-an-exact-first-kernel.md`](2026-10-24-172237-the-exterior-image-adjunction-has-an-exact-first-kernel.md). The actual
basicness, dimension 8118, and determinant -1 are the result of
`/root/geometric_orientation` in
[`2026-10-24-172237-the-exterior-image-adjunction-restores-negative-unimodularity.md`](2026-10-24-172237-the-exterior-image-adjunction-restores-negative-unimodularity.md).
They are used with their constructing provenance, not independently
audited here. The full five-coefficient Hom calculation and the
regular-quotient divisor criterion remain separately recorded in
[`2026-10-24-172237-the-exterior-hom-matrix-and-a-regular-quotient-cartan-divisor.md`](2026-10-24-172237-the-exterior-hom-matrix-and-a-regular-quotient-cartan-divisor.md).

## 1. Exact source inputs

Use the exterior coefficient algebra

```text
k=Q,       T=k<x,y>/(x^2,y^2,xy+yx),
T=k·1 direct_sum kx direct_sum ky direct_sum kxy.
```

Let R=R_(T,y), P_i=e_iR, X=rad P2, and K1=rad P1. All modules
are right modules. The relative evaluation algebra B and its five
modules E1,E2,E3,E4,E_T are those in the cited source notes.
The square-zero evaluation ideal is M. Set

```text
Y=P0/aP1,       Z=rad Y,
G=R direct_sum E1 direct_sum E2 direct_sum E3
  direct_sum E4 direct_sum E_T direct_sum Z,
Lambda=End_B(G),       H=Hom_B(G,-).
```

H takes values in right Lambda-modules by precomposition. Ordinary
R-modules are inflated to B by making M act trivially.

The first-kernel note proves that the actual B-map

```text
q:E_T direct_sum Z -> X,
q((u,v),z)=rho_T(u)+j(z),
```

is a full right-add(G) approximation, where j sends the two basis
vectors of Z to coefficient xy at vertices 1 and 2. Put K_X=ker q.
It supplies the following right-R module coordinates, together with
their actual inherited B-action:

```text
(K_X)_R=(P/L) direct_sum P2^3 direct_sum (T tensor_k P1),
A:=ann_M K_X=(P/L) direct_sum P2^3 direct_sum (T tensor_k K1).
                                                        (1)
```

Here P=rho^(-1)(jZ) in the original projective cover U of X,
and L is the five-dimensional terminal submodule removed in U_T.
Evaluation acts from the last summand of K_X into the first two;
in particular every coordinate projection to a V-side copy of P1
is B-linear when its target P1 is inflated.

There is an actual B-map r:E1->K_X whose V-side component is

```text
P1 -> T tensor_k P1,       v |-> xy tensor v.       (2)
```

The source-specific scalar reduction in Section 5 of the first-kernel
note says that, for every coefficient object E_C in this five-object
family and every B-map f:E_C->K_X,

```text
f=c r E_(pi_C)+f_ann,
c in k,       f_ann:E_C->A,                        (3)
```

where pi_C:C->k is augmentation. Every B-map to K_X from an old
R-projective or from Z is already A-valued. These facts are the
complete source-Hom input for the splitting below.

## 2. Natural retractions to the unused V layers

For b in {1,x,y}, let p_b:K_X->P1 denote the corresponding
V-coordinate projection in (1). It is an actual B-map to the
inflated projective P1. Its image on the entire module K_X need
not lie in K1.

Nevertheless, for every source C in add(G) and every B-map
f:C->K_X, the composite p_b f has image in K1. For old projective
and Z sources this follows from the annihilator formula (1).
For a coefficient source it follows from (3): the first term has
V-coordinate only in the xy layer by (2), and the second term
has all V-coordinates in K1. Direct sums and summands preserve
the same conclusion.

Thus p_b f factors uniquely through the actual inclusion
K1->P1. Denote the resulting map C->K1 by p_b^H(f). These maps
commute with precomposition by every morphism between objects
of add(G), because they were obtained from one fixed coordinate
projection and a fixed monomorphism. At C=G they therefore give
right-Lambda-linear maps

```text
p_b^H:H(K_X)->H(K1).                              (4)
```

The coordinate inclusion i_b:K1->K_X is itself B-linear: it lands
in A and has zero coefficient top, so evaluation acts by zero.
For b,b' in {1,x,y},

```text
p_b^H H(i_b') = identity if b=b', and zero otherwise.
```

Consequently

```text
H(K_X) contains H(K1)^3 as an actual direct summand.             (5)
```

This argument uses sourcewise factorization to obtain a natural
Hom-module retraction. It does not replace K_X by its annihilator
or assert a B-retraction K_X->K1^3.

## 3. The six simple summands

In the source R, the coefficient row J1 together with the arrow a'
forms a submodule Y_c of K1. The two remaining directed basis
vectors are c and d. They are killed by all radical actions:
their left action on the coefficient ideal is zero, and their
terminal vertex has no outgoing directed arrow. Radical products
from Y_c remain in Y_c. Hence the actual R-module decomposition is

```text
K1=Y_c direct_sum kc direct_sum kd
  =Y_c direct_sum S2^2.                            (6)
```

It is also a decomposition of inflated B-modules. Applying H to
(6) and using (5) proves

```text
H(K_X) contains H(S2)^6 as an actual direct summand.             (7)
```

No splitting of the old-U part of K_X is used in (7).

## 4. The ordinary infinite projective resolution

Put S_old=H(S2). The supplied action-image calculation gives

```text
E_C/E_CM=X_C direct_sum P1^(dim C).
```

The a' map in X_C is surjective, so Hom_R(X_C,S2)=0; also
Hom_R(P1,S2)=0. Thus Hom_B(E_C,S2)=0 for all five coefficient
sources. Since a' is the identity in Z, Hom_R(Z,S2)=0 as well.
Only the old P2 summand contributes to H(S2), and it contributes
one copy of k. Therefore S_old is the old vertex-2 simple, and

```text
0 -> H(X) -> H(P2) -> S_old -> 0                   (8)
```

is exact. The full right approximation q gives a second exact
sequence with projective middle term:

```text
0 -> H(K_X) -> H(E_T) direct_sum H(Z)
  -> H(X) -> 0.                                   (9)
```

In particular H(K_X) is the second kernel in an ordinary
projective prefix of S_old. There is no assumed right exactness
of H beyond the sourcewise approximation assertions.

The simple S_old is not projective. Indeed H(P2) is an
indecomposable projective: its endomorphism ring is the local
primitive corner End_R(P2). The nonzero kernel H(X) in (8)
prevents this epimorphism from being an isomorphism. If it split,
H(P2) would decompose. To see H(X) is nonzero, one may use its
old P1 component X e1=T.

Suppose S_old had finite projective dimension p>0. From (8)--(9),
the projective dimension of H(K_X) is at most max(p-2,0).
But (7) makes S_old a direct summand of H(K_X), forcing
p<=max(p-2,0), a contradiction. Equivalently, after discarding
projective summands from the prefix,

```text
Omega_Lambda^2(S_old) contains S_old^6 stably.
```

Therefore

```text
pd_Lambda S_old=infinity,       gldim Lambda=infinity.           (10)
```

The exact outcome is an actual basic nine-simple algebra over Q
of dimension 8118 and Cartan determinant -1 with an explicit
infinite-pd simple. The image adjunction removes the previous
Cartan divisibility obstruction, but the permitted scalar
intertwiners still occupy only the xy coefficient layer; the
other three V layers retain the six recurrent simple summands.
