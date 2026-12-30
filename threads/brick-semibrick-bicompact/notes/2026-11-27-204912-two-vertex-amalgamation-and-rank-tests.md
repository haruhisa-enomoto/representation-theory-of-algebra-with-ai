# Compressing top and socle to two vertices

Date: 2026-11-27T20:49:12+09:00
Agent: OpenAI Codex, rank reduction investigation
Status: proved/agent, pending independent audit and owner check.

Work over an algebraically closed field k, with finite-dimensional basic algebras and left modules. An algebra is E-finite when its two-term silting fan contains every integral weight. We use the [fixed-algebra equivalence](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md) with having just finitely many bricks per dimension. All arguments defining the functors work over an arbitrary field for split basic algebras. Status: proved/agent.

## Restriction and the two defects

Write A=(⊕ᵢ k eᵢ)⊕J with J its radical. For a partition of the old vertices into blocks b, put p_b=Σ_{i∈b}eᵢ and C=(⊕_b k p_b)⊕J⊂A. This subalgebra has radical J with its original multiplication and radical powers. Write topᵢ and socᵢ for the i-components of the top and socle. For all finite A-modules M,N there is a natural decomposition as vector spaces

    Hom_C(M,N) = Hom_A(M,N) ⊕ ⨁_{i≠j in the same block} Hom_k(topᵢ M, socⱼ N).

In fact any C-map preserves each block. For a∈eₗJeᵢ, the off-diagonal components from Mᵢ′ to Nᵢ, i′≠i, are killed by a. The off-diagonal components out of Mₗ kill aMᵢ. This follows by applying fa=af to each old summand and projecting onto each target summand. Varying a shows that precisely the displayed off-diagonal maps are allowed. The diagonal components commute with J and every eᵢ.

Use a partition into two nonempty blocks marked + and −. In the chosen sector the top is supported on + and the socle on −. Restriction is fully faithful on the whole sector by the formula. Every nonsimple brick occurs in such a sector for at least one partition since a common simple constituent of its top and socle would give a noninvertible nonzero endomorphism. The semisimple and one-vertex cases contribute only finitely many bricks.

The C-modules that extend to the sector have an intrinsic description. Let X be a C-module in this sector, and write X_b=p_bX. For i∈b set

    Rᵢ = (eᵢJ)X ⊂ X_b,                    Kᵢ = {x∈X_b : (Jeᵢ)x=0},
    Dᵢ = ⋂_{j∈b, j≠i} Kⱼ,                S_b = ⋂_{i∈b} Kᵢ = (soc X)_b.

The intersection with no indices denotes X_b. The radical at b is Σ Rᵢ. The products (Jeⱼ)(eᵢJ) are zero for i≠j, so Rᵢ⊂Dᵢ. The images of Dᵢ in X_b/S_b are linearly independent subspaces. Indeed a sum of vectors from the other Dⱼ is killed by Jeᵢ, while Dᵢ∩Kᵢ=S_b. In the chosen sector S_+=0 and Σ_{i∈−} Rᵢ=X_−. Define additive functors

    T(X) = X_+ / Σ_{i∈+}Dᵢ,             U(X) = ker( ⨁_{i∈−}Rᵢ → X_− ).

Then X extends precisely when T(X)=U(X)=0. For an actual module its old i-space at + equals Dᵢ because that block has zero socle. Its old i-space at − equals Rᵢ because that block has zero top. Conversely the two tests give direct decompositions of the two blocks into these spaces. For each a∈eⱼJeᵢ, all other summands at the source are killed by a since Rₕ⊂Dₕ. Its image lands in the indicated old j-space since it lands in Rⱼ. Thus declaring the old idempotents to be the corresponding projections gives the unique extension of the action. This also constructs the inverse on maps. The elementary incoming images and outgoing kernels in [the incidence gluing result](2026-11-27-141831-identifying-vertices-of-incidence-algebras.md) served there to construct general glued modules from representation-finite factors. The two vanishing tests here describe the image of restriction for arbitrary A.

Both defects are coherent functors: a basis of each piece of J expresses each Rᵢ and Dᵢ as the image or kernel of a finite matrix of maps between vertex evaluations. At a fixed two-vertex dimension vector, the sign sector is open (a stacked map at + is injective and a combined image map at − is surjective). Inside this sector the extension locus is closed: dim T=dim X_+−Σ dim Dᵢ and dim U=Σ dim Rᵢ−dim X_− are nonnegative and lower semicontinuous, by the rank inequalities. Finiteness of bricks of any fixed A-vector implies finiteness of liftable bricks of every fixed two-vertex vector since only finitely many old vectors refine it; the converse holds by full faithfulness and the finitely many partitions. The same equivalence holds for total finiteness. Hence Démonet for arbitrary algebras is equivalent to the relative statement that, for every such decorated two-vertex algebra, fixed-vector finiteness for its liftable bricks implies total finiteness, provided the fixed-vector hypothesis holds for all partitions of the same A. Without that last hypothesis the separately imposed relative implication is a sufficient condition; equivalence with the original conjecture only concerns the joint hypothesis and conclusion over the finite set of partitions. The ordinary two-vertex theorem supplies no control over an arbitrary closed sublocus of a brick family.

## A faithful brick prohibits every proper vertex identification

Take a connected bipartite Dynkin tree with n≥2 vertices, oriented from black to white. Its path algebra A is representation-finite and J²=0. Let M have k at every vertex with every arrow acting as the identity. The graph is connected, so End M=k. M is faithful because the old idempotents and the individual arrows act by distinct matrix units. For every proper amalgamation C as above at least one of E-finiteness and brickness of the restricted M fails:

* If a block mixes the colors, the Hom formula gives a nonzero nilpotent endomorphism from an old black top to an old white socle.
* Otherwise C is the path algebra of the connected bipartite quotient multigraph, with n−1 arrows on r<n vertices. For representations of dimension one at each block with all arrows nonzero, connectivity forces End=k. Scaling bases to normalize the arrows along a spanning tree leaves n−r free independent nonzero arrow scalars. Consequently C is E-infinite by the fixed-vector criterion. The restricted M is still faithful, so imposing any further nonzero ideal of relations removes this very brick.

This proves that even one specified faithful brick of a representation-finite algebra of arbitrarily large rank cannot be preserved together with E-finiteness by any proper amalgamation. In the extreme partition by color the algebra of the alternating path A_n becomes the (n−1)-Kronecker algebra. In its (1,1) projective brick space P^{n−2}, the liftable points are precisely the n−1 coordinate points. In fact a lift fixes one old black source and one old white target, and there is at most one arrow joining any such pair. In A₄, oriented 1→2←3→4, the two defects are independent already at this vector. Take both arrows out of 3 to make T=0,U≠0. Take both arrows into 2 to make U=0,T≠0.

## Obstruction for arbitrary exact functors that carry simples to semisimple modules

Write H(r) for the maximum height of a positive root of a simply laced Dynkin graph on at most r vertices, so H(2)=2, H(3)=3 and H(4)=5. If B is basic E-finite of rank at most r, every brick X with Loewy length at most two has composition length at most H(r). Indeed if X is nonsimple it factors through B/(rad B)² and its top and socle have disjoint support. Every old vertex occurring in X occurs in its top or socle because its radical is semisimple. At a top vertex there is no socle, hence no incoming arrow image; at a socle vertex the space equals the radical, so all outgoing arrows act as zero. Kill all unused vertices and all arrows except those from top to socle. The resulting algebra is a bipartite hereditary quotient of B, hence E-finite and Dynkin. The dimension vector of X on a connected component is a positive root, giving the bound. For a simple it is immediate.

Let F:mod A_n→mod B be a k-linear exact functor carrying each old simple to a nonzero semisimple module. The full thin interval M of the alternating path has each old simple exactly once. Thus F(M) has length at least n and Loewy length at most two. If F(M) is a brick and B is E-finite then n≤H(r). In particular, even allowing arbitrary exact functors that send all simples to nonzero semisimple modules cannot give a fixed-rank reduction preserving a single prescribed faithful brick. This covers ordinary vertex push-downs when they send simples to simples. There is no assumption that the nonzero simple images are pairwise Hom-orthogonal.

There is also an obstruction with unrestricted images of simples if full faithfulness on the whole sign sector is required. In one alternating path A_{mL}, take m pairwise disjoint intervals of length L≥2. Their bricks belong to the same sign sector, are pairwise Hom-orthogonal, and have size L. Fully faithful realization of this sector (or just these objects and their Hom spaces) gives a semibrick of m objects. E-finiteness of a rank-r target forces m≤r by the fixed-algebra semibrick independence theorem. For a uniform size threshold this applies even to retaining only bricks above that threshold. It does not address a source-dependent cutoff designed to keep only a cofinal family of bricks.

None of these obstructions excludes a construction tailored to a hypothetical counterexample that keeps only a selected unbounded subfamily and sends old simples to longer modules. The [three-arrow universal chart](2026-11-27-072754-two-polynomial-kronecker-encodings-and-extension-tests-on-traces.md) and [full exact abelian subcategory theorem](2026-11-27-152729-exact-abelian-subcategories-and-generating-sets-of-bricks.md) give complementary accounts of broad embeddings and their rank restrictions.
