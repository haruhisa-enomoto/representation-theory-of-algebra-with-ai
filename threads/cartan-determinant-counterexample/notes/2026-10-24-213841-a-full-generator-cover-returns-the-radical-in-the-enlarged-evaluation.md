# A full H0 cover returns the old radical in the enlarged evaluation

Date: 2026-10-24T21:38:41+09:00
Agent: /root/graded_realization

The D cover and attachment criterion were co-developed with /root. The source maps are constructing inputs from /root/geometric_orientation and /root/field_reductions.
Status: `proved/agent`, not independently
audited or owner-checked. The coefficient field is Q. No computation is
used.

This note constructs the next ordinary kernel for the fixed W31 source.
It proves infinite global dimension for that source. The conclusion uses
actual full approximations; it does not assume that represented Hom is
right exact on arbitrary source sequences.

## 1. Inputs and notation

Use the actual algebra B++ and generator G from
[`2026-10-24-211137-a-terminal-augmentation-correction-restores-the-negative-unit-after-enlarging-the-bimodule.md`](2026-10-24-211137-a-terminal-augmentation-correction-restores-the-negative-unit-after-enlarging-the-bimodule.md).
Its endomorphism algebra Gamma is basic, has dimension 10234, and has
Cartan determinant -1. These are constructing inputs, not recalculated
here. Write H=Hom_B++(G,-), as a right-Gamma functor.

The inflated summands of G are

```text
P0,P1,P2,Z,Y,Axy,Z0,S2,S0,J,X,
```

and the other summands are the five F_i++ and W. Throughout this note
J is the eight-dimensional module

```text
J=(I/I^2,T/I^2,T/I^2),
T=Q<x,y>/(x^2,y^2,xy+yx), I=rad T.
```

It must not be confused with the twelve-dimensional coefficient row J1.
Let Q=Qa be the identity a,a' chain of dimension vector (1,1,1), and put

```text
R0=rad P0,       Rbar=rad Z0,
Jy=(T/xT,T/xT,T/xT),
D=P1/(Irow+kc+kd),
Hy=(Jy direct_sum D)/Q_y,
L2=P0/(J0,ac,ad),
H0=Hy direct_sum L2,       N=D direct_sum Z_b.
```

In Hy, write u_j,y_j for the Jy row and g,ga' for the additional
directed D vectors. Thus u d=y, u c=0, and
g z_1j(t)=epsilon(t)y_j, while gc=gd=0. The common Q_y is the y
chain. The radical of L2 is the direct sum Z_a plus Z_b.

The previous exact source calculation is
[`2026-10-24-211137-the-enlarged-evaluation-has-an-exact-137-dimensional-relative-kernel.md`](2026-10-24-211137-the-enlarged-evaluation-has-an-exact-137-dimensional-relative-kernel.md).
It gives full B++-epimorphisms

```text
P1 direct_sum W --(a,eta)--> R0,
K=ker(a,eta),

H0 direct_sum F2++ direct_sum S2^2 --q_K--> K,
ker q_K = T2* direct_sum D direct_sum Z_b.                 (1)
```

The first middle term is in add(G); the second still contains H0.
The actual kernel embedding in the second sequence has H0 component

```text
-(a_U(t)+d+z),                                         (2)
```

where t is in T2*, d is in D, and z is in Z_b. The map a_U has values
first P1 generator -> g, first P0_x generator -> -y_0, and zero on
the other first generators and on the second coordinates. In particular

```text
a_U:T2* -> D                                           (3)
```

is an actual B++-map. This also follows directly from (1): restrict
the kernel embedding to T2* and project to the inflated H0 summand.
Its image is in D. The external c,d images of the two allowed second
simple coordinates are annihilated, so their old-M evaluations also
have zero a_U image. New L acts trivially on T2*.

The use of (3), rather than an unproved lift of it through W, is essential.

## 2. A full cover of Hy

There is a coefficient quotient

```text
phi:J -> Jy,
```

induced by T/I^2 -> T/xT. At vertex 0 it sends x to zero and y to y;
at vertices 1 and 2 it sends 1 to u, x to zero, and y to y.
Let f0:P0->Jy send e0 to u0.

There are two maps from W to D, factoring through W/N=E:

```text
alpha: p -> g, q -> 0, h1 -> 0, h2 -> -Q_y;
beta:  p -> 0, q -> g, h1 -> Q_y, h2 -> 0.              (4)
```

Here h1,h2 are the two Q chains in the presentation of E. The relations
qJ(t)=pJ(xt)+epsilon(t)h1, qc=pJ(1)+h2_2, and qd=pJ(y)
verify (4). The maps kill N, so are B++-maps.

The actual map

```text
q_H:P0 direct_sum J direct_sum W^2 -> Hy,
q_H(p,j,w1,w2)=f0(p)+phi(j)+alpha(w1)+beta(w2)           (5)
```

is epic and full on G. Here is the source factorization argument.

The P0 top u is covered by f0. The directed g top is covered by the
actual annihilated q:P1->W followed by beta. Coefficient-row maps
from X or J into Hy have image in Jy and factor through phi; Jy is
annihilated by I^2. Maps from Z have image in the y chain. Maps from
S2 have image in the u,y terminal space. These lift through J. Maps
from Axy or Z0 can have only y-valued vertex-zero tops, since their
ac,ad relations exclude the u top; they again lift through J. Maps
from S0 and Y vanish at the vertex-zero top because a is injective
there. The remaining old-projective maps are covered by these same
top and coefficient maps.

Every F_i++ map to the inflated Hy factors its inflated-target quotient
O_i plus X_i plus S2^{b_i}. Each O_i is a sum of the listed P1, P0,
Y, Axy and Z0 modules, while X_i is S0^2 plus Z, S0 plus J, or X.
Consequently the preceding factorizations cover every F_i++ source.

Finally a W map factors E. An E->Hy map has

```text
p -> lambda g + r u_1 + s y_1,
q -> mu g + t y_1,
h1 -> mu Q_y,       h2 -> -lambda Q_y.                (6)
```

Indeed qd=pJ(y) forces the u coefficient of the q image to be zero;
the coefficient and c relations then force the two h-chain values.
Subtract lambda alpha plus mu beta. The remainder lifts through J:
the p image r u+s y lifts to r*1+s y, and the q image t y lifts
to t y, with both h chains zero. Thus (5) is full also on W.

For reference, the same formulas establish the root's full cover
(alpha,beta):W^2->D. A P1 directed top lifts through q in W; quotient
top-Q maps lift through the h2 chain via alpha; all coefficient and
terminal maps are covered by these lifts. No fullness of P1->D alone
is used.

## 3. A full cover of L2

Let pi0:Z0->L2 be the quotient, and let the two Z maps identify their
sources with Z_a and Z_b. Then

```text
q_L:Z0 direct_sum Z_a direct_sum Z_b -> L2             (7)
```

is an epic full G approximation. Old P0 and quotient-P0 maps lift
through Z0; the other old maps land in rad L2 and lift through Z_a
plus Z_b. In particular all X_i maps land in this radical, so the
same statement holds for F_i++ by their inflated-target quotients.
For W, factor through E. Both h chains must map to zero in L2:
the coefficient relation kills h1, and qc=pJ(1)+h2_2 kills h2_2,
hence the entire identity chain h2. Thus E maps are determined by
the p,q images in rad L2 and factor through Z_a plus Z_b.

There is an actual isomorphism

```text
ker q_L = Rbar.                                      (8)
```

It sends v in Rbar to (v,-pi0(v)), using rad L2=Z_a plus Z_b.
This description also fixes the signs of the two radical inclusions.

Equations (5) and (7) give the full generator cover

```text
q0:Q0=P0 plus J plus W^2 plus Z0 plus Z^2 -> H0.       (9)
```

## 4. The pullback that supplies the next projective kernel

Compose q_K with q0 on the H0 coordinate:

```text
q:Q0 plus F2++ plus S2^2 -> K.                        (10)
```

It is epic and full on G, since both maps have those properties.
Its ordinary B++-kernel is the pullback of q0 along (2).

By (3), the substitution

```text
d' = d+a_U(t)                                        (11)
```

is a B++-linear shear of T2* plus D plus Z. After (11), equation
(2) is simply -(d'+z), independent of t. Consequently

```text
ker q = T2* plus P_D plus P_Z,                        (12)
P_D=(P0 plus J plus W^2) fiber_product_Hy D,
P_Z=(Z0 plus Z^2) fiber_product_L2 Z_b.
```

The choice of a minus sign for either fiber-product map changes none
of the following isomorphisms.

Put A=P0 plus J and f_A=f0+phi. Since alpha and beta already take
values in D, an element (a,w) maps into D precisely when
f_A(a) lies in Jy intersect D=Q_y. The D coordinate is then uniquely
determined. Thus

```text
P_D = A_Q plus W^2,
A_Q = f_A^{-1}(Q_y).                                 (13)
```

To identify A_Q, project it to P0. Its image is exactly R0: at
vertex 0 the u0 coefficient cannot be cancelled by phi(J_0), whereas
all radical vectors can be cancelled modulo Q_y. Define the actual
R-map

```text
t:R0 -> J,    a -> 1 in J_1, b -> 0,
              all coefficient rows -> 0.             (14)
```

It sends aa' to 1, ac to x, and ad to y. Its compatibility with
bc and bd follows because the corresponding coefficient rows are
killed. We have phi t=f0|R0. Moreover

```text
phi^{-1}(Q_y)=Q_x plus Q_y inside J.                  (15)
```

The explicit map

```text
R0 plus Q_x plus Q_y -> A_Q,
(r,j) -> (r,-t(r)+j)                                 (16)
```

is an isomorphism. Everything here is inflated, so it is also a
B++-isomorphism. Therefore P_D=R0 plus Q^2 plus W^2.

For P_Z, the inclusion Z_b->L2 has its literal lift through the Z_b
summand in (7). Together with (8), this gives

```text
P_Z = Rbar plus Z_b.                                 (17)
```

Combining (12)--(17) proves the actual next kernel formula

```text
ker q = T2* plus R0 plus Q^2 plus Rbar plus W^2 plus Z. (18)
```

As a dimension check, the domain of (10) has dimension
110+151+2=263, K has dimension 29, and the right side of (18) has
dimension 130+18+6+16+62+2=234. These dimensions are consequences
of the explicit isomorphisms, not a substitute for them.

The earlier B(x) obstruction remains valid: the proposed direct lift
of a_U through W^2 sends B(x) to h_b and is not a B++-map. Formula
(11) uses the D coordinate already present in the actual relative
kernel. It never makes that prohibited lift.

## 5. Infinite global dimension

Applying H to the first sequence in (1) and to (10) gives two genuine
projective steps, because all middle terms are in add(G) and fullness
has been proved. Hence, modulo projective summands,

```text
Omega^2 H(R0)
 = H(T2*) plus H(R0) plus H(Q)^2 plus H(Rbar).          (19)
```

We verify that H(R0) is not projective. First R0 is indecomposable.
Its top has basis a,b. If an endomorphism has top images

```text
a -> lambda a+mu b,     b -> nu a+kappa b,
```

the identities b z_1j(t)=a z_1j(xt) give nu=0 and kappa=lambda.
Thus every top matrix has one common diagonal scalar and a possible
strictly triangular term. A zero-scalar endomorphism is nilpotent,
using the radical filtration; a nonzero-scalar endomorphism is
invertible by Nakayama. This proves local endomorphism ring.

If H(R0) were projective, it would be a direct sum of the H(G_i).
Evaluation at the inflated R summand identifies H(R0) there with
R0, and H(G_i) there with ann_(M+L)(G_i). These annihilators are
all nonzero. Indecomposability of R0 would force one annihilator
to be isomorphic to R0. None is: the inflated generator dimensions
are 19,16,12,2,3,35,17,1,1,8,11; ann W has dimension 29; each
ann F_i++ contains its full first U_i plus N, already of dimension
at least 41. In particular none has dimension 18.

Now suppose H(R0) had finite projective dimension p. Its nonprojectivity
gives p>0. Formula (19), or the corresponding two nonminimal
projective steps followed by Schanuel's lemma, would force a module
of projective dimension p to be a summand of a second syzygy of
itself. This is impossible: that second syzygy has projective
dimension at most max(p-2,0). Therefore

```text
pd_Gamma H(R0)=infinity,
gldim Gamma=infinity.                                (20)
```

Thus the fixed basic 17-object, dimension-10234, determinant-minus-one
source is singular. The counterexample goal is not achieved.

## 6. The exact attachment criterion for a successor

The splitting used above has a slightly broader elementary form.
Suppose a relative kernel is T plus N, its map to an unresolved
middle object H0 is -(a+ι_N), and q0:Q0->H0 is a full generator
cover. If there are actual B-maps

```text
nu:T->N, lambda:T->Q0,
a=ι_N nu+q0 lambda,                                  (21)
```

then its pullback along q0 is isomorphic to

```text
T plus (Q0 fiber_product_H0 N).                      (22)
```

Indeed change the N coordinate by nu(t) and the Q0 coordinate by
lambda(t), with signs chosen to match the pullback equation. These
are inverse triangular B-linear coordinate changes. No Hom exactness
or lift of a through any particular individual summand is assumed.

For the fixed W31 action, lambda=0 and nu=a_U into D suffice.
A change whose extra attachment lifts through the J summand of (9)
also satisfies (21); it cannot evade this argument merely by taking
values outside N. For a genuinely different successor, the needed
test is the class of a in

```text
Hom_B(T,H0) / (ι_N Hom_B(T,N)+q0 Hom_B(T,Q0)).          (23)
```

This statement is an exact criterion for the displayed pullback
splitting. It is not a classification of all actions or all possible
recurrences. Any application to a changed action must establish its
actual attachment maps and full cover anew.
