# Finite support on a family of faces and an exact test for the comparison

Date: 2026-12-14T03:46:06+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. Independent audit and owner check are outstanding.

This gives a multiplicative model and a converse to the sufficient test in [the one-point case of the polyhedral product calculation](2026-12-06-164848-bivariant-stratifying-polyhedral-products-and-cubic-join-uniqueness.md), Theorem 3.4(2). It also gives a direct proof for the join without adding a vertex to its projective resolution. The coefficient on a map between two different rows has a finite-support requirement at the **target** indices. This distinction gives the converse. Compare [the two-ideal proof for a binary join](2026-12-13-230745-one-diagram-computes-the-ordinary-and-singular-endomorphism-algebras-of-a-join.md) and [the correction to the restriction formula for an arbitrary triangular algebra](2026-12-13-230542-the-cone-of-the-structure-map-tests-bounded-duals-in-a-triangular-algebra.md).

## Rows, including the maps between them

Take finite-dimensional algebras Rᵢ over an arbitrary field k and nonzero finite **right** modules Vᵢ, for i in [r]={1,…,r}. Choose finite-type projective resolutions Pᵢ→Vᵢ in degrees ≤0. Let Eᵢ be the dg algebra of all graded endomorphisms of Pᵢ, Iᵢ its ideal of maps supported in finitely many source degrees, and Sᵢ=Eᵢ/Iᵢ. We use the Vogel model, so the last arrow computes localization to the singularity category (Chen–Wang, [Differential graded enhancements of singularity categories](https://doi.org/10.4171/ECR/21/6), §§3–4). A tensor without a subscript is over k, with sums in total complexes. For an index set A write R_A, E_A, P_A, V_A and I_A for the corresponding tensor products. In particular I_A means the tensor of the ideals, with the empty tensor k. Write Sᵢ only for individual quotients. In general E_A/I_A is **not** the tensor of the Sᵢ.

Form Δᵢ=[[k,Vᵢ],[0,Rᵢ]], with the new idempotent at the first corner. In D=⊗Δᵢ write e_A for the tensor idempotent choosing Rᵢ on A and the new vertex elsewhere. Choose a nonempty family 𝒰 of subsets of [r], excluding ∅, and put e=Σ_{A∈𝒰}e_A, T=eDe. The marked module X=e_∅De has component V_A at A with the canonical structure maps. Only in the final translation to a simplicial complex will we require 𝒰 to be upward closed. Direct multiplication gives

    e_A T e_B = R_A ⊗ V_{B∖A}   for A⊆B,     zero otherwise.

All these rows are left free. Let J_A=P_A⊗_{R_A}e_A T. They are bounded-above complexes of finite projectives resolving the induced modules. For B⊆A there is a map J_A→J_B given by augmentation in the coordinates A∖B, identity in B. These maps compose strictly.

**Row calculation.** The dg category on the J_A, with its dg ideal of finite-support maps, has the following model. The entry in direction A→B is zero unless B⊆A. For B⊆A the entry and its ideal are

    E(A,B) = E_A,             I(A,B) = I_B ⊗ E_{A∖B}.                         (1)

For f:A→B, g:B→C use (g⊗1_{A∖B}) f in E_A. Permuting homogeneous factors uses the tensor signs. The distinguished augmentations are 1 in E_A. The model simultaneously computes the dg comparison to the quotient. For example, when A={1,2} and B={1}, the singular entry is S₁⊗E₂.

Indeed take external products, followed by augmentation in the omitted factors. By adjunction the actual target of this map of Hom complexes is

    Hom_{R_A}(P_A, P_B ⊗ V_{A∖B})

with product totalization. Composition is as stated since an earlier coordinate that has been augmented never occurs in a subsequent output. The map on E is a quasi-isomorphism. Apply the remaining augmentations on the right, and the individual augmentations on all the left factors. These induce quasi-isomorphisms since each source is bounded above and projective termwise. The resulting comparison is an isomorphism by finite projectivity, as each total degree of P_A is a finite sum. For finite support one can do even better before taking the remaining augmentations. In the common coordinates the Hom factors must have finite support, whereas in a dropped coordinate every fixed-degree map Pᵢ→Vᵢ has only one possible nonzero component. Thus

    I_B ⊗ ⨂_{i∈A∖B} Hom_{Rᵢ}(Pᵢ,Vᵢ)

maps isomorphically onto the finite-support subcomplex. There are no completed products in this identity. The chosen comparison to it is a quasi-isomorphism by the dropped augmentations. The quotient assertion follows by exactness. Formula (1) defines an ideal by inspection of the multiplication.

The same argument works for arbitrary external-product modules in place of V_A at the chosen sources of induction, retaining the fixed Vᵢ on the missing coordinates. Replace a common Eᵢ or Iᵢ by the corresponding bivariant complex, and a dropped Eᵢ by ordinary derived Hom to Vᵢ. Thus (1) is a description of morphisms, including compositions, between induced products, not just their dimensions.

## The marked module for any upward closed family

From now on assume 𝒰 is upward closed. Let 𝒢 be its inclusion-minimal members, with a fixed total ordering. For a nonempty subfamily γ⊆𝒢 put Aγ=⋃_{G∈γ}G. Make a complex Q with one term J_{Aγ}[|γ|−1] per γ and with the alternating simplicial boundary using the maps above when one member is removed. At length one use the augmentation to X. In cochain notation the internal differential is multiplied by (−1)^{|γ|−1}. Omitting a member with p predecessors has coefficient (−1)^p.

This is a resolution of X. At vertex U each surviving term resolves V_U and the resulting augmented rows are the augmented simplex on the nonempty set {G∈𝒢:G⊆U}. Passing to these rows is a quasi-isomorphism by the finite length filtration. They are contractible by adjoining any one of their vertices.

**Comparison model.** Take matrices from the γ-summand to the δ-summand of Q, using (1), with A=Aγ and B=Aδ, and the differential induced by the indicated shifts and commutator with the simplicial boundary. Include I and quotient by I entry by entry. This gives a model of the full dg comparison for X. The functor in (1) acts on each shifted entry with the usual shift convention and preserves the units used for the boundary. Filter by |γ|−|δ|, retaining values above a given bound. The new differential raises that difference by one. There are finitely many values, so the row comparison proves the assertion for endomorphisms, the ideal and their quotient. We allow repeated unions Aγ, with the identity map between matching rows. In particular if a row is redundant then its contracting homotopy is accounted for. A single incidence cochain per flag of faces need not compute the finite-support term.

There is a useful simplification for computing **only the underlying arrow of complexes**. Only the spans

    k → Eᵢ ← Iᵢ

enter the matrices and their differentials. On deleting an index from δ (shrinking the target union) use the maps Iᵢ→Eᵢ on lost coordinates. On adding an index to γ (enlarging the source union) insert units. The comparison to ordinary endomorphisms is inclusion on the surviving coordinates. Hence an objectwise quasi-isomorphism of these spans induces a quasi-isomorphism of the arrows by the same finite filtration. After such replacements the singular term is the **cone** of the resulting comparison I→E, since inclusion may have been lost.

Each span is equivalent to its cohomology span with zero differentials. Here are details ensuring this replacement respects the arrows. Use k·1 in H(Eᵢ) as a distinguished line. Choose bases of H(Iᵢ), H(Eᵢ) adapted to the image of H(Iᵢ) and to this line. The line lies in the image exactly when Vᵢ is perfect, in which case Iᵢ→Eᵢ is a quasi-isomorphism. For a nonperfect input it is independent of that image. For all image basis vectors use their chosen preimage cycles as representatives in Eᵢ. If the unit is in the image, take a bounded projective resolution, so that the actual unit is in Iᵢ. For each kernel basis vector represented by a cycle x of Iᵢ include in the new E-entry a two-term contractible pair with differential y↦z. Send x to z in this intermediate span, map z to the actual image of x and y to a chosen primitive in Eᵢ. Use cycle representatives for all remaining classes. This intermediate span maps by objectwise quasi-isomorphisms to the original and the cohomology spans. No formality assertion for the input dg algebras is involved.
## When is the finite-support ideal acyclic?

Write Z={i:H(Iᵢ)=0}. Suppose each H(Eᵢ) contains some nonscalar class, possibly of degree zero. Then

    H(I_T(X,X))=0    ⇔    every G∈𝒢 meets Z.                               (2)

Equivalently, all ordinary self-maps compare isomorphically with the singular ones exactly under this hitting condition. Sufficiency holds even without the nonscalar hypothesis. Indeed the target union B contains a member of 𝒢. If it meets Z every entry I(A,B) is acyclic, so the total ideal is acyclic.

For necessity, use the cohomology spans just proved valid. Let Lᵢ denote the image of H(Iᵢ) in H(Eᵢ), and let R={i∉Z:Lᵢ=0}. Choose G∈𝒢 disjoint from Z with G∩R minimal by inclusion among these choices. Put B₀=G∩R.

For N⊇G let C_N be the simplicial cochain complex with one basis vector γ of degree |γ|−1 for each nonempty γ⊆𝒢 with N⊆Aγ, differential adjoining a member with the usual signs. It is closed under the differential. There is some N⊇G with H(C_N)≠0, since over the integers

    Σ_{N⊇G} (−1)^{|N|−|G|} χ(C_N)
       = Σ_{γ:Aγ=G} (−1)^{|γ|−1} = 1.                                      (3)

The inner alternating sum over G⊆N⊆Aγ vanishes unless Aγ=G, and the latter forces γ={G}. In particular (3) works over every field.

Choose this N and the following one-dimensional coordinate summands of the spans. All choices may be homogeneous.

* At i∈B₀ take a nonzero basis vector of H(Iᵢ) with zero image. It must occur in the target union.
* At i∈G∖B₀ take a nonscalar basis vector in Lᵢ together with its preimage. There is one because Lᵢ≠0, and either it misses the scalar line or the whole E-cohomology is its image.
* At i∈N∖G take a nonscalar basis vector of H(Eᵢ), including the paired preimage if the vector is in Lᵢ.
* Elsewhere take the scalar summand, with its preimage if there is one. Only this summand includes the entry k of the span.

Let P be the indices where an I-vector was used. Then G⊆P, P∩Z=∅ and P∩R=B₀. In the ideal, the resulting summand at (γ,δ) is one-dimensional exactly for

    N⊆Aγ,       B₀⊆Aδ⊆P∩Aγ.                                                  (4)

Indeed an absent coordinate uses the unit, all required nonscalars must occur in the source union, pure kernel coordinates must actually occur in the target, and the latter allows only I-vectors. This describes a **direct summand of complexes**. The decomposition is made in the category of spans, so adjoining coordinates or projecting to the larger E-entry cannot mix summands.

For fixed γ satisfying N⊆Aγ, use all the members G′∈𝒢 contained in P∩Aγ. This is a nonempty set because it contains G. Every one of its members contains B₀: it avoids Z, and its intersection with R is contained in B₀, hence equals B₀ by minimality. Therefore the δ-part of (4) is exactly the nonaugmented chain complex of the simplex on this set. Its homology is one line in chain degree zero. As γ increases, the maps between these lines are identities under augmentation. Taking these augmentations in the target variable gives a quasi-isomorphism of the chosen summand to C_N[−d], where d is the sum of the chosen internal degrees. The assertion follows either by the finite source filtration or by contracting every target simplex towards the same vertex G. The Hom differential on the source gives the cochain signs up to the common degreewise change from a dual chain complex. This proves necessity.

For arbitrary inputs the argument also gives a direct sum formula, with no restrictions on nonscalar classes. Choose any elementary coordinate summands of the cohomology spans. Let N be the coordinates not supporting the unit (including pure kernels), P those with an I-vector, and B₀ those with an I-vector only. For each choice take the finite double complex (4), with degree |γ|−|δ| plus the sum of the internal degrees. In the two directions use the simplicial coboundary and boundary, with the Hom signs, omitting terms that do not occur. To compute the arrow to the ordinary calculation, use all Aδ⊆Aγ with N⊆Aγ on the ordinary side if B₀ is empty, and zero there otherwise. On common entries take the identity. This includes cases where P or N is empty. Take the sum over all choices; in any fixed degree use direct sums even if infinitely many combinations of internal degrees contribute. One cannot drop the nonscalar hypothesis from (2), already for an ordinary binary join of an exceptional input of empty interior with another input of nonempty interior. The first has scalar ordinary and singular self-maps, so the joined comparison is an isomorphism.

In simplicial notation let K={σ:[r]∖σ∈𝒰}. Then G runs over complements of facets, and (2) reads Z∉K. For example if all maximal faces have cardinality d and all d-subsets occur, then at least d+1 of the factors must have empty interior. If all pairs but no triples occur on four vertices, then three suffice, whereas a binary iterated join on those four inputs requires all four. This concerns comparison, not the separate condition on heights.

## The two-source calculation as dg algebras

Take 𝒢={{1},{2}}, and abbreviate E₁⊗E₂ by D. The complex Q has just one shifted term J₁₂[1] mapping to J₁⊕J₂ by the signed augmentations. Its graded endomorphisms in the model are triangular. In the singular quotient the diagonal entries are S₁, S₂, and

    C = D/(I₁⊗I₂).

The two off-diagonal entries are B₁=S₁⊗E₂ and B₂=E₁⊗S₂, with degrees raised by one. The arrows out of C are the quotient maps. The actions from Sᵢ insert units at the missing coordinate. The off-diagonal ideal squares to zero. In the ordinary calculation put Eᵢ in place of Sᵢ and D in all three other positions.

Set B=S₁⊗S₂. Simultaneously project C,B₁,B₂ to B. This defines a dg algebra map, since it preserves products, insertion of units and the two augmentation elements. It is a quasi-isomorphism. Indeed C is the pullback of B₁→B←B₂, by intersection of the kernels I₁⊗E₂ and E₁⊗I₂ in D. Thus ker(C→B) maps isomorphically to ker(B₁→B)⊕ker(B₂→B) by the two projections. The kernel of the dg algebra map is exactly this isomorphism and its internal differential, a contractible cone. One may change the sign on the second edge to arrange two positive augmentation elements. All projections commute with comparison from the ordinary calculation.

For either pair of dg algebras F₁,F₂ (ordinary or singular) this leaves diagonal entries F₁,F₂,F₁⊗F₂ and two shifted copies of F₁⊗F₂. Take the subalgebra in which the third diagonal entry is the image of F₁ and the first shifted entry is zero. This condition is closed under the differential because the first arrow now commutes. The quotient complex has the first discrepancy and the first shifted entry, the cone of an identity. The inclusion is therefore a quasi-isomorphism. What remains is the homotopy pullback of F₁→F₁⊗F₂←F₂.

To specify multiplication, the second off-diagonal entry has left action from F₂ and right action from F₁. Use the interval with initial endpoint F₂ and terminal endpoint F₁, so the edge is multiplied on the left by the initial value and on the right by the terminal value. For a degree n element put the diagonal on the shifted term equal to (−1)ⁿ times the image of the F₁ entry. A map from that shifted term to the second source has unsuspended degree n−1. Take its unsuspended coefficient as the coefficient of the edge in (F₁⊗F₂)⊗C*(interval), writing the edge second. Indeed the commutator with the positive augmentation contributes (−1)ⁿ times the difference “terminal minus initial”, and multiplying on the right by a degree m diagonal contributes (−1)ᵐ. These are the differential and multiplication of the tensor product with the two-vertex interval. This recovers [the whole comparison arrow](2026-12-13-230745-one-diagram-computes-the-ordinary-and-singular-endomorphism-algebras-of-a-join.md), with the roles of the endpoints interchanged if desired, using only three induced rows.

The same proof applies to two minimal subsets with disjoint index sets partitioning [r] by grouping the inputs within each subset as one tensor-product factor. Formula (1) and the simplicial matrix construction apply without any disjointness requirement.

## Relation to the catalog

The common-coordinate formula is an external product calculation as in claim 29. For the simultaneous calculations the local ideal (1) and the cone above replace the step of filling in the missing vertex of the join in claim 30. The new converse applies to the one-point examples of claim 33, not to arbitrary stratifying pairs. No hypothesis on characteristic, separability, finite total singular cohomology or bounded regular duals is used.
