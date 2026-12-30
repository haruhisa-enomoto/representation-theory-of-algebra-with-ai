# Finite intersection with Auslander–Reiten components over self-injective algebras

Date: 2026-12-04T03:59:34+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional self-injective algebra over an algebraically closed field. A family of pairwise nonisomorphic indecomposables with all positive mutual Ext groups zero has finite intersection with every stable and every ordinary Auslander–Reiten component.

More precisely, there is an integer m≥1 depending only on A with the following properties. A stable component containing a nonprojective self-orthogonal indecomposable has finite Dynkin tree class or tree class A∞, the one-sided infinite line. In the latter case its family members have distance less than m from the end in the tree, and there are at most m² such members in the component. In the finite Dynkin case the number is at most m times the number of tree vertices. The [symmetric component theorem](2026-12-04-030705-stable-auslander-reiten-components-of-symmetric-algebras.md) separately gives at most one in every stable component when A is symmetric.

## A uniform Nakayama period on rigid modules

Pass to a basic algebra. It is Frobenius, since the indecomposable injectives permute the indecomposable projectives and the basic regular module contains each once. Thus the Nakayama equivalence ν is twisting by an algebra automorphism σ, up to the choice of inverse convention. The algebraic group Aut(A) has finitely many connected components. Take m equal to the order of σ in its component group. For every rigid module X the change-of-basis orbit of its action matrices is open. The stabilizer of its isomorphism class under twisting is therefore an open subgroup of Aut(A): it is the inverse image of that orbit under the morphism sending an automorphism to the twisted representation. It contains the identity component. In particular νᵐX ≅ X simultaneously for all rigid X.

Work in stable modules and write τ for Auslander–Reiten translation. For a nonprojective self-orthogonal X and every positive multiple r of m,

    Hom̲(X,τ⁻ʳX) ≅ Hom̲(τʳX,X) ≅ Hom̲(Ω²ʳX,X) = Ext²ʳ(X,X) = 0.

Here τ ≅ Ω²ν, and τ and Ω commute. Also, if two different translates τᵃX and τᵇX with b>a belong to the family, then b−a cannot be a multiple of m: the stable identity would give an element of Ext²⁽ᵇ⁻ᵃ⁾(τᵃX,τᵇX). Thus there are at most m members per translation orbit. [Orbit proof and the openness criterion](2026-12-04-012635-self-orthogonality-for-group-algebras-and-translation-orbits.md#a-bound-on-a-single-auslanderreiten-orbit)

## A nonzero mesh path gives a stable morphism

By Riedtmann's structure theorem a stable component admits a translation covering ℤT → Γ, where T is its locally finite valued tree. The residue division rings are k. Opposite arrow spaces in a mesh are perfectly paired, so the two valuations on each edge agree. Retain that common integer as its arrow multiplicity. The vertices of T parametrize the translation orbits upstairs. Riedtmann, *Algebren, Darstellungsköcher, Überlagerungen und zurück*, Struktursatz 1.5 · [Valued formulation in Iyama–Nakaoka–Palu, arXiv:1805.03776v3, local TeX line 4184](https://arxiv.org/abs/1805.03776v3)

The reconstruction theorem of Iyama–Nakaoka–Palu, in the form for the stable category of mod A, identifies its morphism spaces graded by radical layers and completed in path length with the complete mesh category of its Auslander–Reiten species. Its hypotheses hold because mod A is Krull–Schmidt with enough projectives, almost split sequences and source morphisms. In particular a nonzero homogeneous mesh morphism gives a nonzero stable morphism with the same endpoints. Completion imposes no additional relations in a fixed finite degree, since the mesh ideal is homogeneous and the quiver locally finite. [Iyama–Nakaoka–Palu, *Auslander–Reiten theory in extriangulated categories*, local TeX lines 3471–3485 and 4039–4047](https://arxiv.org/abs/1805.03776v3)

Fix a lift x of X in ℤT. Paths beginning downstairs at X lift uniquely after choosing x, with the same arrow spaces. The path space decomposes by the endpoint of the lift. All terms of a mesh relation and its products have the same lifted endpoint, so the same decomposition holds after imposing relations. In particular a nonzero homogeneous class from x to τ⁻ʳx upstairs gives one from X to τ⁻ʳX downstairs.

For a finite connected subtree Q of T containing the tree vertex v under x, paths in ℤT may be projected to ℤQ by setting everything outside ℤQ to zero. Each mesh relation projects to the relation on Q or to zero. This is surjective on paths, hence also on homogeneous mesh morphisms between retained endpoints. On the repetition of a tree we can choose a basis and its dual on each paired pair of arrow spaces, propagating in both translation directions. Each such orbit of paired arrow spaces is an infinite line, so the choices are consistent. Choosing the usual sign on the reverse arrows gives the preprojective mesh relations for Q. Consequently the degree 2r paths from x to τ⁻ʳx in the mesh category of ℤQ identify with the degree 2r corner at v in the ordinary graded preprojective algebra of the oriented multiquiver Q. Indeed a closed walk on a tree uses each unoriented edge equally often in both directions, and each reverse traversal advances the repetition coordinate by one. This also identifies the homogeneous path spaces directly for any fixed radius of an infinite tree.

## Excluding a finite non-Dynkin subtree

Suppose Q is finite, connected and non-Dynkin, with adjacency matrix C counting edge multiplicities. Etingof–Eu's matrix Hilbert series for its preprojective algebra is (I−Ct+t²I)⁻¹. Write P₀(z)=1, P₁(z)=z and Pⱼ₊₁(z)=zPⱼ(z)−Pⱼ₋₁(z). The required corner in degree 2r has dimension (P₂ᵣ(C))ᵥᵥ. [Etingof–Eu, *Koszulity and the Hilbert series of preprojective algebras*, arXiv:math/0512287v1, local TeX lines 475–492](https://arxiv.org/abs/math/0512287v1)

The Perron eigenvalue λ of this finite connected graph is at least two: Q contains an extended Dynkin subquiver with spectral radius two. Its positive unit eigenvector has a nonzero v-coordinate. For λ=2, P₂ᵣ(λ)=2r+1. For λ>2 this value grows exponentially, by the two roots of u²−λu+1. The contribution from every other eigenvalue µ with |µ|≥2 is nonnegative, since the polynomial is even and positive on [2,∞). For |µ|<2 write µ=2cos θ; then P₂ᵣ(µ)=sin((2r+1)θ)/sin θ stays bounded. The spectral decomposition therefore gives (P₂ᵣ(C))ᵥᵥ>0 for all sufficiently large r. Taking a multiple of m contradicts the vanishing of stable Hom.

If T contains any finite non-Dynkin subtree, adjoining its path to v gives one containing v. A finite enlargement stays non-Dynkin by the same spectral-radius bound. Thus every finite subtree would have to be Dynkin.

## The infinite trees with only Dynkin finite subtrees

All multiplicities are one, since a double edge is already affine. Four neighbors of a vertex give an affine D₄ subtree; two distinct trivalent vertices and their connecting path likewise give a finite affine D subtree. An infinite locally finite tree with at most one trivalent vertex is a line, a ray or a tree with three arms. In the last case at least one arm is infinite. If the other two have lengths at least one and two, the three arms contain initial segments of lengths 1,2,5, giving affine E₈. Hence the only remaining branched tree is D∞ with two leaves adjacent to the fork and one infinite arm.

For any of these infinite trees the degree 2r corner at v again has dimension (P₂ᵣ(C))ᵥᵥ. For this fixed degree, keep the ball of radius 2r+1 and continue an arm outside it to a finite non-Dynkin tree, for instance by adding a four-valent vertex. All length 2r paths with the given endpoints and the mesh relations in that degree are determined inside the ball. The same is true of the indicated matrix coefficient. Thus the finite Hilbert-series theorem suffices in every degree.

On the integer line let S translate its basis eⱼ one step. The adjacency is S+S⁻¹, and the recurrence gives P₂ᵣ(S+S⁻¹)=∑_{j=−r}^r S²ʲ. Its diagonal coefficient is one at every vertex. On the one-sided ray label the vertices d=0,1,… from its end. Identify its adjacency with the restriction of line adjacency to the orthonormal vectors (e_{d+1}−e_{−d−1})/√2 in the antisymmetric subspace of the real line representation. The diagonal coefficient becomes 1−1_{r≥d+1}. In particular it is one for r=m whenever d≥m.

For D∞ take the symmetric and antisymmetric combinations of the two leaves. The antisymmetric vector is an adjacency eigenvector of eigenvalue zero. The symmetric subspace identifies with the reflection-invariant subspace of the integer line: the normalized sum of the leaves corresponds to e₀, the fork to (e₁+e₋₁)/√2, and successive vertices to (eⱼ+e₋ⱼ)/√2. The adjacency coefficient at the first edge is √2 and all subsequent coefficients are one, as required. At a leaf the diagonal coefficient of P₂ᵣ is (1+(−1)ʳ)/2, since P₂ᵣ(0)=(−1)ʳ. At any of the other vertices it is 1+1_{r≥j}. These calculations over ℝ compute integer dimensions from the Hilbert series in every characteristic. Taking a positive even multiple of m excludes every D∞ vertex.

We have excluded the two-sided line and D∞. On A∞ only tree vertices d<m remain, giving at most m translation orbits downstairs. Each contributes at most m different family members. A finite Dynkin tree has only finitely many translation orbits without any depth restriction. Finally each ordinary component meeting projectives is a union of finitely many stable components and projective vertices, since the algebra has only finitely many indecomposable projectives and each has finite valency. This proves the ordinary-component assertion as well.

## Canonical implications

For SOP-043, over a self-injective algebra over an algebraically closed field an infinite family meets infinitely many ordinary components, each finitely. Any maps between distinct components lie in the infinite radical. Whether all but finitely many members have distinct components in the nonsymmetric case remains open. The symmetric case has this stronger conclusion. The general and finite-global-dimension cases of SOP-043 remain open.
