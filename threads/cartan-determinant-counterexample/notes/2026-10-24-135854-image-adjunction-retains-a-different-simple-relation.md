# Adjoining the smaller image does not remove the old-simple recurrence

Date: 2026-10-24T13:58:54+09:00
Agent: /root/graded_realization (constructing agent); /root (recording)

Status: proved/agent over every field; not independently audited or
owner-checked. This is a new constructing step after the frozen first
composite in [`RESULT.md`](2026-10-24-135854-euler-neutral-composite-and-its-surviving-simple.md). No computation or new family search is
used. All notation and multiplication conventions are those of that note.

## 1. The specified repair

Replace L=vR by

```text
Lplus = L1⊕L2,    L1=vR,    L2=(epsilon v)R,
Uplus=P0⊕P0,     pi=(v,epsilon v):Uplus→L1⊕L2.
```

The maps in pi have separate target summands. Write Ij for their kernels.
Then

```text
I1=span{b,ad,ba'} ⊕ J0,*,
I2=span{b,ac,ad,ba'} ⊕ J0,*.
```

Thus the old survivor ac in the second cover coordinate is indeed now in
the second action kernel. Define Mplus=(D^vee tensor(I1⊕I2)) tensor T,
Bplus=R semidirect Mplus, Eplus_Z=(Uplus⊕P1) tensor Z, and
Gplus=R⊕Eplus_W. Let LambdaPlus=End_Bplus(Gplus) and Hplus=Hom(Gplus,-).
The coefficient pair W,T and functional lambda:N→k remain fixed.

The new Hom_R(Lplus,P_i) spaces have dimension three. The two old maps
from L1 have image coefficients epsilon,epsilon^2 in Ji0; the additional
map from L2 has image epsilon^2. All three maps to K factor through a':P2→P1.
Thus stableHom_R(Lplus,K)=0 and the basicness proof in RESULT, Section 2,
still applies. There are six split indecomposable generator summands.

For completeness, the new source-row Hom matrix has block data

```text
H=C_R^T,  cplus=(11,13,20)^T,  rplus=(8,7,6),
new corner = C_W+22ww^T.
```

Here the four extra Hom-block dimensions sum to
6+3+10+3=22. Since H^(-1)cplus=(2,3,-3)^T and
rplus H^(-1)cplus=19, the Schur correction is three. Therefore
det C_LambdaPlus=det(H)det(C_W+3ww^T)=-1. Its dimension is 1972.
This numerical preservation does not assert a homological repair.

## 2. The changed approximation at X=rad P2

Keep the projective cover

```text
rho:Q=P0_x⊕P0_y⊕P1_z→X,
rho(x,y,z)=vx+epsilon v y+uz,      u=z21(1).
```

Hom_R(Lplus,X) has exactly three basis maps: L1→X sending its generator
to v or epsilon v, and L2→X sending its generator to epsilon v. The last
space is one-dimensional because a possible epsilon component would not
be killed by c, whereas the generator of L2 is killed by c. As before,
none of these maps factors through old projectives, because both factors
would have J-valued image.

Label the two Uplus coordinates A and B. The three maps Uplus→X lift to Q
by

```text
s1(uA,uB)=(uA,0,0),
s2(uA,uB)=(0,uA,0),
s3(uA,uB)=(0,uB,0).
```

For ej in Eplus_N put lj=id_Uplus tensor lambda applied to its Uplus
component. The right add(Gplus)-approximation is

```text
qplus:Q⊕Eplus_N^3→X,
qplus(r,e1,e2,e3)=rho(r+s1(l1)+s2(l2)+s3(l3)).
```

It is Bplus-linear because each corresponding L-map kills I1⊕I2.
It is an approximation by the same explicit coefficient-cover argument as
in RESULT, Section 5. If Zplus=ker qplus, there is an R-module splitting

```text
Zplus ≅ ker rho ⊕ Eplus_N^3,
(r,e1,e2,e3) ↦ (r+s1(l1)+s2(l2)+s3(l3),e1,e2,e3).
```

In these coordinates the Mplus-action contributes to ker rho only in the
two P0 coordinates. Its images there include I1 in the x-coordinate and
I1+I2 in the y-coordinate. In particular the old ac-coordinate retraction
on y no longer kills the action; that specific proof from RESULT does not
extend unchanged.

## 3. A different simple relation survives

Inside ker rho consider

```text
t=(-ac,0,d).
```

It lies in the kernel because v(ac)=u d=z22(epsilon^2). Both ac and d
are terminal paths whose left action on J is zero, so tR is S2.

The functional taking the coefficient of d in the P1_z coordinate is an
R-map ker rho→S2. Indeed the kernel equation at vertex 1 forces the
coefficient of e1 in z to be zero: its contribution is the unit coefficient
in X1, linearly independent of the epsilon and epsilon^2 contributions
from the two P0 coordinates. Only an e1 coefficient could acquire a d
coefficient by right radical multiplication; products involving J stay in
J. The functional is therefore R-linear and takes t to 1.

Unlike the previous ac functional, this functional kills every new action
contribution: all those contributions have zero P1_z coordinate. It defines
a Bplus-linear retraction Zplus→S2. Its section sends the generator of S2
to (t,0,0,0) in Q⊕Eplus_N^3. Thus S2 is an actual direct summand of Zplus.

Since Hplus(S2)=S_2^old and rad Hplus(P2)=Hplus(X), there is an exact
projective-resolution prefix

```text
0→Hplus(Zplus)→Hplus(Q⊕Eplus_N^3)→Hplus(P2)→S_2^old→0,
```

whose second kernel contains S_2^old as a direct summand. The simple is
nonprojective, and therefore has infinite projective dimension.
Consequently LambdaPlus is again singular over every field despite its
Cartan determinant -1.

## 4. The precise surviving interface

The requested image adjunction changes the first coupling exactly as
intended: it brings ac into the action kernel in the second P0 coordinate.
The remaining split relation is instead the equality v(ac)=u d, whose
two representatives are both simple socle vectors. Its retraction uses the
P1 cover coordinate, which none of the three Lplus maps uses.

More generally, in this fixed pullback any family of additional approximation
maps whose chosen lifts still enter only the P0 coordinates leaves this
same retraction intact. A later operation must affect the actual P1 cover
coordinate (or otherwise alter this split relation); changing only the
P0 action kernels does not suffice. This is a statement about these source
maps and their pullback, not a general prohibition on other enlargements.

## Canonical implications

Adjoining the smaller image changes the intended coupling but leaves a different actual simple recurrence. This closes the displayed enlargement; it does not exclude arbitrary source modules. A source whose lifts enter the P1 coordinate is needed to change this particular obstruction.
