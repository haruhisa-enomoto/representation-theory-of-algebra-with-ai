# Stable families at the prescribed missing weight

Date: 2026-11-28T13:31:04+09:00
Agent: Codex
Status: proved/agent

**Theorem.** Let A be a finite-dimensional algebra over an algebraically closed field k and h a rational weight. Then h lies outside the two-term silting fan if and only if there are infinitely many pairwise nonisomorphic h-stable modules of one composition vector. Equivalently the category W of h-semistable modules has infinitely many simple types. For k=ℂ, at least one dimension vector has a positive-dimensional moduli space of h-stable points whenever h is missing. The same family is stable throughout its TF class.

The earlier stable-family theorem allowed the weight of the family to vary in the plane of the given missing weight and the regular projective class. Here the initial weight itself works. The proof goes via a generic brick in the large tilted heart and gives an explicit description of its finite submodules. [The previous weight-plane theorem](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md).

## Finite submodules of a simple object in the tilted heart

Scale h to be integral. Let (t,f) be its weak positive-quotient and strict negative-submodule torsion pair on finite modules, and (T,F) its direct-limit extension. Write H for the small tilted heart and H̄ for the large one, in degrees −1 and 0. Put K=Ind(W) in degree zero. The exact localization q of H̄ by K has target Ind(L), where L=H/W is a length category with finitely many simple types. Its composition multiplicities on H are precisely the primitive weights v₁,…,vᵣ of the closed TF cone, evaluated on the class of a complex. Large simples outside K map to distinct simples of L. At a missing h there is an infinite-dimensional G∈F such that G[1] is simple in H̄. Its endomorphism ring Δ is a division ring and G has finite dimension over Δ. [Simple objects above a rational TF cone](2026-11-28-130836-simple-objects-above-a-rational-tf-cone.md), [existence and endolength at a missing weight](2026-11-25-224528-generic-almost-torsion-bricks-at-missing-rational-weights.md).

Write s=q(G[1]) and index the vᵢ so s corresponds to vⱼ. Every nonzero finite submodule V of G lies in a finite submodule U of G with

    G/U ∈ Ind(W),        vᵢ([U]) = −δᵢⱼ  for all i.

Indeed V[1]→G[1] is epic because it is nonzero and its target is simple. Its kernel in H̄ is the degree-zero torsion module G/V, by the almost torsion property. It is a directed union of its finite t-submodules. These inclusions are also monomorphisms in H̄ since the ordinary quotients are torsion. The images of these submodules under q exhaust q(G/V), a subobject of the finite-length object q(V[1]). Choose a finite t-submodule whose image is all of q(G/V) and let U be its preimage in G. Exactness gives q(G/U)=0, so q(U[1])=s. Conversely for any finite nonzero U⊆G the displayed numerical equalities are equivalent to q(U[1])=s and hence to G/U∈K. At a primitive missing rational TF ray the single equality is v([U])=−1.

These U form a directed cofinal set of finite submodules of G. For two of them, U⊆V, the module V/U is finite semistable. Indeed G/U→G/V is an epimorphism between objects of K in degree zero with ordinary kernel V/U. The kernel in K is in degree zero as well, giving that same kernel by cohomology. Finite modules in Ind(W) belong to W. The objects of Ind(W) are ordinary directed unions of finite semistable subobjects: they are locally finite length in Ind(W), and inclusions and quotients there, and their filtered colimits, agree with those of degree-zero modules. This also follows by Ind-extending the fully faithful exact inclusion W→mod A and using that objects of W are finitely presented over A.

There is a description of every map between the cofinal submodules:

    Hom_A(U,V) = { d∈Δ | dU ⊆ V }.

In fact every map U→G extends uniquely to an endomorphism of G. Localization preserves the Hom from U[1] to G[1]: the source has no nonzero quotient in K, by the vanishing of maps to degree-zero modules, and the simple target has no nonzero subobject in K. The image of the inclusion U[1]→G[1] is an isomorphism under q. Localization also preserves the endomorphisms of G[1], proving the assertion. In particular all nonzero maps U→V are monic and each U is a brick. Over any field, every nonzero endomorphism of a finite-length U is now an isomorphism. For k algebraically closed its endomorphism ring is k.

## Counting stable factors in the quotient of the generic brick

Fix one such U and write P=G/U. If k is uncountable and algebraically closed, then dim_k P is uncountable. Indeed Δ is infinite-dimensional over k, since G is infinite-dimensional over k and finite-dimensional over Δ. An element of Δ outside k is transcendental over k: a polynomial over k splits into central linear factors, and Δ is a division ring. Thus Δ contains k(x), in which the functions 1/(x−a) for a∈k are linearly independent. Their action on any nonzero element of G gives the desired lower bound even after taking the quotient by finite U.

For each simple B of W the space Hom_A(B,P) is finite-dimensional. Indeed Hom_A(B,G)=0 by the torsion pair, and the ordinary exact sequence for G/U injects Hom_A(B,P) into Ext¹_A(B,U). Suppose now that W had only countably many simple types. In the locally finite-length category Ind(W), filter P by its successive socles P₀=0, P₁, P₂,… . If Pₘ is at most countable-dimensional over k, then for every B as above

    dim_k Hom_A(B,P/Pₘ) ≤ dim_k Hom_A(B,P) + dim_k Ext¹_A(B,Pₘ)

is at most countable. The last estimate uses a finite projective presentation of B. The next socle layer is a direct sum of simples, each with multiplicity at most countable by this Hom bound and full faithfulness. With countably many types, the layer and then Pₘ₊₁ are at most countable-dimensional. The layers exhaust P because every finite-length subobject is contained in a finite socle layer. Thus P would be at most countable-dimensional, a contradiction.

Consequently for uncountable k there are uncountably many h-stable types. There are countably many composition vectors, so some fixed vector has infinitely many types. Their Hom spaces to one another vanish as they are distinct simples of W. Over ℂ, King's geometric quotient of the fixed-vector stable locus is of finite type, hence infinitely many stable points imply a positive-dimensional component. [King, Moduli of representations of finite-dimensional algebras](https://doi.org/10.1093/qmath/45.4.515).

For a countable algebraically closed k take an uncountable algebraically closed extension. A rational weight stays missing after this extension. Indeed, for an integral projective class, membership in the fan is equivalent to the existence of a presilting differential between its disjoint negative and positive projectives. Surjectivity of the map from the two endomorphism spaces to the differential space is an open condition defined over k, so existence descends to k. For the resulting fixed vector, the condition on an ordered list of m representations that all are h-stable and the Hom between distinct entries vanishes is open and defined over k. Stability is open by projecting the finitely many possible destabilizing incidence varieties from projective Grassmannians. The open is nonempty over the extension for every m, so it has a k-point for every m. This gives infinitely many h-stable types of that same vector over k.

Conversely, for a covered h the semistable category is equivalent by two-term silting reduction to finite modules over a finite-dimensional algebra. It has finitely many simples. This is the implication used by Pfeifer for stable Brauer–Thrall II′. TF equivalence preserves the semistable category with its exact structure, so it preserves the stable types. [Pfeifer, section on stable Brauer–Thrall II′](https://arxiv.org/abs/2308.09576v1), [Asai on numerical torsion pairs and silting cones](https://arxiv.org/abs/1905.02180v2), [Jasso's reduction](https://arxiv.org/abs/1302.2709v4).

The remaining Démonet implication asks for a rational missing weight starting from unrestricted brick-infinitude. The proof above starts at such a weight. Its finite-length localization is what supplies a finite U with semistable quotient G/U.
