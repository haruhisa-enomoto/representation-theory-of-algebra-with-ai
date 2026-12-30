# Finite projective-dimension targets from a torsion class of the top regular Ext

Date: 2026-12-04T23:01:05+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

No field restriction. Modules may have arbitrary dimension unless finiteness is specified.

Let A be a finite-dimensional algebra with n=id(_A A)=pd(DA_A)≥2 finite. Set

    V=Extⁿ_(right A)(DA,A),      C=End_A(V)ᵒᵖ,       L=C⊗_A DA.

Left modules Hom_A(V,Y) carry a left C-action by precomposition, restricting to the usual left A-action by the right action on V. Thus C is an A-algebra for the indicated tensor. Equivalently C is the stable endomorphism algebra of the penultimate right syzygy of DA. Write T for the smallest torsion class of finite left C-modules containing L. The hypothesis below is that T=Fac U for some finite C-module U, where Fac means quotients of finite direct sums. In particular it holds for τ-tilting finite C, including C of finite representation type. The τ-tilting finite implication is Theorem 3.8 of Demonet, Iyama and Jasso, using the finite-generator description of functorially finite torsion classes. [Demonet, Iyama and Jasso, version 6](https://arxiv.org/abs/1503.00285v6)

**Theorem.** Suppose T=Fac U. For every left Y with pd Y≤n, its penultimate syzygy Ωⁿ⁻¹Y, after taking a direct sum with a projective, is a directed union of finite modules of projective dimension at most one. Consequently Ωⁿ⁻²Y is a filtered colimit of finite modules of projective dimension at most two. In particular, if n=2, the left modules of finite projective dimension are exactly the filtered colimits of finite left modules of projective dimension at most two. Every finite submodule of any left module of finite Gorenstein flat dimension then embeds in a finite left module of projective dimension at most two.

If C has finite representation type, Ωⁿ⁻¹Y itself is a direct sum of modules from a fixed finite list of finite modules of projective dimension at most one, independent of Y.

### Saturating finite submodules of the top homology

Take a projective resolution of Y of length n, allowing zero projectives. Write d:P_n→P_(n−1) for its monic last map. On arbitrary left projectives the Nakayama equivalence ν=DA⊗_A− takes sums of indecomposable finite projectives to sums of indecomposable finite injectives. Its inverse on all injectives is ν⁻¹=Hom_A(DA,−). Both claims follow from the finite additive equivalence because injectives over an Artin algebra decompose into finite injectives and DA is finitely presented.

The ordinary kernel H of νd is Tor_n^A(DA,Y)=Hom_A(V,Y). The second equality follows from the finite right projective resolution of DA by identifying its last tensor kernel with Hom out of the cokernel of the dual differential. It respects the A-action and identifies the C-action by precomposition, as in the [top Ext calculation](2026-12-04-212923-big-and-little-finitistic-dimensions-on-the-finite-side.md). Applying the left exact ν⁻¹ to the injective copresentation

    0 → H → νP_n → νP_(n−1)

shows Hom_A(DA,H)=0 because ν⁻¹νd=d is monic. By induction–restriction adjunction this says Hom_C(L,H)=0. The finite modules M with Hom_C(M,H)=0 form a torsion class containing L, so Hom_C(U,H)=0.

For each finite C-submodule F⊂H there is a finite C-submodule F′⊃F such that Hom_C(U,H/F′)=0. Indeed, Hom_C(U,H/F) embeds in the finite space Ext¹_C(U,F). The sum W of the images of all maps U→H/F is therefore finite and belongs to Fac U. Put F′ equal to its preimage. If a map U→H/F′ had nonzero image W′, its preimage W″ in H/F would be an extension of W′ by W. Both are finite and belong to Fac U. The finite module W″ would then belong to Fac U by extension closure, contrary to the definition of W as the trace. This proves the assertion. These F′ form a cofinal directed set by applying the assertion to sums of finite submodules. Since L∈Fac U, we have Hom_A(DA,H/F′)=0. Also Hom_A(DA,F′)=0 by the embedding in H.

### Returning to a projective resolution

Use the functorial left injective copresentation

    0→X→I(X)→I(I(X)/X),       I(X)=Hom_k(A,X).

The natural map sends x to a↦ax. Both injective-term functors are exact, commute with filtered colimits and take an exact sequence to a split exact sequence in each term. Put G(X) equal to the cokernel after applying Hom_A(DA,−) to the two injectives. It commutes with filtered colimits, and the kernel of the map between its two projective terms is Hom_A(DA,X). The snake lemma for F′→H→H/F′ gives

    Hom_A(DA,H/F′) → G(F′) → G(H).

Thus G(H) is the directed union of the finite submodules G(F′). Their projective dimensions are at most one since Hom_A(DA,F′)=0.

For any injective copresentation 0→H→J⁰→J¹, the two injectives and their map split as a minimal copresentation of H, an identity I→I, and 0→I′. To see this, split off the injective envelope E(H) in J⁰. The complementary injective maps monomorphically into J¹ and its image is disjoint from the image of E(H). Extend the projection onto that complementary image across J¹ to split it off while retaining the image of E(H) in the kernel of the projection. Finally split off the injective envelope of E(H)/H in the remaining term. This works in arbitrary cardinality. Applying ν⁻¹ shows that the two cokernels obtained from any two copresentations of H are isomorphic after adding projectives. For the original copresentation the cokernel is K=Ωⁿ⁻¹Y. Thus, for some projectives P,Q,

    K⊕P ≅ G(H)⊕Q.

The right side is a directed union of finite submodules of pd≤1. If C has finite representation type, H is a direct sum of a fixed finite list of finite restricted C-modules. Its minimal injective copresentation is the direct sum of the corresponding finite minimal copresentations. Indeed sums of their injectives are injective and the sum of the essential inclusions is essential, as can also be seen on the socle over an Artin algebra. Applying ν⁻¹ to this splitting and the preceding minimal comparison gives a direct sum decomposition of K itself with the asserted finite list; the monicity of d makes the map in each finite block injective.

In the resolution of Ωⁿ⁻²Y, now enlarge the projective cover by P mapping to zero. Its kernel K⊕P is a directed union of finite modules K_i of pd≤1. The enlarged projective Q₀ is a direct sum of finite projectives. Take the directed system of pairs (K_i,Q_j) where Q_j is a finite direct subsum of Q₀ containing K_i. Its cokernels Q_j/K_i have projective dimension at most two and colimit Ωⁿ⁻²Y. The two unions are the whole kernel and projective, respectively, so exactness of filtered colimits proves this claim.

For n=2, every arbitrary left module of finite projective dimension has pd≤2. In any finite minimal projective resolution the highest nonzero projective summand admits a map into A whose image is not in rad A; all boundaries have image in rad A. Hence the last regular Ext is nonzero, also for arbitrary ranks, and the bound follows from id(_A A)=2. Conversely, pd≤2 is closed under filtered colimits since flat dimension is detected by Tor and flat left modules over A are projective. Any map from a finitely presented X to a filtered colimit of the indicated finite modules factors through one of them. If the original map is monic so is the resulting map from X to that finite term.

For the last assertion Emmanouil's approximation theorem embeds every module of Gorenstein flat dimension d into a module of ordinary flat dimension d. An Artin algebra is left perfect. Therefore, in the preceding n=2 situation, a finite submodule of such a target has an embedding into a finite left module of pd≤2. This is a pointwise assertion, including finite modules with nonzero regular Hom and grade-one simples. [Emmanouil, *Modules of finite Gorenstein flat dimension and approximations*, Theorem 2.1(ii)](https://doi.org/10.1002/mana.202200555)

The result gives equality of the big and little left finitistic dimensions at n=2 under the single torsion-class hypothesis. If the little value is t≤2, filtered colimits of modules of pd≤t have pd≤t, proving the reverse bound. Relative to the earlier [representation-finite result](2026-12-04-212923-big-and-little-finitistic-dimensions-on-the-finite-side.md), it treats each finite submodule and arbitrary maps from finitely presented modules. Huisgen-Zimmermann and Smalø obtain a filtered-colimit result under contravariant finiteness of all finite modules of finite projective dimension in the ambient module category. Here the hypothesis concerns one specified torsion class over C. [Huisgen-Zimmermann and Smalø, *A homological bridge between finite and infinite dimensional representations of algebras*](https://arxiv.org/abs/1407.2326)

The argument does not produce a target when the simple has no existing embedding. At n>2 it reaches the specified high syzygy. A directed-colimit description of Ωⁿ⁻²Y alone does not ensure a directed union by submodules of finite projective dimension in the next projective of the resolution.

The finite enlargement step can genuinely fail for an ordinary algebra and a single finite testing module. Over the Kronecker algebra take L=(k,k;1,0) and H=(k(t),k(t);1,t). They satisfy Hom(L,H)=0. A finite subrepresentation F=(F₁,F₂) containing (0,k·1) has F₁⊂F₂. If Hom(L,H/F)=0 then t⁻¹F₂⊂F₁: any x with tx∈F₂ defines a map from L to H/F, given by x modulo F₁ and x modulo F₂ on the two vertices. It follows that F₂ contains every t⁻ʲ, an impossibility. Thus no such F has orthogonal quotient. This example concerns the enlargement argument for a general pair (C,L). A realization of this pair as the canonical top row of an algebra of finite left regular dimension has not been established.
