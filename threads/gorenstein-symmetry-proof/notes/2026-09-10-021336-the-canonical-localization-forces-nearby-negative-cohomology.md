# The canonical localization forces nearby negative cohomology

Date: 2026-09-10T02:13:36+09:00
Agent: /root
Status: proved/agent; independently audited; no publication-novelty claim.
Provenance: /root/fresh_gsc_route proved the canonical right-generator lemma and the closing restriction-functor argument. /root combined it with Euler injectivity and proposed the general finite cohomology window. /root/fresh_arc_route independently audited the proof and supplied the extension allowing an arbitrary lower negative tail. All three checked the displayed actions and the general window.

## 1. Statement

Let A be a basic finite-dimensional algebra over any field, with
n=id(_A A)=pd(DA_A)>=2. Assume that the ordinary LEFT regular Ext Euler
map is injective on K_0(mod-A_left):

    [M] |-> (sum_(i=0)^n (-1)^i dim_k Ext_A^i(M,Ae_j))_j.       (1)

Let A->R be the actual canonical DA localization. Suppose its unit
induces an isomorphism A->H^0R and

    H^iR=0 for 1<=i<=n-2,       Q=H^(n-1)R!=0.                (2)

Then n is even, and there is an integer j with

    1<=j<=max(1,n-2),       H^(-j)R!=0.                       (3)

In particular, when n=2, the unit isomorphism A->H^0R forces both
H^(-1)R and H^(-2)R to be nonzero. No vanishing of the more negative
cohomology is assumed.
For odd n, the unit and positive gap in (2) are already impossible,
regardless of the negative tail.

Hypothesis (1) holds if the ordinary Cartan matrix is nonsingular, or if
A admits a nonnegative grading with semisimple degree zero, by
[the graded Euler theorem](2026-09-10-020840-positive-grading-and-finite-injective-dimension-detect-all-modules.md).
Injectivity of the Euler map is the condition used here; Strong Nakayama
alone is not substituted for it. Basic Morita reduction preserves the
statement and the canonical localization, so the conclusion also applies
after that reduction to a nonbasic algebra.

## 2. Canonical identities and the top regular dual

Set T=DA and retain both actions on

    U=RHom_right-A(T,A),
    F=- tensor_A^L T,       G=RHom_right-A(T,-).

Here F,G act on RIGHT derived categories. The left action on U comes
from its target A; the right action comes from the left action on T.
The canonical identities, established in GSC13 and GSC102–105, are

    GF=Id,       T tensor_A^L U=A,
    K=U tensor_A^L T -> A -> R -> K[1],
    GR=0,        RHom_left-A(R,A)=0,
    H^iR=0 for i>n-1.                                       (4)

U has a finite left projective model in degrees 0 through n: dualize
a length-n projective resolution of T_A. Its left derived dual is T.
Thus U tensor_A^L- on LEFT derived categories is left adjoint to
T tensor_A^L-, with unit the isomorphism in (4). In particular this
left tensor functor is fully faithful.

Put X=tau^(>=0)R and N=tau^(<=-1)R. The unit and (2) give a triangle

    A -> X -> Q[-n+1] -> A[1].                               (5)

Since id(_A A)=n, its left regular dual shows RHom_left(X,A) is
supported in degrees at most 1. But N is supported in degrees at most
-1, so RHom_left(N,A) is supported in degrees at least 1. The triangle
N->R->X and (4) identify

    RHom_left(X,A)=RHom_left(N,A)[-1],

which is supported in degrees at least 2. Both bounds force this
object to vanish. Dualizing (5) therefore gives, with the target-right
action retained,

    RHom_left-A(Q,A)=A[-n].                                  (6)

Its Euler vector is (-1)^n times that of the left regular module A.
Injectivity in (1) implies

    [Q]=(-1)^n[A].                                           (7)

Odd n is impossible. For even n, dim_k Q=dim_k A. This entire step
allows arbitrary negative cohomology of R.

## 3. A finite negative gap concentrates the canonical dual

Now suppose n is even and, contrary to (3), H^(-j)R=0 for
1<=j<=m=max(1,n-2). We first show

    U=V[-n],       V=Ext_right-A^n(T,A).                      (8)

Every right-module map T->A has zero composite with A->R, because
GR=0. On H^0, the latter map is an isomorphism. Hence
Hom_right-A(T,A)=0, without any negative-gap assumption.

Consider the finite-width hyper-Ext spectral sequence

    E_2^(p,q)=Ext_right-A^p(T,H^qR) ==> H^(p+q)(GR)=0,
    d_r:(p,q) -> (p+r,q-r+1),       0<=p<=n.                 (9)

It converges even for the unbounded negative tail: a fixed finite
projective resolution of T gives only n+1 columns and finitely many
terms on every total-degree diagonal. For 1<=p<n, an incoming
differential to (p,0) starts at (p-r,r-1), where the positive gap in
(2) makes its source zero. An outgoing differential ends at
(p+r,1-r), with r<=n-p<=n-1. The assumed negative gap makes that
target zero. Thus Ext_right^p(T,A) is permanent and must vanish.
Together with Hom vanishing, this proves (8).

In the same spectral sequence, the only possible nonzero differential
incident with either Hom_right(T,Q) at (0,n-1) or V at (n,0) is d_n
between them. All other incident terms lie in the positive gap.
Convergence therefore gives a right A-module isomorphism

    Hom_right-A(T,Q) ~= V.                                   (10)

This identification retains the action induced by the left action on
the source T. No exchange of the two module sides is involved.

The left projective model of U gives pd(_A V)<=n and

    RHom_left-A(V,A)=T[-n],
    RHom_left-A(V,V)=Aop[0].                                 (11)

The second identity follows from the fully faithful LEFT tensor
functor in section 2. In degree zero it is the actual right-action
identification b |-> (v |-> vb).

## 4. Only finitely many right Ext vanishings are needed

Equation (8) and the counit triangle imply

    F(V)=K[n],       H^0F(V)=Q.

For 1<=i<=n-2, H^(-i)F(V)=H^(n-i-1)R=0. The unit isomorphism
gives H^1K=0, and H^0K=H^(-1)R=0. Consequently

    Tor_i^A(V,T)=0 for 1<=i<=n,
    V tensor_A T=Q.                                         (12)

When n=2, the first range is empty, but the last two equalities for K
still give both needed Tor vanishings. Taking k-duals yields

    Ext_right-A^i(V,A)=0 for 1<=i<=n,
    Hom_right-A(V,A)=D(Q_A).                                 (13)

No vanishing for i>n is asserted or needed.

Apply Hom_left-A(-,V) to a length-n left projective resolution of V.
Self-orthogonality in (11) gives an exact RIGHT module sequence

    0 -> A_A -> V_0 -> V_1 -> ... -> V_n -> 0,
    V_i in add(V_A).                                        (14)

Although End_left(V) has the opposite-ring composition law, its right
target action identifies it with A_A: r_b times a is r_(ba).

Let C=im(V_0->V_1). In the tail of (14), repeated dimension shifting
and (13) inject Ext_right^1(C,A) into Ext_right^n(V_n,A)=0.
Thus the initial sequence 0->A->V_0->C->0 splits. It follows that

    A_A in add(V_A),       _A A in add(_A D(Q_A)).             (15)

The second membership is obtained by applying the ordinary right
regular dual to the split maps. Basicness and Krull–Schmidt imply
that D(Q_A) contains every indecomposable left projective, so it
contains A itself as a summand. Equality of dimensions in (7) gives

    _A D(Q_A) ~= _A A,       Q_A ~= T_A.                      (16)

Now (10) implies V_A~=Hom_right(T,T)=A_A.

## 5. A fully faithful restriction cannot be a proper self-map

Transport the left action of V along V_A~=A_A. It is a unital algebra
endomorphism f:A->A, and V tensor_A- is restriction along f on left
modules. Since U=V[-n] has a fully faithful left tensor functor,
ordinary restriction along f is fully faithful as well.

Choose a such that S=im(f^a)=im(f^(2a)). Then f^a restricted to S is
an algebra automorphism. Define the algebra retraction

    h:A --f^a--> S --(f^a|S)^(-1)--> S --> A.

It satisfies h f^a=f^a. In particular h is an endomorphism of the
left module obtained by restricting _A A along f^a. Restriction along
f^a is fully faithful, being a composite of fully faithful functors.
Thus h is an ordinary A-linear endomorphism of _A A. Since h(1)=1,
it is the identity. Therefore S=A, and finite-dimensionality makes
f an automorphism.

It follows that _A V is a twisted regular projective module. This
contradicts V!=0 and Hom_left(V,A)=0 from (11). The assumed negative
gap is impossible, proving (3).

## 6. Further scope and remaining obstruction

For n=2, the left regular-dual spectral sequence has only columns
p=0,1,2. Its middle column vanishes, and its only possible differential
identifies Hom_left(H^jR,A) with Ext_left^2(H^(j+1)R,A).
Since H^0R=A, this gives Hom_left(H^(-1)R,A)=0 and
Ext_left^1(H^(-1)R,A)=0. Euler injectivity implies Strong Nakayama,
so the nonzero H^(-1)R must have nonzero second regular Ext.
The same differential identifies that group with
Hom_left(H^(-2)R,A), proving H^(-2)R!=0. This does not force every
lower degree to survive.

If R has only H^0R=A via the unit and H^cR=Q!=0, with no negative
cohomology, then K=Q[-c-1]. Its regular dual in (4) gives
RHom_left(Q,A)=A[-c-1]. Under (1), every even c is therefore impossible
by the sign of the Euler class. For odd c<n-1, this pure two-degree
argument does not concentrate U, and no exclusion is claimed here.

The main theorem allows arbitrary cohomology below the finite window.
It does not exclude a nontrivial degree-zero unit map, a positive
cohomology group inside the stated gap, or the nearby negative
cohomology it forces. In dimension two, the remaining case includes
H^(-1)R!=0; that group prevents the second right Ext vanishing in
(13) and the splitting in (14). These are exact remaining conditions,
not a proof of Gorenstein symmetry.

## Canonical implications

GSC108 records the finite-window theorem. It uses the actual canonical
DA identities, so the noncanonical localization in GSC107 does not
contradict it. GSC67 supplies the Euler hypothesis for positive gradings
and for nonsingular ordinary Cartan matrices. No full classical
conjecture is resolved, and the active goal and resolution counts are
unchanged.
