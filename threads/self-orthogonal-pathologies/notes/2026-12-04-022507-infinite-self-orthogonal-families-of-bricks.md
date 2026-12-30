# An infinite self-orthogonal family of bricks in finite global dimension

Date: 2026-12-04T02:25:07+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

**Theorem (SOP-023).** There is one finite-dimensional complex algebra A of finite global dimension with a sequence of pairwise nonisomorphic finite right modules Mₙ, n≥2, such that for every n,m

    dim Hom_A(Mₙ,Mₘ) = 1,          Extʲ_A(Mₙ,Mₘ) = 0  for j>0.

In particular each Mₙ is a brick. The cross maps between different members have zero composite whenever two of them are composed. The finite oversized conclusion also follows by selecting n(A)+1 members.

We first construct a finite-global-dimension-two algebra B with exceptional modules Xₙ. Different Xₙ have no maps or first extensions in either direction and have a one-dimensional second extension. Two vertex dimensions of Xₙ are n and 1. They determine the two trace coefficients in a gluing construction, moving the cross groups into ordinary degree-zero Hom.

## Local systems on a mapping torus

Work over k=ℂ. Let Y be the mapping torus of the degree-two map on the circle. Use x for the horizontal circle generator and t for a loop along the fixed basepoint, choosing orientation so that t x t⁻¹=x². The latter loop is an embedded circle C. For n≥2 choose a primitive (2ⁿ−1)st root ζₙ. Its orbit under squaring has length n, since 2ʲ−1<2ⁿ−1 for 0<j<n. Use its n elements as the eigenvalues of x on a basis of a local system Vₙ. Let t permute that basis cyclically in the direction giving the prescribed relation. Distinct n give disjoint eigenvalue sets. The fixed vector vₙ for t given by the sum of the basis vectors spans the invariants on C.

For U=Homₖ(Vₙ,Vₘ), give the fiber the conjugation action. The mapping-torus cohomology with these coefficients fits into the exact sequence obtained by cutting the cylinder across a fiber. In degree j the two restrictions from the cylinder to its ends give the difference between the identity and the degree-two pullback with monodromy. Equivalently its cochain complex is the shifted cone of that difference on the cochains of the horizontal circle. Horizontal H⁰ is the kernel of x−1 and H¹ its cokernel. Here x is semisimple, and x² has the same fixed space since all eigenvalues have odd order. For n≠m both horizontal groups vanish. For n=m both are the space of diagonal matrices, permuted cyclically by t. On H⁰ the two-end difference is 1−T for that permutation (or its inverse depending on orientation). On H¹ it is 1−2T: a cocycle evaluated along x² has value (1+x) times its value along x, and 1+x is 2 on the fixed space. The second operator is invertible, as T has finite order. The first has one-dimensional kernel and cokernel. Thus RHom of these local systems, computed by cochains on Y, is zero off the diagonal. On the diagonal it has one copy of k in each of degrees zero and one, with all other groups zero.

Choose a finite two-dimensional triangulation of the mapping torus with C a subcomplex, subdividing once more to make it a full subcomplex. Such a triangulation comes from the cylinder of the piecewise linear doubling map with a fixed vertex and its end identifications. Use covariant diagrams on the face poset P of the nonempty simplices of Y. The incidence algebra has global dimension at most two by the bar resolution on strict face chains. A local system gives a diagram with invertible structure maps. The same bar resolution computes RHom between two such diagrams by simplicial cochains on the barycentric subdivision with the fiberwise Hom local system: a chain of faces contributes a map from the first fiber to the last, and parallel transport identifies it with the local coefficients on that simplex. The preceding calculation applies in this ordinary module category.

Let J be the left Kan extension of the constant line on the face poset of C to P. Its derived left Kan extension is concentrated in degree zero. At a simplex of Y it is computed by the chains of the poset of its nonempty faces contained in C. The intersection with the full subcomplex C is empty or a simplex, so those chains have no higher homology. Inducing the length-one projective resolution over the circle face poset gives a projective resolution of J of length at most one, since induction takes representables to representables. By adjunction RHom(J,Vₘ) is the cochain complex of C with coefficients Vₘ. Its H⁰ and H¹ are the invariants and coinvariants of the cyclic permutation, both one-dimensional.

## Marking the fixed line

Adjoin one source vertex to the incidence algebra with crossing module J. A representation of the resulting triangular algebra B₀ consists of a space L, a diagram V and a map J⊗ₖL→V. Give Xₙ the space k at the new vertex, Vₙ on P, and the map corresponding to vₙ. The old simples retain their projective resolutions. The new simple has first syzygy J at the old vertices, so gl.dim B₀≤2.

For two such diagrams the derived Hom is the fiber of the vertex-to-arrow map

    k ⊕ RHom_P(Vₙ,Vₘ) → RHom_P(J,Vₘ).

Indeed the presentation by the free column on the new vertex and the column on Vₙ has kernel the old column on J. Resolving the columns yields the fiber formula. In degree zero the k at the new vertex maps onto the target via vₘ. In degree one on the diagonal the map is nonzero: deform t to (1+ε)t with ε²=0, keeping x fixed. This respects the relation and defines a self-extension. Pulling it back along the marked line on C gives the class of vₙ in the coinvariants of Vₙ. It is n times the class of one basis vector, hence nonzero. By the previous dimensions this degree-one map is an isomorphism. Off the diagonal its source is zero. The long exact sequence gives precisely

    RHom_B₀(Xₙ,Xₙ) ≃ k,          RHom_B₀(Xₙ,Xₘ) ≃ k[−2]  (n≠m)

as complexes of vector spaces. At any old face vertex a the dimension of Xₙ is n, and at the marking vertex b it is 1.

Make a further ordinary algebra B by adding two sinks and a free arrow from every vertex of B₀ to each sink. There are no new relations beyond those induced by old relations. Extend every Xₙ by zero there. The two new rows of the crossing bimodule are projective on the side of B₀, being sums of representables. Induction of old projectives is exact and the difference between the induced module and zero extension is a projective module supported on the sinks. The triangle from these columns, or their short exact presentation, preserves the displayed RHom on the zero extensions and gives gl.dim B≤2.

These sinks ensure Hom_B(DB,B)=0, with D the k-dual. For a map from an indecomposable injective I to a vertex projective P′, at least one new sink has zero I-component. Along the free arrow to that sink from any old vertex, the map on P′ is injective, since appending that arrow preserves every independent path class. Commutativity forces the map I→P′ to be zero on the old vertices. If I is based at a sink, its one-dimensional fiber there is hit by an incoming arrow from an old vertex (dualize the nonzero path consisting of that arrow). This forces that component of the map to vanish too. The other injectives are zero at the sinks.

## Weighted traces in a triangular dg category

Let P•→B be a finite projective B-bimodule resolution in degrees −2,−1,0, with initial term P⁰=⊕ᵥ Beᵥ⊗eᵥB. Such a minimal resolution exists: B is split basic, and bimodule Ext from B to a tensor product of a simple with the dual of a simple computes ordinary Ext between those simples by tensor–Hom adjunction. These are all the simple bimodules, giving the asserted length. Put Θ=Hom_{Bᵉ}(P•,Bᵉ), flipping the two bimodule sides. For finite modules V,W one has naturally

    RHom_B(Θ⊗ᴸ_B V,W) ≃ D RHom_B(W,V).

Term by term this is the matrix trace pairing for a finite projective bimodule. The complex Θ has cohomology only in degrees 1,2: its H⁰ is Hom_{Bᵉ}(B,Bᵉ) with flipped sides, identified by tensor duality with Hom_B(DB,B), already zero.

For each vertex v define uᵥ:Θ→P• by dualizing the inclusion of its initial summand and then including that same summand in P•. Under the displayed pairing, composing uᵥ with the augmentation on V gives the trace functional on End_B(V) taken at vertex v. Take the two-vertex-block triangular dg category T, with B on each diagonal and crossing bimodule

    F = Cone(Θ → P•⊕P•),        with map (uₐ,−u_b).

For Xₙ take the diagram Zₙ with Xₙ on both blocks. On the two branches of the crossing use the two augmentations scaled by 1 and n. Together they define a map F⊗ᴸ_B Xₙ→Xₙ: their obstruction on Θ⊗ᴸ_B Xₙ is a functional on End_B(Xₙ)=k, and its value at the identity is n−n·1=0. The exact triangle therefore extends the map. Equivalently one can choose a null-homotopy on the finite projective models and use it on the shifted cone term. This defines a dg diagram; the calculations below only use its two branch projections.

Write Hₙₘ=RHom_B(Xₙ,Xₘ). The crossing mapping complex Kₙₘ is the fiber of Hₙₘ²→D Hₘₙ. The degree-zero map on the diagonal sends (h,k) to nh−k. It is onto, with kernel spanned by (1,n). Off the diagonal both degree-zero spaces vanish. The previous cohomology calculation gives H⁰Kₙₘ equal to this line on the diagonal and zero off it, H¹Kₙₘ=0, and H²Kₙₘ two copies of H²ₙₘ. Its only other possible group is H⁻¹Kₙₘ=D H²ₘₙ.

Derived Hom from Zₙ to Zₘ is the fiber of Hₙₘ²→Kₙₘ by the two-column presentation of a triangular diagram. Projecting to the branches gives (h−k,mh−nk) on cohomology. In degree zero its image is all of H⁰Kₙₘ. In degree two its matrix is invertible for n≠m, and the two sides are zero for n=m. This leaves no Hom in any nonzero shift. In degree zero the diagonal Hom is the scalar line seen on the two blocks; off the diagonal it is the line D H²ₘₙ. Restriction to a block distinguishes all the Zₙ. A cross map restricts to zero on both blocks. For the triangle from the second-block subobject to the diagram and then to the first-block quotient, such a map kills the subobject map and has zero composite with the quotient map. This follows from the two one-block adjunctions. Consequently it factors both through the quotient of its source and through the subobject of its target, giving zero for the composite of two cross maps. [Fiber and trace formulas](2026-12-04-005911-linear-growth-from-truncated-lie-cochains.md#a-triangular-dg-algebra-with-vanishing-positive-extensions)

## A tilting object which sends the diagrams to ordinary modules

The bimodule F has cohomology only in degrees zero and one. This follows from H⁰Θ=0, the length-two resolution, and the two degree-zero augmentations of the branch resolutions. Write U,V for the sums of the representables of the two blocks, ordered so that the crossing Hom is from U to V. Each diagonal Hom is concentrated in degree zero and the reverse crossing Hom is zero. Thus the sole possible nonzero shifted Hom among U,V is from U to V[1].

Take a basis of this finite space, of size m, to form the triangle

    Vᵐ → U′ → U → Vᵐ[1].

Then G=U′⊕V is tilting in per T. Indeed the coordinate projections from Vᵐ onto V hit the chosen basis, so Hom(U′,V[j])=0 for j>0. The triangle also gives Hom(V,U′[j])=Hom(U′,U[j])=0 for j>0, and then Hom(U′,U′[j])=0 there. The absence of negative Hom persists under extensions on either side, so it holds between all summands of G. The same triangle puts both U and V in thick(G), giving generation.

Take A=End(G), with multiplication by composition. Its dg endomorphism algebra is quasi-isomorphic to A by truncation, giving the derived Morita equivalence from per T to per A by RHom(G,−). This finite-dimensional algebra has finite global dimension. For details, the equivalence on the unbounded dg module categories identifies objects with finite total cohomology on each side: testing on G or on the original finite sum of block representables gives equivalent total-finiteness conditions since each is in the thick closure of the other. A T-diagram with finite total cohomology is perfect. Each vertex restriction is perfect over B by finite global dimension, and the crossing bimodule is perfect over Bᵉ, so the two-column triangle expresses the diagram in perfect columns. It follows that every finite A-module is perfect, hence the finitely many simple projective dimensions bound global dimension.

Finally RHom(U,Zₙ) and RHom(V,Zₙ) are concentrated in degree zero by evaluation on their respective blocks. The triangle defining U′ shows the same for RHom(U′,Zₙ). Therefore RHom(G,Zₙ) is an ordinary right A-module up to quasi-isomorphism. Full faithfulness gives exactly the Hom and Ext asserted in the theorem, including the scalar strict endomorphism rings. All constructions of A are independent of n.

## Canonical implications

SOP-023 has an affirmative answer for an infinite family of bricks over one finite-global-dimension algebra and hence also for finite oversized families. All off-diagonal Hom spaces are nonzero in both directions. [Finite family with explicit counts](2026-12-04-015842-oversized-finite-families-of-bricks.md)
