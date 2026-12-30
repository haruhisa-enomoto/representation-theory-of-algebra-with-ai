# Four one-cone input families for the noncommutative return

Date: 2026-10-10T04:47:00+09:00
Agent: /root/regular_ext_construction.
Status: proved/agent, not independently audited or owner-checked.
No computations or data outputs. These are four specified families,
not a statement about arbitrary perfect image coefficients.

## 1. Setup and theorem

Keep the [actual b:Perf(L)→C and its detector](2026-10-10-043531-noncommutative-four-dimensional-return-and-strict-growth.md), where

    L=k⟨c,η⟩/(c^2,η^2,cη),  |c|=0, |η|=1,
    Eη=L/(c,ηc),
    d(P)=dim H*(P⊗L^L Eη).

Right dg modules are used for Perf(L). The test modules below are
LEFT modules. The exact sequence 0→Eη→L→Eη→0 of left modules
makes d finite and positive on every nonzero perfect P, and invariant
under shifts.

Define two actual two-cell perfect RIGHT modules:

    Mc: x in degree -1, y in degree 0,  d(x)=y c;
    Mη: x,y in degree 0,                 d(x)=y η.

Thus Mc=Cone(c:L→L), and Mη=Cone(η:L→L[1])[-1], up to the
usual harmless cone signs. The source C has projectives E,F and
two arrows αi of degree0 and two arrows βi of degree1 from E to F.

**Theorem.** Let a be any enhanced functor specified by ONE of

    (a(E),a(F))=(Mc,L), (L,Mc), (Mη,L), (L,Mη),               (1.1)

and arbitrary closed arrow maps of their required degrees between
these displayed chain models. Put H=ab. Then, for nonzero perfect P,

    d(H(P))>d(P).                                           (1.2)

Hence H has no nonzero shifted periodic perfect object in any of
these four families. This includes zero arrows and all scalar choices.
The assertion concerns the displayed unshifted image pairs; arbitrary
independent shifts or two changed coefficients are not included.

Let

    N=Ln, |n|=0, d(n)=ηc n.                                (1.3)

This finite left dg module is a test coefficient only; no perfection
is asserted. It is the same N as in the common-regular-image strict
growth theorem, now canonical at
`threads/gorenstein-symmetry-counterexample/notes/2026-10-10-043531-noncommutative-four-dimensional-return-and-strict-growth.md`.
That theorem is used as constructing input only in section 3.

In every case we compute W=a(G)⊗L^L Eη as an ACTUAL left L-module.
Then d(H(P))=dim H*(P⊗L^L W). The right tensor may be computed
ordinarily because a(G) is finite semifree on the right. The left
action on the outer cone remains c:F3_source→F1_source, together
with the degree-one source-to-target identity η, on all component
cells. Thus the nonzero ηc map and its source-projection boundary
homotopy are retained throughout.

## 2. Source image Mc, target image L

A closed degree-zero map Mc→L sends x to0 and y to a multiple of c.
A closed degree-one map sends x to an arbitrary element of L^0 and
y to a multiple of ηc. These statements follow directly from the
equation f d=0: for the second, the target coefficient s must satisfy
s c=0, forcing s∈kηc.

After tensoring the RIGHT coefficients with Eη, all arrow values on
y vanish, and the internal map x→y c also vanishes. Hence the y
coordinate in T'=a(U')⊕a(F3) is isolated from every differential,
f-map, and c-action. Its source and target in Cone(f), with left η
the identity between them, give

    Eη[1]⊗k Eη_right

as an actual left dg L-module direct summand of W. Forgetting the
remaining right coefficient grading gives Eη[1]⊕Eη. Therefore

    d(H(P))≥2d(P),                                          (2.1)

for all arrow maps in this family.

## 3. Source image L, target image Mc

A closed degree-zero map L→Mc has an arbitrary L^0 coefficient on
y and an arbitrary L^1 coefficient on x. A closed degree-one map
has an arbitrary L^1 coefficient on y and zero x coefficient. For
the first assertion, c annihilates L^1 on its left, so the displayed
source coefficients satisfy the chain equation automatically.

In the RIGHT Eη reduction, let x_i,y_i denote the cells of the ith
copy of Mc. The internal c differentials vanish. The x2 coordinates
with right coefficient1 form a direct Eη[2] summand of W. The x3,x1
coordinates with right coefficient1 form a direct N[2] summand:
f sends x3 to x1, the left c sends their source coordinates in the
same direction, and left η identifies source with target. No arrow
from E enters these blocks: its x-components carry right coefficient η.
Thus

    W=Eη[2]⊕N[2]⊕R.                                       (3.1)

Inside R, the x-coordinates with right coefficientη form the actual
submodule N[1]⊕Eη[1]. The quotient consists of E and the y-cells.
It is exactly the left module W0 of the common-regular-image theorem,
with the y-components of the present arrows as its arrow values.
The extension need not split; retain its triangle

    N[1]⊕Eη[1]→R→W0→.                                    (3.2)

Write n=dim H*(P⊗N), r=dim H*(P⊗R), and w=dim H*(P⊗W0),
with all tensors derived over L. The total-cohomology triangle
inequality in (3.2) gives w≤n+d(P)+r. On the other hand (3.1) gives
d(H(P))=d(P)+n+r. The common-regular theorem says w>d(P) for nonzero
P. Consequently

    d(H(P))≥w>d(P).                                        (3.3)

This argument retains the maps into the source cells of Mc in the
nonsplit triangle (3.2); it does not delete them by passing to a
direct-sum picture.

## 4. Source image Mη, target image L

A closed degree-zero map Mη→L sends x to an arbitrary element of
L^0 and y to a multiple of c, because its y coefficient must
annihilate η on the right. A closed degree-one map has arbitrary
L^1 coefficients on both x,y. After RIGHT Eη reduction write

    αi(x)=ui, αi(y)=0,
    βi(x)=ρiη, βi(y)=λiη.

As in the common model, let n0,n1 be the free left L generators
coming from F3_source with right coefficients1,η, respectively;
their degrees are -1,0, and their differentials are ηc times
the generator. Let q0,q1 be the corresponding F2_source copies
of Eη, in degrees -1,0. The x,y cells give quotient-module
generators x0,y0 in degree -1 and x1,y1 in degree0. The complete
remaining differentials are

    d(x0)=η(u1n0+u2q0)-y1-ρ1 c n1-ρ2 q1,
    d(y0)=-λ1 c n1-λ2 q1,
    d(x1)=η(u1n1+u2q1),
    d(y1)=d(q0)=d(q1)=0.                                   (4.1)

Cancel the Eη identity pair x0,y1. There is no other incoming map
to y1 and no outgoing map from it, so no correction is produced on
the remaining generators. The result has a direct summand Eη q0
in degree -1 and a direct N[1] generated by n0. Its remainder R
has generators n1,y0,x1,q1 and the remaining maps in (4.1).

If λ2≠0, cancel the identity multiple from y0 to q1, retaining its
incoming map from x1. The result is a module D' on Ln1⊕Eη x1
with dn1=ηc n1 and

    d(x1)=u1η n1-(u2λ1/λ2)ηc n1

(a simultaneous change of cone signs gives the isomorphic convention).
There is an exact triangle N→D'→Eη. Thus W≃Eη[1]⊕N[1]⊕D',
and the last two summands cannot both tensor to zero on a nonzero
P, by the detector Eη. This proves strict growth.

If λ2=0, the quotient R/N is the DIRECT SUM of Eη y0 and the
two-cell cone on x1,q1 with differential u2η. If P⊗N and P⊗R
both vanished, their quotient would vanish and its isolated Eη
summand would force P=0. The same decomposition

    W=Eη[1]⊕N[1]⊕R

therefore gives strict growth without assuming u2 nonzero.

## 5. Source image L, target image Mη

A closed degree-zero map L→Mη has zero x coefficient and arbitrary
L^0 y coefficient, because η:L^0→L^1 is injective. A closed
degree-one map has arbitrary L^1 coefficients on both cells. In the
RIGHT Eη reduction write

    αi(1)=ui yi,
    βi(1)=(λi xi+ρi yi)η.

The x3,x1 coordinates with right coefficient0 form a free left L
block generated by nx0. The y3,y1 coordinates with right coefficientη
form another, generated by ny1. Their differential is

    d(nx0)=ηc nx0-ny1,   d(ny1)=ηc ny1.                    (5.1)

This is an actual contractible left L submodule, even with its
internal ηc terms: the degree -1 L-linear homotopy sends ny1 to
-nx0 and nx0 to0. The two ηc contributions cancel in dh+hd.
The analogous F2 pair qx0,qy1, with d(qx0)=-qy1, is also an
actual contractible submodule. Quotient by these submodules. Since
they have no outgoing maps to the quotient, this is a quasi-isomorphism
of left dg L-modules, including any incoming arrow maps.

The remaining free generators are n0=ny0 and n1=nx1 with
dn_i=ηc n_i. The remaining quotient generators are q0=qy0,
q1=qx1, e0,e1, in degrees -1,0,-1,0 respectively. The only new
nonzero differential is

    d(e0)=η(u1n0+u2q0)-λ1 c n1-λ2 q1,   d(e1)=0.            (5.2)

In particular e1 is isolated. If λ2=0, q1 is isolated as well.
If λ2≠0, cancel the Eη identity pair e0,q1; no other map enters
q1 and no outgoing map leaves it, so q0 is then isolated alongside
e1. In either case W has Eη[1]⊕Eη as a direct summand. Therefore

    d(H(P))≥2d(P).                                         (5.3)

## 6. Scope and next boundary

The closed-map descriptions in sections 2--5 are exhaustive for the
specified finite chain models, so the proof includes every arrow
tuple between each pair in (1.1), not only selected maps. Replacing
the coefficients themselves is essential: these are not claimed as
corollaries of the common-regular-image theorem, except for its exact
use in the quotient (3.2).

The simple Mc is independently excluded as a periodic witness under
any H with [H(L)]=0 by the nilpotent-cone fiber argument: after the
augmentation, its two-dimensional fiber would force a single graded
Jordan block of a square-zero endomorphism on H^p(L)⊗k, contradicting
its zero Euler characteristic. Mη has nonzero augmentation Euler
class2 and is likewise not such a witness. The point of the four
families above was to use these objects as different IMAGE
coefficients, a distinct question now decided in this exact scope.

Two changed projective images, independent shifts, and larger coupled
perfect coefficients remain outside the theorem. No local minimality
claim, general endofunctor classification, or GSC refutation is made.
