# Equal first rows: the coefficient core and the regular-core return

Date: 2026-10-24T18:06:50+09:00
Agent: /root/field_reductions
Status: `proved/agent`, over Q; no independent audit or owner check.

The parent proposed the core reduction and its rank arithmetic.
This note constructs the Hom comparison, an ambient splitting, and
the regular-core homological return. The source Hom/Cartan formula
is supplied by `/root/geometric_orientation` and
`/root/graded_realization`; the single-simple-core return and final
combination for all L are owned by the parent and
`/root/graded_realization`. No finite-size scan is used.

## 1. The actual equal-row source kernel

Let T=Q<x,y>/(x^2,y^2,xy+yx), I=rad T, and let m>=1. For any
k-subspace L<=T^m define an R-submodule of J1^m by

```text
K(L)e0=K(L)e1=L,
K(L)e2=L+Lx+Ly.
```

The arrows a,a' are the identity and inclusion, b is zero,
and c,d_a are componentwise right multiplication by x,y.
The coefficient ideal J acts by zero. These are actual
restrictions of the coefficient-row actions, so K(L)<=P1^m.
Use the projective evaluation source V0=P1^m and its quotient
D0=P1^m/K(L), with the fixed S,U',I' and five coefficient
objects plus Z. Write G,H,Gamma for the resulting generator,
Hom functor, and ordinary endomorphism algebra.

Define the largest right-T submodule contained in L by

```text
N={v in L : vT<=L}.
```

Put h=dim N, s=dim soc_T N, and let a be the rank of the
coordinatewise augmentation map N->k^m. The repeated use of
the letter a here is a scalar rank; the source arrow is named
explicitly when needed.

## 2. The exact Hom spaces are core Hom spaces

For the five coefficients C, the vertex-1 and vertex-2 components
of X_C=C tensor_S X are respectively

```text
A_C=k, T/I^2, T, T, T,
```

and a' is the identity between them. A map X_C->K(L) therefore
has equal vertex-1 and vertex-2 images inside L. Compatibility
with c,d_a forces its common map to be right-T-linear and
to land in N. The vertex-0 map is uniquely forced by the
arrow a, since that arrow is injective on K(L). Conversely
any right-T map A_C->N supplies this forced vertex-0 map
and an R-map X_C->K(L). Hence

```text
Hom_R(X_C,K(L)) = Hom_T(A_C,N).                    (1)
```

The first dimension in (1) is s. The second is the dimension
of the annihilator of I^2 in N. Right multiplication by xy
on T^m sends v to epsilon(v)xy, coordinatewise; its restriction
to N therefore has rank exactly a. Thus this annihilator
has dimension h-a. The other three dimensions are h.

Similarly a map Z->K(L) is a vertex-1 vector killed by x,y,
with its vertex-2 image fixed by a'. Any such vector in L
already lies in N. Consequently

```text
q=(s,h-a,h,h,h),       gamma=dim Hom_R(Z,K(L))=s.   (2)
```

There is no row-difference correction in q or gamma, because
the first two component dimensions of K(L) are equal.

## 3. Splitting unit directions inside the ambient free module

There is an actual decomposition of right-T modules

```text
T^m=F direct_sum F0,
F~=T^a <=N,
N=F direct_sum N0,       N0<=I F0.                (3)
```

Here is an elementary construction. Choose a vectors in N whose
augmentations form a basis of its image in k^m. Extend those
augmentation vectors to a basis of k^m and lift the remaining
vectors to T^m. The resulting square matrix over T is invertible:
after multiplying by the inverse of its constant matrix it is
1+B with B having entries in I, and B^3=0. Its inverse is
1-B+B^2. Thus the chosen a vectors are part of a T-basis of
T^m and span the summand F.

Since F<=N, subtracting F components shows that
N=F direct_sum (N intersection F0). The augmentation of the
second term is zero by the choice of the first a basis vectors.
This proves (3) with N0=N intersection F0. No abstract
self-injectivity argument or unrecorded splitting is required.

Write n=dim N0 and t=dim soc N0. Since soc T=k xy,

```text
h=4a+n,       s=a+t.                              (4)
```

Also n>=t, and t=0 forces N0=0: a nonzero module over this
nilpotent local algebra has a nonzero socle.

The ambient splitting also restricts to the actual source kernel.
Because F<=N<=L, write L=F direct_sum L0 in the ambient
decomposition (3). Since F and F0 are right-T submodules,

```text
L+Lx+Ly=F direct_sum (L0+L0x+L0y).
```

The right-T projection and section thus define actual R-maps
on all three rows, proving

```text
K(L) ~= J1^a direct_sum K(L0).                    (5)
```

The ambient basis change acts on J1^m. It is not asserted to
extend to an automorphism of the projective module P1^m;
only the actual R-module splitting (5) is needed.

## 4. The determinant gate leaves only two core types

The supplied ordinary source Cartan formula is

```text
det C(Gamma)=2-Phi,
Phi=phi q+11 gamma,
phi=(-15,21,27,-23,-18).
```

Substituting the actual Hom dimensions (2) gives

```text
Phi=7h-21a-4s
   =3(a+t)+7(n-t).                                (6)
```

Both terms in the last expression are nonnegative integers.
In particular Phi cannot be 1. Thus determinant +1 cannot
occur anywhere in this equal-row family. The only possible
unimodular value is determinant -1, requiring Phi=3.

Equation (6) then forces n=t and a+t=1. There are exactly
two possibilities:

```text
a=1, N0=0:       N~=T;
a=0, n=t=1:     N is the one-dimensional simple module.
```

This is a classification of the coefficient core, not of
the arbitrary subspace L. It places no dimension bound on m
or L. In the first case (5) supplies an actual J1 summand of
K(L). The second case is the subject of the separate
single-core returned-kernel proof.

## 5. The J1 approximation for arbitrary source multiplicity

The ordinary Hom source theorem supplies, for V0=P1^m,

```text
E_C/E_CM=X_C direct_sum P1^(m dim C),
ann_M E_C=U_C direct_sum K(L)^(dim C),
```

one common coefficient intertwiner, and
rho_T Hom_R(X_C,U_T)=0. These are the only multiplicity
properties needed below.

Set u=z_10(1). The actual map

```text
q_J:E_T direct_sum P0 direct_sum Z -> J1,
q_J=(a' rho_T,u,a'j)                              (7)
```

is a full right-add(G) approximation for every L,m. Its
factorization proof is the same finite source argument as
in [`2026-10-24-180650-exact-returns-for-the-enlarged-quotient-kernels-w-and-j1.md`](2026-10-24-180650-exact-returns-for-the-enlarged-quotient-kernels-w-and-j1.md):
all X_C->J1 maps land in a'X and lift through E_T; the
P1 summands lift through the R-epimorphism on the target
annihilator; old R-projectives lift; and the only Z map is
the added xy chain. The number of P1 summands does not
alter any of these actual lifts.

Let Q_J=ker q_J. For a map E_C->Q_J, the coefficient
intertwiner again has image in k xy. On U_C the rho_T
correction is zero. Its P0 correction is coefficient-valued
and killed by u. The Z component can cancel only the xy
chain. Subtracting the canonical E1 map therefore leaves
an annihilator-valued map. This assertion uses the common
intertwiner theorem for the full quotient D0, not separate
intertwiners for its individual vector directions.

The V-coordinate of Q_J is T tensor P1^m, and its
annihilator coordinate is T tensor K(L). Projections onto
the coefficients 1,x,y kill the canonical xy term and
give natural H-level retractions, with actual sections
from the annihilator. Hence

```text
H(Q_J) contains H(K(L))^3 as a direct summand.      (8)
```

This is accompanied by the actual exact sequence

```text
0 -> H(Q_J) -> H(E_T) direct_sum H(P0) direct_sum H(Z)
  -> H(J1) -> 0.                                  (9)
```

## 6. Nonprojectivity and the regular-core verdict

H(J1) is nonprojective for this arbitrary L,m source. If it
were isomorphic to a projective H(Y0), with Y0 in add G,
evaluation on the old inflated R-projectives would identify

```text
ann_M(Y0) ~= J1
```

as R-modules. This is the annihilator, not the whole
underlying R-module when Y0 contains coefficient objects.
Each ann_M(E_C) contains U_C of dimension at least 34,
whereas dim J1=12. Thus no coefficient-object summand is
possible. The old P0,P1 are also too large. P2 has vector
(3,4,5), Z has vector (0,1,1), and no sum of these has
the vector (4,4,4) of J1. The supplied basicness theorem
ensures that these are the relevant additive-generator
summands. This excludes projectivity.

If the core is regular, (5) makes H(J1) a direct summand
of H(K(L)). Equations (8),(9) therefore return H(J1)^3
inside the first projective kernel of H(J1). Dimension
shifting contradicts any finite positive projective
dimension; projectivity was just excluded. Hence Gamma
has infinite global dimension in the regular-core case.

Together with the separately constructed single-simple-core
return, (6) leaves no finite-global-dimension member of
this entire equal-first-row construction: nonunimodular
cases fail the finite-global-dimension Cartan condition,
and the only remaining core types both return. The final
combination and single-core proof retain the parent and
`/root/graded_realization` provenance.
