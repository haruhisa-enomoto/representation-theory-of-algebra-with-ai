# Projective cores and the remaining graph return

Date: 2026-10-24T18:31:59+09:00
Agent: /root and /root/graded_realization

Constructing proof: `/root` and
`/root/graded_realization`.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No module-family search is used.

Every actual source kernel K<=rad(P1^m), for every m>=1, gives
infinite global dimension in the specified fixed exterior evaluation
compiler. The source kernel may have nonzero action by the coefficient
ideal. The proof separates a residual core quotient, which returns
H(K) itself, from the remaining projectively generated core. In the
latter case the negative-unit condition forces a graph copy of
rad P0 in the next ordinary kernel.

The parent proposed the projective-core reduction and the final graph
construction. The actual projective image, Hom factorization, and
full approximation are the constructing input of
`/root/geometric_orientation` in
[`2026-10-24-183159-projective-core-images-for-evaluation-kernels-with-a-prime-tops.md`](2026-10-24-183159-projective-core-images-for-evaluation-kernels-with-a-prime-tops.md).
The concrete two-copy illustration, with its necessary Z correction,
is the construction of `/root/field_reductions` in
[`2026-10-24-183159-a-source-kernel-with-nonzero-coefficient-ideal-action-and-its-exact-return.md`](2026-10-24-183159-a-source-kernel-with-nonzero-coefficient-ideal-action-and-its-exact-return.md).
These inputs are used with their provenance, without independent audit.
The natural return and general graph splitting below are the joint
root/graded construction.

## 1. Fixed compiler and the common old simple

Keep the exterior source R=R_(T,y) over Q, where

```text
T=Q<x,y>/(x^2,y^2,xy+yx),       I=rad T.
```

Keep the nine-dimensional coefficient cover S, the target U' and
its fixed source X=rad P2, the five right coefficient modules
S/J,S/J^2,S/J^3,S,T, and the inflated image
Z=rad(P0/aP1). For an arbitrary actual

```text
m>=1,       K<=rad(P1^m),
```

use V=S tensor P1^m and D=S tensor(P1^m/K), with the full
evaluation bimodule Hom_S(D,K'). Denote its square-zero algebra
by B_ev, its basic generator by G, and put

```text
Lambda=End_(B_ev)(G),       H=Hom_(B_ev)(G,-),
S_old=H(S2).
```

All modules are right modules. The source quotient of each
coefficient object is X_i direct_sum P1^(m n_i). Consequently
S_old is still the nonprojective old P2 simple: those quotients
and Z have no maps to S2, while H(P2)->S_old has nonzero kernel
H(X).

The common first approximation E_T direct_sum Z->X has
intertwiner restricted to kxy. Its three unused V layers give
the already constructed natural return

```text
Omega_Lambda^2 S_old contains H(K)^3 stably.        (1)
```

If K has an actual S2 direct summand, (1) already proves
singularity. Hence assume below that it has no such summand.

## 2. The actual projective image and core

Let b be the rank of the a'-coefficient projection of the
directed vertex-2 part of K. The source theorem constructs
actual basis lifts and a monomorphism

```text
F:P2^b -> K.                                     (2)
```

The coefficient image of (2) is the ambient free right-T
submodule P=T^b. Write A=K e0 and B=K e1, inside T^m. Then

```text
PI<=A<=B,       P<=B,
N={t in B:tI<=A},       P<=N.                      (3)
```

The letter P in (3) denotes this coefficient submodule, not
the whole projective source P2^b. Its row images are PI at
vertex 0 and P at vertices 1 and 2. The projective top in
(2) is an additional directed a' vector in each copy.

The source theorem proves that extra directed vectors with
zero a' projection, and extra coefficient terminal directions
outside B+Bx+By, would give actual S2 direct summands. They
were excluded at the start. It also proves the precise
factorization statements:

```text
Hom_R(X_i,K)=Hom_S(Z_i,N),
maps factoring old projectives correspond exactly to
Hom_S(Z_i,P),
Hom_R(Z,K)=soc N.
```

In particular old P0 and P1 corrections vanish on X_i;
only the P2 source contributes the coefficient image P.
This replaces the coefficient-ideal-zero hypothesis of the
earlier core-quotient argument.

## 3. A nonzero residual core gives a self-return

Suppose

```text
d=dim N/(P+soc N)>0.                             (4)
```

Take a basis of every Hom_S(Z_i,N), let C_coef be the direct
sum of the corresponding coefficient sources, and let
p:C_coef->N be the sum of those maps. It is onto. Together
with an ordinary projective cover Q_K->K and a socle basis,
the source theorem gives a full approximation

```text
q:Q_K direct_sum E_(C_coef) direct_sum Z^(dim soc N) -> K.
```

Write L_q=ker q. For every source map E_i->L_q, its coefficient
intertwiner h:Z_i->C_coef satisfies

```text
image(p h)<=P+soc N.                              (5)
```

Indeed restriction of the kernel equation to U_i kills the
E_(C_coef) corrections by rho_j Hom(X_i,U_j)=0; the old
projective corrections land in P by the actual factorization
statement above; and the Z corrections land in soc N.

Choose a basis of the dual of N/(P+soc N) and pull its
functionals back to C_coef. Equation (5) makes each pulled-back
functional annihilate every h. The associated V-coordinate
projection sends every source map into L_q to the ordinary
submodule K<=P1^m. Unique factorization through that inclusion
commutes with precomposition, giving natural H-module maps
H(L_q)->H(K). Choosing dual coefficient vectors gives actual
B_ev-inclusions K->L_q in those V coordinates. They are killed
by evaluation and by q. Thus

```text
H(L_q) contains H(K)^d as an actual direct summand.              (6)
```

This is the same natural-coordinate construction as the earlier
core-quotient theorem, now using the quotient by P+soc N.
It does not assert a global B_ev-retraction L_q->K^d.

The module H(K) is nonprojective. Restrict a hypothetical
projective decomposition to the old inflated R summand. In K,
the coefficient ideal acts by zero on the vertex-0 and vertex-1
spaces: both are coefficient rows. Therefore H(P0), H(P1),
and every H(E_i) are excluded. The first two have nonzero
coefficient-ideal action on their tops; H(E_i) restricts to
ann_M(E_i), which contains the fixed P1 summand of U_i.
Only H(P2) and H(Z) can remain.

Their restriction would give K isomorphic to P2^u direct_sum
Z^v. Such a module has core generated by its projective
coefficient image and its socle, so N/(P+soc N)=0. This
contradicts (4). Hence H(K) is nonprojective, and (6) in
the first projective kernel gives

```text
Omega H(K) contains H(K)^d stably.
```

It follows that H(K), and therefore Lambda, has infinite
projective dimension. No determinant condition is needed
in this case.

## 4. The remaining determinant boundary

It remains to consider N=P+soc N. Choose a semisimple
complement E to soc P inside soc N. The actual ambient
splitting gives

```text
N=P direct_sum E,       dim E=t.
```

Write delta=dim B-dim A. The actual Hom-Cartan formula has
h=4b+t, socle dimension b+t, and augmentation rank b. Thus

```text
Phi=3(b+t-delta),
det Cartan Lambda=2-3(b+t-delta).                  (7)
```

It cannot equal +1. A unit therefore forces determinant -1
and

```text
delta=b+t-1.                                     (8)
```

All other cases are singular by their nonunit Cartan
determinant. Under (8), the dimension inequality inside
B/PI gives

```text
dim((A intersect N)/PI)
 >= dim(A/PI)+dim(N/PI)-dim(B/PI)
 = b+t-delta=1.                                  (9)
```

Choose xi in A intersect N whose class modulo PI is nonzero.
Its class can be included in a basis of the vertex-0 top A/PI
of K. It supplies a distinguished P0_xi component of an
ordinary projective cover Q_K->K.

## 5. Fullness of the projective-and-socle approximation

Choose the projective cover Q_K so that its P2^b components
are the actual injection F in (2), and include P0_xi as in
Section 4. Its remaining components cover the other top
basis vectors of K.

The semisimple complement E gives t actual maps Z->K. At
vertices 1 and 2 they are its chosen basis vectors, and at
vertex 0 they vanish. Together with F these form a literal
monomorphism

```text
i:P2^b direct_sum Z^t -> K.                       (10)
```

At vertex 0, the Z part is zero. At vertices 1 and 2, its
coefficient image E is disjoint from P; the directed a' tops
belong only to the projective part. This proves injectivity
of the entire map, not merely independence of its top maps.

Consider

```text
f:Q_K direct_sum Z^t -> K.                        (11)
```

It is a full right-add(G) approximation. Old projective maps
lift through Q_K. Every X_i map corresponds to a coefficient
map into N=P direct_sum E: its P part lifts through F and
its E part through Z^t. The P1^(m n_i) part of a coefficient
source quotient lifts by projectivity. Finally every Z map
has image in soc P direct_sum E, and hence lifts through
P2^b direct_sum Z^t. Thus H of the ordinary kernel of (11)
is the next projective kernel of H(K), up to projective
summands.

The Z^t term must be retained. Even when Q_K alone is an
ordinary R-epimorphism, those socle-chain maps need not lift
through it.

## 6. The graph copy of rad P0

Let e_xi:P0_xi->K be the chosen top-generator map e0|->xi.
Its restriction to rad P0 has image in the monomorphism (10).
Indeed xi belongs to P direct_sum E, so its a and a' images
belong to the coefficient part of (10). Its c,d products
xi x,xi y lie in PI, because EI=0. The b and coefficient-ideal
products of xi are zero. These generators account for
xi rad P0.

There is consequently a unique R-map

```text
g:rad P0 -> P2^b direct_sum Z^t,
i g=e_xi|_(rad P0).                              (12)
```

In the kernel L_f=ker f of (11), define

```text
s:rad P0 -> L_f,
s(v)=(-g(v),v),                                  (13)
```

where the first entry uses all P2^b and Z^t coordinates
of (12), the second is in P0_xi, and every remaining
coordinate is zero. The graph is an actual R-submodule.
Omitting the Z coordinates would in general fail to lie
in the kernel.

The coordinate projection of L_f to P0_xi lands in rad P0.
To prove this, reduce the vertex-0 kernel equation modulo
PI. The P2^b images lie in PI. Images from P1 top generators
have zero vertex-0 coefficient contribution, since their
chosen vertex-1 values lie in the coefficient row B. The
Z sources have no vertex-0 part. The remaining P0 top
images are the chosen independent basis of A/PI. Therefore
the e0 coefficient in the P0_xi coordinate must vanish.

This coordinate projection is an R-map

```text
pi:L_f -> rad P0,
```

and pi s is the identity. Thus

```text
rad P0 is an actual direct summand of L_f.         (14)
```

All terms in (11) are inflated R-modules. Applying H to
(14) and using fullness gives

```text
Omega H(K) contains H(rad P0) stably.              (15)
```

## 7. The four-step return and the complete boundary

The actual map (a,b):P1^2->rad P0 remains a full right-G
approximation. Maps from X_i and Z have coefficient-row
image and lift through a; the remaining source P1 parts
lift by projectivity. Its ordinary kernel is J1 direct_sum
S2^2. Hence (15) gives

```text
Omega^2 H(K) contains S_old^2 stably.
```

Together with (1),

```text
Omega^4 S_old contains S_old^6 stably.             (16)
```

Since S_old is nonprojective, (16) rules out finite projective
dimension. This closes the last Cartan-unit case in (7).

The proof has now covered: an actual S2 summand of K; a
nonzero residual core N/(P+soc N); nonunit determinant in
the projectively generated case; and the forced graph
return in its only unit case. Therefore

```text
gldim End_(B_ev)(G)=infinity
for every m>=1 and every actual K<=rad(P1^m)
in this fixed exterior quotient-evaluation compiler.
```

The conclusion does not assert a boundary for arbitrary target
modules, coefficient families, or evaluation bimodules. The proof
uses the fixed faithful common-intertwiner model, the vanishing
rho_j Hom(X_i,U_j)=0, the actual projective image P, and the
presence of the inflated image Z. A construction changing those
inputs requires new source maps.
