# The active second chain still leaves an external coefficient-row return

Date: 2026-10-24T22:26:52+09:00
Agent: /root/graded_realization

Source maps and operator classification are the construction of /root/geometric_orientation. The host and annihilator are the construction of /root/field_reductions.
Status: `proved/agent`, over Q, not independently audited or
owner-checked. No computation is used.

This note concerns the repaired W37 action with q and h active. It does
not use the initially proposed q,H0-annihilated action, whose claimed
incoming operator fails compatibility. The full first cover now contains
both old P1 summands.

## 1. The repaired source and its exact operator input

Use
[`2026-10-24-222652-a-unit-valued-correction-and-an-active-second-chain-give-a-negative-cartan-unit.md`](2026-10-24-222652-a-unit-valued-correction-and-an-active-second-chain-give-a-negative-cartan-unit.md)
for the ordinary algebra, action, basicness and negative-unit Cartan
calculation. Let G be its current generator and H=Hom_B(G,-).

The underlying R-extension is

```text
0 -> H0 -> W -> R0=rad P0 -> 0,
H0=Hy plus L2,
Hy=J1_T plus Z_g,       gJ(t)=xt, gc=gd=0.             (1)
```

Here dim H0=19 and dim W=37. The action image is the specified
12-dimensional N, and W/N=Etrunc. Its first coefficient chain is

```text
(T/xT,T/xT,0),
```

while its second h-chain is Q=Qa. In particular H0 is no longer
annihilated by the old ideal: its h-chain has the repaired action.
The added ideal still acts on p onto N and kills q,h.

The source note proves the precise annihilator

```text
ann W = J1_p plus Hy plus Z_b
        plus S2_pc plus S2_(pd-h aa'),                (2)
```

of dimension vector (8,10,12). No q or qa' top occurs in (2).

Its complete incoming coefficient-operator calculation is also an
input. Modulo annihilator-valued maps, every F_i->W map is a combination
of the following two types:

```text
ha type, every i:
 first P1 -> 1_T, second P1 -> ha, other coordinates zero;

p type, only i=3,4:
 first P1 -> g, first P0_y -> 1_T,
 second P1 -> p, second P0_y -> h,
 appended N -> N identically.                        (3)
```

The p types are generated from the F3 type. There is no q type, even
after arbitrary annihilator corrections. In particular none of the
maps in (3) has a q or qa' component.

The absence of q types is essential below. The proposed map with
first P0_x->1_T fails already on the source vector
C(1)=c-P0_x aa': its image has a nonzero T-row unit whereas the
required q action there is zero. The full source proof shows that
correction maps cannot repair that unit discrepancy.

## 2. The full first cover

The actual full cover of R0 is

```text
q:P1_p plus P1_q plus W -> R0,
q=(a,b,eta).                                         (4)
```

It is epic already on the old projective summands. On every unchanged
source, the known (a,b) factorization is unchanged: outgoing maps to
an inflated target kill the entire appended ideal image. For the W
source, maps factor Etrunc. Every Etrunc->R0 map is a scalar multiple
of eta plus a coefficient-row map, and the latter lifts through
a:J1->J0.

One can see the changed-source assertion directly. Write the p,q
directed-top images as lambda a+mu b and nu a+kappa b. At vertex 2
the first h1-chain is zero, so the coefficient relation gives nu=0
and kappa=lambda. The qc and qd relations then force mu=0. The
remaining h2 image is a coefficient socle vector. Subtract lambda
eta; the whole map is coefficient valued. This proves fullness of
(4), without using the old reduced cover P1 plus W.

Let K=ker q. Its underlying R-module has the actual coordinates

```text
K=P1_p plus P1_q plus H0,
(t,u,h) |-> (-t,-u,pt+qu+h) in the kernel of (4).      (5)
```

The R-dimension is 16+16+19=51. The action of either square-zero
ideal on these coordinates has zero external P1_p and P1_q
components; its image is in H0. This follows either by transporting
the W action in (5) or by the original two projections to inflated
projectives. No R-splitting in (5) is declared a B-splitting.

## 3. All represented maps avoid the external q top

Inside the second external P1 put

```text
V_q=J1_q plus kc plus kd = J1_q plus S2^2.
```

This is an actual R-submodule; c,d kill the coefficient ideal and
are terminal simple vectors. Define the B-submodule

```text
K_good={ (t,u,h) in K : u in V_q }.                  (6)
```

It is stable under the added ideals, since their images have zero
external components. We prove that every G-source map into K lands
in K_good.

For an inflated source, its image in K is annihilated. Project to W
using (5). By (2), that W image has no q or qa' top. Applying eta to
(5) shows that the external u cannot have an e1 or a' coefficient:
b and ba' are independent of the image aP1. Thus u is in V_q.

For a coefficient source F_i, project a map F_i->K to W. By the
complete calculation (3), it is an annihilator-valued map plus p
and ha types. These too have no q or qa' component. The same
independence of b,ba' modulo aP1 forces the external u to lie in V_q.
This uses all actual incoming operators, including the new h action;
it does not replace them by zero.

Finally take the W source. Projection of any W->K map to the
inflated external P1_q is a B-map W->P1 and hence factors Etrunc.
Every Etrunc->P1 map is coefficient valued. In fact, if its p,q
images have directed e1 coefficients alpha,beta, the vertex-2
coefficient relation, where h1 is zero, forces beta=alpha=0
by independence of 1 and x in T. The h2 chain has only coefficient
socle image, and all remaining generators then have coefficient
image. Hence this external projection even lands in J1_q.

We have proved the natural equality of represented functors

```text
H(K_good) -> H(K) is an isomorphism.                 (7)
```

The inclusion K_good->K is not asserted epic; (7) follows from the
source-by-source image statements and injectivity of the inclusion.

## 4. The split coefficient row in the first kernel

The projection onto the J1 factor in V_q gives an actual B-map

```text
pi:K_good -> J1_q.                                  (8)
```

It is R-linear because V_q=J1 plus S2^2. It kills the action image
of the extra ideals, whose external coordinates are zero. The
inclusion

```text
j:J1_q -> K_good,       j(v)=(0,v,0)                 (9)
```

is also a B-map: the q coefficient row is annihilated, since the
coefficient ideal acts trivially on the left of the evaluation
bimodules. Clearly pi j is the identity. Consequently

```text
K_good = J1 plus K_res,
H(K) = H(J1) plus H(K_res).                          (10)
```

Here dim K_good=49 and dim K_res=37. The decomposition (10) is
obtained from the explicit source-image restriction and actual
retraction, not from an R-direct-sum decomposition of K itself.

## 5. A full cover of J1 returns R0

There is an actual epic map

```text
f:P0 plus X -> J1,
f(e0)=1_T at vertex 0,       X -> J1 by inclusion.    (11)
```

It is full on the current G. Maps from X,J,Z,S0,S2 and the X_i
factor X. For Z0 and Axy the source ac,ad relations force radical
vertex-zero row values, again giving an X factorization. Y has
zero top image. P1,P2 maps have zero vertex-zero image, so factor
X; a P0 map is a scalar multiple of the displayed unit map plus
a map through X. The F_i maps factor their inflated-target
quotients, which are sums of these same ordinary sources.

For W, factor through Etrunc. The truncated h1 chain has no map
to the a'-injective J1: its vertex-1 component must be zero and
then its vertex-zero component is zero. The h2 identity chain
maps into the right socle kz. The p,q coefficient vectors map to
zero because J1 kills the coefficient ideal. Hence every vertex-zero
image is in I, and the whole W map factors through X. This verifies
the remaining source for (11).

The actual kernel of (11) is R0. Indeed the P0 component must
have zero top coefficient at vertex zero, since X_0=I; it is
therefore in rad P0. Its image in J1 lies in X and uniquely
determines the opposite X coordinate. Thus

```text
0 -> H(R0) -> H(P0) plus H(X) -> H(J1) -> 0           (12)
```

is a genuine projective step.

## 6. The resulting two-step return

Equation (4) gives a projective step for H(R0), and (10) shows
that its kernel contains H(J1). Equation (12) returns H(R0).
Equivalently, modulo projective summands,

```text
Omega H(R0) contains H(J1),
Omega H(J1) = H(R0),
Omega^2 H(R0) contains H(R0).                        (13)
```

The module H(R0) is not projective. R0 is the same indecomposable
18-dimensional R-module as in the earlier full-cover proof. If its
represented Hom were projective, evaluation at the inflated R
summand would express R0 as a sum of generator annihilators. The
source is basic by the supplied source theorem. The fixed inflated
summands are not R0; the coefficient annihilators contain U_i plus
N and have dimension at least 46; ann W has dimension 30 by (2).
None is R0. This excludes projectivity.

The nonprojective return (13) is incompatible with finite projective
dimension. Therefore

```text
pd H(R0)=infinity,
gldim End_B(G)=infinity.                             (14)
```

The new head-reaching attachment and active second chain eliminate
the premises of the preceding cover-head proof, but they do not
eliminate this external-row return. The precise missing interaction
is an actual incoming q operator, or another change that prevents
all represented maps from factoring K_good. Merely activating q
as a vector of W is insufficient: its activity is present here,
while the complete source calculation still forbids q intertwiners.
