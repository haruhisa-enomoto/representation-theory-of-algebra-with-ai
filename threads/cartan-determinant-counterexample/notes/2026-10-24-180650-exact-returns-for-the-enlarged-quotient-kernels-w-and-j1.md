# Exact returns for the enlarged quotient kernels W and J1

Date: 2026-10-24T18:06:50+09:00
Agent: /root/field_reductions
Status: `proved/agent`, over Q; not independently audited or
owner-checked. No computation is used.

The parent proposed retaining the projective evaluation source P1 while
enlarging its quotient from S1 to P1/K, first for K=W and K=J1.
This note proves the actual returned-module obstructions. The full
nonsimple-quotient Hom construction and the determinant -1 of both
resulting sources are supplied by `/root/geometric_orientation` in
[`2026-10-24-180650-evaluation-through-an-actual-quotient-of-p1.md`](2026-10-24-180650-evaluation-through-an-actual-quotient-of-p1.md).
The general Schur/return criterion is separately developed by
`/root/graded_realization`. Neither determinant nor ordinary source
syzygies alone are used to infer an endomorphism-algebra recurrence.

## 1. Source convention and the common first return

Keep the exterior R,S,U',I', the five coefficient modules C_i,
and the image module Z from the previous construction. Write

```text
X=rad P2,       J1=e1J,       W=k a' direct_sum J1.
```

For K=W or J1 set

```text
D0=P1/K,       V=S tensor P1,       D=S tensor D0,
M=Hom_S(D,I'),       B=R semidirect M,
E_C=C tensor_S(U' direct_sum V),
G=R direct_sum (direct_sum_C E_C) direct_sum Z,
H=Hom_B(G,-),       Gamma=End_B(G).
```

The full quotient Hom theorem supplies one common coefficient
intertwiner for each map between coefficient objects and gives

```text
ann_M E_C=U_C direct_sum (C tensor K),
E_C/E_CM=X_C direct_sum (C tensor P1).              (1)
```

Its correction blocks are the ordinary R-maps from the second
displayed module to the first at the target. The supplied source
calculations also give rho_T Hom_R(X_C,U_T)=0 and
Hom_R(X_C,X)=Hom_S(C,T).

Consequently H(S2)=:N is again the old-P2 simple, and the actual
maps

```text
P2->S2,
q_X:E_T direct_sum Z -> X,       q_X=(rho_T,j)
```

are full right-add(G) approximations. For q_X, the X_C parts lift
by coefficient maps and the P1 parts lift through the old
projective cover U->X; Z contributes the image chain j. Write
K_X=ker q_X. The projective prefix is

```text
0 -> H(K_X) -> H(E_T) direct_sum H(Z)
  -> H(P2) -> N -> 0.                              (2)
```

The ordinary kernel has V coordinate T tensor P1 and annihilator
V coordinate T tensor K. A map E_C->K_X has coefficient
intertwiner only in k xy: on U_C its correction is killed by
rho_T, while its image in X must lie in the xy chain jZ.
Subtracting the canonical E1->K_X map leaves an annihilator-valued
map. The old R and Z sources are already annihilator-valued.

Projecting the V coordinate onto the three coefficients 1,x,y
therefore defines natural H-level retractions to H(K). The
canonical coefficient map has V coefficient xy and is killed
by these projections. Their actual sections put K into the
corresponding annihilator coordinates. Thus

```text
H(K_X) contains H(K)^3 as a Gamma-direct summand.   (3)
```

This is a statement about actual maps on every generator source,
not an ordinary-syzygy transport assertion. N is nonprojective:
the epimorphism H(P2)->N has nonzero kernel H(X), and H(P2) is
indecomposable projective.

## 2. Two source factorization facts

Every R-map X_C->P0 is coefficient-valued, with image in J0=e0J.
At vertex 0 an e0 component cannot be annihilated by J. At
vertex 1 a directed component lambda a+mu b acts on coefficient
vectors by lambda+mu x; since 1,x are independent it cannot be
annihilated unless lambda=mu=0. Finally a' is onto in X_C,
so its vertex-2 image is already forced to be coefficient-valued.
The same argument at vertices 1,2 proves that every Z->P0 map
is coefficient-valued. Such maps lift through the monomorphism
a:P1->P0, since a transports J1 isomorphically to J0.

Every map X_C->W lands in J1 and factors through the submodule
a'P2 of W. To see the last assertion, its vertex-1 and vertex-2
coefficient maps agree under a' and commute with right x,y.
They are therefore a right-T map of the corresponding quotient
of T. Its vertex-0 image, forced by a, lies in I, which is
exactly the vertex-0 part of a'P2. A map Z->W also lands in
a'P2: its image is a coefficient chain at vertices 1,2.

These assertions also hold with W replaced by

```text
W_(lambda,mu)=k(a'+lambda c+mu d_a) direct_sum J1.   (4)
```

The map W->W_(lambda,mu) that is the identity on J1 and sends
a' to the displayed generator is an R-isomorphism. Its
projective P2 submodule has the same coefficient image a'X,
because c,d_a kill J on the right.

## 3. W returns to the old simple in two more steps

Put u=z_10(1). The actual R-projective cover of W is

```text
p_W:P2 direct_sum P0 -> W,       p_W=(a',u).
```

Its kernel is rad P0. Explicitly, for v in rad P0 one has
uv in a'X, and

```text
v |-> (-(a')^(-1)(uv),v)                          (5)
```

identifies rad P0 with the kernel. The induced quotient to
W/a'P2=S0 shows that these are all kernel elements.

This cover is a full right-add(G) approximation. For coefficient
sources, use (1): their X_C parts factor through a'P2 by
Section 2, and their P1 parts lift through the R-projective
cover. The Z maps also factor through a'P2, and old projective
sources lift. Hence

```text
0 -> H(rad P0) -> H(P2) direct_sum H(P0)
  -> H(W) -> 0                                   (6)
```

is exact. The same proof with a'+lambda c+mu d_a applies to
(4); its inverse on the coefficient image in (5) is unchanged.

Next consider the actual cover

```text
(a,b):P1^2 -> rad P0.
```

The map a is monic. The elements v in P1 for which bv lies
in aP1 are exactly

```text
J1 direct_sum kc direct_sum kd_a.
```

Indeed the e1 and a' components would produce the independent
directed paths b and ba', while all coefficient components and
c,d_a do land in aP1. Thus the kernel is

```text
J1 direct_sum S2^2,
v |-> (-a^(-1)(bv),v).                            (7)
```

This is also a full right-add(G) approximation. Section 2 lifts
the X_C and Z parts through a; the projective P1 parts and old
projective sources lift through the cover. Therefore

```text
0 -> H(J1) direct_sum N^2 -> H(P1)^2
  -> H(rad P0) -> 0                               (8)
```

is exact.

Combining (2),(3),(6),(8), any finite positive projective
dimension of N would have to decrease by four on a returned
copy of N. Formally, dimension shifting along the two
projective pairs makes Ext^i(N,-)^6 a direct summand of
Ext^(i+4)(N,-) for i>=1. Taking i equal to a hypothetical
finite projective dimension gives a contradiction. Since N
is nonprojective, this proves infinite global dimension for
the evaluation kernel W, including every embedded graph (4).

## 4. J1 has an actual one-step self-return

Now take evaluation kernel K=J1. The image a'X is a submodule
of J1 with quotient S0. Define

```text
q_J:E_T direct_sum P0 direct_sum Z -> J1,
q_J=(a' rho_T,u,a' j).                            (9)
```

It is epic: a'X supplies I at vertex 0 and all coefficients
at vertices 1,2, while u supplies the remaining vertex-0 unit.
It is a full right-add(G) approximation. Every X_C->J1 map
has image in a'X by the right-T calculation of Section 2 and
lifts to E_T. Its projective P1 parts lift to the R-epimorphism
on the annihilator of (9). Old projective sources lift the
same way. Finally Hom_R(Z,J1) is exactly the xy coefficient
chain, supplied by the Z term. The latter cannot simply be
discarded: its map is killed by neither its target inclusion
nor the image-adjunction obstruction.

Let K_J=ker q_J. It has V coordinate T tensor P1. A map from
E_C to this kernel has again coefficient intertwiner only in
k xy. Indeed the rho_T correction is zero; the P0 correction
is coefficient-valued by Section 2 and is killed by u; and
the Z component can cancel only the xy coefficient chain.
Subtracting the same canonical E1 map leaves an
annihilator-valued map. The annihilator V coordinate is now
T tensor J1. The three V-coordinate projections and their
sections consequently give

```text
H(K_J) contains H(J1)^3 as a direct summand.        (10)
```

There is an actual exact sequence

```text
0 -> H(K_J) -> H(E_T) direct_sum H(P0) direct_sum H(Z)
  -> H(J1) -> 0.                                  (11)
```

H(J1) is nonprojective. If it were projective, it would be
isomorphic to H(Y0) for some Y0 in add G. Restricting the
isomorphism to the old inflated R-projective components identifies
ann_M(Y0), not necessarily the whole underlying R-module, with J1.
But J1 has dimension vector (4,4,4). Each ann_M(E_C) contains
U_C of dimension at least 34, greater than 12; P0 and P1 also
have dimension greater than 12. P2 has dimension vector (3,4,5),
and Z has vector (0,1,1).
No direct sum of these remaining possibilities has vector
(4,4,4). This excludes such Y0.

Equations (10),(11) now give a one-step self-return for a
nonprojective module. Dimension shifting proves
pd_Gamma H(J1)=infinity, and hence gldim Gamma=infinity.

The two mechanisms are distinct: W reaches the old simple
through the two explicit covers (6),(8), while J1 returns
directly to itself in (11). Removing the old direct simple
summands from the evaluation kernel removes neither mechanism.
