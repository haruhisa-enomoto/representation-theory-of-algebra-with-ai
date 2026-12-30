# Two cubes model the sphere path fibration and its ordinary coefficient resolution

Date: 2026-12-08T12:07:11+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent for the explicit comparison, its regrading and application to the counterexample. The loop homology and the cubical Serre diagonal used in the proof have the primary sources identified below.

For any finite wedge X=∨_i S^(d_i+1) with d_i≥2 there is an integral model of the diagram of normalized cubical chains

    C_*(ΩX) → C_*(PX) → C_*(X).

Its maps to the actual spaces are quasi-isomorphisms of differential graded coalgebras. On the fibre the comparison also preserves the Pontryagin product; on the total space it preserves the right action of the fibre. Dualizing gives an actual comparison of the fibre, path and base associative cochain algebras, including the restriction and pullback. The model is built from one loop cube and one path cube per sphere, works over every commutative coefficient ring, and leads to the ordinary augmentation resolution in the [mixed-complex construction](2026-12-08-105133-mixed-complexes-inside-an-ordinary-algebra-and-the-path-fibration-of-the-sphere.md). Thus the comparison can be made before taking the Serre spectral sequence.

## The model

Let T be the free associative tensor algebra on letters a_i of homological degree d_i, with zero differential and the coproduct making every a_i primitive. A primitive element has coproduct 1⊗a_i+a_i⊗1. Let C have a coaugmentation 1 and primitive letters c_i of homological degree d_i+1 with zero differential. Take the ordinary tensor product of coalgebras P=C⊗T, with its free right T-action. On basis words w define a differential by

    ∂(1⊗w)=0,                    ∂(c_i⊗w)=1⊗a_i w.

This is a coderivation because c_i and a_i are primitive and the coalgebra structure is compatible with the right action. The word basis pairs every nonempty word in T with the unique c_i⊗w that maps to it. Hence H(P)=ℤ in degree zero. The two maps are the inclusion T→P and the projection P→C using the counit on T.

For each summand write the sphere as I^(d_i+1)/∂I^(d_i+1) and use based Moore loops with variable length, whose concatenation is strictly associative. Let s vary in I^(d_i), let ℓ(s) be its distance to the boundary, and for ℓ(s)>0 take the loop

    a_i(s)(r)=[s,r/ℓ(s)]   for 0≤r≤ℓ(s).

For s on the boundary use the constant length-zero loop. This is continuous in the Moore path topology (extend paths constantly beyond their endpoint): as s approaches the boundary, the entire segment [s,I] approaches the collapsed boundary uniformly. Its adjoint, after parametrizing the positive lengths by I, is the quotient cube of the sphere. Each proper positive-dimensional face of this loop cube is constant. It is a cycle and is primitive for the Serre diagonal on normalized cubical chains.

Take PX to consist of Moore paths ending at the basepoint, with projection given by the initial point. To fill a_i choose the cube c_i(s,t) which is the final segment of a_i(s) of length tℓ(s). On t=0 and on each boundary face of s it is the unit path. On t=1 it is the original loop. Thus ∂c_i=a_i up to the choice of orientation of c_i. Its projection is the fundamental cube [s,1−t] up to the same orientation. In every non-extreme term of the Serre diagonal on c_i the complementary faces both have positive dimension and at least one is constant: any face fixing a spatial s-coordinate on the boundary is constant, and only one of two complementary faces can vary all the spatial coordinates. Thus c_i too is strictly primitive, now in chains of PX.

Send each word a_(i₁)⋯a_(i_n) to the cubical product of the chosen loops and each c_i⊗w to the right action of this word on the path cube. Juxtaposing cube coordinates is monoidal for the Serre diagonal and the path action appends based loops. This gives the stated coalgebra and module comparison. Projection sends c_i⊗1 to the chosen base cube and sends all terms involving a nonempty final word to zero as normalized cubes, since their projection is independent of those coordinates. Inclusion of the fibre is equally strict. This proves commutation of the whole diagram.

The base comparison induces the isomorphism on reduced sphere homology. The fibre comparison induces the James tensor-algebra isomorphism on homology of ΩΣ(∨S^(d_i)): its generators are precisely the adjoints of the sphere characteristic maps used here. Integrally the reduced product has one cell per word. In each face where a letter collapses the whole letter is lost, lowering dimension by at least two, so its cellular differential is zero. Juxtaposing letters gives the corresponding homology basis. On total spaces both complexes are augmented acyclic. On the pair (total space,fibre) the map induces an isomorphism by the relative sequence; it respects the skeletal filtration for a single sphere as a filtration of chain complexes. These maps are equivalences also with arbitrary coefficients, and after dualizing: the integral complexes are bounded below free abelian, so an acyclic comparison cone contracts over ℤ. The assertion about multiplication is for the associative cubical cup product.

## Shearing the degrees

Write γ_w for the cochain dual to the fibre word w, including γ_empty=1, and write z_i for the cochain dual to c_i on the base. In the dual total model the underlying graded module over Cᵛ is free, with basis γ_w: the element z_i γ_w is dual to c_i⊗w, up to the standard sign convention for tensor duals. Its differential removes the first letter of any nonempty word,

    dγ_(i w)=±z_i γ_w.

The signs can be fixed by orientation and the convention for cochain duals. The product of two γ's is the signed shuffle product dual to the primitive-letter coproduct. For one sphere with d even this gives γ_r γ_s=binom(r+s,r)γ_(r+s) and dγ_n=zγ_(n−1) after orienting. Every transgression coefficient in this formula is one.

Give z_i and the letter a_i in the index of γ_w unit weight in coordinate i. In each weight vector ν change cohomological degree from j to j−Σ_i 2d_i ν_i. The change is even, additive and preserves the differential and cup-product signs. Now z_i has degree 1−d_i, γ_w has degree minus the sum of the d_i in w, and the base algebra becomes the square-zero extension H=ℤ⊕⊕ℤu_i, u_i=z_i in the changed degree. The regraded path module is semifree over H using the word-length filtration, and contracts over ℤ onto the empty word. It is the bar resolution for the trivial H-module. Its positive Yoneda algebra is correspondingly the free associative algebra on the dual generators t_i of degree d_i (with the appropriate opposite word convention). One may see the multiplication from the ordinary bar coproduct, or use the maps that remove a terminal letter, with its degree sign. Degreewise finiteness of words makes every complex in this small model well-defined over ℤ or any base ring.

For the [returned wedges](2026-12-08-113442-all-euler-compatible-wedges-of-spheres-from-a-finite-returned-family.md) this H is exactly the signed square-zero derived coefficient. For S³ it is Λ(u) with |u|=−1. The resulting ordinary algebra B with regular-null character realizes this entire derived coefficient, and the generator t in degree two is the lowering of divided-power index. Applying [the universal central extension](2026-12-08-114503-quillens-universal-central-extension-of-the-augmentation-ideal-gives-the-counterexample.md) to its augmentation ideal gives the finite ordinary counterexample. This interpretation relates its whole coefficient resolution, with associative cup products, to the geometrically defined path fibration; the field-independent existence of the finite ordinary B still uses the odd-cycle and compact realization proofs.

## Sources

Hatcher, *Algebraic Topology*, §4.J, Theorem 4J.1 and Lemma 4J.2, printed pp. 469–470, gives the reduced product model and the corresponding loop homology calculation; the sphere transgression is in *The Serre Spectral Sequence*, Example 1.5, pp. 9–10. The local editions are identified in the [mixed-complex record](2026-12-08-105133-mixed-complexes-inside-an-ordinary-algebra-and-the-path-fibration-of-the-sphere.md). See also I. M. James, *Reduced product spaces*, Annals of Mathematics 62 (1955), 170–197, for the reduced product of a connected based CW space. [Hatcher’s book](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) · [James](https://doi.org/10.2307/2007107).

A. M. Medina-Mardones and M. Rivera, *Adams’ cobar construction as a monoidal E∞-coalgebra model of the based loop space*, arXiv:2108.02790v4, sec/preliminaries.tex around lines 130–160 and sec/monoidal.tex lines 45–51, establish the cubical Serre coalgebra and its monoidality. The preceding [loop-cube calculation](2026-12-06-115528-ordinary-obstructions-for-the-divided-power-cochains-of-a-loop-space.md) treats the fibre for a single sphere. For a general simplicial comparison see M. Franz, *Szczarba’s twisting cochain is comultiplicative*, arXiv:2008.08943v3, the twisted-shuffle theorem, arxiv-source.tex lines 247–271. The two-cube construction above gives the maps and the ordinary coefficient regrading in this special case. [Medina-Mardones–Rivera](https://arxiv.org/abs/2108.02790v4) · [Franz](https://arxiv.org/abs/2008.08943v3).
