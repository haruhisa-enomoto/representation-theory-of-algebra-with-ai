# Brick Hom spaces in the morphism algebra and tensor products

Date: 2026-11-27T21:23:58+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Work over an algebraically closed field and use basic finite-dimensional algebras. Let U₁,…,U_s and V₁,…,V_t be two finite semibricks in mod A; no assumption is made on Hom between the lists. Form the bipartite quiver having dim Hom_A(U_i,V_j) arrows from i on the first side to j on the second.

If the algebra T₂(A)=A⊗k(1→2) is E-finite, every such quiver is a Dynkin forest. Indeed an object of mod T₂(A) is a morphism in mod A. After choosing bases of the indicated Hom spaces a representation of the bipartite quiver gives a morphism

    ⊕U_i⊗k^{p_i} → ⊕V_j⊗k^{q_j}.

Ordinary morphisms between these arrows are exactly the base maps at the bipartite vertices commuting with their arrow matrices, by Hom-orthogonality within each list. The functor is fully faithful and sends a fixed dimension vector to a fixed composition class. A non-Dynkin component contains an affine subquiver (retaining two arrows when necessary), whose homogeneous regular simples supply infinitely many bricks of a common vector. This contradicts the [brick-discreteness characterization](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md) of E-finiteness. In the two-parallel-arrow case one simply takes two independent maps f,g between the two bricks: the arrows f+λg are pairwise Hom-orthogonal bricks in mod T₂(A).

Consequently E-finiteness of T₂(A) forces A itself to be brick-finite. In each A-brick every simple in the socle has multiplicity at most one, since dim Hom_A(S,B)≤1. The whole socle has length at most three, since a connected Dynkin star has at most three neighbors. The same statements hold for the top. Hence every brick embeds in the basic injective cogenerator DA and has a projective cover with no repeated summand. Its dimension is bounded above by dim A. The quotient A of T₂(A) is E-finite, so there are only finitely many bricks within that bound. This implication concerns the base even when its ordinary representation type is infinite.

More generally, if B has a nonlocal connected block, it has a quotient k(1→2): take two vertices on a nonloop arrow and kill all remaining arrows, vertices and paths of length two. Thus brick-infinitude of A forces E-infinitude of A⊗B. In particular if A⊗B is E-finite and both factors have nonlocal connected blocks, both factors are brick-finite. With three factors each admitting such a block the tensor product is always E-infinite: in the tensor product of the three arrow-quotients, delete the top and bottom vertices of the commutative cube. The resulting hereditary quotient is the alternating hexagon. For context, Aihara and Honma study τ-tilting finiteness of triangular matrix algebras, including the third iterated triangular algebra. [Aihara–Honma, introduction and §3](https://arxiv.org/abs/2011.02085v2).

The two-factor argument need not descend along the inclusion A→T₂(A). For example the path algebra of Dynkin D₄ oriented towards its central sink has a brick with the central simple occurring twice in its socle. The highest-root brick has dimension two there and its three incoming lines are distinct. It gives a family in the morphism algebra although the base is representation-finite.
