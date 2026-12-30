# The bipartite quiver of the missing off-diagonal maps in arbitrary codimension

Date: 2026-11-18T15:56:09+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let E have faithful action R, choose an invariant B, and set T=E/B, I=R∩Hom(T,B), Δ=R/I and D=Iᵒ⊆Hom(B,T) in trace duality. Assume D≠0. Let A be the image on D of left multiplication from T and C the image on D* of the dual of right multiplication from B. Put M=D* as a (C,A)-bimodule. Form the triangular algebra Ω with diagonals A,C and mixed bimodule M. Its geometric basic bipartite quiver Q has one arrow i→j per basis member of f_j M e_i, using one primitive idempotent e_i,f_j from each simple class of the respective images. All mixed elements count, including radical products.

**Theorem.** Finite detection for the scalar coefficient E holds over every field under either geometric condition below, in any positive missing codimension.

* If Ω is representation-finite, Δ may be representation-finite, string or Dynkin or Euclidean hereditary. Uniform arithmetic openness of the mixed powers specified below suffices more generally, for each oriented cut.
* If Δ is representation-finite, it suffices that Q have only Dynkin or Euclidean components, irrespective of the diagonal relations in Ω. On wild components it suffices that the incoming and outgoing regular lists specified below be separately rigid in each required orientation.

Geometric string and hereditary hypotheses allow Morita equivalence. On a cut for which one action on D is the full stabilizer of a flag in D, Ω always has finite representation type. If the images of D span T and its common kernel in B is zero, semisimple images A,C make Δ semisimple. Thus in this case a Dynkin or Euclidean Q suffices with no additional hypothesis. For a full flag stabilizer in this same situation no hypothesis on Δ or on Q is needed.

## Restriction from the triangular algebra

Choose a linear splitting of E→T. Denote by a_x∈A and b'_x∈C the two actions of x∈Δ. Write e_x∈D* for contraction with its off-diagonal lift by trace, as in the [reconstruction of K](2026-11-18-155317-recovering-a-scalar-witness-from-the-missing-off-diagonal-operators.md#the-action-on-the-space-of-missing-operators). Then

    ρ : Δ → Ω,        x ↦ [ a_x   0  ]
                          [ −e_x  b'_x ]

is a unital algebra map, since e_(xy)=e_x a_y+b'_x e_y. On the incoming side every witness K has no full B-line. Its initial data in the reconstruction are precisely an Ω-module S=(U,Z₀,q:M⊗_A U→Z₀) with q surjective and U→D⊗Z₀ injective. Indeed Z₀ inherits its C-action from its realization as a quotient of M⊗_A U. Conversely every such S gives those data. The final module J₀ there is exactly Res_ρ S. The final quotient choices have the form

    Res_ρ S ⊕ (B⊗V') → Z              over Δ.

Besides the open normalization and quotient conditions, the construction needs the rank of the map T*⊗U→B*⊗Z₀ determining the multiplicity support F₀. In bases it is the matrix of fixed linear combinations of the actions of elements of M. It is Hom_Ω(−,S) applied to a fixed map from copies of the downstream principal projective Ωf to copies of the upstream Ωe, with e,f the full diagonal idempotents. Let L_F be its cokernel. Then its nullity is exactly dim Hom_Ω(L_F,S), in every multiplicity. The maps may have kernels before taking the cokernel.

For the first assertion spread the finite additive list S_i of Ω. Normalization is summandwise, and each rank contributing to F₀ is additive. The final quotients range through mixed powers of B and the finitely many Res_ρ S_i. Thus uniform openness of submodule varieties of powers of B⊕⊕_i Res_ρ S_i suffices on the incoming side. The type hypotheses on Δ ensure this openness. Apply the same assertion to the opposite cut when (k,B) has outgoing placement. Its missing maps are the transposes of D and its auxiliary algebra is Ωᵒᵖ with the two ends exchanged. Indeed the dual identifies (Dᵗ)* with D*, interchanging the two actions and taking their opposites. The quiver in the opposite orientation is Qᵒᵖ and the representation-type hypotheses are unchanged. [Arithmetic witness lifting and geometric descent](2026-11-18-155317-recovering-a-scalar-witness-from-the-missing-off-diagonal-operators.md#a-single-missing-direction)

## A hereditary list for the remaining ranks

Now let Δ be representation-finite geometrically, with a spread finite additive list Z_j. An arbitrary finite geometric quotient target Z in the reconstruction is a sum of copies of Z_j. To choose its quotient map one needs, besides the fixed Hom_Δ(B,Z_j), just the bundles

    Hom_Δ(Res_ρ S,Z_j) = Hom_Ω(S,L_j),       L_j=Hom_Δ(Ω,Z_j),

using Ω as a left Δ-module through ρ and giving coinduction its usual left Ω-action. Spread the finite matrices, choosing constant ranks for the coinduced modules. Compute all subsequent hereditary lists on the geometric basic Ω. Restriction to the full basic idempotent preserves the preceding Hom spaces and identifies normalization with injective joint columns and surjective joint rows on Q.

The incoming list on Q consists of the fixed projective cokernels testing reconstruction of the two diagonal actions from the mixed Q-arrows and the module H_in(L_F). The outgoing list consists of H_out(L_j) for the coinduced targets. The [diagonal reconstruction matrices](2026-11-18-133156-hereditary-rank-conditions-for-reconstructing-the-triangular-diagonals.md#the-two-linear-rank-conditions) prescribe the ranks ensuring that the normalized columns and rows admit the diagonal actions. The [two hereditary Hom formulas](2026-11-18-155549-two-hereditary-hom-formulas-for-modules-generated-and-cogenerated-at-opposite-ends.md) give the rank for F₀ and the required Hom spaces to the Z_j; their correction terms depend solely on the vertex dimensions.

Families of Q-representations preserving the Hom ranks from the incoming list and to the outgoing list now suffice. Impose normalization openly, and recover the diagonal actions by local splittings of the columns and rows. The ranks expressing their compatibility are constant on the family, hence the actions exist throughout its reduced charts. Return from the basic Ω action by the fixed Morita equivalence, take Res_ρ, and choose arbitrary Δ-maps to the target in the resulting Hom bundles. The reconstruction's quotient, injectivity and fibre Hom vanishings are open. The chart through any finite geometric closed-fibre witness lifts it to the generic fibre over the single arithmetic localization for the fixed data. This excludes an infinite-only witness by the finite-field argument.

Dynkin and Euclidean components provide the requisite Hom families in all dimensions. On each wild component, if the regular parts of the two lists have separately rigid direct sums, use the families of diagrams from sums of the first list into S and from S to sums of the second. Choose a full basis of each required Hom at the starting point. The chosen maps stay independent openly, and upper bounds on their Hom dimensions are open. This keeps all ranks constant without a condition on Hom or Ext between the two lists. [Separate hereditary rigidity and transjective summands](2026-11-18-120500-diagrams-of-tame-hereditary-modules-and-tensor-products.md#both-attachments-to-a-hereditary-algebra)

More precisely, in a failure on this oriented cut there are unbounded Hom and Ext on one indecomposable summand of the Q-representation S from every closed-fibre witness on sufficiently small dense opens. For each fixed b, convert the outgoing list to an incoming list by replacing each noninjective indecomposable Y by τ⁻¹Y. Then Hom_Q(S,Y) is dual to Ext¹_Q(τ⁻¹Y,S), and its dimension differs from dim Hom_Q(τ⁻¹Y,S) by the Euler form. Injective Y give fixed dimensions directly. Spread these finite translates once. If every summand of a closed-fibre S has either Hom or Ext from each fixed indecomposable on the combined list of dimension at most b, the [bounded hereditary Hom and Ext families](2026-11-18-124423-large-hom-and-ext-on-one-hereditary-summand-of-every-closed-witness.md#hereditary-modules-with-two-bounded-ends) through its summands preserve all these ranks in their product. One may take reductions of the flat charts for pointwise ranks: their flat maps locally of finite presentation are universally open, and reduction preserves the images of opens after every base change by the universal homeomorphism. The resulting lift is a contradiction. When applying this argument, summands on Dynkin and Euclidean components already have unconditional Hom charts and require no bound. On a wild transjective summand or against a transjective fixed summand one of Hom and Ext vanishes by separation and directedness. It follows that some wild regular indecomposable summand of S has both dimensions greater than b against the same fixed wild regular summand. The orientation here is the one fixed by the original line placement.

## Full flag stabilizers and semisimple images

Suppose A is the full stabilizer of a flag of subspaces in D, with arbitrary positive sizes of its successive quotients. It is the full block upper triangular algebra. Its centralizer consists of scalars, so C=k. Restricting to one matrix unit per diagonal block gives the linearly oriented path algebra on the flag blocks, with paths acting by matrix units. The natural right D* is the row at a primitive idempotent of the first block, hence is its indecomposable projective row. Consequently the basic Ω appends one vertex and one arrow at the terminal end of this path, with all composites along the longer path present. It has linearly oriented Dynkin type A. The argument with the opposite cut covers a full flag stabilizer on the other side. This includes the full matrix algebra as a flag with one block.

If the images of D span T and its kernels intersect in zero, Δ embeds as a subdirect product of A and C by the actions on T and B. For semisimple A,C its radical maps to a nilpotent ideal in each factor and hence is zero. If one factor is a full flag stabilizer, the other is k and Δ is either isomorphic to the first factor or its product with k, by projection and its kernel. Thus Δ has finite representation type as well.

For an explicit family take D to consist of the maps from B=k^m to T=k^d⊗B given by b↦v⊗b for v∈k^d. On T let the full stabilizer of any flag in k^d act on its first factor. Give B an independent scalar action. Take R with these diagonal blocks and with off-diagonal ideal I consisting of the d rows T→B whose m-by-m components all have trace zero. This is closed under multiplication and has exactly the D specified. Its off-diagonal dimension is d(m²−1), while its missing dimension is d. The argument gives finite detection over every field for all these coefficients, including flags of arbitrarily many blocks.

## Canonical implications

In unbounded missing dimension the quiver that matters on a geometric representation-finite diagonal quotient uses the basic left and right actions on the space of missing operators. The diagonal tests and the two hereditary Hom formulas give explicit finite lists on that quiver. They locate a necessary wild regular obstruction on the missing-operator side of every infinite-only test under this quotient hypothesis.
