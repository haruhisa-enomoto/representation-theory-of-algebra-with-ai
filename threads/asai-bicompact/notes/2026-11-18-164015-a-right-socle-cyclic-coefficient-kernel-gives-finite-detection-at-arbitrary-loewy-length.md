# A right socle cyclic coefficient kernel gives finite detection at arbitrary Loewy length

Date: 2026-11-18T16:40:15+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

**Theorem.** In the one-point coextension test over every field, suppose geometrically that L is split local, W=qL=L/C is cyclic with q corresponding to 1̄, and the mark is Q=span(q,qj), j²=0. If C rad L=0, finite detection holds for every target, without a Loewy-length bound on L. Consequently in a faithful split local codimension-two failure the summand C in the decomposition rad L=C⊕ker(j|L) must have nonzero right radical action.

## Reducing the given cyclic coefficient

Write R=rad L. An attachment on an old Y is a linear map p:Y→V killing CY; joint injectivity is the condition that p be injective on ker(j|Y). If c∈C and jc∈C then every admissible Y is annihilated by c: both p(cy) and p(jcy) vanish. The same holds for the target. These c form a right ideal, so we may divide L by the two-sided ideal they generate. Take the image C′ of C in the new old algebra and keep the new mixed module cyclic with kernel C′. Every original admissible triple factors through these data, and the attachments, maps and two tests on those triples are unchanged. Conversely a triple on the quotient inflates. The right socle condition on C persists. Iterate until c∈C and jc∈C imply c=0. If the mark drops to dimension at most one, the [hyperplane and invariant cases](../CLAIMS.md#124-every-fixed-hyperplane-gives-a-finite-witness-on-a-simple-coefficient-module) suffice. This argument retains the specified form of the coefficient throughout.

Assume a geometric failure on the reduced data. The old regular module with identity attachment now passes the incoming test. If C=0 the [regularly generated local theorem](2026-11-18-162806-codimension-two-finite-detection-for-all-commutative-coefficient-algebras.md#removing-summands-killed-by-the-mark-and-lifting-the-remaining-types) suffices. Otherwise C⊂R, C²=0, and P=LC satisfies PR=0. The projective [single-pencil bound](2026-11-18-163918-a-single-projective-pencil-bounds-the-uncontrolled-evaluations-in-every-marking-dimension.md#a-finite-old-module-and-varying-sink-relations) applies using only the incoming vanishing on the regular projective. It gives jL=k j+jC. The regular quotient Δ=L/P retains j₀, the nonzero image of j, because PC=0 and j acts injectively on C. An incomparable principal ideal in Δ would give a finite [cyclic pencil witness](2026-11-18-162806-codimension-two-finite-detection-for-all-commutative-coefficient-algebras.md#a-pencil-of-cyclic-witnesses) for the target restricted to its old submodule killed by P, hence for the original tests. As in the [regular socle calculation](2026-11-18-163918-a-single-projective-pencil-bounds-the-uncontrolled-evaluations-in-every-marking-dimension.md#the-split-radical-and-the-regular-quotient-socle), Δ is split local Frobenius with two-sided socle k j₀.

## Splitting off the coefficient kernel ideal

The product map Δ⊗_k C→P is onto and is injective on the socle k j₀⊗C, since c↦jc is injective. Thus P is free as a left Δ-module. The radical R is also a left Δ-module by PR=0. As a sum of regular injectives P splits from R, giving a Δ-linear section s:rad Δ→R. For x,y∈rad Δ we have s(x)s(y)=s(xy), since the quotient action of x on R is left multiplication by s(x). Adding the identity gives an algebra section Δ→L. We obtain

    L = Δ ⋉ (Δ⊗_k C),

with zero right radical action on the second summand and the original C identified with 1⊗C. Write j=s(j₀)+u with u∈P.

In a finite admissible old module Y, put D=CY. This lies in ker p and j acts injectively on it. On D the operator j is the section lift of j₀, since PD=0. The map Δ⊗D→Y is injective on its socle, hence is an embedding, and its image splits over Δ. Split further regular summands off its complement while the socle j₀ acts nontrivially there. A vector seeing that socle generates an embedded regular Δ which is injective. This gives a decomposition over Δ

    Y = (Δ⊗D) ⊕ Δᵃ ⊕ Z,                    j₀ Z=0.

Every c∈C maps Y into D and kills the entire first summand and (rad Δ)Y. Its remaining actions are arbitrary linear maps from the top of Δᵃ⊕Z into D with jointly spanning images. The split multiplication shows that these are the full relations.

## Passing to the top of the remaining summand

Normalize the attachment of a finite witness by retracting along p on ker j, and write B=ker p for its new kernel. It is complementary to ker j and the new sink identifies with Y/B. Put Z₁=(rad Δ)Z. This is an L-submodule, since it is Δ-stable and C kills it. Also jZ₁=0. Most importantly,

    jY ⊂ (Δ⊗D)⊕Δᵃ.

Indeed the section part s(j₀) kills Z and the correction u∈P lands in ΔD. Thus Z₁∩jY=0. In the quotient Y/Z₁ the image B′ of B still meets ker j trivially: if jb∈Z₁ for b∈B then jb=0, forcing b=0. Quotient the old space by Z₁ and the sink by p(Z₁). This gives an admissible quotient witness, with outgoing vanishing by precomposition. It is nonzero: for jY≠0 the image jY survives, and for jY=0 one may take any simple quotient with identity attachment after normalization. The otherwise unrestricted summand Z has therefore been replaced by its semisimple top. This needs no representation-type or lifting hypothesis on Δ/soc Δ.

## Arithmetic detection

Spread the split product description, the radical and socle of Δ, a nonsingular Frobenius form, the fixed j, and the finite target. Keep the one-dimensional socle spanned by j₀ by inverting the form determinant, keeping the split local quotient, j₀≠0 and the radical annihilation on j₀. Spread the [numerical overlap certificates](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion) for the putative failure. They give a finite common orthogonal on every remaining geometric closed fibre. The normalization and quotient just proved reduce its Δ-module to Δ⊗D, a further sum of regular modules, and a sum of simples. For its fixed multiplicities use those modules over the base and allow arbitrary C-actions from the top of the latter two summands into D, imposing joint spanning. Add an arbitrary attachment Y/D→V. This is an open in a vector bundle, with the full Hom vanishings again open. The image of the witness locus on the base is open and contains the chosen closed point. It supplies a finite geometric generic witness, a contradiction. Finite scalar descent proves the original assertion.

## Canonical implications

A split local failure requires both a nontrivial right-ideal decomposition of the radical and nontrivial right radical action on its cyclic coefficient kernel. If that kernel is semisimple on the right, its left span splits freely over the regular quotient and only simple or regular quotient modules are needed in arithmetic witnesses.
