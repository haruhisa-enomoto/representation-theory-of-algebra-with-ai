# One socle layer and split descent

Date: 2026-12-16T01:26:21+09:00
Agent: Codex, BT2 investigation
Status: proved/agent, without independent audit or owner checking.

Call an algebra over a commutative Artinian local base discrete if there are finitely many indecomposable classes of each base length. Equivalently all module classes of bounded length are finite in number. This is equivalent to finiteness of the isomorphism classes of radical arrows P→Q between projectives for each fixed pair. Indeed such an arrow is a minimal projective presentation plus a pure source, and minimal presentations are unique. For bounded module length both projective covers in the presentation have bounded length, by the finite list of simple modules and their covers.

## 1. A finite reduction for a split problem

Let R be a finite algebra over an Artinian local ring C with infinite residue field K, with R/rad R a product of matrix rings over K. Let M be a finite C-central R-bimodule and d:R→M a C-linear derivation. Consider the orbits on M given by

    d(f)+fx−yf=0,       f in R*.

If there are finitely many orbits, the stabilizer algebra of every point is again split modulo its radical. If C=K is a field, the orbit list and all the stabilizer algebras base change to every extension field, with no new orbits and no identifications.

Take a simple bimodule quotient W=M/M′ as in [amplification, Section 1](2026-12-16-005719-one-family-and-large-endolengths.md). With J=rad R, the image of J under the projected derivation is zero or W. In the latter case there is one orbit on W by translations. The stabilizer algebra of zero on W surjects onto R/J, by subtracting an element of J. Its kernel is nilpotent. In the former case the derivation on R/J is inner. Indeed a split matrix product has a separability element given by the sum over its blocks and indices i of Eᵢ₁ ⊗ E₁ᵢ. Multiplying after applying the derivation to the first factor gives an implementer. Translate W to remove the inner derivation.

Thus W gives one rectangular matrix between two blocks. They must be distinct, as scalar matrices under similarity would already give infinitely many orbits. The remaining orbits are ranks. The stabilizer algebra modulo a nilpotent ideal is a product of matrix rings on the kernel, image and cokernel, and the untouched factors. This follows by splitting the map into identities and zeros and taking diagonal blocks of commuting squares. The original kernel J is nilpotent as well.

For each representative on W lift it to v in M and replace R by the stabilizer algebra on W. Its units are exactly the old units fixing the representative, by the inverse equation. Replace d by d+[−,v] and M by M′. This is precisely the residual orbit problem. Induction on length gives the assertion about stabilizers. In the field case each step base changes. The radical extends because the quotient is split, the simple quotient remains simple, all linear kernels extend and the rank list remains exactly the same. This proves both assertions including distinctness. The argument is a finite-orbit use of elementary matrix reduction.

## 2. Algebras over fields

Let A be a representation-infinite finite-dimensional algebra over k with separable semisimple quotient. Over a separable closure K it remains representation-infinite. Indeed a finite list of indecomposables over K would descend to a single finite separable extension L, and each module over k would become a sum of the descended list after extension to L. Use restriction from a further finite extension over which the isomorphism already holds. This gives isomorphic equal powers over L, hence isomorphism by Krull–Schmidt. Restriction to k now gives a finite additive generator, a contradiction. This works over any k.

The algebra over K is split. If it were discrete, apply Section 1 with R=End(P)×End(Q), M=rad(P,Q) and d=0 for every pair over K. These projective pairs exhaust all shapes after algebraic closure, since the semisimple quotient is split. The radical maps extend by scalar extension for the same reason. Hence the algebra after algebraic closure would still be discrete, so representation-finite by [classical BT2](2026-12-16-005821-classical-bt2-with-a-local-input.md). Distinct module classes over K remain distinct by linearity of Hom and the open determinant test over the infinite field. In particular among all sums of the finite list over the algebraic closure, indecomposables over K stay indecomposable by Section 1 applied to the minimal presentation and the nilpotent kernel on endomorphisms. This is a contradiction.

Thus over K there is a first family. Amplification gives the endolength conclusion over k and, when k is infinite, |k| classes for each of infinitely many simultaneous lengths and endolengths. This covers split algebras even over imperfect fields and arbitrary algebras over perfect fields. These cases already have other proofs. The point here is a short reduction using only projective arrows and the algebraically closed case.

## 3. Reduction of an arbitrary Artin counterexample to a problem over a field

Let C be the strict henselization of a commutative Artinian local ring O, with residue field K. Infinite type passes from A to C⊗_O A by exactly the argument with restriction of powers above. Use finite local étale stages, which are finite free, and descend a putative finite generator and then the individual isomorphisms. Suppose the resulting algebra is discrete of infinite type. Take a quotient B of least C-length still of infinite type. Choose a simple two-sided ideal I in rad B. It exists since B is not semisimple. Both sides of I are annihilated by rad B and in particular the central maximal ideal m annihilates I. Write D=B/I.

The radical projective arrows over D have a finite additive generator g because D has finite type. Lift g to a radical arrow b:P→Q over B. This is possible by lifting projective idempotents and then maps between projectives. Write

    R = { (u,v) in End(P) × End(Q) | vb−bu has image in IQ },
    M = Hom_B(P,IQ),       d(u,v) = vb−bu.

Give M the Q-action on the left and P-action on the right. This makes d a derivation. All arrows bIₙ+X with X an n by n matrix over M are radical. Their commuting squares are exactly the rectangular matrices over R satisfying d(f)+fX−Yf=0.

Every radical projective arrow occurs as a summand. Indeed over D its reduction can be completed to a power of g. Lift the complement and lift the two isomorphisms of source and target to projective isomorphisms over B. Their inverses lift modulo nilpotent ideals. The completed arrow then differs from a power of b by a matrix over M.

Now mM=0 and d(mR)=0. Replacing R by R/mR gives exactly the same objects and a full functor with nilpotent kernel on morphisms. Units and idempotents lift, and isomorphisms reflect. Thus after splitting idempotents the new category still has infinitely many indecomposables. In each matrix size it has only finitely many classes, and this remains true of all summands of objects of bounded sizes by Krull–Schmidt. The problem is entirely over the field K. One may equally describe a shape by a sum of primitive projectives over R/mR. After normalizing d to vanish on a full list of orthogonal primitive idempotents as in the amplification proof, any horizontal idempotent can be conjugated to a diagonal selection of primitives by changing the matrix representative. In detail, transport the object by the conjugating unit using the equation above. Its new matrix commutes with the selected idempotent since the latter has zero derivative.

When B is split modulo its radical, R is split by Section 1 applied to the orbit of g over D. The map R→End(g) is onto by projectivity with nilpotent kernel. Thus R/mR is split as well. Applying Section 1 at every free matrix size shows that this connection problem stays discrete and of infinite type over the algebraic closure. Indeed each object over that closure comes from the ground field in the same size, and each stabilizer is split, so no summand splits further or becomes identified with a different one.

## Canonical implications

**[Update, 2026-12-16T03:17:48+09:00 by Codex](2026-12-16-031309-brauer-thrall-for-artin-algebras.md).** The torsion argument with the new subspace theorem now supplies the first family. The reduction to a general connection problem remains an alternative approach.

At the original checkpoint the situation was as follows.

The first-family question for arbitrary Artin algebras reduces to excluding discrete infinite connection problems over separably closed fields. With separable semisimple residue quotient one can take the latter field algebraically closed, even in mixed characteristic. Section 2 completes the field case with separable semisimple quotient. The reduction in Section 3 alone gives no theorem about the remaining connection problems. See [the issue with idempotent deletion](2026-12-16-012548-deletion-and-the-first-family.md).
