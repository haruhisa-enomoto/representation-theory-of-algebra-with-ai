# The degree-one universal brick bounds every outgoing endpoint

Date: 2026-11-19T21:38:18+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Let G be the [rational brick of dimensions (4,24,12)](2026-11-19-212912-a-rational-brick-covering-all-mixed-cyclic-points.md). For **every** finite module N with Hom(G,N)=0, each subrepresentation of the four-arrow endpoints of N with source and sink dimensions (a,b) satisfies

    7a ≤ 18b.

On the two-length elliptic residue route a failure requires a subrepresentation with a>8b/3. Consequently any compatible pair passing the residues whose incoming module surjects onto G has a nonzero finite rational common orthogonal. This conclusion allows additional tests on both sides. [Endpoint obstruction](2026-11-19-174530-free-first-arrows-inside-the-mixed-elliptic-bricks.md)

### Coefficients in the two tensor presentations

Write Uᵢ=H⁰(Aᵢ) and Hᵢ=H⁰(Bᵢ)*, so V*=Hᵢ⊗Uᵢ* in both colours. In the change from the Y to the X presentation of V*, insert h∈H_Y and contract the output by any element of H_X*. The resulting maps U_Y*→U_X* span **all four** scalar matrices. The reverse change has the same property.

Here are the bundle details, over geometric characteristic zero. Choose a basis x₀,x₁ of U_X. For b∈H⁰(B_X), expand x₀b and x₁b using U_Y⊗H⁰(B_Y)=V. Before final multiplication the tensors

    x₁⊗(x₀b) − x₀⊗(x₁b)

lie in H⁰(A_X A_Y)⊗H⁰(B_Y), using the multiplication isomorphism U_X⊗U_Y=H⁰(A_X A_Y). The tensors depend injectively on b and fill the kernel of multiplication to H⁰(A_X A_Y B_Y). Indeed the basepoint-free pencil B_Y identifies that kernel with H⁰(A_X A_Y/B_Y), of dimension two. By the same pencil sequence, the coefficient vectors in H⁰(A_X A_Y) of this entire kernel span the product H⁰(B_Y)H⁰(A_X A_Y/B_Y). This is the whole four-space because A_X A_Y and B_Y² are distinct. Under the alternating identification on the X basis, contraction of the displayed tensor by h∈H_Y gives exactly the transpose of the asserted matrix, evaluated using b. Thus the scalar matrices span the four-space. Reversing colours uses A_X A_Y≠B_X² instead. In the rational example the three degree-four classes are 3P, −2P and 4P respectively, with P of infinite order. The argument also uses A_X≠A_Y. [Rational ruling data](2026-11-19-154206-elliptic-residue-bricks-with-an-isomorphic-cross-map-at-two-lengths.md)

### Bounding the possible sources above an old middle

The source and middle simples are quotients of G (its first images span at most sixteen middle dimensions). Thus N is sink-cogenerated. Its middle embeds in V* tensored with its sink and its source embeds by the four corner evaluations. For the given endpoint subrepresentation write S,B for its spaces. Take J equal to the intersection of N's middle with V*⊗B. These three spaces form a native submodule. Set r=4b−dim J.

First work with a subspace J⊂V*⊗B having no full fibre V*⊗kt for 0≠t∈B. For each i define

    Pᵢ = {y∈Uᵢ*⊗B : Hᵢ⊗y ⊂ J},      pᵢ=dim Pᵢ.

Both colour projections of any allowable source belong to their respective Pᵢ. The map P_Y→Hom(H_Y,J/(H_X⊗P_X)) is injective. In its kernel a tensor y satisfies H_Y⊗y⊂H_X⊗P_X. Contracting the X factor and using all the matrices just obtained gives U_X*⊗im(y)⊂P_X, where im(y) is the coefficient span in B. A nonzero such y would put a full fibre into J. Therefore

    p_Y ≤ 2(4b−r−2p_X),       p_X ≤ 2(4b−r−2p_Y).

Adding gives 5(p_X+p_Y)+4r≤16b. In particular this bounds the dimension of any source subspace above J.

For general J let B₀ consist of the t for which V*⊗t⊂J. Write b₀=dim B₀ and let a₀ be the dimension of the kernel of S under corner projection modulo B₀. The quotient middle in V*⊗(B/B₀) has no full fibre: the entire V*⊗B₀ is already in J. Its codimension is still r and the projected allowable source has dimension a−a₀. Hence

    5(a−a₀)+4r ≤ 16(b−b₀).

### What Hom from G counts

A proposed sink map from G has 12b parameters. That the corner tuple of each of G's four source basis vectors land in S costs at most 4(4b−a) equations. Source lifts in S are then unique. The sixteen first images in G are independent: for each colour, evaluate a sum of its two first slots at the two independent matrix columns of the last arrow. Vanishing forces each source polynomial to vanish because multiplication by a nonzero linear form in u is injective. The first images from distinct colours are in distinct middle summands. Their images under 1⊗(sink map) now already lie in J by the source lifts. Each of the remaining eight middle vectors costs at most r equations to land in J. These conditions produce a native morphism, so Hom(G,N)=0 requires

    12b ≤ 4(4b−a)+8r,     or equivalently  2r ≥ a−b.

Apply this same count in the submodule with sink B₀, source of dimension a₀ and full middle V*⊗B₀. It gives a₀≤b₀. Now the projected-source inequality yields

    7a ≤ 18b − 16b₀ + 5a₀ ≤ 18b − 11b₀.

This proves the stated bound, including the case b=0.
