# The affine space of kernel lifts and the size of the outgoing action

Date: 2026-11-18T19:16:00+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Work over an algebraically closed field at a true positive-source canonical upper of a bicompact scalar pair. With I↪T the shared image and outgoing coefficient, let N be the source, Q⊂T⊗N the kernel, Q_I its intersection with I⊗N, and Q̄ its image in (T/I)⊗N. Put D=(I⊗N)/Q_I. Write Λ for the action algebra on T, and Y for the central upper with source N and old sink D.

**Theorem.** The algebra 𝒜 of source endomorphisms preserving both Q_I and Q̄ satisfies

    dim 𝒜 = 1 + dim Hom_Λ(Q̄,D).

Here preservation uses the identity on the respective coefficient space. In particular dim Hom_Λ(Q̄,D)≤dim End(Y)−1, even for maps on Q̄ that do not extend to its containing tensor power. If Y is a brick there is no nonzero map Q̄→D. The transpose gives the corresponding lower-label identity.

For the isotypic preprojective branch of multiplicity r≥2 and index t≥3, let Λ′ be the acting image on T/I on the common basic simple corner. A failure requires the left regular Λ′-module to have a semisimple subquotient of dimension at least a_t+1. Thus a fixed outgoing action admits only indices with a_t<dim Λ′. If T has at most three radical layers, there must be at least a_t+1 independent radical operators on T/I, in particular at least r². Finite detection also holds if some vector-space complement of I in T has stabilizer in the old action mapping onto Λ′. These conditions and their preinjective dual give finite detection over the starting field.

If I consists geometrically of three nonisomorphic simple summands, finite detection holds whenever all central restrictions of the positive-source upper canonical labels are bricks, or whenever all central lower restrictions are bricks. Arbitrary residual old actions are allowed.

## An affine family with fixed intersection and projection

In the quotient (T⊗N)/Q_I take the inverse image of Q̄ along the induced projection to (T/I)⊗N. It is an extension of Q̄ by D which has a Λ-linear splitting, provided by Q/Q_I. Every other kernel inside T⊗N with the same intersection Q_I and projection Q̄ is the full inverse image of the graph of one such splitting. Their parameter space is therefore an affine space under Hom_Λ(Q̄,D). This construction keeps N fixed and sends the family back to the full coefficient E by inverse image under E⊗N↠T⊗N.

On this affine family all kernels and quotients have constant vector dimensions, including the dimensions at the old idempotents. In local frames for the old quotient the family gives ordinary representations of the one-point algebra. The [open orbit of the original canonical label](../CLAIMS.md#11-canonical-and-finite-wide-categories-have-open-loci-and-their-simples-have-open-orbits) pulls back to an open neighborhood of its splitting consisting of isomorphic labels. For source-generated representations an isomorphism is precisely an invertible scalar map on N identifying the two kernel subspaces. When both kernels give members of this family, that scalar preserves both Q_I and Q̄. Conversely every unit of 𝒜 acts on this family. The orbit of the original splitting under 𝒜ˣ therefore contains an open neighborhood, and its stabilizer consists of the invertible scalars because the original label is a brick. The unit group is open in the finite-dimensional algebra 𝒜. This proves the dimension identity. Every element of 𝒜 induces an endomorphism of the central upper Y by its action on the source; that embedding gives the asserted bound. This argument uses ordinary reduced varieties in every characteristic.

## A bound independent of the number of upper copies

Suppose the central outgoing restriction is b copies of P_(t−1), with b>1, on the geometric basic isotypic corner. Such an upper must occur in a failure by the [Kronecker copy bound](2026-11-18-191233-endomorphisms-of-the-central-upper-label-bound-the-outgoing-kernel-on-the-top.md#the-number-of-copies-of-a-preprojective). It is a whole original restricted summand and the argument applies on that corner before any further decrease of T. Its central sink D is semisimple of dimension a_t b. In the one-simple algebra Λ′ acting on T/I write m=dim top Q̄. The affine family gives

    a_t b m ≤ b²−1,

because the endomorphism algebra of the central module is Mat_b(k). In particular m<b/a_t.

On the other hand, soc Q̄ has dimension at least b. Choose a basis of the copy space. For each of its b lines, the [ordinary quotient by that copy line](2026-11-18-191429-maps-from-the-outgoing-coefficient-modulo-its-socle-detect-kronecker-pairs.md#quotients-by-lines-in-the-space-of-copies) forces Q̄ to have a nonzero intersection with the corresponding tensor summand. Each such intersection is a finite nonzero old submodule, hence contains a simple submodule, and these b simple submodules are independent.

Let w be the maximum dimension of a semisimple subquotient of the left regular module of Λ′. Equivalently w is the maximum of dim top L over its left ideals L: a semisimple quotient of L factors through top L, and each top L is such a subquotient. The module Q̄ is generated over Λ′ by m elements, so it is a quotient of (Λ′)ᵐ. A semisimple subquotient of this last module has dimension at most mw. Indeed intersect a submodule producing it with the partial sums of the m coordinates and take the induced images in its semisimple quotient. Each successive factor is a semisimple subquotient of one regular coordinate. Applying this to soc Q̄ yields b≤mw. Together with m<b/a_t it gives w≥a_t+1. If T/I is zero the preprojective pair is already resolved by pure incoming-coefficient detection.

Since w≤dim Λ′, the allowable index is bounded for each fixed action. For a T of Loewy length at most three, T/I has Loewy length at most two because I=soc T, and the faithful action Λ′ has square-zero radical. In a split basic local algebra with radical square zero every proper left ideal is a subspace of the radical, so w=max(1,dim rad Λ′). Thus the image of the old radical on T/I must have dimension at least a_t+1≥r². Transposition gives the stated preinjective analogue.

## A complement to the socle on which the quotient action lifts

Choose a vector-space complement U₀ to I in T and identify U₀ with T/I. Its stabilizer inside Λ is a unital subalgebra. Suppose its image on U₀ is the full algebra Λ′. With this splitting the old kernel Q modulo Q_I is the graph of a k-linear map

    f: Q̄ → D = V⊗B₀,

where B₀ is the copy space of dimension b for P_(t−1) and V is the sink of one copy, of dimension a_t. Invariance of Q under every operator in the stabilizer makes f intertwine its actions on Q̄ and D. Every radical operator of Λ′ has a lift in that stabilizer with zero scalar action on I: in the split local algebra the scalar residue of a lift equals the scalar residue of its image on the nonzero module U₀. Thus f kills (rad Λ′)Q̄ and factors through its m-dimensional top.

For an upper with b>1 the coefficient contractions of im f on the copy space must span B₀. Otherwise choose a nonzero functional B₀→k killing their span, and project the source to the corresponding single copy of P_(t−1). The projected kernel in T tensored with that source has central intersection exactly the kernel of one P_(t−1). Indeed the I-coordinate of every graph vector lies in the projected Q_I since its image under the projected f is zero; conversely projected Q_I contains the entire single-copy central kernel. Taking the full inverse image on the ambient coefficient gives a proper nonzero quotient of the upper with zero incoming Hom, since the central incoming test is a sum of P_t. This is impossible for a relative torsion-free-simple upper. Consequently b≤(dim V)m=a_t m, contrary to the strict bound m<b/a_t from the affine family. If T/I=0, the pure-coefficient argument already gives finite detection. This proves the complement criterion.

For instance, on a three-layer outgoing coefficient with vector spaces for its successive layers, suppose the action on the quotient by the bottom layer is generated by restrictions of operators that preserve the sum of the chosen middle and top spaces. The remaining operators may act from those spaces to the bottom. The stabilizer then maps onto the quotient action, and the criterion permits any number of its radical generators, including noncommutative total actions.

## Central bricks on three distinct shared simples

On a multiplicity-free shared image each simple summand occurs in the central incoming top and outgoing socle. Indeed the incoming contractions span I and the joint outgoing evaluation has zero common coefficient kernel. A common type of the old incoming top and outgoing socle must also occur in I by scalar lifting. The common basic corner thus retains exactly the types of these summands. Restriction to the corner retains the central scalar data up to the Morita equivalence on each split simple block. As in the [whole-summand proof](2026-11-18-191116-radical-operators-and-injective-outgoing-coefficients-at-a-kronecker-pair.md#canonical-labels-after-restriction), each true upper on the corner is one whole proposed upper. This part of that argument only uses relative simplicity of the proposed labels and the common-corner torsion radicals, and applies with several common types.

Suppose there are three summands and the central positive-source uppers are bricks. Write n for the source dimension and d₁,d₂,d₃ for the dimensions of the three sinks in one such brick. The group GLₙ×∏GL_(d_i) has scalar stabilizer at its representation of the three-arrow star. Its orbit is contained in the affine space of the three arrow matrices. Consequently

    n² + Σ_i d_i² − n Σ_i d_i
      = n²/4 + Σ_i (d_i−n/2)² ≤ 1.

Hence n is one or two. At n=2 all three sink dimensions equal one, so D contains every old simple type. Since the central restriction is a brick, the affine-family theorem implies Hom_Λ(Q̄,D)=0. Any nonzero Q̄ would have a simple quotient mapping into D, so Q̄=0. Thus the outgoing kernel on T lies entirely in I⊗N. Its intersections with source lines are determined by three fixed one-dimensional kernels in N, one for each leaf. There are only finitely many resulting scalar section classes, including the zero and full source. Lifting the sections back to E merely takes their full inverse images along E↠T. At n=1 there are only the zero and full sections regardless of the old kernel. Thus each true upper on the common corner has finitely many section classes. The [finite-section criterion](../CLAIMS.md#60-finite-section-classes-on-one-side-give-finite-witnesses-in-the-subspace-test) gives finite detection there, contradicting any original failure. Transposition carries a central lower brick to a central upper brick: endomorphisms on the source preserving a kernel transpose to the endomorphisms preserving its annihilator. This proves the lower version and geometric descent gives the every-field assertion.
