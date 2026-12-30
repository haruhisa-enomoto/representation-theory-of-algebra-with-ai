# Infinite Cohen–Macaulay dominant dimension without a Gorenstein order

Date: 2026-12-16T22:37:11+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check. The input is [claim 1](../CLAIMS.md#1-an-integral-scalar-arc-witness-over-every-field), at the same evidence level.

Requested in the integral ARC paper discussion on 2026-12-16, “Good. First, make order application rigorous.” This supplies the application left open in §6 of the blueprint.

## Statement

Let R be a nonzero commutative Noetherian Cohen–Macaulay local ring with canonical module K. An R-order is a module-finite R-algebra maximal Cohen–Macaulay over R. Write CM(B) for finite right B-modules maximal Cohen–Macaulay over R, with the usual short exact sequences among them. Put ω_B = Hom_R(B,K).

**Theorem.** There is one finite free ℤ-algebra Γ with the following property. Take

    C = R                  if R is Gorenstein,
    C = R ⋉ K              otherwise,
    B = C ⊗_ℤ Γ.

Then B is an R-order. The right and left regular modules admit coresolutions in CM by modules that are both projective and CM-injective. The canonical bimodule ω_B has infinite projective dimension on both sides. If B is semiperfect, in particular if R is complete, then

    CM-domdim(B) = CM-domdim(Bᵒᵖ) = ∞,

and B is not a Gorenstein order. Thus Esentepe's Cohen–Macaulay Nakayama conjecture fails over **every complete Cohen–Macaulay local base with canonical module**. Over a complete Gorenstein local ring, including ℤₚ, the counterexample is already finite free over the given base. The distinction is necessary. Over a non-Gorenstein local base as above, no nonzero finite free order can have a nonzero projective CM-injective module.

The statement uses no generic semisimplicity hypothesis. It concerns CM-injectivity. Even for a DVR this differs from ordinary injectivity.

## Conventions and sources

See Ö. Esentepe, [*A Note on the Global Dimension of Shifted Orders*](https://doi.org/10.1007/s10468-023-10229-7), published §2.3, [arXiv:2107.10149v2](https://arxiv.org/pdf/2107.10149v2#page=7), §§2–3. In the checked source `references/items/arxiv/2107.10149v2/source/cmdomdim.tex`, see lines 145, 181–206 for sides, orders and canonical duality, 225–235 for semiperfectness and minimal coresolutions, and 292 for the conjecture. In particular the target is projectivity of ω_B. The proof below does not use a comparison of minimal resolutions across a parameter quotient.

Write D = Hom_R(−,K). Canonical duality is an exact contravariant equivalence between CM(B) and CM(Bᵒᵖ), with biduality given by evaluation. It exchanges finite projectives and CM-injectives. Indeed the B-projectives give enough projectives by the depth lemma, and applying D gives enough injectives, precisely add ω_B. We use the same facts for R itself, in particular End_R(K) = R via multiplication. Here add denotes direct summands of finite direct sums.

The field construction is Claude Fable 5.2’s [symmetric endomorphism algebra argument, Theorem 2](2026-12-08-194058-one-diagram-of-the-algebras-that-refute-the-nakayama-tachikawa-and-auslander-reiten-conjectures.md). The points requiring care for orders are the dual, the cokernels in the coresolution, and minimality.

## 1. Choosing the coefficients

Both choices of C are commutative local and maximal Cohen–Macaulay over R. They have a C-linear isomorphism

    C ≅ Hom_R(C,K).

For C = R choose K ≅ R. In the other case the product in R ⋉ K is (r,u)(s,v) = (rs,rv+su). Pair the two elements by rv+su. The adjoint sends (r,u) to (u,r) in K ⊕ End_R(K) and is C-linear by associativity. This is the classical canonical-module idealization, cf. [Fossum–Foxby–Griffith–Reiten (1975), (3.7)](https://www.numdam.org/item/PMIHES_1975__45__193_0.pdf#page=12). Only the displayed pairing is needed.

It follows by adjunction that on C-modules D identifies naturally with Hom_C(−,C), compatibly with additional algebra actions. In particular C-free finite modules and their duals are maximal Cohen–Macaulay over R. We will work throughout in the CM category **over R**.

## 2. A symmetric order and its generator

Use the [integral symmetric transfer](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md#symmetric-transfer-and-its-converse) of claim 1. Let Σ be its finite free symmetric ℤ-algebra and S its right augmentation line. Set

    Γ = End_Σ(Σ ⊕ S),
    A = C ⊗_ℤ Σ,       L = C ⊗_ℤ S,       V = A ⊕ L.

Use composition in endomorphism rings. A is symmetric over C, hence DA ≅ A as bimodules by §1. We have

    B = C ⊗_ℤ Γ ≅ End_A(V).

Indeed the four integral blocks are Σ, S, Hom_Σ(S,Σ) ≅ Hom_ℤ(S,ℤ), and End_Σ(S) = ℤ. The identification for maps into Σ uses the symmetrizing form and the coinduction adjunction. These descriptions persist over C, so the canonical base change map is an isomorphism on every block and respects multiplication. This proves finite freeness over C and the order assertion over R.

By the integral input, L is nonprojective and Extⁱ_A(L,L) = 0 for i > 0. Since A ≅ DA is CM-injective and L is maximal Cohen–Macaulay over R, Extⁱ_A(L,A) = 0 for i > 0. Ordinary Ext out of a CM module agrees with Ext in CM here, since all syzygies in a projective resolution with finitely generated terms are CM by the depth lemma. Consequently

    Extⁱ_A(V,V) = 0    for i > 0.

Let e in B project onto A. We have Be ≅ V and eB ≅ Hom_A(V,A) ≅ DV, with the B-actions by postcomposition and precomposition respectively. In particular eB ≅ D(Be) and Be ≅ D(eB) are projective and CM-injective on their respective sides. Also

    BeB ≠ B.                                                        (1)

Otherwise the identity of V would factor through a finite sum of copies of A, making L projective.

## 3. The coresolution and minimality

Take a projective resolution of the left A-module DV with finitely generated terms. All its syzygies are CM over R. Dualizing gives a CM-injective coresolution

    0 → V → I⁰ → I¹ → ⋯

with Iʲ in add DA = add A. Applying Hom_A(V,−) gives

    0 → B → J⁰ → J¹ → ⋯,       Jʲ = Hom_A(V,Iʲ) in add(eB).          (2)

This is exact by the self-Ext vanishing in §2. To see that it is a coresolution **in CM**, write Zʲ for the kernel at Jʲ. For d = dim R the depth lemma gives

    depth Zʲ ≥ min(d, 1 + depth Zʲ⁺¹).

Iterating d times proves every Zʲ is CM, with depth of zero taken as infinity. This avoids assuming that submodules of CM modules are CM. On the left, apply Hom_A(−,V) to a projective resolution with finitely generated terms of V. The same self-Ext vanishing and depth argument give the left version of (2) with terms in add(Be).

Suppose now B is semiperfect. Dualizing (2) gives a projective resolution of the left module ω_B with terms in add(Be). Its minimal projective resolution is a degreewise summand. Indeed lift the identity in both directions between the resolutions. Their composite on the minimal resolution is homotopic to the identity and hence is the identity modulo the Jacobson radical in each degree, since minimal differentials have radical image. Nakayama's lemma and finite generation over the Noetherian ring R make the composite invertible in each degree. Dualizing the minimal resolution gives the minimal CM-injective coresolution, since canonical duality takes projective covers to CM-injective envelopes. Its terms therefore still belong to add(eB). The same proof applies on the left. This proves infinite CM-dominant dimension. If R is complete then B is semiperfect, as for any module-finite algebra over a complete local ring.

## 4. Why the canonical module has infinite projective dimension

No semiperfectness is needed here. If the left projective dimension of ω_B were finite, a sufficiently high syzygy in the dual of (2) would be projective. It is a quotient of a term in add(Be), hence a summand of that term. Truncate there and dualize back. This gives a **finite** coresolution of the right regular module with all terms in add(eB). Starting at the right end, each surjection onto a projective splits. Thus B belongs to add(eB), contradicting (1). Indeed tensor the retraction over B with B/BeB. This kills eB but sends B to the nonzero module B/BeB. The opposite coresolution gives the other side. In particular ω_B cannot be projective.

Finally let H be any finite free R-order. A nonzero projective CM-injective in CM(H) would be free of positive rank over the local base R and a summand of a finite sum of copies of Hom_R(H,K). Thus R would be a summand of some Kⁿ. Applying D would make K a summand of Rⁿ, forcing R Gorenstein. This explains exactly why the second choice of C in §1 is useful.

## Canonical implications

The order application in the paper plan is now proved at the evidence level of the integral symmetric example. The new statement concerns the order conjecture and leaves the general research pause in force.
