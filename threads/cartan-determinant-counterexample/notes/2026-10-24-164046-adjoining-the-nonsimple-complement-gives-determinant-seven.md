# Adjoining the untouched complement has determinant seven

Date: 2026-10-24T16:40:46+09:00
Agent: /root/geometric_orientation
Status: proved/agent, every field, not independently audited or
owner-checked. No computation or adjunction scan is used.

/root selected the actual complement Yc after the new recurrence,
and supplied the proposed incoming column and the old-target row
counts. This note constructs the ordinary quotient-target Hom maps,
basicness, and exact principal Schur calculation. The source cover
and its lifting property are the constructing input of
/root/graded_realization in 2026-10-24-160758-the-retained-nonsimple-complements-force-a-four-step-recurrence.md. The
previous recurrence is not independently audited here.

The specified adjunction is basic with sixteen simples and dimension
15216, but its Cartan determinant is +7. Thus it fails the necessary
unimodularity condition for finite global dimension.

## 1. The actual induced presentation

All modules are right modules. Let Lambda be the original ten-object
algebra, H_old=Hom_B(Gplus,-), and Pi_i=H_old(P_i). Put

~~~
Yc=a'P_2+uP_0⊂rad_R P_1,       u=z_10(1),
W=H_old(Yc).
~~~

This Yc differs from Y=P_0/aP_1 and from Z=rad Y. The actual
cover supplied by 2026-10-24-160758-the-retained-nonsimple-complements-force-a-four-step-recurrence.md is

~~~
0→H_old(rad_R P_0)→Pi_2⊕Pi_0→W→0,
~~~

with cover (a',u). Composing its kernel inclusion with the actual
old-source cover (a,b):Pi_1^2→H_old(rad_R P_0) gives the
Lambda-projective presentation

~~~
Pi_1^2 --d→ Pi_2⊕Pi_0→W→0,
d columns = (-z_21(1),a), (0,b).                  (1)
~~~

For clarity, applying H_old to (a,b) is surjective: old projective
sources lift by projectivity; the X_l parts of maps E_l→rad P_0
land in coefficient rows and lift through the injective arrow a;
their P_1 parts lift through the two arrow columns; and the
coefficient-row maps from Z also lift through a. Thus (1) is an
actual Lambda-projective presentation.

Let f be the sum of the three old projective idempotents. The
corner f Lambda f is R with the specified right-module convention.
For every Lambda-module V, (1) identifies Hom_Lambda(W,V) with
the pairs

~~~
v∈(Vf)e_2,       w∈(Vf)e_0,
v z_21(1)=w a,       w b=0.                       (2)
~~~

This is precisely the actual R-module presentation of Yc. Hence
there is a natural isomorphism

~~~
Hom_Lambda(W,V)=Hom_R(Yc,Vf).                     (3)
~~~

Equation (3) is proved from (1); it is not an assumed preservation
of Hom by taking annihilators or quotients. Equivalently, W is
the module induced from this presentation over the old corner.
Restriction (-)f is exact, which makes the ordinary quotient
targets below legitimate inputs to (2).

## 2. Old and retained E targets

The pair description (2) gives

~~~
dim Hom_R(Yc,P_0)=7,
dim Hom_R(Yc,P_1)=6,
dim Hom_R(Yc,P_2)=3.                              (4)
~~~

For P_0, v can be any of its seven vertex-2 vectors. The equation
in (2) uniquely determines w in J_00; its constant and epsilon
coefficients are determined by the aa' and ba' coefficients of v.
The condition w b=0 then holds. For P_1, the six choices of v
again determine w, through the a' coefficient of v. For P_2 the
identity coefficient of v must vanish: v z_21(1) would otherwise
have a nonzero constant coefficient, while w a lies in epsilon R.
Then w=0, and v is an arbitrary vector of J_22, giving dimension
three.

Other immediate pair calculations are

~~~
Hom_R(Yc,S_0)=k,       Hom_R(Yc,S_2)=k,
dim Hom_R(Yc,Y)=1,     dim Hom_R(Yc,Z)=1,
dim Hom_R(Yc,rad P_1)=6,
dim Hom_R(Yc,P_1/dR)=5.                            (5)
~~~

For Y the vertex-0 coefficient is killed by w b=0, and its
vertex-2 socle vector is free. For S_0 the vertex-0 coefficient
instead is free. These are different maps, despite their equal
dimensions.

Restriction of Pi_(E_l) to the old corner is the actual
annihilator U_l⊕(rad P_1)^l. The source decompositions of U_l
give

~~~
dim Hom_R(Yc,U_l)=(9,18,26,27,28,29).
~~~

Here quotienting a projective sum by one of the displayed terminal
S_2 subspaces reduces the Hom dimension by that subspace's dimension.
Indeed the two constraints in (2) take values at vertex 1, and a
terminal S_2 vector is killed by z_21(1). Every choice of a lifted
v satisfies exactly the same constraints. Thus all such Hom maps
lift, with kernel Hom(Yc,S_2^r)=k^r. The Y and P_1/dR terms
use (5). Adding the six dimensions for each rad P_1 factor yields

~~~
dim Hom_Lambda(W,Pi_(E_l))=(15,30,44,51,58,65).    (6)
~~~

## 3. The ordinary quotient targets

Use (3), together with the exact old-corner restrictions of the
defining Lambda-module quotients.

For D_1, this restriction is

~~~
(U_1⊕rad P_1)/j_1Z
 ≅ (Y/Z)⊕(P_1/dR)⊕P_2⊕rad P_1.
~~~

Since Y/Z=S_0, replacing Y by Y/Z preserves the Hom dimension
one in (5). Thus

~~~
dim Hom_Lambda(W,D_1)=15.                         (7)
~~~

For D_2 the restriction is P_2/i_2Z, where i_2Z removes the
epsilon-squared coefficient vectors at vertices 1 and 2.
In (2), v has two free coefficient coordinates at vertex 2 and
no identity coordinate. The vector w is allowed its epsilon-squared
coordinate at vertex 0, which now maps to zero under a in the
quotient. This gives

~~~
dim Hom_Lambda(W,D_2)=2+1=3.                      (8)
~~~

The three graph quotients have old-corner restrictions

~~~
(U_3⊕(rad P_1)^3)/g_iP_2.
~~~

As R-modules their q_0 buffer is a direct P_2 summand. The map
g_i is its graph with a terminal map into the other coordinates.
The actual R-linear shear subtracting this terminal map removes
the graph. Hence each restriction is isomorphic to

~~~
(U/T_soc)⊕P_2^2⊕(rad P_1)^3,
~~~

where T_soc=span{tau_0,tau_1,tau_2}. This shear is only claimed
over R; that suffices because (3) was established independently
as a Lambda-Hom statement. Equations (4),(6) now give

~~~
dim Hom_Lambda(W,Delta_i)=44−3=41
                         for i=u,c,d.            (9)
~~~

For Q, its old-corner quotient removes only q_0 rad P_2. The
q_0 summand therefore becomes S_2 rather than disappearing.
Using (5),

~~~
dim Hom_Lambda(W,Q)=44−3+1=42.                    (10)
~~~

These are actual maps obtained from the pair equations; no
right exactness of Hom_Lambda(W,-) on an arbitrary quotient
was presumed.

## 4. Endomorphisms, basicness, and the incoming column

Taking V=W in (3) gives End_Lambda(W)=End_R(Yc). A map is
specified by its value on a' and u. The identity scalar has equal
coefficient on those two generators. In addition, a' may map to
any of the three coefficient vectors in J_12, while u maps to
zero. The latter maps kill the coefficient rows, so their pairwise
composites vanish. Thus

~~~
End_Lambda(W)=k⊕k^3,       (k^3)^2=0.              (11)
~~~

In particular W is split indecomposable. Its minimal projective
cover in (1) is Pi_2⊕Pi_0: every entry of the kernel presentation
is radical. All existing summands of M15 have a single
indecomposable projective cover. Thus W is distinct from every
one, and adjoining it gives a basic sixteen-object list.

The source-cover theorem in 2026-10-24-160758-the-retained-nonsimple-complements-force-a-four-step-recurrence.md proves
that every nonprojective source summand of M15 maps into the
monic submodule H_old(a'P_2)≅Pi_2 of W. Maps from retained E_l
also do so, by its explicit X_l coefficient calculation. On old
projective sources the only additional dimension is one at P_0.
Consequently, if H15 is the exact Hom matrix of M15,

~~~
n_W=dim Hom_Lambda(M15,W)=col_(P2)(H15)+e_(P0)
 =(3,3,4,4,8,12,15,18,21,4,3,11,10,11,12)^tr.      (12)
~~~

This uses the supplied actual lifting theorem with its constructing
provenance. Combining (4),(6)–(10), the outgoing row is

~~~
v_W=(7,6,3,15,30,44,51,58,65,15,3,41,41,41,42).   (13)
~~~

The diagonal is four by (11).

## 5. Exact determinant obstruction

The new ordinary algebra is

~~~
End_Lambda(M15⊕W).
~~~

Its Hom-Cartan matrix is H15 bordered by (12),(13) and diagonal
four. A direct integer inverse-column certificate for the previously
constructed H15 is

~~~
H15^(-1)e_(P0)
 =(-7,12,-10,0,0,0,0,0,0,-1,-1,2,3,4,-8)^tr.      (14)
~~~

One way to obtain (14), retaining the successive block data, is:
the paired matrix has inverse column
(1,-4,-3,0,0,1,0,0,0,-1,-1)^tr at P_0; its three graph
rows evaluate to (-2,-3,-4). Their identity Schur block gives
the fourteen-object inverse column
(1,-4,6,0,0,-8,0,0,0,-1,-1,2,3,4)^tr.
The Q outgoing row evaluates there to eight, and its residual
diagonal is one. The final inverse column is exactly (14).
Each step is an integer block identity on the displayed actual
Hom matrices.

The row (13) dotted with (14) equals

~~~
-49+72-30-15-3+41(2+3+4)-8·42=8.
~~~

By (12), the Schur scalar is therefore

~~~
4−v_W H15^(-1)n_W
 =4−Hom(W,Pi_2)−v_W H15^(-1)e_(P0)
 =4−3−8=−7.
~~~

Since det H15=−1,

~~~
det C(End_Lambda(M15⊕W))=(−1)(−7)=7.              (15)
~~~

The incoming column sums to 139 and the outgoing row to 462,
so the algebra has dimension 14611+139+462+4=15216.
All entries and maps hold over every field.

Equation (15) violates the integer unimodularity required by finite
global dimension. This closes the single specified adjunction
without resolving another kernel or changing the module list again.
