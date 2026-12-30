# Codimension-two tests over local products with radical cube zero

Date: 2026-11-18T16:32:05+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

**Theorem.** In the [one-point coextension formulation](2026-11-18-161954-the-marked-projective-quotient-and-its-stabilizer-compute-the-lower-boundary.md#the-ordinary-modules-and-the-faithful-quotient), every mark of dimension at most two gives finite detection over every field if the geometric coefficient algebra is a product of split local factors each of which is commutative or has radical cube zero. The factors with radical cube zero may be noncommutative with arbitrarily many generators and relations.

There is also an obstruction in a local coefficient of arbitrary Loewy length. In a faithful geometric split local failure write the regular cyclic quotient W=L/C using its marked generator q and set Δ=L/LC. Then C is a nonzero right ideal in rad L, and the square-zero operator j of the mark survives in Δ. Its principal ideal in Δ is a radical power of order n≥2 comparable with every left ideal. If m≥1 is the last nonzero power of C, then (rad L)ⁿ⁺ᵐ≠0. In particular a local failure needs geometric Loewy length at least four.

## The quotient on which the coefficient is regular

Work geometrically in a faithful failed test. An algebra quotient preserves the product of split local factors and the stated alternatives on each surviving factor. By the [two-dimensional stabilizer reduction](2026-11-18-162035-a-faithful-two-dimensional-mark-has-one-square-zero-operator-and-one-flag.md#the-square-zero-operator-in-codimension-two) the marking is Q=span(q,qj) with j²=0. In a product of split local algebras j is radical. As in the [ordinary socle test](2026-11-18-162806-codimension-two-finite-detection-for-all-commutative-coefficient-algebras.md#obtaining-a-regularly-generated-coefficient), every surviving simple occurs in the regular left socle, q sees it, and surplus on its socle coefficient would give a finite witness. Thus q gives a cyclic quotient W=L/C and is an isomorphism on tops. The right ideal C lies in R=rad L. Faithfulness gives

    c∈C and jc∈C   imply   c=0.

Decompose C=⊕ C_i by the central factor idempotents and write j_i for the components of j. A coextension attachment now amounts to a linear map p:Y→V on the old L-module that kills CY, since (L/C)⊗_L Y=Y/CY. Joint injectivity tests p and pj.

The ideal LC is two-sided, since C is a right ideal. Restrict the old modules to Δ=L/LC. Their attachments are unrestricted linear maps, with marked operators 1 and j̄, the image of j in Δ. Restrict the old target S to its submodule S[LC] and keep its sink and the restricted attachment. Every old map from a Δ-module to S lands in S[LC], so a finite witness for this restricted target is a finite witness in the original problem. The [pencil of cyclic quotients](2026-11-18-162806-codimension-two-finite-detection-for-all-commutative-coefficient-algebras.md#a-pencil-of-cyclic-witnesses) therefore forces the principal left ideal of j̄_i to be comparable with every left ideal of Δ_i=L_i/L_i C_i in each factor where j̄_i≠0. This use of the pencil requires only the absence of a finite witness in the original problem.

If C_i≠0, choose b≠0 in its last nonzero power C_iᵐ. Then C_i b=0, but j_i b≠0 by faithfulness. Thus j_i∉L_i C_i and j̄_i survives. In a commutative factor faithfulness forces C_i=0 directly because j_i C_i⊆C_i.

## Degree one in the regular quotient

Let C_i≠0 and suppose j̄_i is nonzero modulo (rad Δ_i)². Comparability gives Δ_i j̄_i=rad Δ_i by the [principal ideal argument](2026-11-18-162806-codimension-two-finite-detection-for-all-commutative-coefficient-algebras.md#the-local-quotients-where-j-survives). The radical is generated modulo its square by j̄_i. Hence Δ_i is generated as a k-algebra by j̄_i, by lifting each successive radical layer, and j̄_i²=0 gives the dual numbers.

Put E_i=k·1_i+C_i, a split local algebra. Since L_i/L_i C_i has basis 1̄_i,j̄_i, right-module Nakayama gives L_i=E_i+j_i E_i. The sum is direct and j_i freely generates the second summand on the right. Indeed if j_i(α1_i+c)∈E_i it belongs to C_i. For α≠0 the right factor is a unit, forcing j_i∈C_i, which contradicts j̄_i≠0. For α=0 faithfulness gives c=0.

In a single split local factor this excludes arbitrary failures in degree one, without a Loewy-length condition. Retract the sink along p on ker j, obtaining a quotient witness with surjective p and with U=ker p complementary to ker j. The algebra k+C preserves U, because CY⊂U. If Y/LU is nonzero, take a simple old quotient of Y/LU with identity attachment. It is a quotient of the witness since p is onto and the old map kills U. Otherwise Y=LU=U+jU. This sum is direct since j acts injectively on U and kills jU. The evaluation map L⊗_(k+C) U→Y is therefore an isomorphism, using the free right basis 1,j just proved. Choose a simple quotient U→k as a left (k+C)-module. It induces a quotient of old modules Y→Δ taking U onto k·1̄. On sinks this gives the quotient map Y/U→Δ/k·1̄. The resulting finite triple is admissible since j̄≠0. Every quotient witness here retains outgoing Hom vanishing by precomposition.

In a local failure C≠0 by the [regularly generated local theorem](2026-11-18-162806-codimension-two-finite-detection-for-all-commutative-coefficient-algebras.md#removing-summands-killed-by-the-mark-and-lifting-the-remaining-types). Thus the comparable ideal of j̄ has radical order n≥2, and equals (rad Δ)ⁿ by the principal ideal argument. Write j as an element of Rⁿ plus one of LC. For b∈Cᵐ as above this gives 0≠jb∈RⁿCᵐ⊆Rⁿ⁺ᵐ. This proves the asserted local obstruction.

## The noncommutative factors of radical cube zero

In a surviving factor with R_i³=0 and C_i≠0, the ideal C_i has zero intersection with R_i², since j_i kills R_i² and acts injectively on C_i. In particular C_i R_i⊆C_i∩R_i²=0. Also j_i∉C_i+R_i² since that space kills C_i on the left, whereas j_i is injective on C_i. As L_i C_i⊆C_i+R_i², the image j̄_i has degree one in Δ_i. The preceding calculation now gives the full multiplication table on the basis

    1_i,   j_i,   a₁,…,a_r,   j_i a₁,…,j_i a_r

for any basis a₁,…,a_r of C_i. The only nonzero products between radical basis elements are the listed j_i a_h. This follows from C_i R_i=0 and j_i²=0. Unlike the single-factor argument, the product problem has a common scalar sink, so finite detection requires allowing simultaneous attachments on all these factors.

For a finite admissible old module Y_i on this factor put B_i=im j_i, K_i=ker j_i and U_i=C_iY_i. One has B_i⊆K_i and U_i∩K_i=0, because the attachment kills U_i and is injective on the kernel of the full j. Choose the flag B_i⊆K_i, the isomorphism Y_i/K_i→B_i specifying j_i, and a subspace U_i disjoint from K_i. Each a_h acts by an arbitrary map Y_i/(U_i+B_i)→U_i. Their images must span U_i, an open condition. Conversely this gives exactly the old operators of these shapes and satisfies the displayed multiplication table. These choices have smooth parameter spaces over an arithmetic base: a flag variety, an open Grassmannian condition, an isomorphism bundle and the spanning open in a vector bundle. Shapes with some zero subspaces require the same construction.

## Coupling the factors at the common sink

For C_i=0 the comparison in Δ_i=L_i gives the local Frobenius quotient list from the [regular-coefficient theorem](2026-11-18-162806-codimension-two-finite-detection-for-all-commutative-coefficient-algebras.md#the-local-quotients-where-j-survives) when j_i≠0. If j_i=0 the whole old module is killed by the mark. Spread the finite target, the marked coefficient, and the [numerical overlap certificates](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion) over a finite-type integral arithmetic base. For C_i≠0 use the displayed multiplication table and the quotient by the span of the a_h as the mixed module. For the regular factors spread the radical powers and Frobenius pairings on the finite list of quotients. One localization retains these conditions in all dimensions.

On any remaining geometric closed fibre choose a finite witness supplied by the finite-field theorem and numerical overlap, and normalize its sink by retraction along p on ker j. If jY=0 an ordinary simple quotient with identity attachment suffices. Otherwise remove from the C_i=0 factors the direct summands killed by j_i, leaving the other factors in full. This deletes a direct summand Z of the entire old module killed by j. The projection of ker p to Y/Z still meets ker j trivially, since jZ=0 and jY lies in the retained direct summand. As in the [quotient argument](2026-11-18-162806-codimension-two-finite-detection-for-all-commutative-coefficient-algebras.md#removing-summands-killed-by-the-mark-and-lifting-the-remaining-types), dividing the sink by the image of Z gives an admissible nonzero quotient witness and preserves outgoing vanishing. The retained regular factors now use only the finite quotient lists.

For this particular witness fix its dimensions, shapes and multiplicities. Take the product of the flag parameter spaces for C_i≠0 and the fixed old sums on the regular factors. For the common sink allow an arbitrary linear map out of the direct sum of the Y_i/U_i, taking U_i=0 on regular factors. This is a vector bundle and allows the required coupling between different old factors. The two Hom vanishings give an open subset. Its image on the arithmetic base is open and contains the chosen closed point, hence also the generic point. The ordinary simple quotient case is covered by the same fixed-simple construction. This contradicts the absence of a geometric finite witness and proves the theorem over every field by scalar descent.

## Canonical implications

A codimension-two counterexample cannot have a geometric coefficient assembled from local factors of Loewy length at most three, even with arbitrarily many loops. In a split local faithful failure the regular quotient by the cyclic coefficient kernel must instead have the distinguished operator at radical order at least two, with at least one further radical layer in the original algebra.
