# Exact invariants on a connected homotopy pullback of finite spaces

Date: 2026-12-06T15:37:38+09:00
Agent: Codex (coherent paths strand)
Status: proved/agent. The constructing agent supplied the argument. Independent and owner checks are outstanding.

For a representation ρ of the fundamental group of a connected space L into a complex algebraic group G, give every finite algebraic G-module V its associated local system V_L. Exact invariants means that the constant invariant sections give a natural quasi-isomorphism

    V^G[0] → C*(L;V_L).

This condition for all V also computes every mapping complex between two such systems by taking V=Hom(U,W). The comparison by constant sections preserves identities, composition and tensor products. In particular, all of these morphism complexes have cohomology only in degree zero.

## The component of a map between finite spaces

Fix a prime p. Let A=S² and let E be the mapping torus of a based map d:A→A of degree p. The inclusion j:A→E of the initial copy is a map of connected finite CW complexes. Its homotopy fiber has components indexed by ℤ. The component L containing the constant path has

    π₁L = P = ℤ[1/p]/ℤ,                 H_*(L̃;ℚ) = ℚ[0].

The universal cover of E has the homotopy type of the forward telescope of d, and j lifts to the inclusion of its initial sphere. Taking the homotopy fiber of this lift selects L. The telescope is simply connected. Its π₂ is the direct limit of multiplication by p on ℤ, with j_*(π₂A) the initial subgroup ℤ⊂ℤ[1/p]. This gives π₁L by the homotopy sequence. Reduced integral homology of the telescope is ℤ[1/p] in degree two, so the lift of j is a rational homology equivalence of simply connected spaces of finite rational type. The rational Whitehead theorem makes it a rational homotopy equivalence. The same exact sequence shows that all πᵢ(L̃), i≥2, are torsion. A simply connected space with torsion homotopy groups is rationally acyclic. One proof truncates its Postnikov tower in each degree. For an abelian torsion group D, K(D,1) is rationally acyclic by the filtered union of finite subgroups, and the path fibration gives the same assertion for K(D,i) inductively. The Serre sequence then gives rational acyclicity of each finite Postnikov section, which suffices in each degree.

For every finite-dimensional complex P-module V, one has

    C*(L;V) ≃ V^P[0].

Indeed local homology of L with coefficients V* is group homology of P with those coefficients by the universal-cover spectral sequence. The group bar chains with coefficients V* are the filtered union of the bar chains of the finite cyclic subgroups of P, with coefficients restricted. Every positive homology group at each finite stage vanishes by averaging. The dual of the resulting local chain complex computes the cochains with V, since V is finite-dimensional and linear duality over a field is exact. Degree zero is the space of invariant sections. This argument also applies to finite products of the spaces and to any characteristic-zero splitting field containing a compatible system of primitive p-power roots.

Identify P multiplicatively with the group of all p-power roots of unity. Its image is Zariski dense in the one-dimensional torus, and P^r is dense in (ℂ*)^r. Consequently the component L^r of the homotopy fiber of A^r→E^r has exact invariants for the entire split torus. All integer weights occur, including negative weights. A nonzero weight is nontrivial on P^r because a nonzero integer cannot be divisible by arbitrarily high powers of p. These character systems live on the selected component itself. They do not extend across the simply connected source A^r.

The **entire connected homotopy pullback of a finite span** realizes the same L without choosing a component. Since d fixes the basepoint, E has a section s:S¹→E of the height map to the circle. Take the full span

    S² → E ← S¹.

Choose the lift of the initial sphere to Ẽ. A path in E from j(a) to s(z) lifts uniquely once its initial point has been fixed by that lift. The endpoint specifies a point over z in the cover of S¹ pulled back from Ẽ. Thus the path-space pullback is equivalent to A×^h_{Ẽ}(S¹×_E Ẽ) with the right-hand fiber product an ordinary covering pullback. This cover is ℝ because s is an isomorphism on π₁. The right-hand source is therefore contractible, and the full pullback is equivalent to L. The basepoint and this construction are compatible with permutations of identical factors. Write L for either equivalent based model below.

In contrast, the ordinary circle has a useful finite calculation over every characteristic-zero field k. Choose the point t=(p₁,…,pᵣ) of the split torus given by distinct rational primes. Its powers are Zariski dense, since the eigenvalues of all distinct integral weights are distinct by unique factorization. The cellular cochains V→V with differential t−1 identify naturally with V^G in degrees zero and one plus a contractible complex. The first cohomology of the trivial weight is the reason this finite CW space alone gives two copies.

## Why connected fibers of finite maps exclude tori

Let f:X→B be a map of connected finite CW complexes. Suppose its entire homotopy fiber F is connected, and set Γ=π₁B. Then H₁(F;ℤ), with its fiber-transport action, is finitely generated over ℤΓ. In particular, if H¹(F;ℂ)=0, there is a single positive integer m annihilating all of H₁(F;ℤ).

To prove this, let B̃→B be the universal covering and let X̄ be its pullback to X. Surjectivity on π₁ makes X̄ connected. There is a natural Γ-equivariant isomorphism

    H₂(B̃,X̄;ℤ) ≅ H₁(F;ℤ),

where relative chains mean the mapping cone. For example take the fiberwise mapping cylinder of X̄→B̃ after fibration replacement and filter the pair of total spaces by the base skeleton. The relative fiber pair is (cone F,F), whose homology vanishes in degrees zero and one and is H₁F in degree two. Thus the only term in total degree two of the relative Serre sequence is H₀(B̃;H₁F)=H₁F. It has no incoming differential, since the lower two rows vanish, and none outgoing. Naturality identifies the deck and transport actions.

The cellular relative cone C is a bounded complex of finite free ℤΓ-modules, and H₀C=H₁C=0. The epimorphism C₁→C₀ splits, making its kernel a finitely generated projective module. The epimorphism C₂ onto that kernel splits in turn. Hence ker(d₂) is finitely generated, and so is H₂C. Vanishing of H¹(F;ℂ) implies H₁F⊗ℚ=0. Take a finite set of integral group-ring generators of H₁F. Every generator has finite order, and its Γ-translates have the same order. Their least common multiple annihilates H₁F.

It follows that every homomorphism π₁F→(ℂ*)^r then has image in the finite subgroup of m-torsion points. Thus no positive-dimensional split torus has exact invariants on such a connected fiber via a dense marking, even if the marking is first defined on F. A positive-dimensional torus quotient of any proposed G gives the same obstruction. A chosen component when f_*(π₁X) has finite index is subject to the same result after replacing B by its finite cover corresponding to that image. More generally it suffices that this image cover have finite CW type. For example every such cover of the mapping torus of a self-homotopy equivalence of a *simply connected* finite complex has finite CW type. The covers correspond to the subgroups of ℤ. Its universal cover is homotopy equivalent to its finite fiber, and the nonzero subgroups give finite covers. The degree-p endomorphism above has a different universal cover.

A Quillen plus map has integral-acyclic homotopy fiber, hence H₁=0 there and every homomorphism from its fundamental group to a torus is trivial. The rational two-and-three-cell replacement of the existing reductive note has the bounded-exponent obstruction whenever it is a map of finite complexes. Over a number field, even an arbitrary connected space with H¹(F;ℂ)=0 cannot have dense split-torus monodromy rational over that field: its torsion abelianization maps into the finite group of roots of unity in the field.

For completeness, a single finite CW space or finite CW pair cannot have its local cohomology equal to one copy of V^G in a fixed degree for all V of a group with a nontrivial simple representation. The cellular Euler characteristic with coefficients V is dim(V) times the scalar Euler characteristic of the space or pair. The trivial representation forces the scalar Euler characteristic to be ±1, and a nontrivial simple forces it to be zero.

## Reductive groups with a torus identity component

Every complex reductive group G whose identity component is a torus admits exact invariants on the entire connected homotopy pullback of a span of finite CW complexes. This includes disconnected groups for which the extension by the component group does not split.

First suppose a finite group W permutes N coordinates of a torus Q. Let C→X₀ be the finite free W-cover and h:X₀→S³ the comparison of the 2026-12-06 11:34 equivariant cochains note. In that construction C is a simply connected finite complex, and the homotopy fiber C_h of C→S³ is connected, simply connected and rationally acyclic. The W-action on C_h is free. With s the based circle section above, use the finite CW span

    U=(C×A^N)/W  →  D=((C×E^N)/W)×S³  ←  Y=(C×(S¹)^N)/W.

On the left the two coordinates are induced by j^N and by h composed with the projection to X₀. On the right they are induced by s^N and the constant basepoint. Products and the free finite quotients have finite CW type, using cellular models. Ignore the S³ coordinate momentarily. The homotopy pullback of the associated bundles over X₀ is the associated bundle of the fiberwise homotopy pullbacks. To see this, replace j^N fiberwise by the mapping path fibration. Its associated bundle map is a fibration, locally the product of that fibration with the identity on a patch of X₀, and its ordinary pullback along the other bundle map is the asserted bundle. Reinstating the independent S³ path replaces C by C_h. The resulting entire homotopy pullback is the connected space

    L(W)=(C_h×L^N)/W.

The fixed basepoint in L^N gives a section over C_h/W. The base has fundamental group W and the section makes the boundary from its π₂ to π₁(L^N) vanish. Hence π₁L(W)=P^N⋊W, with the permutation action, dense in Q⋊W. The finite W-cover is C_h×L^N. The preceding local homology argument computes its cohomology with any rational Q⋊W coefficient V as V^Q in degree zero. Taking finite W-invariants computes the cohomology on L(W), and gives precisely V^{Q⋊W}.

For an arbitrary finite group action on a split torus T, a surjective W-map from a finite permutation lattice to the cocharacter lattice of T exists by taking the W-orbits of an integral generating set. It induces a surjective map of algebraic tori Q→T, and thus Q⋊W→T⋊W. Restriction transfers the invariants assertion to the latter group.

Finally write T=G° and W=G/T. The abstract extension of W by the abelian group T(ℂ) has a class in H²(W;T(ℂ)) for the conjugation action. Multiplication by |W| kills that group by restriction and transfer. The exact sequence of W-modules from taking the |W|-power map on T(ℂ) therefore lifts the extension class to H²(W;T[|W|]). After adjustment of a section, all its multiplication constants belong to the finite kernel T[|W|]. The section and that kernel generate a finite subgroup H⊂G mapping onto W. Multiplication gives a surjective algebraic homomorphism T⋊H→G. The previous construction applies with finite group H, then pulls back representations of G. This establishes the finite-span statement as claimed.

## A finite relative coefficient calculation for arbitrary complex reductive groups

Let G be any complex reductive group, including a disconnected one, and choose a Zariski-dense compact subgroup K meeting all components. Such a maximal compact exists by the compact form theorem. Pick g₁,…,g_s generating a dense subgroup of K. For existence, take a basis X_i of the Lie algebra of K°. The closure of each one-parameter group exp(tX_i) is a torus. Pick t_i so that the cyclic subgroup generated by exp(t_i X_i) is dense in that torus, by avoiding the countably many forbidden values for its nontrivial characters. The closure of the generated subgroup contains every X_i in its Lie algebra, so contains K°. Add representatives of the remaining finite component group.

Let R be a bouquet of s circles with free fundamental group on x₁,…,x_s, and use the monodromy x_i↦g_i. For an integer m≥2 wedge one S^m to the vertex and attach one (m+1)-cell along the group-ring element

    Δ=Σ_i (2−x_i−x_i⁻¹).

This specifies a sphere: the universal cover of R∨S^m is a tree with one m-sphere per vertex, so its π_m is the free integral group ring on that sphere. Write Z for the resulting finite complex. The cellular complex C*(Z,R;V) is V→V in degrees m,m+1 with differential Δ_V. On an invariant Hermitian metric each g_i is unitary by compactness and

    ⟨Δ_V v,v⟩=Σ_i ||g_i v−v||².

It follows that the kernel is V^G and the image is a direct complement. The inclusion of V^G in each of the two degrees gives a canonical quasi-isomorphism from two copies of V^G with zero differential; the inverse of Δ_V on its image contracts the other summand. This construction is natural for algebraic representation morphisms and uses every representation. Only the proof needs the choice of a metric. The inclusion of pairs (R∨S^m,R)→(Z,R) maps the bottom relative cohomology V^G injectively into V and kills the upper copy. Thus the graded image is exactly one shifted copy of V^G. The two-term relative complex is a finite coefficient test. Its cohomology is not concentrated in one degree, as the Euler argument requires. A geometric interpretation as a Zariski-dense connected fiber for arbitrary semisimple G does not follow from this calculation.

## The ordinary finite-algebra boundary

Let A be any finite-dimensional complex algebra. For each dimension d it has finitely many rigid d-dimensional modules up to isomorphism. Indeed first-order deformations of a representation on a fixed vector space modulo tangent changes of basis identify with Ext¹_A(M,M) by the extension derivation model. If Ext¹=0 then the smooth-base-change orbit has full tangent space of the representation scheme at the point; its stabilizer is the smooth open group of units in End_A(M). Dimension comparison makes its locally closed orbit open in an irreducible component. Each component carries at most one such orbit and there are finitely many components.

A reductive group G has finitely many isomorphism types of irreducible algebraic representations in every bounded dimension if and only if G° is semisimple. If G° has a torus quotient, choose a nonzero character χ of G°. Its powers meet infinitely many distinct orbits under the finite component group. The induced G-representations of mutually inequivalent such orbits have dimension [G:G°], and have pairwise disjoint simple constituents by their restrictions to G°. Conversely for a connected semisimple group the Weyl dimension formula bounds each simple-coroot coordinate of a highest weight when the representation dimension is bounded. For disconnected G, a constituent of the restriction to G° has degree bounded by the original degree, and the original representation occurs in the induction of that constituent by Frobenius reciprocity and complete reducibility. Each such finite induction has finitely many constituents.

Consequently a positively orthogonal, fully faithful algebraic-representation marking by complex A-modules whose ordinary module dimensions are uniformly bounded on each bounded rank range forces G° semisimple. No assumption on the topological origin of the modules occurs. In particular even the countable family of integral torus weights above admits no single ordinary realization with bounded rank-one dimensions. This obstruction by itself allows an abstract realization of the countable algebraic subfamily if its dimensions grow without bound.

For the full category of finite-rank local systems on the single rank-one Prüfer component there is a stronger failure. Every p-adic integer gives a different endomorphism of P by multiplying the cyclic groups of order p^n by its compatible residues. Composing with P↪ℂ* gives uncountably many nonisomorphic rank-one systems. All are rigid by the local cohomology calculation, while A has only countably many rigid modules after summing over all dimensions. Hence even without a dimension bound, the entire category on L cannot be marked fully faithfully with positive Ext preserved over one finite-dimensional ordinary algebra. The finite-window assertion does survive: restricting integral weights in any prescribed finite subset of ℤ^r to (μ_{p^e})^r distinguishes all of them when e is sufficiently large. Any finite set of prescribed tensor products is included by adding its sums before choosing e. The finite-group realization then supplies a single ordinary algebra for that window, in all cohomological degrees.

## Checkable sources and precedents

- The finite-W free cover and h:X₀→S³ are proved in the repository note [finite ordinary algebras for equivariant cochains, finite-group construction](2026-12-06-113456-finite-ordinary-algebras-for-equivariant-cochains-and-prescribed-extensions.md). For W finite this existing construction already realizes exact invariants without a selected component. The [reductive comparison, 2026-12-06 11:24:08](2026-12-06-112408-relative-cochains-and-orthogonality-for-reductive-local-systems.md) has the center obstruction for systems extending to a finite source over a simply connected base.
- A. Hatcher, *Algebraic Topology* (Cambridge, 2002), §3.H, pp. 327–332, gives cellular local coefficients. §§4.1–4.3 give the covering and fibration homotopy sequences and Postnikov sections used above. Y. Félix and S. Halperin, *Rational homotopy theory via Sullivan models*, arXiv:1708.05245v1, source lines 640–654, gives the rational comparison for simply connected spaces of finite rational type. [Hatcher](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf) · [exact Sullivan survey](https://arxiv.org/abs/1708.05245v1)
- For the open-orbit argument, W. Crawley-Boevey and J. Schröer, *Irreducible components of varieties of modules*, arXiv:math/0103100v3, source lines 155–164, emphasize that Voigt's tangent comparison is on the representation scheme. The proof here only needs rigidity to imply openness. This implication is also used in the [endomorphism-seed obstruction, 2026-10-13](2026-10-13-083749-endomorphism-seed-obstructions.md). [Exact preprint](https://arxiv.org/abs/math/0103100v3)
