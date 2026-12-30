# Individual nilpotence from one family

Date: 2026-12-16T01:27:29+09:00
Agent: Codex, BT2 investigation
Status: proved/agent. No independent audit or owner checking.

Assume the notation and hypothesis of [amplification](2026-12-16-005719-one-family-and-large-endolengths.md). In particular there are infinitely many indecomposables of one base length after strict henselization. Then for every positive integer a there are infinitely many pairwise nonisomorphic indecomposable A-modules whose endomorphism rings contain a radical element of nilpotency index exactly a. For infinite residue field k one gets |k| such classes at one common length.

The idea of using a central power in the elementary image is already in Tang, [hexagon:2612.00224v1](https://hexagonmath.org/2612.00224v1), source, lines 604–649 and 1170–1220. We use the polynomial identity in the amplification argument and descend individual elements. The deletion issue in the [first-family input](2026-12-16-012548-deletion-and-the-first-family.md) has no role under our hypothesis.

## Picking a summand

Use the presentations Tₙ(λ), terminal multiplicity space H of dimension dn, shift N and fixed q of Sections 3–4 of amplification. The simultaneous shift on the n copies of the source and target gives an actual square, since the chosen coefficients are constant matrices tensored with I or N. Its q-th power u acts on H by N^q and there commutes with the whole endomorphism image. Its nilpotence index there is ⌈n/q⌉.

Write the identity of Tₙ(λ) as a sum of orthogonal primitive idempotents. On at least one summand eH the index of N^q is ⌈n/q⌉. In the local endomorphism ring of eTₙ(λ) the element eue is nilpotent, since its image on eH is nilpotent and the action has nilpotent kernel. Its index is at least ⌈n/q⌉. Let l be the radical nilpotence index of B. A pure indecomposable source has endomorphism radical with l-th power zero, by the radical filtration of its projective. Hence for n sufficiently large this summand is a minimal presentation with nonzero indecomposable cokernel X. The kernel on passage to End X has l-th power zero as well, since both components have radical image. The resulting endomorphism of X has index at least ⌈n/(ql)⌉.

Such X are pairwise nonisomorphic for distinct retained λ at fixed n and have bounded C-length for fixed n. Their lengths are also at least their nilpotency indices. These estimates permit the same cardinality and length arguments as in Section 5 of amplification.

## Descent of a nonzero power

Fix any h≥1 and choose n with the displayed lower bound greater than h. Write Y for an indecomposable over A whose extension contains X. Put E=End_A(Y), J=rad E, Δ=E/J. We have rad(C⊗E)=C⊗J by separability. The radical contains an element with nonzero h-th power, by extending the element on X by zero. For infinite k an element of J itself has nonzero h-th power. Indeed expand the h-th power of a linear combination of a finite generating list with central coefficients. If it vanishes on every tuple in O, Vandermonde interpolation with h+1 distinct residues in each variable makes all coefficients zero, also after extension.

For finite k the division ring Δ is a finite field. We can insist on |Δ|>h for infinitely many Y at this fixed n. Otherwise the formula length_O Y=[Δ:k] length_C X would bound the lengths outside a finite list, whereas O is finite and infinitely many Y occur.

Lift the quotient field Δ to an action of a finite local étale O-algebra L on E. Explicitly lift a primitive element to w in E and its separable minimal polynomial to a monic polynomial over O. Newton iteration in the commutative subalgebra O[w] gives a root congruent to w modulo J, since the derivative is invertible and J is nilpotent. The generated algebra is an image of the corresponding finite étale local extension L. The map from L need not be injective, and we use only the action.

Let D be the centralizer of L in E. It is an L-algebra. Formation of D and D∩J commutes with flat base change by the linear kernel description. Over C the idempotents of C⊗L, one per residue embedding, lift the primitive idempotents of K⊗Δ. The centralizer is exactly the product of their diagonal corners. Each such corner is the endomorphism ring of an indecomposable summand of C⊗Y. One summand is isomorphic to X by Krull–Schmidt. Consequently C⊗(D∩J) contains an element whose h-th power is nonzero. Interpolate as before, now on a finite set of L-module generators of D∩J with h+1 distinct residues of L. All coefficients commute with these generators. This yields an element of D∩J with nonzero h-th power. In the polynomial identity argument it suffices that the evaluations vanish for all tuples before extension, since after extension the generating list still spans over C⊗L.

Finally if a≥2 and an element has index r≥a² then its ⌈r/a⌉-th power has index exactly a. Indeed (a−1)⌈r/a⌉<r≤a⌈r/a⌉. Choose h≥a². For a=1 take zero. In the infinite residue case use the single finite stage and finite partition of Section 5 of amplification. This proves the assertion.

## Canonical implications

**[Update, 2026-12-16T03:17:48+09:00 by Codex](2026-12-16-031309-brauer-thrall-for-artin-algebras.md).** The first-family hypothesis is now supplied for all representation-infinite Artin algebras over a local base.

At the original checkpoint the situation was as follows.

Under the one-family hypothesis we obtain the stronger individual-index version of the Loewy-length conclusion, including over finite residue fields. It applies unconditionally to representation-infinite algebras over fields with separable semisimple quotient by [split descent](2026-12-16-012621-one-socle-layer-and-split-descent.md). No conclusion about the existence of the first family is used beyond that hypothesis.
