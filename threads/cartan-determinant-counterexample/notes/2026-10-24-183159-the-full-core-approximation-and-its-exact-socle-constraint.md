# The full core approximation and its exact socle constraint

Date: 2026-10-24T18:31:59+09:00
Agent: /root/geometric_orientation
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or source search is used.

The parent proposed a full coefficient approximation for unequal-row
evaluation kernels. This note constructs it and proves the coefficient
constraint needed in the parent's and `/root/graded_realization`'s separate
natural-retraction proof. It also records actual Hom and dimension data
for the supplied Jordan-core example.

Inputs are the general quotient-source Hom/basicness theorem in
[2026-10-24-180650-a-proper-coefficient-row-coupling-in-p1-squared.md](2026-10-24-180650-a-proper-coefficient-row-coupling-in-p1-squared.md),
the actual unequal-row Hom correspondence in
[2026-10-24-180650-unequal-first-row-support-and-the-exact-source-hom-space.md](2026-10-24-180650-unequal-first-row-support-and-the-exact-source-hom-space.md),
and `/root/field_reductions`'s source in
[2026-10-24-183159-an-unequal-row-negative-unit-source-with-an-indecomposable-nonsemisimple-core.md](2026-10-24-183159-an-unequal-row-negative-unit-source-with-an-indecomposable-nonsemisimple-core.md), SHA256
`35c4928912a4eb0cf920297586b0fbe7fd7f7f36a4b1245d467bcce9c9e434ee`.
These are used with provenance, without independent audit.

## 1. Actual maps represented by the core

Retain the exterior source over Q, T=Q<x,y>/(x^2,y^2,xy+yx), its
coefficient cover S, and the five fixed right coefficient modules Z_i.
Let K be an actual submodule of the coefficient rows J1^m, with vertex
spaces A contained in B contained in C and Bx+By contained in C. Put

```text
N={t in B : tT contained in B, tI contained in A}, I=rad T.
```

The unequal-row theorem identifies N with Hom_R(X,K), X=rad P2.
The element t gives multiplication r|->tr at the appropriate vertices.
The right-S action on this Hom space is precomposition with the left
S action on X, and corresponds to the right-T action on N. Tensor-Hom
adjunction therefore gives the actual natural identification

```text
Hom_R(C0 tensor_S X,K)=Hom_S(C0,N)                 (1)
```

for every finite right-S module C0. In particular

```text
Hom_R(X_i,K)=Hom_S(Z_i,N),
Hom_R(Z,K)=soc_T N,                               (2)
```

where Z=rad(P0/aP1). The second identification sends xi in soc N
to j_xi:Z->K, with value xi at vertices 1,2. The composites X_i->Z->K
correspond exactly to Hom_S(Z_i,soc N).

Use the actual evaluation source V0=P1^m, D0=V0/K, and the full
shared evaluation into the fixed K'. Its algebra is B_K and its
basic generator list is G_K=R direct_sum E1 direct_sum ... direct_sum
E5 direct_sum Z. The supplied Hom theorem gives one common coefficient
intertwiner, correction spaces from X_i direct_sum V0^(n_i) to
U_j direct_sum K^(n_j), and

```text
rho_j Hom_R(X_i,U_j)=0.                           (3)
```

## 2. A full right-add(G_K) approximation

Choose a k-basis of each Hom_S(Z_i,N), of dimension d_i, and define

```text
C0=direct_sum_i Z_i^(d_i),
p:C0->N
```

to be the sum of those basis maps. It is a right-add{Z_i} approximation
by construction. It is also onto: Z_4=S occurs with a basis of
Hom_S(S,N)=N, whose regular summands cover every vector of N.

Let F_p:C0 tensor_S X->K correspond to p in (1). The actual coefficient
direct sum gives E_(C0) in add{E_i}. Define

```text
q_E:E_(C0)->K, q_E(u,v)=F_p(rho_(C0)(u)).          (4)
```

This is B_K-linear and zero on its entire V part. It kills the
evaluation image because rho_(C0) does. Choose an ordinary R-projective
cover pi:Q_K->K, and a basis xi_1,...,xi_s of soc N. Let q_Z:Z^s->K
have columns j_xi_l. Then

```text
q=(pi,q_E,q_Z):Q_K direct_sum E_(C0) direct_sum Z^s -> K        (5)
```

is an epimorphism and a full right-add(G_K) approximation.

Indeed maps from old projectives lift pi, and maps from Z are covered
by q_Z. Every map E_i->K factors through X_i direct_sum V0^(n_i).
Its X_i part is captured by p using (1); its V0 part lifts pi since
V0 is R-projective. The projection E_i->V0^(n_i) is B_K-linear since
evaluation only enters the U part. Thus every source summand of G_K
is covered. Minimality of (5) is not asserted or required.

## 3. The coefficient of a kernel map is socle-valued

Put L_K=ker q. Given F:E_i->L_K, compose it with the inclusion into
the source of (5) and project to E_(C0). Let h:Z_i->C0 be its common
coefficient intertwiner. Then

```text
image(p h) is contained in soc N.                 (6)
```

Restrict qF=0 to U_i and pass through rho_i:U_i->X_i. Its Q_K
contribution is zero: every X_i->Q_K map has coefficient-row image,
and pi kills that image because K J_R^c=0. Here J_R^c is the ordinary
coefficient ideal, not rad S. This is the one step using the present
coefficient-annihilated scope.

For the E_(C0) contribution, subtract the canonical tensor lift of h.
Equation (4) kills the correction's V part, while (3) kills its U
part on X_i. The remaining contribution is F_(ph), by naturality of
(1). Finally the Z contribution is a sum of maps X_i->Z->K, which
correspond to Hom_S(Z_i,soc N) by (2). Therefore qF=0 forces F_(ph)
to belong to this last space, proving (6).

If C_soc=p^(-1)(soc N), then every h above has image in C_soc, and
surjectivity of p gives

```text
C0/C_soc isomorphic to N/soc N.                   (7)
```

Equations (5)--(7) are the complete input for the separate natural
Hom-functor retraction. They do not assert that L_K itself splits as
an ordinary B_K-module. They also do not extend the vanishing of the
Q_K contribution to kernels with nonzero ordinary coefficient action.

## 4. Actual Hom and dimension data for the supplied Jordan source

The source in 2026-10-24-183159-an-unequal-row-negative-unit-source-with-an-indecomposable-nonsemisimple-core.md has m=6 and

```text
dimvec K=(3,12,15), dim K=30,
dim N=6, dim soc N=3, augmentation rank N=0,
delta=12-3=9.
```

That source note supplies the actual coordinate embedding and all
actions. Equations (1),(2) give

```text
d=(3,6,6,6,6),
q=d-r delta=(-6,-21,-30,-30,-30),
q_Z=3-9=-6.
```

For phi=(-15,21,27,-23,-18), phi q=69 and phi q+11q_Z=3.
Thus the actual basic nine-object Cartan determinant is -1.

The exact source-block dimension calculation starts from the original
single-projective-source eight-object dimension 8027. Its three block
changes are

```text
old-to-new: 24*(30-15)=360,
new-to-old: (6-1)*24*(6+5+4)=1800,
new-to-new:
  24*(27-16)+5*24*146+(6*12-4)*24^2
 =56952.
```

The eight-object dimension is therefore 67139. The actual inflated-Z
incoming column sums to 2+sum_i(1+6n_i)=151, and its outgoing row
sums to 3+sum_i(dim Hom_R(Z,U_i)+3n_i)=3+32+72=107. Including the
diagonal gives

```text
dim End_(B_K)(G_K)=67139+151+107+1=67398.
```

For this example the explicit coefficient approximation uses

```text
C0=Z1^3 direct_sum Z2^6 direct_sum Z3^6 direct_sum Z4^6
   direct_sum Z5^6.
```

The map p is the sum of any actual bases under (1). An ordinary
projective cover is P0^3 direct_sum P1^9, with the coordinate maps
specified in the realization note. Thus (5) uses actual modules
and actual maps, with no bounded resolution inference.

Here N/soc N has dimension three. Its consequence for the next syzygy
is the separate theorem of the parent and `/root/graded_realization`.
The determinant and dimension above are not a finite-global-dimension
claim.
