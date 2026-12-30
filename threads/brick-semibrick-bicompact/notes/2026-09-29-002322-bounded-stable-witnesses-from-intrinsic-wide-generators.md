# Bounded stable witnesses from intrinsic wide generators

Date: 2026-09-29T00:23:22+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

## Result

Let d>=1. There is an integer N_d, independent of the algebraically
closed field and its characteristic, with the following property.
Let A be a nonzero finite-dimensional algebra with dim_k A<=d, and
assume P(A): every wide subcategory of mod A is functorially finite.
Use finite right modules.

Every brick B with dim_k B>N_d has a proper quotient Q and a proper
submodule R such that

    dim_k Q<=d,                    dim_k R<=d,
    Ext_A^1(B,Q)!=0,               Ext_A^1(R,B)!=0.               (1)

Both R and Q are stable for integral weights, which may differ.
Every nonzero map B->Q is epic, and every nonzero map R->B is monic.
Moreover,

    Hom_A(Q,B)=0=Hom_A(B,R),       Hom_A(Q,R)=0.                  (2)

For a fixed A satisfying P(A), there is one finite set of stable bricks
from which R and Q can always be selected. The result applies to all
sufficiently large bricks, without a self-Ext-vanishing hypothesis on B.

The threshold N_d is existential, not a numerical bound computed here.
This is a detection result. It does not bound the number of B sharing
one pair R,Q and does not settle the all-wide conjecture.

## A uniform Euler gap at bounded algebra dimension

The first ingredient strengthens the uniformity in
[Claim 85](../CLAIMS.md#85-e-finiteness-forces-a-uniform-quadratic-euler-gap).
There is a positive rational epsilon_d, independent of the field and
characteristic, such that every E-finite algebra C of dimension at most d
satisfies

    dim End_C(X)-dim Ext_C^1(X,X)
        >= epsilon_d (dim_k X)^2                                (3)

for every X of projective dimension at most one. The dual inequality
holds for modules of injective dimension at most one with the same
epsilon_d.

First suppose C is basic, with r<=d simple classes. Use the finite-cone
description of
[Claim 86](../CLAIMS.md#86-a-finite-quotient-cone-attains-the-minimum-normalized-euler-value).
Its minimum normalized Euler value mu_C is determined by precisely the
following integer data:

    the Cartan matrix C_C;
    D_C={dimvec Y : Y is a quotient of DC}.

Every Cartan entry is between 0 and d, and D_C is a subset of the finite
box {0,...,d}^r. There are only finitely many possible pairs of such
data as C and the algebraically closed field vary. Each pair determines
the cone, its normalized compact section, and the quadratic minimum.
Consequently the positive values of mu_C belong to a finite set of
positive rational numbers. That set is nonempty, since it includes
the value for k. Let nu_d be its least member. E-finiteness implies
mu_C>0 by Claim 85, so (3) holds with nu_d for basic C.

For a possibly nonbasic C, choose a full basic idempotent e and put
C'=eCe. Then dim C'<=d and C' is E-finite. For a right C-module X,
Morita equivalence gives

    X=(Xe) tensor_(C') eC,         dim X<=d dim(Xe).

It preserves End, Ext^1, and projective dimension. Thus the basic
inequality for Xe implies (3) with epsilon_d=nu_d/d^2.
Applying the same argument to C^op proves the injective assertion.
No field-specific classification, realization algorithm for D_C, or
effective evaluation of epsilon_d is being claimed.

Choose N_d so that

    N_d>d,                       epsilon_d N_d^2>1.              (4)

## The projective generator supplies a quotient witness

Fix B as in the theorem and set

    C=A/ann_A B.

The all-wide property passes to C by
[Claim 91](../CLAIMS.md#91-the-all-wide-approximation-property-passes-to-quotients-corners-and-wide-module-categories).
In particular C is E-finite, and W=Filt_C(B) is a finite module
category. Here B is faithful over C. Write P for its intrinsic
indecomposable projective cover and Gamma=End_C(P), a finite local
algebra with residue k. Put

    b=dim_k B,       ell=dim_k Gamma.

The equivalence W=mod Gamma takes B to the unique simple and P to the
regular module. Hence

    dim_k P=ell b,                dim_k End_C(P)=ell.             (5)

Since W is full and extension-closed, intrinsic and ambient Ext^1 agree
on its objects. Thus P is ordinarily rigid:

    Ext_C^1(P,P)=0.                                               (6)

It is also faithful over C, because it surjects onto B.

The module P cannot be tau-rigid. Otherwise its faithfulness would give
pd_C P<=1. For clarity, this implication follows directly from the
presentation criterion: if f:P_1->P_0 is a minimal presentation of a
faithful tau-rigid module M, every map P_1->M factors through f.
Faithfulness embeds P_1 into a finite sum of copies of M, so ker f=0.
Apply this with M=P.

Equations (3), (5), and (6) would then give

    epsilon_d (ell b)^2<=ell,
    epsilon_d b^2<=1,

contrary to b>N_d and (4).

Now apply the rigid-module part of
[Claim 126](../CLAIMS.md#126-brick-quotients-of-one-copy-detect-tau-rigidity)
to P over C. A minimum nonzero image of a map P->tau_C P is a stable
brick Q with

    P -->> Q,                    Ext_C^1(P,Q)!=0,
    dim Q<=max_J dim(J/soc J)<=dim C<=d,                         (7)
    Q soc(C_C)=0.

The maximum ranges over indecomposable right C-injectives J.
All their dimensions are at most dim C. Minimality also says that
every nonzero map P->Q is epic: composition with the chosen embedding
Q->tau_C P would otherwise have smaller positive rank.

The passage from P to B is the additional step. Since P is B-filtered,
Hom_C(B,Q)=0 would imply Hom_C(P,Q)=0 by induction on that filtration.
Thus there is a nonzero u:B->Q. Its composite with the cover P->B is
nonzero and hence epic by the preceding paragraph. Therefore u is epic.
The same argument applies to every nonzero map B->Q.

Likewise, Ext_C^1(B,Q)=0 would imply Ext_C^1(P,Q)=0 by induction on a
B-filtration and the long exact Ext sequence. This contradicts (7).
Thus Ext_C^1(B,Q)!=0. The quotient is proper because b>N_d>d>=dim Q.

Notice that the rigidity used here belongs to the intrinsic projective
generator P, not to B. A nonsplit self-extension of B causes no failure
in this argument.

## The injective generator supplies the submodule witness

Apply the projective argument over C^op to DB. Its filtered category is
the dual of W and has a finite projective generator. Duality yields a
stable brick R with

    R --> B,                     Ext_C^1(R,B)!=0,
    dim R<=max_L dim rad L<=dim C<=d,                            (8)
    R soc(_C C)=0,

where L ranges over indecomposable right C-projectives. Every nonzero
map R->B is monic. Its embedding is proper by (4).
Stability is transported by duality with the sign of the weight
reversed.

Inflation from C to A preserves every Hom space and every submodule.
It injects Ext_C^1 into Ext_A^1: if a short exact sequence of C-modules
split as A-modules, its A-linear section would already be C-linear.
Thus (7)--(8) give the Ext assertions in (1). Integral stability weights
lift by extending their values from the surviving simple types of C
to those of A. This proves the stability assertions over A as well.

The annihilator assertions in (7)--(8) concern the socles of C.
They do not assert annihilation by the corresponding socles of A
when ann_A B is nonzero.

For a proper brick quotient B->>Q, a nonzero map Q->B would compose
to an invertible endomorphism of B, forcing that quotient to be an
isomorphism. Hence Hom_A(Q,B)=0. The dual argument gives
Hom_A(B,R)=0. Since R embeds into B, these imply Hom_A(Q,R)=0.
This proves (2); in particular R and Q are not isomorphic.

## Finite witnesses and the remaining interval

Under P(A), every semibrick is finite: its wide extension category is
functorially finite and therefore has finitely many simple objects.
By
[Claim 6](../CLAIMS.md#6-fixed-dimension-brick-families-yield-infinite-semibricks-covering-biserial-generalized-standard-component-and-strongly-simply-connected-algebras),
A consequently has only finitely many bricks of any bounded dimension.
Take F_A to be the stable ones of dimension at most d. This is the
single finite set promised in the theorem.

If A satisfying P(A) were brick-infinite, the theorem and finite
pigeonhole would give fixed R,Q in F_A and infinitely many pairwise
nonisomorphic B satisfying all of (1)--(2) and the mono/epi assertions.
Their dimensions are unbounded.

These bricks lie in the extension-closed subcategory

    C_(Q,R)={X : Hom_A(Q,X)=0=Hom_A(X,R)}.                        (9)

Because Hom_A(Q,R)=0, there is a torsion-class interval

    [T_A(Q), {}^perp R].                                         (10)

Both endpoints are functorially finite by
[Claim 96](../CLAIMS.md#96-all-wide-functorial-finiteness-is-equivalent-to-left-or-right-finiteness-of-every-semibrick).
More explicitly, if M_Q is the tau-rigid generator of T_A(Q) and N_R
the tau-inverse-rigid cogenerator of F_A(R), then

    C_(Q,R)=M_Q^perp intersect {}^perp N_R,
    Hom_A(M_Q,N_R)=0.                                            (11)

The equalities follow because right Hom perpendiculars are closed under
quotients and extensions in their first input, and left Hom
perpendiculars are closed under submodules and extensions in their
second input. Equivalently, vanishing against Q extends to T_A(Q),
and vanishing into R extends to F_A(R).

Equations (9)--(11) do not make C_(Q,R) wide. Even in the path algebra
1->2->3, take Q=S_1 and R=S_3. The interval modules [1,2] and [2,3]
belong to (9), but the map [2,3]->[1,2] which is the identity at
vertex 2 has kernel S_3 and cokernel S_1, both outside (9).
Their wide closure is mod A. This elementary example illustrates
only the failure of automatic wide closure; it does not have the
infinite family or the two Ext witnesses of the theorem.

In a smallest all-wide counterexample, the wide closure of any infinite
brick family from (9) must in fact be mod A, because every proper wide
category is brick-finite. A further argument must use the bounded
witnesses, their Ext conditions, and the global all-wide hypothesis to
exclude that family. No such exclusion is proved here. The earlier
Omega_3 example already shows that a fixed bounded quotient witness
alone can have unbounded faithful source bricks outside the global
hypothesis.

## Canonical consequences and provenance

- Claim 85 gains a positive Euler-gap constant uniform in bounded algebra
  dimension and arbitrary algebraically closed characteristic.
- Claim 147 records bounded stable submodule and quotient witnesses for
  every sufficiently large brick under the all-wide hypothesis.
- The current attack now has finitely many pairs R,Q and corresponding
  Hom-perpendicular intersections to consider. They are not smaller
  wide categories merely because their torsion-interval endpoints are
  functorially finite.

The finite-size semibrick criterion, the all-wide conjecture, and all other
full campaign targets remain open. This proof uses Claims 85--86, 91, 96,
and 126 at their recorded evidence levels; they were not independently
reaudited. The only literature-dependent stability input is already
audited in
[the September 28 source note](../../brick-conjectures/notes/2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md).
No mathematical computation, data artifact, or manuscript edit is involved.
