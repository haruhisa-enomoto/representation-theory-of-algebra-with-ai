# The lattice action on fully twisted Heegaard Floer infinity

Date: 2026-12-16T19:14:08+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let Y be a closed connected oriented three-manifold, s a torsion spinᶜ structure (meaning c₁(s) is torsion), and

    L_Y = H¹(Y;ℤ) ≅ H₂(Y;ℤ),           S_Y = ℤ[L_Y],          R = ℤ[U,U⁻¹].

Use the usual orientation system for fully twisted infinity, characterized by the trivial action on its homology. We identify the derived S_Y⊗R-module of the **chain complex** C_Y of fully twisted infinity. With u=U⁻¹, write a_Y∈Λ³ L_Y* for integral triple cup product evaluated on [Y]. Choose a basis of L_Y and the corresponding group variables gᵢ. In the notation of [the lattice tensor formula](2026-12-16-185832-the-tensor-product-of-rank-one-lattice-actions-explains-the-insertion-powers.md) the answer up to grading shift is

    C_Y  ≃  P_{A(σ u a_Y)},                                                    (1)

where σ is a sign, which we do not fix. Here |U|=−2 and |u|=2 in homological grading. Equivalently use the cohomological grading of that note by negating degrees. The underlying graded module on the right is

    S_Y ⊗ R ⊗ Λ(θ₁,…,θ_b),                |θᵢ| = 1 homologically.

Its differential is the sum of Σ_i(gᵢ−1)ιᵢ and the expression A(σ u a_Y) acting by contractions ιᵢ in the θᵢ's. The parameter in (1) before applying A is a pure cubic. The differential itself can have many higher terms. Simultaneous inversion on the lattice interchanges the two possible signs by naturality. In particular (1) does not purport to identify a distinguished generator or the absolute sign of a transgression.

We use the Ozsváth–Szabó fully twisted theory, a surgery result of Behrens–Golla, and a three-torus calculation. For the passage from examples realizing all forms to arbitrary Y we also use a theorem of Cochran–Gerges–Orr. No comparison with monopole Floer homology is used. The application to the universal coefficient spectral sequence (§6) requires the coefficient-linear chain maps in these inputs. An invariance statement about the ranks of the untwisted groups would not suffice.

## 1. Reading an integral parameter

By [Ozsváth and Szabó, Holomorphic disks and three-manifold invariants, properties and applications](https://arxiv.org/abs/math/0105202v4), Theorem 10.12, the fully twisted homology in question is R with trivial L_Y-action. See `references/items/arxiv/math-0105202v4/source/hfinf2.tex` lines 399–449. The complex is termwise S_Y-free, U acts invertibly, and the relative grading is integral since s is torsion. Give its homology line a generator in degree zero by an overall shift.

Apply [the periodic normal form](2026-12-16-190818-the-periodic-lattice-normal-form-identifies-the-universal-coefficient-filtration.md). There is a unique parameter

    α(Y,s) ∈ ⨁_{j≥1} uʲ Λ^{2j+1} L_Y*

such that the complex is P_{A(α)} up to derived isomorphism. A different choice of generator does not affect this parameter. The even shifts of the normalized complex are identified by powers of U. The parameter base changes to ℚ. In particular equality up to sign can be **tested over ℚ**, since the displayed group is torsion-free. This does not rationalize the integral complex used in (1). We read an element of a free abelian group after injection into a vector space and then use the integral classification.

A chain map commuting with U and equivariant for a homomorphism j:L_Y→L_Z, inducing an isomorphism of the homology lines over ℚ, gives

    α(Y,s) = j* α(Z,t).                                                      (2)

Indeed on the right one restricts the action along j. This is precisely the ordinary exterior pullback in the additive parameter α, by §§3–5 of the lattice tensor formula and its periodic version. If the action on one side is written with inverse group elements, change j to −j and thus the right hand side to its negative, since all degrees are odd.

Here and below one can use maps homogeneous up to shift. Even if given only a U-linear chain map on the two lines' complexes inducing a Laurent-module isomorphism, after putting both homology generators in degree zero, take its homogeneous component of the even degree carrying the nonzero unit on homology. This is a chain map because the differentials are homogeneous, and respects U and the lattice. Multiply by the appropriate power of U. In the case of a nonzero Laurent polynomial one can likewise take any one of its nonzero coefficients over ℚ. The sign in shifting a differential can also be removed by the chain isomorphism given by parity of the degree, which commutes with U.

## 2. Coefficients on diagram and handle maps

Here are the chain-level facts used in applying (2). References with paths below are under `references/items/arxiv/`.

* The action on a diagram is by the group ring of the **cohomology** lattice L_Y. The fully twisted differential multiplies its individual terms by the group elements of an additive assignment. A change of assignment is a diagonal change of basis by monomials. The continuation and isotopy maps transport the assignments, multiplying each disk count by its group element and extending by linearity. The stabilization identification uses the original group elements. A handleslide uses the twisted triangle map with the top generator on the auxiliary side, with the two lattice actions identified by the product cobordism. The maps giving diagram invariance thus give a zigzag of equivariant quasi-isomorphisms. A diffeomorphism transports the diagrams and assignments by the induced lattice identification. The canonical orientation class is preserved by its characterization on fully twisted homology. See `math-0105202v4/source/twisted2.tex` lines 12–120, 183–240 and 382–404, and [Ozsváth and Szabó, Holomorphic triangles and invariants for smooth four-manifolds](https://arxiv.org/abs/math/0110169v2), `math-0110169v2/source/floerpre.tex` lines 1119–1212 and 1228–1297. Thus an orientation preserving self-diffeomorphism preserving s preserves α up to at most one overall sign.
* For a two-handle W from Y to Z, let B⊂H₂(W;ℤ) be the sum of the two images of boundary H₂. The induced coefficient module on the target from the fully twisted source is ℤ[B]. This is Poincaré–Lefschetz duality applied to the image of the coboundary from H¹(∂W). In the triangle formula a term with coefficient m on the input has coefficient m⊗exp(A_W(ψ)) in the induced module, for a triangle ψ, where exp denotes a group element. Its output index is the sum of the input indices less n_z(ψ). Thus the map **on chains** commutes with U and carries an incoming group scalar to its image in ℤ[B], with the possible inversion in the incoming convention. This applies term by term with a fixed spinᶜ structure on W. It survives sums when the same lattice identification is used. Translation ambiguity in the triangle assignment multiplies by units and does not affect equivariance. See the last cited source lines 1228–1297, [Jabuka and Mark, Product formulae for Ozsváth–Szabó four-manifold invariants](https://arxiv.org/abs/0706.0339v1), `0706.0339v1/source/products.tex` lines 515–546, 657–689 and 936–948, and [Behrens and Golla, Heegaard Floer correction terms, with a twist](https://arxiv.org/abs/1505.07401v2), `1505.07401v2/source/sect/HF_review.tex` lines 14–84 and 96–133. In cohomological boundary coordinates the two restrictions of one extending class have opposite signs in the coboundary formula. Equivalently the input conjugation in the convention of Jabuka–Mark accounts for the incoming boundary orientation. In either convention the two lattice maps in H₂ coordinates are the inclusions up to a uniform sign. No independent choices of signs on individual basis elements are involved.

No composition or strict naturality of the choices of Heegaard maps is needed for these assertions. All uses of signs below allow the equivalence α∼−α.

## 3. The restriction rule for a surgery

Let W be given by one two-handle on a knot of finite order in H₁(Y), with b₂⁺(W)=0. Use either a surgery with b₁(Z)=b₁(Y) or a surgery with b₁(Z)=b₁(Y)+1. In the latter case we will only need nullhomologous knots between manifolds with free H₁. Take compatible torsion spinᶜ structures on the ends, restrictions of a spinᶜ structure on W.

The two maps H₂(Y)→H₂(W)←H₂(Z) are injective with primitive images. Indeed the relative integral homology with respect to either end is ℤ in degree two alone, by the two-handle and its dual. Also H₂(W) is free of rank b₁(Y)+1 since the boundary of the first relative generator is torsion. If the Betti numbers agree, the two images coincide. One direct proof uses that H¹(W) restricts isomorphically to H¹(Y) since the knot is torsion. On the other side the dual knot must be torsion as well by the rank count, giving the same result. Poincaré–Lefschetz duality for a class of H¹(W) identifies the two Poincaré dual boundary classes in H₂(W), with Y and Z given their own orientations. If the Betti number increases then H₂(Z)=H₂(W) by primitivity. In both cases B=H₂(Z) in the notation of §2 and the incoming inclusion defines a primitive embedding

    j:L_Y→L_Z,      given by extending H¹ over W and restricting to Z.

The equality of triple products on extending classes gives a_Y=j* a_Z, by evaluation on the oriented boundary of W.

Now apply [Behrens and Golla](https://arxiv.org/abs/1505.07401v2), Proposition 4.8 ([published text](https://ems.press/content/serial-article-files/36841)), `1505.07401v2/source/sect/cobordism_behaviour.tex` lines 6–14 and 237–299. The finite order condition there is that on the class of K in H₁(Y), as specified immediately before the proposition and by the proof. It gives the fully twisted infinity isomorphism induced by the handle. By §2 the target uses precisely its own fully twisted module and the map is a map of complexes for the incoming lattice after restriction. Thus

    α(Y,s) = ± j* α(Z,t).                                                    (3)

A detail about the increasing case is useful here. In case (3) of the proof in that source the triangle uses the intermediate coefficient module M_K of the knot exterior. It sets the generator of the additional summand of H₂(Z) equal to 1, retaining the full incoming group ring. See `HF_review.tex` lines 267–340. The argument gives a nonzero map into the kernel of the dual knot action on this partially twisted homology, already sufficient over ℚ. The map with those coefficients is the projection of the full triangle map just discussed. Indeed apply the quotient to m⊗exp(A_W(ψ)) in the triangle formula for each ψ. This gives the additive assignment with the extra generator set to 1, with the same counts. One may choose reference assignments before projection. In the free H₁ case in use, H₁(W)=H₁(Y) is free and H₂(Z)→H₂(W) is an isomorphism, so H²(W)→H²(Z) is an isomorphism. The fixed outgoing structure has a unique extension, giving no ambiguity from summing extensions. In particular the full map is nonzero on homology. Even if one tracks orientation systems by this specialization, a nontrivial sign on the extra generator would give zero after specialization over ℚ, by the two-term resolution with map that generator minus 1. The incoming scalars must act trivially on the full target line by equivariance and nonvanishing. Thus it is the canonical line that occurs. This explains why use of the partially twisted triangle in the proof is compatible with (3).

## 4. Determining the parameter on a connected sum

For T³ use [Ozsváth and Szabó, Absolutely graded Floer homologies and intersection forms for four-manifolds with boundary](https://arxiv.org/abs/math/0110170v2), `math-0110170v2/source/samples.tex` lines 291–329, proposition labelled T3. The untwisted infinity group is free of Laurent rank six in the torsion structure. In particular it is the specialization with canonical orientations. Any other orientation system gives a nontrivial sign character on the fully twisted homology, hence zero untwisted homology over ℚ by the Koszul resolution with one difference acting by −2. See the end of the proof of Theorem 10.12 cited in §1.

On this lattice only the cubic is possible. Write α=c u vol where vol is the three-torus volume form. The untwisted calculation from [the periodic normal form](2026-12-16-190818-the-periodic-lattice-normal-form-identifies-the-universal-coefficient-filtration.md) has the single possible arrow from exterior degree three to zero, with coefficient ±c u. Thus c=0 would give rank eight, and |c|>1 would give torsion. This proves c=±1.

Let Z_N be a connected sum of N positively oriented copies of T³, N≥3, with its unique torsion spinᶜ structure. Write L=⊕ L_i for its H¹ lattice, vol_i for the volume forms. The self-diffeomorphisms include the actions of SL₃(ℤ) on each summand and all permutations of the summands. Indeed use the linear torus maps adjusted on a ball, and permute the punctured summands in the connected sum.

First consider a single elementary transvection in SL₃(ℤ) on one factor. Its action on the entire space of alternating forms over ℚ is unipotent, so preservation up to sign forces actual invariance, including when the parameter is zero. On each of Λ¹ and Λ² of the factor there is no nonzero form fixed by all such transvections, as is seen on basis vectors and their duals using volume. It follows by separate exterior degrees in the factors that α is an integral linear combination of products of distinct vol_i's with the required powers of u.

Its cubic coefficient at the first factor has absolute value one. To see this use the presentation of T³ by zero surgery on the Borromean rings in the reference above. Start with T³ and add all other factors by zero surgeries on split copies of that link in balls. Pairwise linking numbers within each copy vanish, so at every step the knot is nullhomologous, its framing has linking number zero and the first Betti number increases by one with H₁ remaining free. The intersection form on each trace has zero positive index since the outgoing H₂ fills H₂ of the trace. The unique torsion structures are compatible by the H² isomorphism with the outgoing end and the vanishing of the first Chern class. The inclusion of the first lattice is the inclusion of the original factor, so (3) gives the assertion.

Permutation symmetry up to sign makes every cubic coefficient a unit. Each transposition fixes a third nonzero coefficient, so acts with sign plus on the **whole** parameter. Consequently all cubic coefficients agree. In any product of at least two volume forms, transposing two included factors reverses the sign of that monomial, with no other monomial mapped to it. Integral invariance kills the coefficient. Thus

    α(Z_N) = ± u Σ_i vol_i.                                                   (4)

This uses only a small amount of symmetry. In particular no connected sum formula identifying the fully twisted derived modules is required.

## 5. Realizing and transporting the form

Let a be any alternating integral cubic on a free lattice L of rank b. There exists a primitive embedding j:L→H¹(Z_N;ℤ), N≥3, with a=j*Σ_i vol_i. For each unit of a coefficient in a coordinate expansion, project to those three coordinates on a separate summand, reversing one coordinate for a negative sign. Use extra factors with image of rank one so that projection back to selected entries recovers the identity on L. Pad with zero projections if necessary.

Here is the geometric meaning of the embedding, following [the realization of forms](2026-12-16-183822-from-the-periodic-sphere-to-monopole-floer-homology-and-the-integral-cup-question.md#2-realization-with-free-first-homology). The dual map H₁(Z_N)→L* is split surjective. Represent a basis of its kernel by disjoint embedded circles. Perform one framed surgery on each, successively. A primitive attaching class is hit with intersection one by a dual surface, so its meridian vanishes in the first homology of the exterior. The surgery kills just that basis element, independently of framing, leaves free first homology, and makes the dual knot nullhomologous. This follows also from the excision sequence of the exterior and the filling relation. The remaining basis circles stay primitive in the quotient.

Reading these traces backwards gives precisely the increasing steps of §3, since the reverse framings on the nullhomologous dual knots increase the first Betti number. Both sides carry the torsion structures with zero Chern class and they extend as in §4. The successive restrictions in H¹ realize j because they annihilate exactly the successive attaching classes. Write Y_a for the resulting three-manifold. We have a_{Y_a}=a and

    α(Y_a) = ± u a

by (3) and (4). This proves (1) on a free-first-homology realization of **every** integral form. It already suffices for the higher differentials.

For the general assertion, [Cochran, Gerges and Orr, Dehn surgery equivalence relations on three-manifolds](https://arxiv.org/abs/math/9809163v1), `math-9809163v1/source/arxiv-source.tex` lines 1741–1762, Theorem 5.1, equivalence ℚA–ℚC, identifies having isomorphic integral triple forms with equivalence by integral non-longitudinal surgeries on rationally nullhomologous knots. Compare the reduction of the untwisted problem by [Lidman, On the infinity flavor of Heegaard Floer homology and the integral cohomology ring](https://arxiv.org/abs/1002.4389v1), `1002.4389v1/source/hfinfinitycohomology.tex` lines 76–128. Here we carry the integral alternating parameter across the moves.

Apply the theorem between Y and a Y_a for its form. Each such move preserves b₁, with the dual knot also rationally nullhomologous. Choose the direction making the trace have b₂⁺=0. Indeed modulo the boundary subspace the form has rank one and reversing the trace reverses its sign. A prescribed torsion structure on **either** end extends to the trace. One may start with any spinᶜ structure on the trace and translate by a class of H², which surjects onto H² of the specified end by the relative two-handle description. Existence also follows directly by extension of a spinᶜ lift across a relative two-cell, since H³ relative to that end vanishes. The restriction to the opposite end has torsion Chern class since the images of the two H₂ groups coincide. Thus starting from any given s on Y we can propagate structures along the sequence, regardless of the directions used for (3). Each j in this part is an isomorphism preserving the ordinary triple products. Formula (3) now propagates (1) back from the free realization. No prescribed final identification of the lattices by the surgery theorem is necessary.

## 6. What the argument uses

The integral ingredients are the fully twisted line, the T³ calculation and the integral naturality in the lattice normal form. For nonvanishing of the handle maps even rational coefficients suffice. The increasing case alone, besides diagram invariance and the T³ input, gives the realization statement in §5. The equal-rank case and Theorem 5.1 are needed only for the final extension to arbitrary Y. We used no assertion that the untwisted homologies are ordinary cup homology and no comparison theorem concerning their filtrations.

What identifies the universal coefficient spectral sequence is the filtered Koszul comparison in [the periodic normal form](2026-12-16-190818-the-periodic-lattice-normal-form-identifies-the-universal-coefficient-filtration.md#2-the-filtration) applied to (1). The T³ input used only its untwisted homology as a Laurent module. Knowing such modules for arbitrary Y would not by itself determine that spectral sequence.
