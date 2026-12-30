# Adding simple modules with vanishing mutual first and second extensions

Date: 2026-12-12T20:50:18+09:00
Agent: Codex /root
Status: proved/agent, without independent or owner review.

Let A be a finite-dimensional split basic selfinjective algebra without semisimple factors. Take a family X₁,…,Xᵣ of projective-free modules permuted up to isomorphism by the Nakayama functor ν, such that

    Hom_st(Xᵢ,Xⱼ) = k δᵢⱼ.

They need not generate. We construct a split basic selfinjective algebra C with old corner A and r additional simples Dᵢ. It is symmetric for symmetric A. The new labels are stable under Nakayama permutation and Ext¹_C(Dᵢ,Dⱼ) = Ext²_C(Dᵢ,Dⱼ) = 0 for every pair. If e is the old idempotent and fᵢ a new primitive idempotent, then eCfᵢ = Xᵢ. Conversely every such cut by a Nakayama-stable simple set with these two vanishings in a split basic selfinjective algebra without semisimple factors is obtained this way.

A biadjoint stable equivalence of Morita type between two old algebras lifts to one between the enlargements at corresponding families. It matches the new simples and all its external projective errors can be taken on the old vertices. Hence it preserves the original difference. In particular an arbitrary discrepancy over an algebraically closed field can be realized in the presence of arbitrarily many matching simple labels satisfying the two vanishings.

## The category of projectives

Use the symbols Gᵢ for the old indecomposable projectives and the new Xᵢ together, keeping the two lists disjoint. At each pair use the space

    F(U,V) = Hom_A(U,A) ⊗_A V.

One may equivalently take pairs of composable maps through any finite projective and impose bilinearity and the relation sliding any map between projectives from one half to the other. This follows by expressing a projective as a summand of a finite free module. Write ε for evaluation into Hom_A(U,V). Composition of two tensors concatenates the factorizations and evaluates the middle maps. In particular composing a tensor with a morphism on either side depends only on the ordinary evaluation of that other morphism. Adjoin an identity line for each new object, with the usual scalar action. For an old object F already supplies the identity. These rules are associative by concatenation.

Let C be the opposite endomorphism algebra of the sum in this category. Evaluation onto the full ordinary morphism spaces is surjective by the stable Hom hypothesis. Its kernel is contained in F and is square-zero because of the composition rule. Thus the category after additive closure gives precisely the indecomposable projective labels of C, and C is split basic. For the full old idempotent sum e and new labels fᵢ, the old corner is A and eCfᵢ = Xᵢ. In particular C has no simple projective. The ideal CeC is F and the map

    Ce ⊗_A eC → CeC

is an isomorphism, directly from the tensor description. The quotient C/CeC is kʳ.

## Duality

For a Frobenius algebra one has functorially

    Dₖ F(U,V) = Hom_A(V,νU),      νU = Dₖ Hom_A(U,A).

Let t_U on F(U,νU) evaluate the right side at the identity of νU. Use chosen identifications with the permuted labels and extend t_U arbitrarily over any adjoined identity. Pair Hom_C(U,V) with Hom_C(V,νU) in the projective category by composing and applying t_U. If the first map is a tensor and the second arbitrary, this pairing is exactly the displayed duality applied to the ordinary evaluation of the latter. In particular the pairing detects every nonzero tensor in the first space. If U = V is new, a tensor in F(U,νU) dual to a linear functional on End_A(νU) passing to the stable scalar quotient and taking value one at the identity annihilates every tensor in F(U,U) under composition and detects the added identity. This proves left nondegeneracy. Dimensions agree, since Hom_C(U,V) has dimension dim Hom_A(V,νU) plus the possible identity line at U = V new, and the same is true of Hom_C(V,νU) by the duality and stable Hom hypotheses. These pairings give the asserted selfinjectivity and permutation. For symmetric A take ν = Id via a symmetrizing form and value zero on each extra identity. The t_U are cyclic by the formula on factorizations and cyclicity of the symmetrizing form. This gives symmetry.

## Recognition from the two vanishings

Let C now be any split basic selfinjective algebra without semisimple factors and take a Nakayama-stable subset of simple labels with complementary sum e. Put A = eCe, D = C/CeC. The old corner is selfinjective and has no simple projective, since restricting the Frobenius pairing at a Nakayama-stable cut pairs the old projectives with their old injectives, and retains their nonsimple radical socles. More explicitly, one can choose a Frobenius functional supported on the Peirce components pairing each vertex with its Nakayama partner, by choosing it nonzero on each simple projective socle and zero outside those components. Its restricted form on eCe is nondegenerate. The Nakayama automorphism then preserves e.

No first extensions among the marked simples is equivalent to D = kʳ. Indeed a two-layer extension of these simples is killed by e, and a split basic algebra with no first extensions of simples is semisimple. Under this assumption let K be the kernel of multiplication on Ce ⊗_A eC. It is killed by e on each side. The modules CeC and Ce ⊗_A eC are generated on the left by Ce. Also Ext¹_C(Ce ⊗_A eC,D) = 0, since inducing a projective presentation of the left A-module eC gives a presentation by summands of sums of Ce. Hence

    Hom_C(K,D) ≅ Ext¹_C(CeC,D) ≅ Ext²_C(D,D).

The left side is zero exactly when K = 0. This proves the two vanishings for the constructed algebras and gives the tensor isomorphism in the converse.

For any projectives U,V of C, restriction identifies maps with an old argument with their full ordinary A-morphism spaces. For an old source this is representability at an idempotent. For an old target use Frobenius duality with the corresponding old source. In detail, restriction to eU carries the Nakayama dual of any projective U to ν_A(eU), since Hom_C(U,Ce) identifies with Hom_A(eU,A). For this last identification, when U is a summand of C it suffices to use the natural isomorphism Ce ≅ Dₖ(eC) up to Nakayama twist, and its e-corner A ≅ Dₖ A with the same twist. The map by restriction is the one obtained by pairing with the restricted functional.

Maps through old projectives therefore form exactly F(eU,eV) by K = 0. Their inclusion into Hom_C(U,V), dualized by Frobenius duality, gives the surjection

    Hom_C(V,ν_C U) → Hom_A(eV,ν_A eU).

Indeed pairing a composite through an old projective with a map on the left evaluates its restriction against the tensor, by naturality of projective duality and the restriction just described. Thus all ordinary maps on restrictions lift. A restriction of a new indecomposable cannot have a projective summand, since both maps exhibiting the summand lift through the corresponding old projective and their identity composite on that projective is detected by restriction. Nor can the restriction be zero, since then the new projective is a module for kʳ and is simple. Consequently the new restrictions are nonzero projective-free, and their stable morphism spaces are quotients of the scalar vertex category of D. The identities survive, giving exactly the stated stable semibrick. The identities split the morphism spaces over the category of tensors, and composition with a tensor is the indicated composition after restriction. This reconstructs C.

## Transfer

Let F₀ and G₀ be the given exact biadjoint functors on the two module categories, preserving projectives, with both composites the identity plus functors given by external projective bimodules. Use the projective-free representatives of the matched modules. Their Nakayama permutations agree since the exact biadjunction intertwines Nakayama on projectives by duality and then on all modules by presentations.

On the two new categories of projectives define functors by applying F₀ and G₀ to the objects and formal factorizations and sending identities to identities. Their values on new labels consist of the matched new label and possibly old projectives. Use chosen ordinary decompositions into the labelled modules to express them in the target categories. The sliding relation makes the action on tensors well-defined.

An ordinary natural transformation between composites of such functors lifts by choosing a lift at each indecomposable, then extending by matrices. Naturality on a tensor follows because its images are tensors, with the two halves given by the corresponding ordinary functors. The ordinary naturality identities on these halves and sliding the transformation at the intermediate projective give the required equality of tensors. Naturality on the added identities is automatic. Ordinary isomorphisms lift to isomorphisms by the square-zero kernel.

For one adjunction, lift the ordinary unit and form the adjunction map by applying the lifted right adjoint and precomposing with this unit. On formal factorizations it gives an isomorphism. Indeed, for U on the first side and V on the second, take factorizations through varying projectives P on the second side. The first half Hom(F₀U,P) identifies with Hom(U,G₀P), which is Hom(U,A) ⊗_A G₀P since G₀P is projective. Tensoring with the second half Hom(P,V) modulo sliding now gives Hom(U,A) ⊗_A G₀V by ordinary tensor representation of G₀. On the quotients by the formal factorizations one has the usual stable adjunction, also an isomorphism. Direct sums, including the cases with old projectives, cause no change. This proves the adjunction. The other adjunction follows by applying the same argument in the opposite direction.

The additive functors on projectives thus give tensor functors on modules with kernels projective on both sides. In detail they are represented by their values on the regular modules, projective on the target side. The adjunctions on projectives identify the relevant dual bimodules with the kernels in reverse, so the adjunctions extend to all modules and the tensor functors are exact. The two decompositions of the ordinary composites lift by the transformation observation. An external projective functor U ↦ Aeᵢ ⊗ₖ eⱼU lifts to the corresponding old external projective functor, because Hom from the old projective at j just evaluates eⱼU, including on tensors. The lifted composites therefore have the required projective errors. The new ordinary simples match by testing Hom from each projective and using the reverse adjoint, which carries each new projective to the matched one plus old projectives and carries old projectives to old projectives.

## Relation to earlier constructions

For symmetric A and a single ordinary brick X, this agrees with Chen–Fang–Xi's reduced mirror-reflective algebra of End_A(A⊕X)ᵒᵖ at the old idempotent. See [arXiv:2211.08037v2](https://arxiv.org/abs/2211.08037v2), source lines 529–532, and the [matrix realization and stratification test](../../auslander-reiten-counterexample/notes/2026-12-06-165936-d2-trivial-extension-resolution-and-symmetric-stratifying-recollements.md) in the other thread, §2.1. For a stable brick with additional ordinary endomorphisms the present construction adjoins just the scalar identity to the formal factorizations. The full corner of the ordinary endomorphism algebra in the reduced mirror formula can be larger. The two low-degree vanishings suffice here. No stratification assumption is required in higher degrees.

## Canonical implications

The construction can be iterated or applied to the full simple system of one model and its image system on the other. Even for a hypothetical discrepancy the resulting pairs can have as many matching simple labels as desired. Removing precisely those labels recovers the original pair. Thus finding a large common part after such an enlargement alone gives no descent below the original counts.
