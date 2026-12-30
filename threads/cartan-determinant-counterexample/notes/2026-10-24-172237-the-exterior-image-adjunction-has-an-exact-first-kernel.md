# The actual first approximation and its kernel after the image adjunction

Date: 2026-10-24T17:22:37+09:00
Agent: /root/field_reductions
Status: `proved/agent`, over Q; not independently audited or
owner-checked. No computation is used.

The parent proposed the approximation q and the canonical map r below.
This note constructs their actual kernels and the next annihilator
reduction. The source/Hom inputs are the separately constructed results
of `/root/geometric_orientation` and `/root/graded_realization`, used
with their provenance rather than independently audited. The resulting
V-layer recurrence is assigned to `/root/graded_realization` and is not
reproved here.

## 1. Objects and supplied Hom facts

Use R=R_(T,y), T the exterior algebra on x,y, and the coefficient
algebra S and projective source U' of
[`2026-10-24-172237-an-exterior-coefficient-source-with-a-nonmonomial-inward-action.md`](2026-10-24-172237-an-exterior-coefficient-source-with-a-nonmonomial-inward-action.md).
Write J=rad S, N=ker(S->T), and L=NU'=S2^5. Put

```text
D=S tensor_k S1,       V=S tensor_k P1,
I'=ker(U'->X),         M=Hom_S(D,I'),
B=R semidirect M,      M^2=0.
```

The common evaluation module is E=U' direct_sum V; the ideal M acts
from V through V->D and evaluation into I'<=U'. For a right-S module
C write E_C=C tensor_S E. The five coefficients are S/J^i,
i=1,2,3,4, and T. Abbreviate the corresponding modules to E_i,E_T.
All old R-modules are inflated to B by making M act trivially.

Let Y=P0/aP1 and let Z=rad Y. It has basis bar b at vertex 1 and
bar ba' at vertex 2, with a' the identity. The image map is

```text
j:Z->X,
j(bar b)=z_21(xy),       j(bar ba')=z_22(xy).        (1)
```

Use the generator

```text
G=R direct_sum E1 direct_sum E2 direct_sum E3
  direct_sum E4 direct_sum E_T direct_sum Z,
H=Hom_B(G,-),       Gamma=End_B(G).
```

H takes values in right Gamma-modules by precomposition. The actual
basicness, dimension 8118, and determinant -1 of Gamma are established
in the companion
[`2026-10-24-172237-the-exterior-image-adjunction-restores-negative-unimodularity.md`](2026-10-24-172237-the-exterior-image-adjunction-restores-negative-unimodularity.md).

We use the following supplied Hom calculations from that note and
[`2026-10-24-172237-the-exterior-hom-matrix-and-a-regular-quotient-cartan-divisor.md`](2026-10-24-172237-the-exterior-hom-matrix-and-a-regular-quotient-cartan-divisor.md):

* The ideal action images are faithful for each of the five
  coefficients. Thus ann_M E_C=U_C direct_sum (C tensor K1), where
  U_C=C tensor_S U' and K1=rad P1. Also E_C/E_CM=X_C direct_sum
  (C tensor P1), where X_C=C tensor_S X.
* Hom_R(X_C,X) is the actual coefficient space Hom_S(C,T).
  Its canonical representatives lift by the tensor maps E_C->E_T.
* Every R-map X_C->U_T is killed by rho_T:U_T->X.
* Hom_R(Z,X)=k j, while every map Z->U_T is killed by rho_T.

These are ordinary Hom statements, not derived identifications.
The quotient formulas used below are

```text
U_T=(U/L) direct_sum P2^3,
U1=P1 direct_sum Y^2 direct_sum P2.                 (2)
```

## 2. The old simple and the full approximation of X

The inflated simple S2 has no maps from any E_C: the X_C part has
a' surjective, and its projective V quotient is a sum of P1's.
It also has no maps from Z, since a' is the identity there. Thus
H(S2) is the simple supported at the old P2 vertex, and

```text
0 -> H(X) -> H(P2) -> H(S2) -> 0                   (3)
```

is exact, with H(P2) its projective cover.

Define

```text
q:E_T direct_sum Z -> X,
q((u,v),z)=rho_T(u)+j(z).                          (4)
```

This is a B-map and is an epimorphism, since rho_T is onto.
It is a full right-add(G) approximation. For a coefficient source
E_C, decompose a map to X through the supplied quotient
X_C direct_sum (C tensor P1). Its X_C part lifts to E_T by the
canonical coefficient map. Its P1 part lifts through the old
R-projective cover U->X and then U->U_T. The same lifting treats
the old R-projective sources. The only remaining source is Z,
whose Hom space is exactly the added map j. In particular the
Z term is necessary: j cannot lift to U_T by the last supplied
Hom fact.

Put K_X=ker q. Applying H gives the actual projective prefix

```text
0 -> H(K_X) -> H(E_T) direct_sum H(Z)
  -> H(P2) -> H(S2) -> 0.                          (5)
```

Minimality of the middle approximation is not needed below.

## 3. The kernel and its annihilator

Put P=rho^(-1)(jZ)<=U. As a vector space and as a specified
submodule of U it is

```text
P=K+k(xy tensor a)+k(xy tensor aa').
```

The right-R identification of K_X with its E_T component is

```text
(u,v) |-> ((u,v),-j^(-1)rho_T(u)),
```

on the inverse image of jZ. It gives

```text
(K_X)_R=(P/L) direct_sum P2^3 direct_sum (T tensor P1).           (6)
```

Its M action is inherited from E_T: the V component evaluates
into (K/L) direct_sum P2^3 in the first two summands. Faithfulness
of the T action image therefore gives

```text
A:=ann_M K_X
 =(P/L) direct_sum P2^3 direct_sum (T tensor K1).                (7)
```

A is an actual inflated R-submodule of K_X. The quotient K_X/A
is T tensor S1 as an R-module. These formulas retain the full
evaluation action on K_X; they do not replace K_X by an inflated
module with the same vector-space decomposition.

## 4. The canonical coefficient map and its exact kernel

The right-S map k=S/J->T, 1|->xy, induces E1->E_T. Let

```text
delta:E1 -> X1 -> Z
```

be the map that sends the constant coefficient at vertices 1,2
to bar b,bar ba', respectively, and is zero at vertex 0 and on
the V-side P1 quotient. Define

```text
r:E1 -> K_X,
r=(E_(1|->xy),-delta).                             (8)
```

The equality rho_T E_(1|->xy)=j delta proves that its image lies
in K_X. Both components are B-linear.

On the U1 decomposition (2), the two Y copies vanish under r,
because xyI=0. The root P2 vanishes because a lift st of xy maps
its generator to ell2, which is killed in U_T=U'/NU'. On the
remaining P1 summand, the E_T component is

```text
v |-> xy tensor a v modulo L.                      (9)
```

Its kernel is exactly k c direct_sum k d_a: the map a:P1->P0
is monic, and the intersection of xy tensor aP1 with L is
span{xy tensor ac,xy tensor ad_a}. The Z component delta kills
both these vectors. Finally the V-side map
P1->T tensor P1 is v|->xy tensor v and is injective. Hence

```text
ker_B r=Y^2 direct_sum P2 direct_sum S2^2.          (10)
```

All summands in (10) are inflated R-modules, contained in ann_M E1.
In particular (10) is an ordinary module kernel, not an equality
of Euler classes or only of dimensions.

## 5. All coefficient maps reduce to r and the annihilator

Let f:E_C->K_X be any B-map from one of the five coefficient
objects. Its E_T component has a coefficient intertwiner
a:C->T, together with the correction blocks in the actual Hom
comparison. On U_C the correction terms factor through X_C->U_T;
rho_T kills them by the supplied Hom result.

The condition f(E_C)<=K_X says that rho_T of this component lands
in jZ. Therefore the coefficient action induced by a on X_C has
image in jZ. Evaluating the vertex-1 constant coefficient shows

```text
a(1) in k xy.
```

Conversely xy is annihilated on the right by J, so this is exactly
the one-dimensional space of scalar intertwiners allowed here.
Write a=c(1|->xy) pi_C, where pi_C:C->k is the augmentation
quotient. Subtracting c r E_(pi_C) leaves zero intertwiner.
The ordinary Hom equations then place its whole image in A.
Thus

```text
f=c r E_(pi_C)+f_ann,       f_ann:E_C->A.            (11)
```

For old R-projective sources and for Z, every B-map into K_X is
already annihilator-valued, because those sources are annihilated
by M. Equations (11) and (7) cover every summand of G.

Consequently the actual B-map

```text
h:A direct_sum E1 -> K_X,       h(a,e)=a+r(e)
```

becomes surjective after applying H. Its ordinary kernel is
ann_M E1: the injection sends e to (-r(e),e). Indeed the map on
the coefficient top k tensor S1 -> T tensor S1 is the injective
map 1|->xy, so r(e) lies in A precisely when e lies in ann_M E1.
This gives the next exact Hom sequence

```text
0 -> H(ann_M E1) -> H(A) direct_sum H(E1)
  -> H(K_X) -> 0,                                 (12)

ann_M E1=U1 direct_sum K1.
```

The middle term H(A) has not been declared projective. Thus (12)
is an exact reduction of the next approximation problem, not an
unsupported finite projective resolution. The map h itself need
not be epic as a B-map: its cokernel is (T/k xy) tensor S1. The
surjectivity in (12) is precisely the source-by-source factorization
proved in (11).

The V-layer projections associated to the complement
T=k xy direct_sum span{1,x,y}, and any ensuing recurrent summands,
are handled in the separate constructing proof of
`/root/graded_realization`. No previous one-variable recurrence
has been used in (3)--(12).
