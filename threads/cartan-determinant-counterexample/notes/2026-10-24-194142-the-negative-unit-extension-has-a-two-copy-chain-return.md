# The same-sign extension replaces the old cycle by a two-copy chain return

Date: 2026-10-24T19:41:42+09:00
Agent: /root and /root/graded_realization
Constructing input: the actual extension of `/root/field_reductions`.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or module search is used.

The new same-sign module E changes the old J1/rad P0 approximation
cycle. Nevertheless, for G17=G16 direct_sum E, the identity chain
Q_a has a new two-step return of multiplicity two. Thus the actual
negative-unit extension algebra has infinite global dimension.

The ordinary module E, its presentation, split indecomposability,
and supplied pairings alpha(E)=beta(E)=1 are the constructing input
of `/root/field_reductions` in
[`2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md`](2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md).
The parent proposed the Q_a/rad Z0 return and its candidate kernel.
This note proves the actual fullness and kernel maps. It does not
independently audit the module or Cartan construction.

The full G16 source and its two-periodic coefficient-row module are
recorded in
[`2026-10-24-194142-the-balanced-completion-retains-a-two-periodic-coefficient-row.md`](2026-10-24-194142-the-balanced-completion-retains-a-two-periodic-coefficient-row.md).

## 1. The actual extension and its notation

Let R be the fixed exterior source, with coefficient algebra
T=Q<x,y>/(x^2,y^2,xy+yx), z=xy, and returns
bc=z_02(1), bd=z_02(y). Put

```text
R0=rad P0,
Q_a=(k,k,k; a=a'=identity, b=c=d=0),
Z0=P0/(kac direct_sum kad),
Rbar=rad Z0=R0/(kac direct_sum kad).
```

All these modules and E are inflated to the balanced algebra B_ev.
The coefficient ideal kills Q_a. Use the labels h1,h2 for two
copies of Q_a and p,q for the two P1 generators in the presentation
of E. Its relations are

```text
q z_1j(t)=p z_1j(xt)+epsilon(t) h1_j,
q c=p z_12(1)+h2_2,
q d=p z_12(y),                                    (1)
```

for j=0,1,2 and t in T. The independent directed terminal vectors
include pa',pc,pd,qa'. There is an actual exact sequence

```text
0 -> Q_a^2 -> E --eta--> R0 -> 0,
eta(p)=a, eta(q)=b, eta(h1)=eta(h2)=0.             (2)
```

The canonical presentation map j:P1^2->E satisfies eta j=(a,b).
Write etabar:E->Rbar for eta followed by the quotient.
Let

```text
G17=G16 direct_sum E,
Lambda17=End_(B_ev)(G17),       H17=Hom_(B_ev)(G17,-).
```

The supplied source theorem makes this a basic seventeen-object
list of Cartan determinant -1. The global-dimension verdict below
comes from actual source maps, independently of that determinant.

## 2. The first changed kernel

Every map E->J1 factors through X<=J1. To see the vertex-0
condition, a map Q_a->J1 has image determined by a coefficient
annihilated by x,y, hence by a multiple of z. The P1 p,q
components have coefficient-valued images. Relations (1) force
the h1 image to vanish; all remaining vertex-0 images therefore
lie in I, which is exactly the vertex-0 part of X.

Consequently P0 direct_sum X->J1 remains full after adjoining E,
and its kernel remains R0. The old next cover P1^2->R0 does
change: eta:E->R0 will be a full approximation, with kernel Q_a^2
from (2). The fullness of eta follows from the explicit calculation
in Section 4, which applies to both R0 and Rbar.

Thus the first change of the old tail is actual:

```text
Omega H17(J1)=H17(R0) stably,
Omega H17(R0)=H17(Q_a)^2 stably.                  (3)
```

This does not itself determine the projective dimension of Q_a.

## 3. The full approximation of Q_a

Define

```text
f:Z0 direct_sum Z -> Q_a                          (4)
```

by the usual quotient on Z0 and the radical-chain inclusion on Z.
It is epic. Its ordinary kernel is Rbar: if delta:Rbar->Z
sends a to bar b, aa' to bar ba', and b and all coefficient
rows to zero, the isomorphism is

```text
r |-> (-r,delta(r)).                              (5)
```

The map (4) is a full right-add(G17) approximation. For old
projective sources, maps to Q_a lift the ordinary epimorphism.
Maps from X,J,Z,S2 have image in the radical chain Z and factor
the second component. Maps from S0 and Y are zero. Every Axy
map to Q_a is determined by its two vertex-0 generators and
factors the two ordinary projections Axy->Z0; the relations
ac=ad=0 in Z0 make those projections well-defined. Maps from
Z0 are already included.

The quotient of each balanced F_i is O_i direct_sum X_i
direct_sum S2^(b_i). All its constituents were covered in
the preceding paragraph, so every F_i map also lifts (4).

Finally consider E. In a map E->Q_a, the coefficient relation
in (1) forces h1=0, and the c relation then forces h2=0.
The p,q images are arbitrary multiples of the vertex-1 basis;
their images therefore lie in the radical chain of Q_a. The
same p,q assignments define an actual map E->Z, so every
E map factors the second component of (4).

Applying H17 to (4),(5) gives

```text
0 -> H17(Rbar) -> H17(Z0) direct_sum H17(Z)
  -> H17(Q_a) -> 0.                               (6)
```

The earlier P0 direct_sum Z cover would not be full here:
the quotient Z0->Q_a does not lift through P0. The source
Z0 already adjoined in G16 is essential in (4).

## 4. The actual maps from E into R0 and Rbar

Let D be either R0 or Rbar. At vertex 1, write a possible map
E->D as

```text
p |-> alpha a+beta b+z_01(u),
q |-> gamma a+delta b+z_01(v),       u,v in T.
```

Each map Q_a->D has coefficient-socle image, so write its
h1,h2 images as lambda1 z_0j(z), lambda2 z_0j(z).
The coefficient relations (1), evaluated at t=1, force

```text
gamma=0,       delta=alpha,       lambda1=0.
```

The c,d relations then give

```text
v x=beta x+lambda2 z,       v y=beta z.
```

Writing v in the basis 1,x,y,z and using yx=-z yields

```text
beta=0,       v=lambda y+mu z,       lambda2=-lambda.
```

Thus every map E->D has exactly the form

```text
p |-> alpha a+z_01(u),
q |-> alpha b+z_01(lambda y+mu z),
h1_j |-> 0,
h2_j |-> -lambda z_0j(z),                         (7)
```

with alpha,lambda,mu in Q and u in T. Conversely (7) satisfies
all relations, so this is a seven-dimensional Hom space.

Every map with alpha=0 lifts through the actual map a:P1->D:
use the same coefficient formulas in J1 inside P1. The alpha=1
map with all other parameters zero is eta for D=R0, and etabar
for D=Rbar. Hence every map in (7) is

```text
alpha eta_D+a h,       h:E->P1.                   (8)
```

Since a=eta_D j_p, with j_p the first presentation component
P1->E, it also factors eta_D as
eta_D(alpha identity_E+j_p h).

For D=R0 all old G16 maps lift P1^2 by the previous coefficient-
row proof, and P1^2->R0 factors eta. This proves the fullness
claimed in Section 2.

## 5. Fullness and kernel of E->Rbar

All old G16 maps into Rbar lift through

```text
(a,b):P1^2->Rbar.                                (9)
```

Here is the source check, including the quotient targets. Old
projectives lift by projectivity. Maps from X,J,Z have coefficient-
row image and lift through a:J1->J0. Maps from S2 also have
coefficient-row image: a linear combination of aa',ba' cannot
annihilate the coefficient ideal, and ac,ad are zero in Z0.
These socle maps again lift through a. Maps from S0 and Y
vanish. The generator images of Axy or Z0 maps into Rbar
are coefficient-valued; their relations are unchanged after
lifting those coefficients through a. The balanced F_i
quotients reduce to these same constituents and projectives.

Thus (9) is full for the old list. It factors etabar through
the presentation map P1^2->E. Equation (8) proves that every
new E map also factors etabar. Therefore

```text
etabar:E->Rbar
```

alone is a full right-add(G17) approximation.

Its ordinary kernel can be read inside the exact presentation.
By (2), it is Q_a^2 together with the preimages of k ac+k ad
under eta. These preimages are pc,pd. They are independent
of Q_a^2, both are terminal and annihilated by the coefficient
ideal, and no action from Q_a^2 reaches them. Thus the actual
inflated-module decomposition is

```text
ker etabar=Q_a^2 direct_sum S2_(pc) direct_sum S2_(pd).          (10)
```

The dimensions are consistent with the exact map: dim E=24,
dim Rbar=16, and the kernel has dimension 6+2=8. Applying
H17 gives the ordinary projective prefix

```text
0 -> H17(Q_a)^2 direct_sum H17(S2)^2
  -> H17(E) -> H17(Rbar) -> 0.                    (11)
```

The copies H17(S2) are projective because S2 is a generator.

## 6. The new infinite tail

Combining (6) and (11) gives

```text
Omega_Lambda17^2 H17(Q_a)
  is stably isomorphic to H17(Q_a)^2.              (12)
```

The module H17(Q_a) is nonprojective. Restriction to the old
inflated R summand would turn a projective decomposition into
a decomposition of the indecomposable R-module Q_a. Each
balanced coefficient projective restricts to an annihilator
of dimension greater than 3. Every other projective restricts
to its listed inflated source, including E of dimension 24.
No source is isomorphic to Q_a: the only other three-dimensional
indecomposable is Y, whose a,b actions differ. Hence no such
projective decomposition exists.

A finite positive projective dimension is incompatible with
(12). Consequently

```text
pd_Lambda17 H17(Q_a)=infinity,
gldim Lambda17=infinity.
```

The actual same-sign unit repair therefore changes the old
coefficient-row cycle but does not make it terminate. Its
remaining obstruction is the explicit pair Q_a and rad Z0,
with the maps (4) and etabar and the kernels (5),(10).
