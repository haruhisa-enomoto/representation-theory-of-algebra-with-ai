# Cyclic domain cuts and the changed attached-row kernel

Date: 2026-10-25T03:47:59+09:00
Agent: `/root/graded_realization`.
Coauthor construction: `/root` selected the cyclic-domain alternative
and the single c source; `/root/geometric_orientation` supplies its
actual basicness and negative-unit border. Status: `proved/agent` over Q,
not independently audited or owner-checked. No computation is used.

## 1. Actual detection criterion

Use the same B=R semidirect Hom_k(D,K), D=A_C and K=B_b as in
[UNIFORM-TARGET-CUTS-RETAIN-THE-DEGREE-OBSTRUCTION.md](2026-10-25-034759-every-uniform-target-cut-retains-the-degree-obstruction.md). For any
right R-submodule Q of e_iM, consider F_i/Q. The calculation on
the generator shows that a map into a submodule C of E^a can have
second coordinates d_j in D_i precisely when

```text
d_j in V_Q = intersection_(theta in Q) ker(theta).       (1)
```

Uniform target cuts have V_Q=0. To preserve one nonzero direction,
choose v in D_i and take Q=ann(v) tensor K, where ann(v) is the
subspace of D_i^* vanishing on v. The resulting quotient is

```text
N(v)=P_i+K,
(p,k)theta=(0,theta(vp)).                               (2)
```

It is a literal quotient of F_i, with action image K, quotient
P_i, and annihilator C_v+K, where

```text
C_v=ker[P_i->D, p|->vp].                                (3)
```

Its generator can map into E, or any suitable kernel C, with second
coordinate v and with the K component mapped identically into the
evaluation image. This is the new non-annihilator map. Every map
from N(v) into an inflated target still factors through P_i.

## 2. The single-source comparison is full without being epic

Let n=m+1 and keep the actual B-kernel of the full minimal A cover:

```text
C=C_A+D^n,       (c,d_j)theta=(theta(d_j))_j,
ann C=C_A,       CM=K^n.
```

For the generator G_v=G+N(v), define the B-map

```text
J_v:C_A+N(v)^n -> C,
J_v(a,(p_j,k_j)_j)=(a+(k_j)_j,(vp_j)_j).                (4)
```

The K coordinates are placed in their actual embeddings in C_A.
This map need not be a B-epimorphism: its second image is (vR)^n,
which may be a proper submodule of D^n. Nevertheless it is full
on Hom from G_v. Every old G map into C lands in C_A. By (1),
the second coordinates of a map N(v)->C on its generator are
lambda_j v. Subtracting the corresponding scalar multiples of
the n displayed copies in (4) leaves an annihilator-valued map,
which factors the C_A summand. This proves sourcewise fullness.

The literal kernel of (4) is inflated. In each copy it is C_v+K,
with embedding

```text
(ell_j,k_j)_j |-> (-(k_j)_j,(ell_j,k_j)_j).              (5)
```

Indeed v ell_j=0, and the first equation is a_j=-k_j. The action
on the proposed kernel is zero because theta(v ell_j)=0. Thus,
for H_v=Hom_B(G_v,-), (4) gives an exact comparison sequence

```text
0 -> H_v(C_v+K)^n -> H_v(C_A)+H_v(N(v))^n
                    -> H_v(C) -> 0.                    (6)
```

No ordinary epimorphism or unproved right exactness is used in (6).
Minimality of this comparison is unnecessary. In contrast with the
uniform cuts, H_v(C) is not H_v(C_A), because v is detected.

## 3. The sign-compatible c cut

Take i=2 and v=c in D=A/kz_2. The map P2->D sends its head to c,
and on its radical row X it is left multiplication by f. Its
coefficient-terminal z vector is killed by the cut. Therefore

```text
C_c=J_(1-f)+S2_z.                                      (7)
```

This is an actual ordinary decomposition: the complement to fI at
vertex zero is (1-f)T, and the additional killed terminal line is
the coefficient vector z. The geometric agent supplies the actual
split-basic negative-unit border for adjoining this N(c). The
homological calculation below uses (2)--(7), not the determinant.

Every previous full ordinary presentation of an inflated target
remains full for G_c, because N(c)/N(c)M=P2. The old minimal map
Theta:E^n->A also remains full: each N(c)->A map factors P2, and
the old P2 map already lifted through Theta. Its right minimality
is unchanged. Its kernel is now the full H_c(C), giving

```text
0 -> H_c(C) -> H_c(E)^n -> H_c(A) -> 0.                  (8)
```

The kernel is nonzero, and (8) is a projective cover, so H_c(A)
is nonprojective.

The full B_b cover constructed in
[FULL-BB-COVER-AND-ATTACHED-ROW-KERNEL.md](2026-10-25-032359-the-current-first-action-kernel-has-a-full-attached-row-cover.md)
also stays full by the same ordinary-projective factorization. It is

```text
0 -> H_c(J_(1-f)+A) -> H_c(P1)^2+H_c(S2) -> H_c(K) -> 0.
                                                               (9)
```

The full R0 cover has the identical kernel H_c(J_(1-f)+A), with
projective middle term H_c(P1)^2.

## 4. A new degree contradiction for the c cut

Suppose End_B(G_c) had finite global dimension. Write

```text
a=pd H_c(A), r=pd H_c(R0), u=pd H_c(U_r),
j=pd H_c(J_(1-f)), b=pd H_c(K), t=pd H_c(C_A).
```

Equation (8) and its nonzero minimal kernel give a>=1 and
pd H_c(C)=a-1. The R0 presentation and (9) have the same
nonprojective kernel, so

```text
b=r=max(j,a)+1,       r>=a+1>=2.                        (10)
```

The unchanged full X and U_r presentations give u>=r+2. The
unchanged H_c-exact kernel extension is

```text
0 -> H_c(R0)+H_c(Ytilde) -> H_c(C_A) -> H_c(U_r)^m -> 0,
pd H_c(Ytilde)<=1.                                     (11)
```

Its left term has projective dimension r. Since u>=r+2, the
standard two inequalities for (11) force t=u: first t<=u, and
then u<=max(t,r+1) forces t>=u.

For v=c, the left term of (6) has projective dimension r, by
(7) and (10), while its right term has projective dimension a-1.
Its middle term has projective dimension t=u, because N(c) is
retained. Exactness therefore gives

```text
u <= max(r,a-1)=r,
```

contradicting u>=r+2. Thus the actual negative-unit single-cyclic-c
adjunction has infinite global dimension.

This is not the old annihilator proof: the new maps genuinely see
the second layer. Their explicit comparison kernel (7)+(K) still
has too short a projective dimension to accommodate the required
first-source kernel. No cancellation or split R0 return is assumed.

## 5. Reusable three-generator comparison

The three ordinary generators f_0,c,d generate D. If one retains
all three corresponding cyclic sources N(f_0),N(c),N(d), their
sum Ntot gives an actual epimorphism

```text
C_A+Ntot^n -> C,
(a,(p_0,p_c,p_d;k_0,k_c,k_d))
   |-> (a+k_0+k_c+k_d, f_0p_0+cp_c+dp_d)
```

in each coordinate. It is full for the enlarged generator by the
same detection argument. Put L_D=ker[Q_A->D]=L_A+S2_z. Its kernel
is (L_D+K^3)^n, with action

```text
(p_0,p_c,p_d;k_0,k_c,k_d)theta
       =(0;theta(f_0p_0),theta(cp_c),theta(dp_d)).
```

The sum of the three K outputs is zero for an element of L_D.
Hence summation K^3->K is an actual B-linear retraction, and one
inflated K summand splits. On the remaining sum-zero K^2, use the
ordinary coordinates

```text
L_D=R0+X+J_(1-f)+S2_z,
kappa(r0,eta,j)=(r0,-f nu(r0)+j-h eta,eta).
```

The last two K actions are

```text
(-theta(f nu(r0)+h eta), theta(h eta)).
```

The R-linear shear (k_c,k_d)->(k_c+k_d,k_d) separates them.
Consequently the comparison kernel is the actual B-direct sum

```text
[K+J_(1-f)+S2_z+T_R+T_X]^n,
T_R=R0+K,      r0 theta=-theta(f nu(r0)),
T_X=X+K,       eta theta=theta(h eta).                   (12)
```

The active pieces have concrete source interpretations: after
changing the sign on its K coordinate, T_R is the kernel of
N(f_0)->S0; T_X is the kernel of N(d)->S2. These are B-exact
sequences only; no additional H-fullness assertion is made here.
The parent's separate arithmetic gives factor -1 for this three-source
adjunction, hence determinant m+2-d. It is positive at the earlier
choice m=d-1, but retuning to m=d-3=318348 gives determinant -1.
The triple is therefore a live construction. Formula (12) is its
completed comparison kernel; the projective dimensions of the two
active pieces and the global dimension of this retuned source remain
open. The single-c result in Sections 3-4 does not settle this larger
generator, because its comparison is no longer full on the added
f_0 and d sources.

## Provenance

Promoted by /root from the frozen constructing-agent return. Original SHA256: `f83ffcd38babc731bec35e5006e2e3119ba30184f4be2c79a441b5dfff010a23`. No independent mathematical audit was performed.
