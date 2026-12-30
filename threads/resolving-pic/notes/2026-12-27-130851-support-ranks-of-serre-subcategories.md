# The support rank of a Serre subcategory and finite-type counting

Date: 2026-12-27T13:08:51+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check. The argument uses the ordered
projective quotients of /root. No finiteness of Hom groups over a
ground ring is assumed.

Let E be a functorially finite additive summand-closed subcategory
of an abelian length category. Here assume E=add N for a finite
object N. If E is extension closed with its inherited exact
structure and has enough projectives and injectives, then its two
numbers of indecomposable projectives and injectives agree.
The proof works also for other exact structures on this additive
category with enough projectives and injectives.

## Support rank

Use the [ordered quotients and filtration lemma](2026-12-27-130002-ordered-projective-quotients-and-additive-functions.md)
of /root. The construction of heights applies to the split exact
structure on E, with projective generator N, and likewise on Eᵒᵖ.
In this application extension closure for the split structure is
unnecessary. The argument there only needs finite length,
Hom(N,X) finitely generated over End(N) for all ambient X, and
weak kernels. These follow by right approximations, since E=add N.
Write A=mod E for finitely presented contravariant additive functors
to abelian groups, equivalently finitely presented right modules over
End(N) with composition product. The category A is abelian.

For any Serre subcategory D of A define its support Λ to be the
set of indecomposables X in E, taken up to isomorphism, for which
F(X)≠0 for some F∈D. Then K₀(D) is free of rank |Λ| and embeds
in K₀(A).

Indeed for each i in Λ take a nonzero image of the corresponding
indecomposable projective in some object of D. This image is local
with top i. Take its common local quotient W_i with the ordered
quotient Q_i, by summing the two kernels in the projective. It is
nonzero since the kernels lie in the radical. It belongs to D,
and all proper subobjects have strictly lower maximum height.

The W_i generate K₀(D). Filter by local quotients as in the cited
proof, with all terms and factors in D. Compare each local factor
of top i to W_i via a common local quotient. The two kernels belong
to D and have smaller complexity than the given local factor, using
maximum height first and Loewy length second. This gives generation
by induction. For independence, [W_i] in K₀(A) equals [Q_i] plus a
combination of the [Q_j] of strictly lower height, by applying the
same filtration computation to the kernel of Q_i→W_i. Triangularity
and the basis theorem for A give independence and injectivity.

## Applying the rank

For a conflation X→Y→Z write its two defects as

    F = coker(E(−,Y) → E(−,Z)),
    G = coker(E(Y,−) → E(X,−)),

where the cokernels are taken of the displayed arrows. The defects
F are precisely the objects of A vanishing on projectives. Indeed
given a presentation with last map Y→Z, vanishing there implies
that a deflation to Z from a projective lifts through the map.
One can add that deflation as a redundant summand of the map to Z.
The result is a deflation by the exact axioms, with unchanged
cokernel functor. The dual assertion holds for G. These two
classes are Serre subcategories in the respective functor categories.

The two defect categories are anti-equivalent. To spell this out,
the three representables of the conflation give a length-two
projective resolution of F. Applying Ext² in A against E(−,W)
therefore gives G(W), naturally in W. The dual construction uses
the opposite representables of the same conflation and recovers F.
Naturality of the recovery follows by lifting morphisms to chain
maps between these resolutions and dualizing twice, which recovers
the given chain maps by Yoneda. This proves the anti-equivalence,
which is exact since both categories are abelian.

Every nonprojective type lies in the support of the first category
by taking a deflation from a projective onto that type and testing
the identity. Projectives are absent. Dually the other support
consists of the noninjectives. The equality of Grothendieck ranks
therefore gives equality of the numbers of nonprojectives and
noninjectives. Subtract from the common finite number of types.

This use of subtraction is limited to finite type. For an infinite
category the same defect equivalence alone does not compare the
finite complements.
