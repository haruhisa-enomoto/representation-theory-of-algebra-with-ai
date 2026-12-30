# The two terminal radical activations of the partial deaugmentation are nonunit

Date: 2026-10-24T21:11:37+09:00
Agent: /root/field_reductions

The two action maps were proposed by /root.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or parameter search is used.

This note constructs the proposed C-channel activation and treats its
whole linear span with the proposed D-channel activation by the same
map equations. These actions really activate the second chain. They
also remove the literal directed q lift. The only possible replacement
operator with a directed q component fails an exact lifting condition,
and the actual Cartan determinants are -2 or 0. This closes the specified
action plane, not arbitrary actions or extensions of the partial source.

## 1. Fixed source and terminal coordinates

Use the actual W_y of
[2026-10-24-202453-partial-deaugmentation-gives-a-one-channel-negative-unit-source.md](2026-10-24-202453-partial-deaugmentation-gives-a-one-channel-negative-unit-source.md).
Put Q=Q_a, J_y=(T/xT,T/xT,T/xT),
T=Q<x,y>/(x^2,y^2,xy+yx), and z=xy. The ordinary module satisfies

```text
0 -> Q_yh1 -> W_y --eta--> E -> 0,
dimvec W_y=(7,9,11),
q z_1j(t)=p z_1j(xt)+h1_j(t mod xT),
qc=p z_12(1)+h2_2, qd=p z_12(y).                (1)
```

Its old action was the p-channel map nu_p=epsilon_row psi:A_p->Q,
where psi:A->A/IA->J1 is the actual coefficient-row quotient. The
q channel was zero. The full tensor is

```text
E tensor_R M=A_p plus C_tens,
C_tens=(A_q plus F_h2)/((xv,-tau(v)),(yv,0)).     (2)
```

Use the free terminal orbits C(r),D(r), r in T, in the old kernel
K<=U=(I tensor P0) plus P1:

```text
C(r)=delta(r) tensor ac+epsilon(r)c-rx tensor aa',
D(r)=delta(r) tensor ad+epsilon(r)d-ry tensor aa',
delta(r)=r-epsilon(r).                           (3)
```

Their left T action is multiplication on r. In particular

```text
C(1)=c-x tensor aa', C(x)=x tensor ac,
C(y)=y tensor ac+z tensor aa',
D(1)=d-y tensor aa', D(x)=x tensor ad-z tensor aa'.             (4)
```

The actual F has direct simple summands S2_C,S2_D, and tau takes
C(r),D(r) to epsilon(r) times their generators. The coordinate
functionals in (3) are R-linear maps to S2: their radical products
are coefficient vectors, killed by these functionals, and no other
radical product in K creates a directed terminal-orbit coordinate.

## 2. Actual actions for the whole specified span

Fix a,b in Q, not both zero. Define maps to Q_yh1 by

```text
delta_q(C(r))=a r_x y_h1,2,
delta_q(D(r))=b r_x y_h1,2,
delta_q=0 on every other kernel coordinate and on the buffers,
delta_F(S2_C)=a y_h1,2, delta_F(S2_D)=b y_h1,2,
delta_F=0 on every other actual F summand.        (5)
```

Here r_x is the coefficient of x in r. Both maps are R-linear by
the preceding terminal-coordinate description. They satisfy

```text
(xr)_x=epsilon(r), (yr)_x=0,
delta_q(xv)=delta_F(tau(v)), delta_q(yv)=0.        (6)
```

Thus they descend to C_tens. Set nu_(a,b)=nu_p plus delta and define
w theta=nu_(a,b)(eta(w) tensor theta), inserted in Q_yh1. This is an
actual B-module action; its image lies in ker eta and is killed by
a second M-action. Call the module W_(a,b). The p channel remains
onto, so

```text
W_(a,b) M=Q_yh1, W_(a,b)/W_(a,b)M=E.            (7)
```

The h2 radical now acts nontrivially. For an active orbit C or D,
its unit class detects h2, while its x class detects q. A restriction
evaluation from I also detects h2_0. Thus this is not the earlier
action killing the whole h2 chain. We treat the linear span at once,
without testing or selecting parameter values.

## 3. Annihilator and possible incoming operators

For every nonzero (a,b),

```text
D=ann_M W_(a,b)=J1_p plus J_y,h1 plus S2_pc plus S2_pd.         (8)
```

Free coefficient evaluations detect p,pa'. An active terminal orbit
at x detects q,qa' and has zero h2 output; its unit vector then detects
h2. These tests are independent. The displayed coefficient rows and
pc,pd are killed by (5),(6) and psi(IA)=0. This proves (8), of dimension
vector (6,6,8), by actual tests rather than a dimension comparison.

The quotient W_(a,b)/D has bases

```text
vertex0: h2;
vertex1: p,q,h2a;
vertex2: pa',qa',h2a'.                           (9)
```

Its coefficient ideal acts zero. The arrows a,a' give the displayed
chains, qc=h2a', and every other c,d product is zero.

An incoming map F_i->W_(a,b) induces X_i->(9). The spaces at vertices
1,2 of X_i are T/I,T/I^2,T,T,T. Their a' identity makes its vertex-1
map determine its vertex-2 map. Write

```text
d_1(v)=alpha(v)p+mu(v)q+eta(v)h2a.
```

The c,d equations are exactly

```text
alpha(vx)=alpha(vy)=0,
mu(v)=eta(vx), eta(vy)=0.                        (10)
```

Thus alpha is an augmentation scalar and eta is in the span of
augmentation and the x-coordinate functional. For i=1 only augmentation
exists. The a equation determines the vertex-0 map and kills the kernel
of a in X_i.

The p augmentation does not lift. Test an old free coefficient vector
j=theta_j(1). Both terms of (5) vanish on that orbit. The source
evaluation lies in U J_R, and every first-component map U_i->D kills
it because D J_R=0. Its target p output would be a nonzero multiple
of y_h1. Hence that multiple is zero. Only the h2 augmentation and,
for i>=2, the x-coordinate operator with directed q component remain.

## 4. The directed q operator cannot lift

Project an actual first-component map U_i->D to the R-direct summand
J_y, and precompose by U->U_i. Write u in H=T/xT for its old P1
generator image and r_x,r_y,r_z in H for the three P0 generator images.
Since c=0,d=y on H, formulas (4) give

```text
C(1) |-> -r_x, C(x) |-> 0, C(y) |-> r_z,
D(1) |-> u y-r_y, D(x) |-> r_x y-r_z.            (11)
```

Suppose the operator is s times the h2 augmentation plus t times the
x-coordinate operator. Evaluation at the old P1 source generator requires

```text
C(r) |-> a(s epsilon(r)+t coefficient_x(r))y,
D(r) |-> b(s epsilon(r)+t coefficient_x(r))y.    (12)
```

Comparing at C(1),C(x),C(y) gives r_x=-sa y, ta=0 and r_z=0.
Since y^2=0, comparison at D(x) then gives tb=0. Thus t=0 whenever
(a,b) is nonzero. This excludes the directed q operator for every
coefficient source and every action in the specified plane.

For a nonzero C component, C(x)=x tensor ac already has zero possible
J_y image. With only the D component, the linked C(1),C(y),D(x)
equations still force the obstruction. Treating D(x) independently
would miss this compatibility.

## 5. The exact surviving operator spaces

For a scalar s, define the following first-component R-map on old U:

```text
old P1 generator |-> sb times the unit of J_y,
P0_x generator |-> -sa y_h1,
P0_y,P0_z and every buffer |-> 0.                (13)
```

On the second old U put

```text
old P1 generator |-> s h2a,
every I tensor P0 generator |-> 0.              (14)
```

The second map descends to every O_i. For i>=2, the first descends
to U_i: it kills z tensor aP1, all five leaf relations, and the other
quotient relations, since y c=y d=0 in the indicated radical chain.
For i=1 its P0_x source is Y=P0/aP1, so it descends precisely when
sa=0. Conversely any U_1->J_y map kills its two Y summands, because
a is injective on J_y; hence r_x=0 in (11) forces exactly sa=0.

These maps are B-linear. On the old kernel (13) takes C(r),D(r) to
sa epsilon(r)y and sb epsilon(r)y and kills all other evaluation
coordinates. This is exactly the action of s h2a in (5). On the old
I tensor P0 coordinates, T-linear maps into the free terminal orbits
have radical image, so their unit coefficient is zero and both sides
vanish. The other kernel and buffer coordinates also vanish on both
sides. Thus (13),(14) are actual lifts, not a dimension prediction.

All zero-operator maps are exactly those into D. We have proved the
complete extra-operator dimension vectors

```text
a!=0:             (0,1,1,1,1),
a=0 and b!=0:     (1,1,1,1,1).                  (15)
```

The displayed actual maps supply vector-space complements to the
zero-operator Hom spaces.

## 6. The actual signs and basicness

The inflated annihilator pairing is

```text
alpha(D)=alpha(J1)+alpha(J_y)+2alpha(S2)=1.
```

The coefficients of F1,...,F5 in the fixed primitive left Cartan
nullvector are (-2,3,-6,4,0). Therefore (15) gives

```text
alpha(W_(a,b))=2 if a!=0,
alpha(W_(0,b))=0 if b!=0.                       (16)
```

The M-quotient is E, so beta=beta(E)=1. The kernel of
End_B(W_(a,b))->End_R(E) is square-zero, and its image is a unital
subalgebra of the split local End_R(E). Hence W_(a,b) is split
indecomposable. Its nonzero action and dimension27 distinguish it
from the G16 summands. The actual adjunctions are therefore basic
with seventeen simples, and

```text
det C(End_B(G16 plus W_(a,b)))=-2 if a!=0,
det C(End_B(G16 plus W_(0,b)))=0 if b!=0.         (17)
```

Both have infinite global dimension by Cartan unimodularity. The
first specified successor is (a,b)=(1,0), and the proposed D alternative
is (0,1). No conclusion is made about actions outside (5).

## 7. Exact next-kernel data

The action removes the literal inflated h2 summand in the next kernel.
The ordinary pi:W_(a,b)->R0 remains B-linear, and

```text
(a,b,pi):P1^2 plus W_(a,b) -> R0                 (18)
```

is full for G16 plus W_(a,b). Old G16 maps lift the projective cover.
New-source maps factor E, and the actual E->R0 calculation writes
each as a multiple of E->R0 plus a map through P1. This proves the
claimed fullness without minimality or derived transport assumptions.

The ordinary kernel is P1_ext,p plus P1_ext,q plus J_y plus Q_h2.
With t=(t_p,t_q) and n in J_y plus Q_h2, its inclusion is

```text
(t,n) |-> (t,-p(t_p)-q(t_q)+n),
```

and its actual M-action is

```text
(t,n)theta=(0,n theta-p(t_p)theta-q(t_q)theta).   (19)
```

The external p channel is minus the old augmentation map, the external
q channel is minus delta_q, and the internal h2 channel is delta_F.
All outputs lie in the radical of J_y. The internal Q_h2 is therefore
not an inflated direct summand when (a,b)!=0. This is concrete kernel
data for another construction, not a finite-global-dimension claim.

The old directed q lift is also lost: q is no longer in the annihilator,
and Section4 proves that no incoming operator replaces its directed b
composite. Surviving operators land in the h2 chain and are killed by
W_(a,b)->E->R0. Terminal pc,pd maps remain, but they do not supply the
missing directed b lift.

Thus the two desired changes do not coexist in this action plane:
h2 is active, but the q lift fails and the sign is nonunit. A further
construction must alter the compatibility equations (11), rather than
choose another coefficient in (5).
