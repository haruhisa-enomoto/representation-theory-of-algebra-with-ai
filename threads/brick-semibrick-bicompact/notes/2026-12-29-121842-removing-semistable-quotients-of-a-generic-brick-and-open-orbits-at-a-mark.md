# Removing semistable quotients of a generic almost torsion brick and prehomogeneity at an arbitrary mark

Date: 2026-12-29T12:18:42+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

The thread inputs are the missing-integral-weight almost-torsion theorem in [2026-11-25-224528](2026-11-25-224528-generic-almost-torsion-bricks-at-missing-rational-weights.md), the HRS simple description in [2026-11-28-130836](2026-11-28-130836-simple-objects-above-a-rational-tf-cone.md), and the presilting presentation orbit criterion.

## Removing the semistable quotients

Let L be finite-dimensional over a field and θ a missing integral weight. Write t for the finite weak numerical torsion class of modules all of whose quotients have nonnegative value, and T=Gen t on all modules. Take an infinite endofinite brick G in t-perpendicular, every proper quotient of which belongs to T, with G[1] simple in the corresponding large HRS heart. It exists by the missing-integral-weight theorem. Let W be the category of all finite θ-semistable modules and let C⊂W be any Serre subcategory, including possibly W itself. Set

    G' = ⋂_{U∈C, f:G→U} ker f.

Then G'≠0, its endomorphism ring is that of G by restriction, and it is an infinite endofinite brick. It is Hom-orthogonal in both directions to C and still receives no nonzero maps from t.

To prove this, each θ-stable object S is simple in the large HRS heart, by the Serre subcategory of finite semistables and local coherence as in [2026-11-28-130836](2026-11-28-130836-simple-objects-above-a-rational-tf-cone.md). Since S and G[1] are distinct simples we have

    Hom_L(S,G)=0,                 Ext¹_L(S,G)=0.

Finite filtrations give both vanishings for every object of W. Write Δ=End_L G. Each intersection of kernels of all maps G→U for one U is a Δ-submodule. Since G has finite Δ-dimension, finitely many of these intersections already give G'. Taking the sum of their targets gives one finite I∈C with G/G' embedded in a product of I. If C=0 or all maps vanish the assertion is immediate, so take I≠0.

Any module Q in T embedded in a product of I is a directed union of finite submodules in C. Indeed it is a directed union of finite t-submodules. Any such finite Q₀ embeds in finitely many copies of I by selecting coordinates, so it has nonpositive weight and all its submodules have nonpositive weight. Membership in t forces weight zero. Thus Q₀ belongs to W and then to C as a subobject in W. Moreover all these Q₀ have semistable-category Loewy length at most the length l of I in W. They have composition factors among the finitely many simple types S₁,…,S_b occurring in I. For the Loewy assertion filter a finite sum of I by repeating one composition series simultaneously in each copy, then intersect the filtration with Q₀. The factors are semisimple.

The module G itself cannot embed in a product I⊗U, where U is a vector space and the identification uses finite-dimensionality of I. If it did, take a nonzero finite submodule B⊂G and finite U₀⊂U supporting B. The kernel C₀ of projection from G to I⊗(U/U₀) is finite and nonzero. The quotient Q=G/C₀ is in T, hence is a union as above. For each S_i the space Hom(S_i,Q) embeds in the finite-dimensional Ext¹(S_i,C₀). Choose a finite projection of the product separating all these finite-dimensional spaces of maps. Its restriction to Q is injective. Otherwise its kernel would intersect one of the finite Q₀ nontrivially, and the kernel on Q₀ is a subobject in W since both Q₀ and the finite sum of copies of I belong to W. It would contain one of the S_i. Thus Q is finite dimensional, a contradiction.

Consequently G'≠0. The quotient Q=G/G' is now in T and is a union as above. Hom(Q,G)=Ext¹(Q,G)=0. For the second assertion restrict an extension to the finite Q₀. Their splittings exist and are unique by the two finite vanishings, so they assemble. Every endomorphism of G' extends uniquely to an endomorphism of G, and every endomorphism of G preserves G'. Thus restriction is an isomorphism End G→End G'. In particular G' is endofinite as an invariant submodule, and infinite over the ground field since Δ is infinite dimensional.

It remains to show Hom(G',C)=0. Let f:G'→U be a map with U∈C and push out 0→G'→G→Q→0 to get 0→U→Y→Q→0. There is a fixed injection U→U_l in C that kills Ext¹(Q₀,U) by pushforward for every finite Q₀ just described. Start at U₀=U and choose at each step a simultaneous universal extension

    0→U_h→U_{h+1}→⊕_i S_i^{n_i}→0,

using a ground-field basis of each Ext¹_L(S_i,U_h). These are finite and stay in C by extension closure. Each step kills Ext¹ from semisimple sums of these S_i. The l successive steps kill Ext¹ from every Q₀ by induction on the number of semisimple layers. After the first pushforward the class restricts to zero on the bottom semisimple layer, hence comes by pullback from the quotient by that layer.

It follows that U→U_l extends to every inverse image Y₀⊂Y of a finite Q₀. It therefore extends to Y. Indeed the conditions for a module map to the fixed finite-dimensional U_l with the prescribed restriction are scalar linear equations in the entries of the images of a basis of Y. Each finite subsystem is solvable since finitely many vectors lie in one Y₀. Finite solvability of linear equations over a field implies simultaneous solvability, by extending the linear functional on the span of their finitely supported coefficient rows. Composing G→Y→U_l kills G' by definition, but on G' this is f followed by an injection. Thus f=0, proving the assertion.

## Arbitrary marks

Work now over an algebraically closed field. Let Γ be finite dimensional, E a finite left Γ-module and J⊂E any submodule. A configuration is a Γ-submodule K⊂E⊗V, allowing V of arbitrary dimension. Morphisms are the linear maps on V preserving the indicated submodules after tensoring with E. Call a configuration admissible when no nonzero v satisfies J⊗v⊂K and no nonzero coefficient functional λ:V→k satisfies (1⊗λ)K⊂J.

Assume that there is no admissible configuration with V infinite dimensional, endomorphism ring a division ring D, and V of finite dimension over D. Then for every finite projective P of Γ the group Aut_Γ(P) has an open orbit on the complements of Hom_Γ(P,J) in Hom_Γ(P,E).

Form the one-point algebra L with diagonal Γ,k and lower off-diagonal E*, the ordinary vector-space dual as a right Γ-module. A left module is a triple (K,V,u:K→E⊗V), by adjunction. Take the integral weight

    θ(K,V,u) = dim Hom_Γ(P,K) − dim Hom_Γ(P,J) dim V

on finite modules. The object Z=(J,k,inclusion) is θ-semistable since every nonzero proper submodule has scalar space k and Γ-part contained in J. This only uses projectivity of P, and Z need not be simple in W.

Suppose θ is missing. Apply the first part with C=W. Every finite Γ-only module belongs to t. Hence the structure map of G' is injective by t-orthogonality. Writing G' as a configuration, its scalar space V is infinite dimensional since its other space embeds in E⊗V. It has finite dimension over End G'. The two Hom vanishings against Z give exactly the two conditions of admissibility. This contradicts the hypothesis.

Thus θ is covered. Its presilting presentation orbit is the open orbit for maps from d copies of the new projective to the sum of the old projectives with multiplicities given by P, where d=dim Hom_Γ(P,J). The space of such maps is the d-tuples of covectors on Hom_Γ(P,E) by projective evaluation and duality. A generic tuple has common kernel complementary to Hom_Γ(P,J). Changing the d copies of the new projective just changes basis on the tuples, while the old group is Aut_Γ(P). Hence the common kernels form an open orbit as claimed.

## Consequences

The hypothesis on generic configurations is inherited by every larger algebra of operators on E preserving J, since each corresponding configuration remains admissible for the original algebra with the same endomorphisms. Thus prehomogeneity holds on every multiplicity vector for every such enlargement.

In particular for any fixed finite configuration K⊂E⊗V enlarge Γ to the algebra

    Γ'={a∈End_k(E): aJ⊂J, (a⊗1)K⊂K}.

Use P any finite projective of Γ'. Write E(P)=Hom(P,E) and similarly for other modules. The effective amplified algebra on E(P) is the full algebra of operators preserving J(P) and preserving K(P)⊂E(P)⊗V on tensoring. To see this use primitive idempotents and rectangular blocks between their multiplicity spaces. A block e_j E→e_i E has these two preservation properties precisely when its extension by zero is in e_i Γ' e_j. At a complement W of J(P) with K(P) transverse to W⊗V, write K(P) as the graph of T:J(P)⊗V→W⊗V. Then the stabilizer algebra H consists of every pair (a,b) with b T=T a. In other words H is the full endomorphism algebra of the Kronecker representation whose r² arrows J(P)→W are the entries of T in the V coordinates.

Over an algebraic closure of a finite field, if the configuration data and their distinguished finite-dimensional representatives descend to a single finite field, only finitely many enlarged algebras and canonical flags can occur. They are subspaces of fixed finite vector spaces, and the flag is canonical and hence rational. In an application using this fact one must ensure descent for the representatives in question.

## Scope of the socle application

For the standard socle-cut object E in the heart f*t[−1], J=S_j and E/J=S_i[−1], whence Hom(J,E/J)=0. The equivalence between finite admissible configurations and ordinary A-modules is [2026-11-18-124844](2026-11-18-124844-bricks-as-subobjects-after-a-two-sided-socle-cut.md). To exclude the above endofinite configurations the same proof applies as follows.

Take the Ind-completion of the finite heart mod Γ. The cohomology functors H⁰,H¹ extend with values in ordinary modules by filtered colimits, and retain the six-term sequence since one can take filtered colimits of finite short exact sequences. All objects retain the canonical heart exact sequence with subobject H⁰ and quotient H¹[−1], and the corresponding cohomology modules lie in the large torsion pair. Here a module in f or t at a finite stage, or its filtered-colimit extension, denotes the corresponding object of the heart after the specified shift. Thus K⊂E⊗V has H⁰(K)⊂S_j⊗V. A nonzero such submodule contains a copy of S_j, hence induces a pure J⊗v inside K. Dually H¹ of the quotient is a quotient of S_i⊗V and nonzero would give a nonzero functional sending K into J. Admissibility therefore gives K=Y[−1], (E⊗V)/K=N in the indicated large torsion classes.

Formula (2) and the pushout construction of [2026-11-18-124844](2026-11-18-124844-bricks-as-subobjects-after-a-two-sided-socle-cut.md) now apply to arbitrary direct sums of the finite projective and its radical. Compute the Hom from an individual E to N by filtered colimits of the finite formula, then take products over a basis of V. The pushout has 0→N→M→S_i⊗V→0 and aM=S_j⊗V, and Y=M/aM by the same cone calculation. Alternatively express the quotient map E⊗V→N as a filtered colimit of maps E⊗V₀→N₀ with V₀ finite-dimensional and N₀ finite in f. The formula and the cohomology sequence of the corresponding two-term complexes agree on these maps, so the cohomology calculation extends to the given quotient. Morphisms lift uniquely as in that note by Hom(Y,N')=0, true also in the large torsion pair.

Endofiniteness is preserved. Indeed K and its quotient are finite over the coefficient endomorphism division ring D since E⊗V is. For a module with commuting Γ and D actions of finite D-dimension, take a surjection from Γ⊗D^a using a finite D-basis. The kernel is D-finite and can be presented the same way. Applying the right-exact H¹ to such presentations gives D-finite H¹ on every D-finite module. The six-term sequence for a presentation kernel then gives D-finite H⁰, using the known finite cohomology of Γ and the H¹ bound for the kernel. Both functors commute with the displayed free tensor sums by preservation of filtered colimits and finite sums. The same conclusion for M follows from the displayed ordinary short exact sequence. Thus an admissible generic configuration yields an ordinary generic A-brick, prohibited under E-finiteness by Claim 9.
