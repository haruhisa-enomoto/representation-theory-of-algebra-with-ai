# Non-Gorenstein fibers and coefficient projective dimension

Date: 2026-10-28 02:27:09 JST
Agent: /root
Status: proved/agent. Not independently audited or owner-checked.
Novelty is unassessed. The unrestricted ARC campaign remains open.

## Setting and the remaining possibility

Let (D,m,k) be a commutative Noetherian local ring satisfying the
coefficient hypothesis of claim 21: after a possibly empty regular
sequence it has a quotient (B,n) with

    0 != z in soc B,     z not in n^2,     n != (z).

Let R be a finite flat commutative local D-algebra and A=R/mR.
Unlike the preceding Frobenius theorem, A is not assumed Gorenstein.

If A satisfies ARC, every ARC witness M over R would have to satisfy
all of the following:

    pd_D M = infinity;
    M is not totally reflexive over R;
    Hom_R(Omega_R^j M,R) is D-free for every j>=0.       (1)

These are necessary conditions, not a construction or a freeness
theorem for every R-module. In particular a non-Gorenstein fiber
does not by itself make the complete-resolution patching method
escape the coefficient reduction.

We use the [linear-socle complex theorem](2026-10-28-015733-linear-socle-complexes-and-frobenius-fiber-reduction.md):
a bounded-below complex of finite free D-modules whose positive
cohomology is zero is homotopy equivalent to its free degree-zero
cohomology, if it starts in degree zero. We also use its paired
Ext consequence, claim 21.

## 1. The dual is free over D without a Frobenius hypothesis

Suppose Ext_R^i(M,R)=0 for all i>0. Choose a resolution P of M by
finite free R-modules. Each term of Hom_R(P,R) is finite free over
D, and its positive cohomology is zero. The complex theorem gives

    M*=Hom_R(M,R) is D-free.                           (2)

Applying this to every syzygy proves the last assertion in (1).
This conclusion concerns the R-dual, not the D-dual. There is no
identification of the two without the relative Frobenius structure.

It also does not prove that M is D-free or that the evaluation
M->M** is an isomorphism. These missing implications are exactly
why the all-module Frobenius proof cannot simply be repeated for
a non-Gorenstein fiber.

## 2. Finite coefficient projective dimension suffices

Assume that M satisfies the full ARC vanishings and pd_D M=p<infinity.
Since every R-free module is D-free, the syzygy X=Omega_R^p M is
D-free. The full ARC vanishings pass from M to X.

For the self-Ext assertion, put Y=Omega_R M in
0->Y->F->M->0. Dimension shifting in the first argument identifies
Ext_R^i(Y,Y) with Ext_R^(i+1)(M,Y) for i>0. The latter sits between
Ext_R^i(M,M) and Ext_R^(i+1)(M,F), both zero. Regular-target
vanishing shifts directly. Iterating gives the assertion for X.

Claim 21, first for (X,X) and then for (X,R), now gives

    Ext_A^i(X/mX, (X/mX) direct_sum A)=0  for every i>0. (3)

If A satisfies ARC, X/mX is free over A. Lifting a fiber basis makes
X free over R, since X is D-free. Hence pd_R M is finite. The last
nonzero term in a minimal finite R-free resolution would give a
nonzero final Ext into R, so the regular-target vanishing forces
M itself to be free.

Thus ARC(A) excludes every R-witness with finite pd_D, not just
those initially assumed D-free.

## 3. Totally reflexive modules are already D-free

Let M be totally reflexive over R and choose a complete free
R-resolution F: F and its R-dual are doubly infinite exact complexes
of finite free modules. Every cycle Z of F is the degree-zero
cohomology of a rightward exact tail of finite free D-modules.
The complex theorem therefore makes every such Z D-free. In
particular M is D-free. The same reasoning applies to all cycles
of the R-dual complex.

All the cycle short exact sequences split over D. Reduction modulo
m consequently preserves exactness of F and of its R-dual. The
reduced dual is the A-dual of the reduced complex, so

    U=M/mM is totally reflexive over A.                (4)

Claim 21 also gives

    Ext_R^{>0}(M,M)=0 iff Ext_A^{>0}(U,U)=0.            (5)

Freeness is equivalent for M and U. Thus every nonfree self-orthogonal
totally reflexive module over R reduces to one over A, without
assuming either ring Gorenstein.

## 4. Lifting from the fiber

Suppose D is complete and contains a coefficient field k. Every
finite self-orthogonal A-module U has a D-free R-lift M: the
successive multiplication errors of lifted action matrices lie in
Ext_A^2(U,U) tensor_k m^n/m^(n+1), which vanishes. The precise
normalized bar correction and inverse-limit construction are in
Section 4 of the preceding coefficient note. That lifting argument
does not require the Frobenius hypothesis.

If U is an ARC witness, the reverse implication of claim 21 applied
to (M,M) and (M,R) supplies both positive Ext vanishings for M.
Nonfreeness is preserved. Therefore

    ARC(R) implies ARC(A).                            (6)

For the lift alone and this implication, the linear-socle hypothesis
on D is unnecessary: the reverse fiber-to-total vanishing follows
from a minimal D-free Hom complex over any local D.

If U is totally reflexive as well, then M is totally reflexive.
Indeed the same minimal Hom-complex argument gives

    N=Hom_R(M,R) is D-free,     N/mN=Hom_A(U,A).

The fiber on the right has all positive regular-target Ext zero,
so Ext_R^{>0}(N,R)=0. Its dual is also D-free and reduces to U**.
The evaluation map M->N* reduces to the isomorphism U->U**.
Between these finite free D-modules, reduction being an isomorphism
makes the evaluation an isomorphism. Together with the two Ext
vanishings this proves total reflexivity.

Consequently the existence of a nonfree self-orthogonal totally
reflexive module is equivalent for R and A. This is a restricted
witness equivalence; it is not ARC(R) iff ARC(A) for arbitrary
modules when A is non-Gorenstein.

## 5. Consequence for non-Gorenstein Cohen--Macaulay branches

Let S be complete equicharacteristic Cohen--Macaulay, let I be
generated by a regular sequence of length r, and glue m>=2 copies
of S along T=S/I. Suppose (m,r)!=(2,1). Extend the sequence to
parameters and choose a coefficient field as in
[the Gorenstein-branch note](2026-10-28-020400-regular-sequence-gluing-of-gorenstein-branches.md).
Its proof constructs a finite free presentation D->R with closed
fiber an Artinian parameter quotient A of S. The construction and
the linear-socle verification for D use Cohen--Macaulayness of S,
but do not use Gorensteinness. Only the subsequent Frobenius step
used that stronger hypothesis.

If S satisfies ARC, so does A by regular-element equivalence for
complete local rings. Sections 2--3 show that every counterexample
over R would have infinite projective dimension over this D and
would not be totally reflexive. In particular the outputs of the
complete-resolution patching construction, with arbitrary branch
modules and fiber identifications, cannot give such a counterexample.
The principal two-branch exception already satisfies ARC(R) iff
ARC(S) by its monogenic presentation, with no Gorenstein assumption.

This does not address the earlier Segre ring of dimension three and
depth two: it is not Cohen--Macaulay and the stated finite free
parameter presentation is unavailable there. Its rectangular
coefficient extensions are therefore a separate remaining test.

## Canonical implications

Claim 76 records the non-Gorenstein coefficient boundary and the
restricted witness equivalence. The previously known Frobenius
case still gives the stronger all-module statement in claim 25.
Further use of a known-ARC Cohen--Macaulay branch must leave both
the finite-coefficient-projective-dimension class and the complete-
resolution construction, or change the ring operation.

No external theorem from this turn's searches for rigid modules and
fiber products was used as a new proof input, and no new source
was fetched. The argument uses the earlier coefficient theorem and
the already source-matched regular-element theorem with their
recorded evidence levels. No computational data was produced for
this argument.
