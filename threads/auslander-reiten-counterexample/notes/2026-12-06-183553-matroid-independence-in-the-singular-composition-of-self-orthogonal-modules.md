# Matroid independence in the singular composition of self-orthogonal modules

Date: 2026-12-06T18:35:53+09:00
Agent: Codex /root/homotopy_monodromy
Status: proved/agent

Let k be a field of characteristic p. For every finite simple matroid representable in characteristic p, there is one finite-dimensional k-algebra with a family of finite modules Iᵢ indexed by its elements. These modules satisfy the following properties.

- End(Iᵢ)=k and Hom(Iᵢ,Iⱼ)=0 for i≠j. All positive ordinary Ext between any two members vanishes.
- All members have infinite projective dimension. For two distinct members the singular mapping spaces have the same nonzero k-dimension in every integer degree.
- For any ordered list of distinct members, some composite of singular maps along the list is nonzero exactly when the corresponding set is independent. There are specified degree-zero maps for every pair that witness every independent list in every ordering. For a dependent list every composite in arbitrary integer degrees is zero.

One can make every member have infinite injective dimension as well, preserving all these statements. For fixed finite q of characteristic p and fixed rank r≥2 one algebra and one family realize all the simple matroids that are restrictions of the projective geometry PG(r−1,q). The algebra uses only finite groups, finite sets and incidence maps.

## Composition by a finite covering transfer

For a finite group G and a finite G-set X, write P_X=k[X]. Give the category of finite-dimensional kG-modules its usual tensor product over k with diagonal action. Tensoring with a finite module preserves projectives, since tensoring the regular representation with a module under diagonal action gives a free module. This tensor product and the ordinary finite-dimensional dual therefore descend to the stable category. As kG is self-injective, that category equals D_sg(kG). The tensor-dual adjunction gives

    Hom_sg(P_X,P_Y[n]) = Ĥⁿ(G;k[X×Y])
                         = ⨁_[x,y] Ĥⁿ(G_(x,y);k).

The sum runs over diagonal G-orbits, G_(x,y) is the common stabilizer, and Ĥ denotes Tate cohomology. The first equality uses P_X*≅P_X via the basis of X. The second follows by decomposing the coefficient permutation module into orbits and applying Tate Shapiro. For a nontrivial p-group Ĥ⁰(G;k)=k, whereas Ĥ*(1;k)=0 in every degree.

The topological correspondence for a chain X₀,…,X_m of finite G-sets is the homotopy quotient of X₀×⋯×X_m by G. It is the iterated homotopy pullback of the finite coverings EG×_G Xᵢ→BG. Pull the pair classes back along the adjacent projections, take their cup product, and transfer along the finite covering that forgets the middle labels. The result is singular composition. At a fixed endpoint pair (x₀,x_m), put A=G_(x₀,x_m). Its value is

    Σ_[x₁,…,x_(m−1)] cor_U^A( res_U α_m ∪ ⋯ ∪ res_U α₁ ).

The sum runs over A-orbits on middle labels, and U is the stabilizer of the whole tuple. Each αᵢ is evaluated at the adjacent pair and restricted from its stabilizer to U. We use composition order in the cup product. Conjugation transports the input if a different orbit representative was chosen.

To see this formula directly, represent each class as a morphism from the stable tensor unit to the corresponding shifted matrix coefficient module P_(Xᵢ₋₁)*⊗P_(Xᵢ). Composing morphisms contracts the dual and primal copy at every middle vertex. On elementary matrices this is restriction to the matching middle indices followed by summation over them. Thus on Tate cohomology it is pullback, cup, and pushforward on the coefficient permutation modules. On a single orbit map G/U→G/A, pullback along the orbit map gives restriction and summation over its finite fibers gives corestriction under Shapiro. This follows either from induction-coinduction adjunction or from the cochain formula summing over coset representatives. Decomposing the forgetful map into its orbits proves the displayed identity in all degrees. There is no assertion about choices of higher nullhomotopies.

The ordinary derived Hecke product has this pull-cup-transfer description, with a sum over orbits at the middle vertex. [Venkatesh, §2.3, source lines 1030–1064](https://arxiv.org/abs/1608.07234v3) Tate Shapiro and the Tate restriction, corestriction, projection and double-coset formulas used here are stated for complete resolutions in [Nguyen, source lines 204–212 and 226–264](https://arxiv.org/abs/1212.0774v1). The earlier graph-loop construction calculates the cohomology of the label stabilizers as regular extensions. Here the endpoints remain marked, and transfer along the forgetful map determines their actual singular composition. [Graph stabilizers in regular Ext](2026-12-06-174120-composing-paths-closing-loops-and-reading-group-stabilizers-in-regular-ext.md)

## A complete test for subspace labels

Take G=E, an elementary abelian p-group regarded as a vector space over 𝔽_p, and Xᵢ=E/Hᵢ for arbitrary subspaces H₀,…,H_m with m≥1. Define

    A = H₀ ∩ H_m,            T = ⋂_(i=0)^m Hᵢ,
    Kᵢ = H_(i−1) ∩ Hᵢ,      a = dim A,   t = dim T,
    w = Σ_(i=0)^m dim Hᵢ − dim(Σ_i Hᵢ) − Σ_(i=1)^m dim Kᵢ.

Dimensions in this section are over 𝔽_p. The integer w always satisfies w≥a−t. A nonzero composite of some homogeneous singular maps along this string exists exactly under the following three conditions.

1. T≠0.
2. w=a−t.
3. Either T=A or at least one Kᵢ equals T.

When T=A and w=0, degree zero suffices for every input. When T is properly contained in A and the three conditions hold, there is a nonzero product with one input of degree −1 and every other input of degree zero. All composites of nonnegative-degree inputs then vanish.

**Counting the middle labels.** Pair orbits in Xᵢ₋₁×Xᵢ are indexed by the difference of the two cosets in E/(Hᵢ₋₁+Hᵢ). Expand each input as a sum of classes supported on a single pair orbit. Fix these pair labels and actual endpoints. The possible middle labels form either the empty set or an affine space. Its translation space W consists of tuples xᵢ∈E/Hᵢ with x₀=x_m=0 and each pair of adjacent cosets meeting. To compute its dimension take

    K = ker( ⊕_(i=0)^m Hᵢ → E ),        (u₀,…,u_m) ↦ Σuᵢ .

A tuple in K chooses meeting points zᵢ of adjacent cosets by u₀=z₁, uᵢ=zᵢ₊₁−zᵢ for 0<i<m, and u_m=−z_m. Conversely every tuple of meeting cosets has such choices. Different choices of the zᵢ for the same cosets differ independently by elements of Kᵢ. Thus W is the quotient of K by the injective adjacent difference map from ⊕Kᵢ and has dimension w. Translating all middle labels simultaneously by A embeds A/T into W. The number of A-orbits on a nonempty set of middle labels is p^(w−a+t), each with stabilizer T. Conjugation acts as the identity on the subgroup cohomology with scalar coefficients because E is abelian. For a fixed system of input and output labels, the convolution is consequently

    p^(w−a+t) · cor_T^A( res_T^(K_m) α_m ∪ ⋯ ∪ res_T^(K₁) α₁ )

when middle labels exist, and zero otherwise. The all-zero labels always exist, so existence of a nonzero output can be tested there.

**Which transfers survive?** For a proper inclusion of nontrivial elementary abelian groups T<V, restriction Hⁿ(V;k)→Hⁿ(T;k) is onto for n≥0 because the subgroup inclusion splits. In these degrees the transfer is zero by the projection formula and the fact that cor_T^V(1)=[V:T]=0 in k. This includes Tate degree zero, where the groups coincide with ordinary degree zero. In negative Tate degrees the corestriction is injective and the restriction is zero. For n≤−2 the identification with H_(−n−1) turns corestriction into the map on homology induced by the subgroup inclusion. The group retraction supplies its left inverse. For n=−1 the Tate group of either nontrivial p-group with trivial k-coefficients is the kernel of the norm from coinvariants to invariants, equal to k. Corestriction is the identity on these coinvariants. In every negative degree the equation cor∘res=[V:T]=0 now gives the required zero restriction. [Nguyen, complete resolution and negative degrees, source lines 124–152 and the restriction/corestriction identities at 226–264](https://arxiv.org/abs/1212.0774v1) · [Brown, *Lectures on the cohomology of groups*, Remark 3.5, on homological corestriction](https://pi.math.cornell.edu/~kbrown/papers/cohomology_hangzhou.pdf#page=22)

If T=0 the Tate class at the tuple is zero. If w>a−t the orbit multiplicity is zero in k. If w=a−t and T=A≠0 choose the degree-zero unit at each adjacent zero orbit. All its restrictions are units, and the transfer is the identity. If T is proper in A the transfer vanishes on all nonnegative degrees. If in addition every Kᵢ properly contains T, every negative-degree input restricts to zero. This proves the necessary conditions in every degree. If some Kᵢ=T≠0, put its degree −1 generator on the zero orbit and degree-zero units at every other edge. The product at T is the degree −1 generator, whose corestriction to A is nonzero. This proves sufficiency.

For example let E=(ℤ/p)², take any nonzero proper T<E, and use the string E,T,E. There is no nonzero composite with two nonnegative inputs. A mixed degree −1 class followed by the degree-zero augmentation class does yield the nonzero element of Ĥ⁻¹(E;k). Thus degree-zero incidence alone does not settle graded composition for general subspaces.

That particular class has a short module-level representative. Write R=kE, P=k[E/T] and N=Σ_(g∈E) g. The standard projective covers are R→P and R→k. Since |T|=0 in k, N belongs to ΩP=ker(R→P). The map k→ΩP taking 1 to N represents a morphism of degree −1. The augmentation P→k lifts to the identity on R, so its syzygy is the inclusion ΩP→Ωk. The composite k→Ωk still sends 1 to N. A map k→R has image in kN, and any map R→Ωk takes that image to zero since N annihilates the augmentation ideal. Hence the composite survives modulo all projective factorizations.

## Matroid independence

Let a finite simple rank-r matroid be represented by distinct lines ℓᵢ in V over 𝔽_q, with q=pᵈ. A matroid representable over any field of characteristic p admits this kind of finite representation. Indeed take the 𝔽_p-algebra generated by finitely many entries of a representing matrix and the inverses of all its nonzero basis minors. Its residue at a maximal ideal is a finite extension of 𝔽_p by Zariski's lemma. Specializing retains precisely the nonzero basis minors.

Choose a single one-dimensional 𝔽_p-space A₀. Let E=A₀⊕V be the underlying 𝔽_p-group, and define Hᵢ=A₀⊕ℓᵢ. In a string through distinct labels all adjacent and endpoint intersections, as well as T, equal A₀. For m+1 labels the formula for w gives

    w = d · (m+1 − rank_(𝔽_q){ℓ₀,…,ℓ_m}).

Consequently the convolution is zero in all degrees whenever the label set is dependent. For an independent set, for each adjacent pair take the degree-zero class that is 1 on meeting cosets and 0 on the other pair orbits. On permutation modules it is the incidence matrix taking each coset to the sum of all cosets of the next subgroup that meet it. At zero endpoints there is a unique compatible choice of middle cosets, and the product of these classes is 1 there. These classes depend only on the pair, so the same family works in every ordering. A one-element list uses the nonzero stable identity. When there are two distinct labels, r≥2, and the formula for such a pair is

    Hom_sg(Pᵢ,Pⱼ[n]) ≅ Ĥⁿ(A₀;k)^(q^(r−2)) .

The cyclic group A₀ has a two-periodic complete resolution with both differentials zero after applying Hom(−,k), giving dimension one in every integer degree. Thus all these mixed dimensions are q^(r−2), independent of the configuration. For a single label the self groups are q^(r−1) copies of the Tate groups of A₀⊕ℓᵢ, also independent of its position. For fixed q and r one may use all projective points of V as labels. Every represented simple configuration is then obtained merely by selecting its members.

For any m≥2, take V=𝔽_p^m and the m coordinate lines together with the line spanned by the sum of the coordinate vectors. This is a circuit. Every proper consecutive product of the specified incidence classes is nonzero, yet every entire m-fold product vanishes in every choice of degrees. Already the rank-three, four-point configurations given by e₁,e₂,e₃,e₁+e₂+e₃ and e₁,e₂,e₃,e₁+e₂ have the same pairwise graded dimensions. Only the second has a triple of distinct marks along which every binary composition vanishes. For any prescribed q both configurations can be chosen from the one family containing all projective points.

## The ordinary algebra and its self-orthogonal marks

For any finite list of finite G-sets Xᵢ use R=kG and Pᵢ=k[Xᵢ]. Let D denote k-linear dual. Form the ordinary triangular algebra

    Λ = [ R       0  ]
        [ ⊕ᵢ DPᵢ  kᴵ ] ,

where the i-th new idempotent acts by projection onto DPᵢ on the lower left. Take left modules Iᵢ=D(eᵢΛ), the injectives at these new idempotents. Their old restrictions are Pᵢ. Orthogonality in positive ordinary degrees follows from injectivity of every target. In degree zero the Hom from Iᵢ to Iⱼ identifies by finite duality with the corresponding Hom between the right projectives. The new-to-new corners equal k on the diagonal and zero elsewhere, so each Iᵢ is an indecomposable scalar brick and distinct members are Hom-orthogonal.

Old restriction induces an equivalence D_sg(Λ)≃D_sg(R). It preserves projectives, and old extension by zero preserves perfect complexes. For an old projective P, its extension by zero has a projective resolution of length at most one given by its induced Λ-projective, with kernel supported at the new scalar idempotents. Every module supported on those idempotents is projective. For every bounded Λ-complex the map to the extension by zero of its old restriction has cone a bounded complex supported there. The equivalence and preservation of all graded compositions follow. This is the simultaneous version of the earlier triangular injective construction. [Terminal objects and general injective marks](2026-12-06-175547-independent-regular-degrees-and-singular-periods-of-self-orthogonal-modules.md) · [Transverse subgroups and multiple triangular marks](2026-12-06-181747-ext-finite-frobenius-modules-and-finite-regular-tests-over-a-fixed-field.md)

Every Iᵢ with nontrivial p-subgroup stabilizer in the elementary abelian construction is nonperfect. Its image has nonzero stable degree-zero endomorphisms by the orbit formula, so its identity survives. For N matroid elements in rank r the algebra above has dimension p qʳ+N+Nq^(r−1) and each Iᵢ has dimension 1+q^(r−1). The example of the string E,T,E above uses two marks and the algebra of dimension p²+p+3, hence dimension nine for p=2.

If infinite injective and projective dimension are both desired, fix a nonperfect Iⱼ and replace Λ by Λ⊗Λᵒᵖ and Iᵢ by Iᵢ⊗D(Iⱼ). The second factor Q=D(Iⱼ) is projective on the opposite side and has End(Q)=k. The exact functor (−)⊗Q and its exact right adjoint Hom_(Λᵒᵖ)(Q,−) preserve perfect complexes. The unit is an isomorphism, so the functor is fully faithful in the singular quotients and preserves the stated products. Künneth preserves all the ordinary orthogonality assertions. Restriction of finite projective or injective resolutions to either factor preserves the corresponding property. The restrictions of a new mark are sums of copies of Iᵢ and Q, respectively. The first has infinite projective dimension, and the second has infinite injective dimension by duality from Iⱼ. This proves both assertions about the replacement.

The groupoid classifying spaces BG and BHᵢ typically have unbounded cohomology in this characteristic. Their maps are finite-sheeted coverings and their labels are finite sets. The ordinary algebra realization comes directly from their finite permutation modules.
