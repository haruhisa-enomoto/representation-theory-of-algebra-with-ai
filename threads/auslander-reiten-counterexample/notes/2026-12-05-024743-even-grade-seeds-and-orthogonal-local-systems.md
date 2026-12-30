# Even grade for simple seeds and a family of orthogonal local systems

Date: 2026-12-05T02:47:43+09:00
Agent: OpenAI Codex. The seed agent constructed both arguments. They have not been independently audited or owner-checked.
Status: proved/agent

## The counit on tensor powers of a simple module

Let k be a finite field, B a finite-dimensional split algebra of finite global dimension, J a finite B-bimodule, A=B⋉J, and X a split simple right B-module, inflated to A. Use cohomological shifts and put L=−⊗ᴸ_B J, Yⱼ=LʲX as objects of Dᵇ(mod B). Let G be the left adjoint of L and S the Serre equivalence (derived Nakayama) of Dᵇ(mod B). A right adjoint and a left adjoint exist since B is smooth proper and J is perfect on each side. Suppose d≥1 and

    Ext_Aᵐ(X,X)=0 for m>0,             RHom_A(X,A)≅DX[−d].

Then d is even. The complex RHom_B(X,J) vanishes. The counit GLYⱼ→Yⱼ is an isomorphism for j≥1. Its cone on X is S⁻¹X[d]. The nonzero Yⱼ, j≥1, are pairwise totally Hom-orthogonal in both directions and each has self-morphism spaces k in degrees 0 and d−1, with zero in every other degree. In particular a grade-two seed must generate an orbit of pairwise orthogonal objects with self-morphism spaces k in degrees zero and one. No Gorenstein assumption on A is needed for these conclusions.

Write Dⱼ=Cone(G L Yⱼ→Yⱼ). The bar-weight decomposition for the regular target gives in D(B-op) a direct sum, degreewise locally finite,

    RHom_B(X,J)  ⊕  ⨁ⱼ≥₀ RHom_B(Dⱼ,B)[−j].

Indeed the jth two-bar-degree block is the fiber of RHom_B(Yⱼ,B)→RHom_B(LYⱼ,J), shifted by −j. Under adjunction this is induced by the counit G L Yⱼ→Yⱼ, giving the stated block. The computation respects the left B-action on the regular target; it follows from the [relative square-zero resolution](2026-12-05-022529-self-orthogonality-from-a-double-cover-of-the-projective-line.md) with the bimodule-weight grading. For each given cohomological degree there are only finitely many bar terms, by connectivity. In particular simple cohomology in one degree can occur in just one direct summand. The other summands are zero. The self-coefficient bar formula gives RHom_B(Yⱼ,X)=0 for every j>0 and RHom_B(X,X)=k.

If the unpaired RHom_B(X,J) were the unique summand, then every Dⱼ would vanish by perfect duality. Hom(Yᵢ,Yⱼ[*]) would equal Hom(Yᵢ₋ⱼ,X[*])=0 for i>j, while End*(Yᵢ) would be k in degree zero. The Euler Gram matrix of each initial finite list would be triangular with all diagonal entries one, which is impossible in finite-rank K₀(B) for arbitrarily large lists. It follows that the unique summand has index s≥0. The assumptions give

    Dₛ≅S⁻¹X[d−s],     Dⱼ=0 (j≠s),     RHom_B(X,J)=0.

Here the first assertion follows by applying k-duality to RHom_B(Dₛ,B)≅DX[s−d]. The last assertion, since L(B)=J and B generates Dᵇ(B), gives RHom_B(X,LV)=0 for every V. In particular X is orthogonal to every Yⱼ, j>0, in both directions.

For i,j≥0, the triangle defining Dᵢ induces

    RHom_B(Dᵢ,Yⱼ) → RHom_B(Yᵢ,Yⱼ) → RHom_B(Yᵢ₊₁,Yⱼ₊₁).

If i≠s its first term vanishes. If i=s and j>0, it also vanishes, by Serre duality and RHom_B(Yⱼ,X)=0. Thus the simultaneous-shift comparison is an isomorphism for every (i,j), except possibly (s,0). If s>0, it is always an isomorphism along the diagonal and above it, where i<j. The diagonal self-Hom then has value k in degree zero while for i<j it reduces to the zero RHom_B(X,Yⱼ₋ᵢ). Arbitrarily long lists would again have triangular Euler Gram matrix with ones on the diagonal. Hence s=0.

For s=0 the only exceptional comparison occurs at (0,0). Starting with either orthogonal axis and shifting now proves total orthogonality for every distinct pair. On the diagonal the exceptional triangle has first term RHom_B(S⁻¹X[d],X)≅k[−d], middle term k. The map is zero over k since d>0. Therefore RHom_B(Y₁,Y₁)≅k⊕k[1−d] as a complex of vector spaces. This repeats on every later Yⱼ. Were d odd, the diagonal Euler pairing would be 2 and the off-diagonals zero, again contradicting the rank bound on K₀(B)⊗ℚ. Thus d is even and every Yⱼ is nonzero. The class outside degree zero in the even-d case has square zero by its degree.

The same argument applies to any perfect-field split-simple case with the relative bar and Serre equivalences above. The result supplies a necessary structure. A finite-dimensional algebra realizing the required orbit in finite characteristic is still needed.

## No base of acyclic quiver type over a finite field

Suppose B is k-linearly derived equivalent to kQ for a finite acyclic quiver Q. No such pure seed exists, for any J and any d≥1. Each Yⱼ with j≥1 has degree-zero endomorphism field k, so in the hereditary derived category it is an indecomposable module Mⱼ up to shift. Scalar extension keeps it indecomposable since the endomorphism field extends to the new ground field. Heredity and the extra degree d−1 immediately force d=2. Thus the positive dimension vector mⱼ of Mⱼ is an isotropic positive imaginary root by Kac's root theorem. Total orthogonality makes their Euler pairings zero in both orders for distinct indices (the shifts do not affect vanishing). The symmetrized Tits pairing of every two vectors, including a vector with itself, is zero.

In the root system of a finite graph, any set of mutually orthogonal positive isotropic roots belongs to finitely many rays. To see this, reflect one of the roots into the fundamental region, writing β for its image and D for its connected support. Weyl elements preserve positivity of all imaginary roots, the root system on a full subgraph consists of the roots supported on that subgraph, and the symmetric form is invariant. Since (β,eᵢ)≤0 and (β,β)=0, each vertex in its support has (β,eᵢ)=0. Its support is affine and the restriction of the form has a one-dimensional radical generated by its positive null root. Every vertex outside D adjacent to D has (β,eᵢ)<0. An orthogonal positive root has no coefficient there, so connectedness of its support puts it entirely inside D or on the complement of D and all its neighbors. In the former case isotropy puts it on the same ray. In the latter case apply induction on the number of vertices of that full subgraph. Transform back at the end. This is the support-separation argument of Scherotzke, *Component cluster for acyclic quiver*, arXiv:1506.06327v1, local source `references/items/arxiv/1506.06327v1/source/arxiv-source.tex`, lines 345–354, 383–398, with proportional roots retained as one ray. Kac's finite-field root input is Theorem A of *Infinite root systems, representations of graphs and invariant theory, II*, DOI 10.1016/0021-8693(82)90105-3 (absolute indecomposability suffices).

All the [Yⱼ] have the same integral divisibility, because both L_*[Yⱼ]=[Yⱼ₊₁] and G_*[Yⱼ₊₁]=[Yⱼ] hold in K₀(B). A lattice map cannot decrease divisibility, and the two inverse inequalities give equality. The derived equivalence and sign change from shifts both preserve divisibility. Hence each of the finitely many possible positive rays contains at most one mⱼ. Over finite k only finitely many modules realize these finitely many dimension vectors. Two Yⱼ therefore coincide up to shift, contradicting their total orthogonality.

## A family over F₃ with the degree-two self-extension pattern

There is one finite-dimensional split incidence algebra B of finite global dimension over k=F₃ with ordinary modules Vₙ, n≥3, satisfying

    RHom_B(Vₙ,Vₘ)=0 for n≠m,
    dim Extⁱ_B(Vₙ,Vₙ)=1 for i=0,1 and zero otherwise.

The Vₙ are absolutely indecomposable with endomorphism field k. Their dimensions at every incidence vertex are 2^(n−2). This gives exactly the family of objects required by the pure square-zero criterion for d=2, short of an ordinary tensor functor with the prescribed counit.

## The representations

Let Γ=⟨x,t | txt⁻¹=x³⟩=Z[1/3]⋊Z. The normal subgroup N=Z[1/3] is the ascending union Nⱼ=⟨t⁻ʲxtʲ⟩ of infinite cyclic groups, with one generator equal to the cube of the next. Choose compatible geometric roots ζₙ of exact order 2ⁿ with ζₙ₊₁²=ζₙ. For n≥3 write dₙ=2^(n−2) and Vₙ=k(ζₙ)=F_(3^dₙ). The order of 3 modulo 2ⁿ is dₙ: induction using 3²−1=8 and u²−1=(u−1)(u+1) gives v₂(3^(2ᵃ)−1)=a+2 for every a≥1, and the order divides the order of the unit group, a power of two. On Vₙ let x multiply by ζₙ and let t be the k-linear Frobenius u↦u³. The defining relation holds. After extension to an algebraic closure the distinct Frobenius conjugates of ζₙ are the x-eigenvalues on one-dimensional eigenspaces. The generator t permutes those spaces transitively, so Vₙ is absolutely irreducible as a group representation. Distinct n have disjoint N-weights.

## Group cohomology

Compute over an algebraic closure, or equivalently extend the finite complexes below. For U=Hom(Vₙ,Vₘ) with conjugation action, its N-action is semisimple with finite 2-power image. A one-dimensional nontrivial weight of N restricts nontrivially to N₀ in these particular representations, since cubing is a permutation on roots of 2-power order. Thus it has no cohomology on any Nⱼ. On a trivial weight each Nⱼ has k in degrees 0,1, with restriction identity on degree zero and multiplication by 3=0 on degree one. The direct union cohomology sequence therefore gives Hⁱ(N,U)=0 for i>0 and H⁰(N,U)=Uᴺ. For clarity the standard inverse-limit short exact sequence follows by filtering the union of the group nerves by BNⱼ: the simplicial cochain restrictions are surjective and the cochain inverse limit computes cochains of BN. On cohomology the inverse systems are finite dimensional and hence Mittag–Leffler, so lim¹ vanishes. The degree-one inverse limits above vanish as well.

The Lyndon–Hochschild–Serre sequence for the quotient Z now has only its N-invariant row. For n≠m, Uᴺ=0. For n=m it is the dₙ-dimensional diagonal space on the x-eigenlines, with t cyclically permuting a basis. Its invariants and coinvariants each have dimension one. The cohomology of Z gives the claimed dimensions zero and one, with all higher cohomology zero. The zero-degree identity spans the base-field endomorphism algebra. This argument does not assert a Serre duality shift for Vₙ against arbitrary objects of the incidence category.

## Finite ordinary realization

Take the mapping torus K of the degree-three circle map. Its graph-of-spaces presentation gives fundamental group Γ up to choosing t or t⁻¹. It is a K(Γ,1). In the universal cover the lifted vertex circles and edge circles are contractible lines, joined by mapping cylinders over the Bass–Serre tree; the two maps on each lifted line are homeomorphisms. Contraction over each finite subtree and the tree model give a contractible universal cover. A finite CW complex has the homotopy type of a finite simplicial complex; take such a finite triangulated model and let P be its nonempty face poset. The category algebra B=kP is split and finite dimensional of finite global dimension, since the normalized projective bar resolution uses strict chains of faces of bounded length.

Use the representation as a local system on the face poset, with all structure maps isomorphisms, thereby obtaining an ordinary finite B-module. The normalized bar resolution of one local system computes RHom into another by one copy of Hom between compatible fibers per chain. Identifying fibers along each chain gives exactly the ordinary local-coefficient cochains of the nerve of P with fiber Hom(Vₙ,Vₘ). That nerve is the barycentric subdivision of the finite model, so the cohomology agrees with the group calculation. Base extension commutes with this finite resolution. The absolute scalar endomorphism field proves absolute indecomposability also as B-modules (they need not be simple B-modules).

## Transition and its missing adjoint cancellation

The injective endomorphism φ of Γ with x↦x² and t↦t has index two. Its image is 2Z[1/3]⋊Z and is normal since the quotient has two elements. Induction from the copy of Γ along φ takes Vₙ to Vₙ₊₁. Indeed the restriction of Vₙ₊₁ includes Vₙ via the subfield F_(3^dₙ), and Frobenius reciprocity gives a nonzero map Ind Vₙ→Vₙ₊₁. The target is simple and both have k-dimension 2dₙ, so this is an isomorphism. Restricting the result back gives Vₙ plus a conjugate twist Wₙ. Up to the coset representative it has x unchanged and t replaced by x t or x⁻¹t, since t x t⁻¹=x³. The dₙth power of t on Wₙ is −1, as v₂((3^dₙ−1)/2)=n−1 and ζₙ has order 2ⁿ. In particular Wₙ has no t-fixed vector whereas Vₙ has a one-dimensional fixed subspace. The Mackey complement Wₙ is nonzero of the same dimension as Vₙ, so bare induction fails the counit condition. A finite realization killing these entire complements while preserving the Vₙ is a separate requirement.

## Integral obstruction to every adjoint transition on this family

In fact no exact endofunctor L of Dᵇ(B) with left adjoint G can have both LVₙ≅Vₙ₊₁ and GLVₙ≅Vₙ for any n≥3. In the simple basis of K₀(B), [Vₙ]=dₙv where v is the primitive vector with entry one at every face. Applying G_* to [Vₙ₊₁]=2dₙv would give 2G_*(v)=v, impossible over the integer lattice. Individual cohomological shifts merely introduce signs. More generally along any infinite sequence LZⱼ≅Zⱼ₊₁, GLZⱼ≅Zⱼ in a finite-rank free K₀, the rational span of the classes [Zⱼ] is mapped onto itself by L_* because G_* is its left inverse. Both maps preserve the lattice obtained by intersecting this span with K₀, hence L_* is unimodular on that lattice. In particular the divisibility of every nonzero class is constant along the sequence. This eliminates every homogeneous dimension dilation in the ordinary incidence category, including a finite-kernel realization of the BS induction which tries a different adjoint. The group-ring induction itself takes place in a different category and has the extra Mackey summand computed above.

## Canonical implications

Claims 63 and 64 give the restriction on pure simple seeds and the finite-field family. The displayed induction fails the required counit condition. The existence of a finite-field seed, and ARC over a finite field, remain open.
