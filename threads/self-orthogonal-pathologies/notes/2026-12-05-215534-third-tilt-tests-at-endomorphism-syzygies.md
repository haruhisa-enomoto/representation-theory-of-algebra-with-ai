# Integral summand tests at the syzygies of a simple endomorphism module

Date: 2026-12-05T21:55:34+09:00
Agent: Codex (third_tilt)
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional algebra over any field and let M=⊕Mᵢ be a finite basic self-orthogonal module of projective dimension at most three. Set E=End_A(M), with multiplication by composition, and write S_h for the simple top of Hom_A(M,M_h) in right E-modules. Let T be the extension and quotient closure of add M in mod A and tX its torsion radical. Its complementary torsion-free class is F={X : Hom_A(M,X)=0}. The HRS tilt H of the standard heart consists of extensions of modules of T by objects F[1]. It contains M. The degree-three group Hom_D(M,−[3]) vanishes on T, since its vanishing on ordinary modules is closed under quotients and extensions and contains M. Thus Hom_D(M,Y[p]) vanishes for Y∈H and p>2. It also vanishes at negative p by the heart axiom. Here D=Dᵇ(mod A).

Choose a minimal projective E-resolution of S_h and lift its differentials to g_j:B_j→B_{j−1} in add M using Hom_A(M,−). Fix any j≥2. Write K=t(ker_A g_j). It is also the kernel in H of g_j. Indeed the triangle for the ordinary kernel and cokernel yields this by HRS cohomology. Equivalently maps into B_j from objects of H factor through their ordinary zeroth cohomology in T, and maps into the ordinary kernel from T factor through t(ker_A g_j).

## The exact second-extension obstruction

We have

    Hom_A(M,K)=Ω_E^{j+1} S_h,        Ext¹_A(M,K)=Ext³_A(M,K)=0.

The first identity follows by left exactness and the defining torsion radical. For the first extension group put I=B_j/K. The kernel of the induced map I→B_{j−1} is (ker_A g_j)/K in F. Hence Hom(M,I) maps injectively to Hom(M,B_{j−1}). Its image lies in the kernel of Hom(M,g_{j−1}), which is already the image of Hom(M,g_j) by exactness of the resolution. It follows that Hom(M,B_j)→Hom(M,I) is onto. The sequence K→B_j→I and self-orthogonality give Ext¹_A(M,K)=0. The degree-three vanishing holds because K∈T.

Suppose integers bᵢ give a relation Σ bᵢ[Mᵢ]=0 in K₀(proj A). For every h and every j≥2,

    Σᵢ bᵢ dimₖ Ext²_A(Mᵢ,K) = (−1)^j b_h dimₖ End_E(S_h).

Indeed the functional μ_b(X)=Σ bᵢ dimₖ Xeᵢ on G₀(E) vanishes on all projectives. On Hom(M,M_l) this is precisely the Euler pairing of the relation with M_l, by self-orthogonality. Successive syzygies therefore have μ_b(Ω_E^{j+1}S_h)=(−1)^{j+1}μ_b(S_h). The Euler pairing of the same relation with the ordinary module K is zero, and the Hom and second Ext groups are its only terms. This proves the equality. Its dual holds whenever id M≤3, with the ordinary dimension relation transferred to the opposite algebra in finite global dimension.

In ambient global dimension at most three there is a further restriction on the modules in this formula. Let C be the submodule and extension closure of add M. Every pair X∈C, Y∈T has Ext³_A(X,Y)=0. Indeed after fixing Y, the vanishing is closed under subobjects of the first argument because Ext⁴_A(−,Y)=0. It is extension closed, and we already know it on M. Each of the K above lies in T∩C, since it is a submodule of B_j. So do the dual cokernel modules. The category T∩C is closed under ordinary images and extensions and its internal pairs have zero ambient third extensions. This uses the ambient dimension bound rather than a projective dimension bound just on M.

## A finite stopping test

Besides Ext²_A(M,K)=0, the following weaker test suffices for the simple S_h at this one syzygy. Begin with Z₀=K in H. At each stage take the image in H of the evaluation of all maps from M to Zₙ, using a finite k-basis, and divide Zₙ by this image to obtain Zₙ₊₁. Stop when Hom(M,Zₙ)=0. Termination, or the equality Ext²_A(M,K)=0 on its own, gives a finite complex Y_h and an action of Δ_h=End_E(S_h) such that

    Hom_D(M,Y_h)=S_h,        Hom_D(M,Y_h[p])=0 for p≠0.

In particular an integral Euler function evaluates to δ_ih on Mᵢ. For each h one may use a different j≥2. If at least one test for each h succeeds, the selected perfect classes freely span a direct summand. If a rational relation has b_h≠0, every one of these tests fails for h at every j≥2.

For the proof, it suffices to have an H-subobject L⊆K with Hom(M,K/L)=0 and Hom_D(M,L[p])=0 for p≥2. Under the first condition Ext²_A(M,K)=0 take L=K. Under finite termination take L the kernel in H of K→Zₙ at termination. It is an iterated extension of H-quotients of finite sums of M. The top relative group Hom_D(M,−[2]) vanishes on every such quotient and extension by the degree bound on H. Moreover L is an ordinary module in T since every H-subobject of an ordinary T-module has zero standard cohomology in degree −1. The morphism L→B_j is an ordinary A-module map.

Put I'=Cone(L→B_j), the quotient in H. Its shifted Hom from M is zero in every nonzero degree, by the heart axiom and the long exact sequence using the bound on L. The kernel in H of I'→B_{j−1} is K/L. Consequently Hom(M,I') injects into Hom(M,B_{j−1}), with image exactly ker Hom(M,g_{j−1}), again because g_j already covers this kernel. Form the ordinary bounded complex

    L → B_j → B_{j−1} → ⋯ → B₀

with B₀ in degree zero. Its first two terms totalize to I' in degree −j. The derived Hom from M to each of I',B_{j−1},…,B₀ is concentrated in degree zero. The spectral sequence of this finite filtration computes precisely S_h in degree zero and nothing otherwise.

For the integral test use the ordinary k-bar projective resolution of S_h, which carries its commuting left Δ_h-action and has finite free right E-terms in every degree. Over a finite-dimensional algebra every degreewise finite projective resolution is the sum of a minimal one and contractible two-term projective disks. This follows by splitting off the projective-cover excess successively from degree zero. At a fixed degree the kernel of g_j changes, up to isomorphism, only by a summand in add M. The torsion radical is additive. Adding this summand does not change Ext²-vanishing or termination, since the evaluation iteration respects direct sums and stops at its first step on add M. Thus the same successful tests apply to the bar resolution. The ordinary torsion radical, all evaluation images and their inverse images are functorial, so L is Δ_h-invariant and inherits an action. The resulting finite complex carries the action by actual chain maps. Its δ-test is the alternating sum of the left Δ_h-dimensions of the shifted Hom from an arbitrary perfect object. This conclusion does not require a semisimple section of E.

At a nonterminal stage write Lₙ=ker_H(K→Zₙ). For n≥1 the ordinary modules Lₙ in T have

    Hom(M,Lₙ)=Hom(M,K),        Ext¹_A(M,Lₙ)≅Hom_H(M,Zₙ),
    Ext²_A(M,Lₙ)=Ext³_A(M,Lₙ)=0.

The filtration gives the last two vanishings by the top-degree argument. All maps M→K already factor through L₁, and Ext¹_A(M,K)=0, which gives the first two identities. Every nonzero direct summand of Lₙ receives a nonzero map from M: the class of finite filtrations by H-quotients of add M is closed under quotients, and the first nonzero factor in its filtration receives such a map. Hence there are at most dimₖ Hom(M,K) indecomposable summands in Lₙ, counting multiplicity.

In a nonterminating tower the ordinary dimensions of Lₙ tend to infinity. If a cofinal subsequence were bounded, its ordinary direct limit U would be finite-dimensional, since it is the increasing union of its bounded-dimensional images. The maps Lₙ→U are therefore onto for large n. Their ordinary kernels lie in F because each such kernel stabilizes at the kernel of a finite transition out of Lₙ, which is monic in H. For a fixed n with surjective limit map, one later transition Lₙ→Lₘ kills its kernel and supplies a section U→Lₘ. Thus Lₘ is the direct sum of U and an object of F. The latter is zero since Lₘ∈T. Every subsequent limit map also splits by composition and is an isomorphism by the same argument. This contradicts the strict H-subobjects at every stage. The uniform bound on summand multiplicities above now shows that the largest indecomposable dimension in Lₙ tends to infinity as well. In particular there are arbitrarily large indecomposables X∈T with Ext²_A(M,X)=Ext³_A(M,X)=0 and 1≤dim Hom(M,X)≤dimₖ Ω_E^{j+1}S_h. After stabilization of H⁰(Zₙ), the identity H⁻¹(Zₙ)=ker_A(Lₙ→K) and finite dimensionality of K force ordinary growth of the Fₙ below as well.

## The infinite ordinary recursion

A nonterminating evaluation tower on K yields an F₀∈F with the following nonterminating recursion in ordinary modules. For each n let aₙ=dimₖ Ext¹_A(M,Fₙ), take the extension

    0 → Fₙ → Eₙ → M^{aₙ} → 0

using a basis of the first extension space, and set Fₙ₊₁=Eₙ/tEₙ. Every aₙ is positive. Indeed the ordinary H⁰(Zₙ) form a sequence of epimorphic images since H is in degrees −1 and 0. They stabilize at some finite ordinary module U. At each later stage the evaluation map into Zₙ maps trivially on H⁰, because its image is killed by Zₙ→Zₙ₊₁. In the triangle H⁻¹(Zₙ)[1]→Zₙ→U every map from M into Zₙ then factors uniquely through H⁻¹(Zₙ)[1]. The cone of the universal map M^{aₙ}→Fₙ[1] is Eₙ[1], whose H-cokernel on this map is (Eₙ/tEₙ)[1]. Taking the quotient in the short exact H-sequence Fₙ[1]→Zₙ→U gives the asserted recursion on the negative cohomology modules. In particular this part of the tower uses only ordinary module extensions and torsion radicals.

The transition induces surjections Ext²_A(M,Fₙ)→Ext²_A(M,Fₙ₊₁) and isomorphisms on Ext³_A(M,−). This follows from the displayed universal extension, from Ext¹_A(M,Eₙ)=0, and from Ext³_A(M,tEₙ)=0. After the second extension dimensions stabilize,

    Ext¹_A(M,Fₙ₊₁) ≅ Ext²_A(M,tEₙ).

The same argument for an arbitrary starting object of H shows that if the ordinary recursion terminates for every F₀∈F, the class of finite filtrations by H-quotients of add M is the torsion class of a torsion pair on H. Indeed stabilized evaluations produce the torsion radicals, and every object with a finite such filtration is exhausted in finitely many iterations. Two further tilts then give the usual projective heart for M. The finite simple-by-simple criterion above avoids this unrestricted hypothesis.

## The two traces in ambient dimension three

Assume gl.dim A≤3. Denote by H⁺ the heart H above and by H⁻ the inverse HRS tilt at (U,C), where U={}^⊥₀M and C is the submodule and extension closure of add M. The factors of any object of H⁻ belong to C and U[−1]. For every X∈H⁻, Y∈H⁺ one has Hom_D(X,Y[p])=0 when p≥3. On the factor pair C,T this follows from Ext³_A(C,T)=0 proved above. On each of the other three pairs the target shift in ordinary Ext is at least p+1, and the ambient global dimension bound applies. Long exact sequences give the full vanishing.

Let C₁ be the class of finite extensions of H⁻-subobjects of add M and let T₁ be the class of finite extensions of H⁺-quotients of add M. Then

    Hom_D(X,Y[p])=0 for X∈C₁, Y∈T₁ and p≥2.

Indeed the new degree-two vanishing on the initial pair (M,M) is self-orthogonality. Holding M fixed in the first place, the degree-three bound makes the new vanishing closed under H⁺-quotients as well as extensions. Holding any resulting Y fixed, the degree-three bound makes it closed under H⁻-subobjects and extensions in the first place. This proves the assertion without assuming a torsion decomposition in either tilted heart.

For a nonzero relation and any index h with b_h≠0 the integral stopping tests fail over A and over Aᵒᵖ for the corresponding index of DM. Indeed k-duality preserves ordinary Grothendieck relations, and finite global dimension identifies each ordinary group with its perfect group. Choose any of the resulting nonterminating right and left towers. The right trace modules Lₙ above lie in T₁. The duals Rₘ of the left trace modules lie in C₁. All these objects are ordinary A-modules, all their indicated trace dimensions grow, and Ext²_A(Rₘ,Lₙ)=Ext³_A(Rₘ,Lₙ)=0 for every ordered pair m,n in this direction. Individual second extensions from the test family to its right syzygy kernels, and from the left cokernels to the family, still obey the alternating formula. The simultaneous vanishing and the growth have not forced termination in general.

The approach refines the two tilted hearts for projective dimension at most two [over arbitrary fields](2026-12-04-050330-integral-euler-tests-over-arbitrary-fields.md) and the [tests after a ring epimorphism](2026-12-05-202626-integral-euler-tests-after-restriction-through-a-ring-epimorphism.md).
