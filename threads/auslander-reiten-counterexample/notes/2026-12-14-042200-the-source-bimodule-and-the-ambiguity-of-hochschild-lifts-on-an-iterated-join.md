# The source bimodule, a canonical lift on a join and all ambiguities

Date: 2026-12-14T04:22:00+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

The two ways of lifting the top class of a join of framed circles agree once we fix its value on the module. In fact there is a distinguished normalization of every such lift, valid for all iterated joins with surjective characteristic homomorphisms. The ambiguity when some input lacks this property is a nilpotent ideal with an exact power filtration. There is a separate filtration of the **image** according to the number of factors that can be lifted.

The proof extends [the cokernel calculation](2026-12-14-003519-a-join-has-a-hochschild-lift-exactly-when-at-least-one-sphere-does.md) and uses one source bimodule per input. Compare the two charts of claim 32, the higher corners of [claim 33](2026-12-06-164848-bivariant-stratifying-polyhedral-products-and-cubic-join-uniqueness.md) and the [comparison on faces](2026-12-14-034606-finite-support-on-faces-and-an-exact-test-for-singular-comparison.md). All tensor products without a subscript are over the field k. Modules are finite-dimensional **right** modules.

## The single source

For 0≠V over R let A=A(V)=[[k,V],[0,R]], s its new source and e its old idempotent. Write

    H(A) = HH*(A),         E(V) = Ext*_R(V,V),      Ē(V) = E(V)/k·1,
    χ̄_V : H(R) → Ē(V),    U(V) = ker χ̄_V,         C(V) = im χ_V,
    Q(V) = E(V)/C(V),     N(V) = ker [ρ:H(A)→H(R)].

Here χ_V is evaluation by V⊗ᴸ_R−, and an overbar on C also removes k·1. The quotient in Ē is only a graded space. The subalgebra U(V) has its character ε_V given by the scalar action in degree zero and zero in other degrees.

Set J=AeA=Ae, S=A/J and K=sAe supported on the arrow. Two exact sequences of A-bimodules fit in the diagram

    0 → K → As⊗sA → S → 0
        ↓     ↓     ║
    0 → J →   A   → S → 0.

The middle arrow is multiplication. The top middle term is projective. We have J=Ae⊗ᴸ_R eA since eA is the regular left R-module. Thus derived Hom of J into A computes Hochschild cochains of R by adjunction, with restriction from the regular bimodule. Also K=As⊗V⊗_R eA, so derived Hom of K into A computes ordinary self-maps of V. The vertical map K→J induces χ_V. Indeed resolve R by its two-sided bar in the expression for J. In the expression for K use V⊗_R Bar(R) for V. The lift of K→J includes sAe into Ae and leaves the bar fixed. Its adjoint applies V⊗ᴸ_R− on the cochains. On the top row Hom of As⊗sA into A is k, mapping to the identity of V. The diagram gives a natural identification and exact sequence

    Ext*_{Aᵉ}(S,A) ≅ Ē(V)[−1],
    ··· → Hⁿ(A) → Hⁿ(R) → Ēⁿ(V) → Hⁿ⁺¹(A) → ··· .               (1)

More precisely the identification uses the connecting arrow of the top row. Under it the boundary of the lower row is χ̄_V. The kernel in degree zero on H(A) is zero, since V≠0. In all degrees

    im ρ = U(V),          N(V) ≅ Q(V)[−1],          N(V)² = 0.

For the square-zero assertion every class in N(V) factors as A→K[1]→A[n] by the two rows. Here K is projective on the left, and K⊗_A K=0 by the idempotents. The product of two classes is their derived tensor over A, using A as the unit, with the order chosen according to the composition convention. This follows by applying the first map on one factor of A⊗ᴸ_A A and then the other map on the other factor. Thus it factors through the zero object K⊗ᴸ_A K shifted by two.

## Remove the common source

Take r≥2 such pairs. Subscripts indicate the inputs. Put D=⊗Aᵢ, p=⊗sᵢ, T=(1−p)D(1−p), X=pD(1−p), R=⊗Rᵢ at o=⊗eᵢ. Then D=A(X) by multiplication of blocks. These data give the iterated join in any grouping. The source simple of D as a bimodule is S=⊗Sᵢ. Consequently (1) and the external product give a canonical graded isomorphism

    Ē(X)[−1] ≅ Ext*_{Dᵉ}(S,D) ≅ ⊗ᵢ Ext*_{Aᵢᵉ}(Sᵢ,Aᵢ) ≅ ⊗ᵢ(Ē(Vᵢ)[−1]).       (2)

Künneth applies by tensoring bounded-above projective resolutions of finite type and mapping to an ordinary module. All signs in the permutation of the inputs in (2) are the ordinary signs on the **shifted** factors. In particular a permutation of identical circle inputs preserves the top class, since their degrees in (2) are two.

The map Ext*_{Dᵉ}(S,D)→H(D) induced by D→S is the tensor of the individual maps to H(Aᵢ). This gives another proof of the characteristic cokernel formula, now in one step for all r. Under (2),

    C̄(X)[−1] = sum of the tensor subspaces with at least one factor C̄(Vᵢ)[−1],
    Q(X)[−1] ≅ ⊗ᵢ(Q(Vᵢ)[−1]).

We use the canonical identification (2) for these assertions. The corresponding statement using the ordinary two-arm boundary is proved in the cokernel note linked above. We do not require a choice of comparison sign between the two tensor descriptions.

Let Fʲ⊂H(D)=⊗H(Aᵢ) be the sum of the tensor subspaces with at least j factors N(Vᵢ). The kernel of H(D)→H(T) is exactly Fʳ by (1) applied to D, since the image of the tensor of linear maps is the tensor of their images. Restriction H(D)→H(R) is ⊗ρᵢ, by taking the component at o on external products of bimodule morphisms. It has kernel F¹ and image ⊗U(Vᵢ). In particular ε=⊗εᵢ is defined on this image. On C(X) use the projection to degree zero, since End_T X=k by (2).

**Theorem.** Restriction to o and evaluation on X give a surjection of graded algebras

    Γ : H(T) → (⊗U(Vᵢ)) ×_k C(X),           h ↦ (h|_o, χ_X(h)).

The fiber product means equality of the two scalars. The kernel B is the image of F¹ under H(D)→H(T). Its powers are

    Bʲ ≅ Fʲ/Fʳ,       1≤j≤r.

The least j≥1 with Bʲ=0 is 1+min(r−1, #{i : Q(Vᵢ)≠0}).

**Proof.** Each positive class in C(X) lifts to a Hochschild class restricting to zero on the overlap o. To see this, use any final binary grouping. The cokernel note gives all positive characteristic values as sums of joins of pairs with at least one characteristic value. The corresponding arm boundaries on the last join restrict to zero on all three diagonal blocks, hence at o. Alternatively use the filtration below.

By (1) for X, after subtracting these lifts every remaining class is the restriction of a class on D. Its restriction to o lies in ⊗U(Vᵢ), and every element of the latter is obtained. Its positive characteristic value vanishes. In degree zero a central element coming from D acts on X by its scalar at p, which equals ε of its restriction to o by the single-source scalar actions and Künneth in degree zero. This proves the assertion on the image. The kernel is the part coming from H(D) and killed at o, namely F¹/Fʳ. Since every N(Vᵢ) is square-zero, multiplying j tensors in F¹ lands in Fʲ. Conversely each elementary tensor in Fʲ is a product of j tensors in F¹ up to sign, by partitioning the coordinates with factors in N among j nonempty groups and using units elsewhere. For j<r the quotient Fʲ/Fʳ is nonzero whenever at least j individual kernels are nonzero. Use j nonzero factors in those kernels and put 1 elsewhere. This proves the exact exponent.

**Consequences.** If all characteristic maps are onto, Γ is an isomorphism. Thus each positive class on X has a unique Hochschild lift vanishing on o. It is independent of the grouping and of the arm used to construct it, for the specified value on X. The positive classes of X have zero products by the ordinary cartesian sequence of the last join. Indeed every such class factors through its boundary and the inclusion from the overlap, whose composite in the reverse order vanishes since that inclusion lifts to the middle term. Thus the distinguished lifts form a square-zero ideal of H(T).

For two framed ordinary circles this selects a line in HH³(T) and even a specific element for a fixed top generator. Any two nonzero members of the line give isomorphic ordinary path space algebras over T. In [the construction](2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md), multiplying η by a scalar c≠0 multiplies its two-cocycle by c. The map scales J and F by c, fixes G, k and the chosen copy of T as a vector space. It respects the multiplication on T′ and F·G as well as all diagonal actions. Cohomologous choices are related by a change of linear section. This statement does not identify path algebras obtained by *arbitrary* changes of frame outside the specified line.

## How many inputs can be lifted?

There is also a filtration on H(T) in the opposite direction of the construction. For I⊆[r] let J_I be the ideal in D that uses Jᵢ on I and Aᵢ outside I, and put

    o_I = ⊗_{i∈I}eᵢ ⊗ ⊗_{i∉I}1,          T_I=o_I D o_I.

Thus J_I=D o_I, o_I D=T_I, and J_I=D o_I⊗ᴸ_{T_I}o_I D. The equalities follow since none of the old idempotents can lead back to its source. For nonempty I these are full corners inside T. In particular J_[r] corresponds to R. The nonempty intersections give the exact augmented sequence

    ··· → ⊕_{|I|=2} J_I → ⊕_{|I|=1} J_I → D(1−p)D → 0

with alternating inclusions. Indeed adjoining D to its right and augmenting to S gives the tensor of the r complexes Jᵢ→Aᵢ augmented to Sᵢ. Resolve the terms and take bimodule Hom into D. The resulting total complex on nonempty I, starting with |I|=1 in column zero, computes H(T) by the same adjunction used for J in (1). Its columns compute H(T_I), with maps given by restrictions.

Let Lₐ⊆H(T), 1≤a≤r, be the image in cohomology of the subcomplex using only |I|≥a. Thus L₁=H(T) and L₂ is the joint kernel of the singleton corner restrictions. Write Mₐ⊂⊗ᵢ(Ē(Vᵢ)[−1]) for the sum with at least a factors in C̄(Vᵢ)[−1].

**Filtration theorem.** Under (2), evaluation gives

    χ̄_X(Lₐ)[−1] = Mₐ.

For a≥2 it induces an isomorphism Lₐ[−1]→Mₐ. In particular Lᵣ is identified with the tensor of *all* reduced characteristic images. L₂ can already be larger when r≥3. For a join of r ordinary spheres of which exactly b are framed, a nonzero top class can be obtained from columns |I|≥a exactly for a≤b. This includes no possible lift when b=0. If b≥2 the lift vanishing on all singleton charts is unique. This condition is stronger than vanishing at o alone.

**Proof.** Choose bounded-above resolutions of finite projectives for each Jᵢ and Aᵢ as bimodules and a comparison lifting the inclusion. Their two-term total complex, with Jᵢ in column −1, resolves Sᵢ. Applying Hom into Aᵢ gives a two-column complex Yᵢ, with vertical cohomologies H(Aᵢ), H(Rᵢ) and horizontal map ρᵢ. In H(Yᵢ)=Ē(Vᵢ)[−1] the image from column one is C̄(Vᵢ)[−1] by (1). Tensoring the resolutions and mapping to D identifies Y=⊗Yᵢ with the entire augmented complex on I, including ∅, by the external Hom identity on finite projectives. Total complexes use finite sums in each degree. The subcomplex of positive columns is the complex for H(T) above shifted by −1, and its inclusion gives χ̄_X by (1) for D. The tensor description also shows independence of the resolutions, since changing lifts of a map by a homotopy gives an isomorphism of the two-column complexes with an off-diagonal correction that increases column. Comparison of resolutions gives filtered maps inducing isomorphisms on every column cohomology.

Over a field the image on H(Y) from columns ≥a is exactly Mₐ. Here are details to see this without a degeneration assumption. In each of the two columns of Yᵢ split off vertical cohomology, leaving contractible summands. The horizontal chain map is homotopic to the induced map between the cohomology summands extended by zero, since maps to or from a contractible complex are null-homotopic. A homotopy changes the total complex by a triangular change of coordinates, the identity in each column. Equivalently the extra term uses the homotopy from the first column to the second, whose commutator with the vertical differential is the required difference, with a sign determined by the totalization. We may therefore split off the vertical contractible summands by filtered homotopy equivalences. Decompose the resulting map of graded spaces into its kernel, an identity between complements and its cokernel. Tensoring distributes over these direct sums. A tensor with an identity complex is contractible in the entire complex and contributes nothing to the image in total cohomology. The remaining tensors have zero differential. A factor in column one here is precisely a factor in the image C̄(Vᵢ)[−1]. Counting such factors proves the formula. This description uses splittings only for the proof. The sum defining Mₐ is intrinsic.

Finally the kernel of χ̄_X is the image of H(D). Its restriction to the singleton charts is injective. In fact the joint kernel on H(D) of the maps applying ρᵢ in just one coordinate is the tensor of all N(Vᵢ), already killed on passage to H(T). Thus L₂ and every smaller subspace Lₐ for a≥2 meet the kernel trivially. This proves the isomorphisms and the assertion about spheres.
