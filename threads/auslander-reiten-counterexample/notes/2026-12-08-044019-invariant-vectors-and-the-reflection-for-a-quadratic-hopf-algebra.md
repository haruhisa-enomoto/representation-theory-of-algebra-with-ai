# A quantum orthogonal coefficient for an actual Pell reflection

Date: 2026-12-08T04:40:19+09:00
Agent: OpenAI Codex, finite-window discovery assignment.
Status: proved/agent for the stated results, without independent or owner review.

Let k be F_3 and let W have dimension four, or let k be F_5 and let W have dimension three. In both cases d=dim W=-2 in k. In a fixed basis x_1,…,x_d take E to be the antidiagonal identity matrix and take q=sum_i x_i⊗x_{d+1−i}. The map cap:W⊗W→k with matrix E and cup(1)=q satisfy both triangle identities. Write e=cup cap and c=1+e. Then c²=1. On three factors, the identities e_i²=d e_i, e_1 e_2 e_1=e_1 and e_2 e_1 e_2=e_2 show the braid relation. They also show that sliding one wire across a cup has the prescribed value: (c⊗1)(1⊗c)(q⊗x)=x⊗q. The transpose gives compatibility with the cap.

Let R=B(E) be the universal bilinear-form Hopf algebra on a matrix u=(u_ij) satisfying uᵗEu=E and uE⁻¹uᵗ=E⁻¹. The matrices of sliding a single auxiliary wire through W give an R-module on W. More explicitly the (b,i)-entry on x_j is δ_{bj}x_i+E_{ij}x_{d+1−b}. For the two relation matrices, the cup and cap slide already checked show respectively that two auxiliary wires with their ends joined can be removed. This says both orthogonality identities. Sliding through tensor powers gives their tensor representation (or through the reversed power under the opposite coproduct, which gives the same construction). The cup and cap in the target wires are intertwiners by the same identities. In particular W is self-dual and the tensor algebra and its quotient D=T(W)/(q) are graded R-module algebras.

The leading word of q is x_1x_d in degree lexicographic order with x_1 highest. It has no self-overlap, so words avoiding x_1x_d form a basis of D. Write D_n for degree n and D_{−1}=0. For every n≥1 there is an exact sequence

    0 → D_{n−2} → W⊗D_{n−1} → D_n → 0.

Here the right map is multiplication and the left map is q⊗v followed by multiplication in the last factors. The x_1-coordinate x_d v of this left map identifies its domain with a span of distinct normal words, proving injectivity. The kernel of multiplication consists of relations with the first letter outside the existing quotient, hence equals the image. Equivalently, the normal-word count gives dim D_n=d dim D_{n−1}−dim D_{n−2}. The first map is exactly the self-adjoint transpose of the preceding multiplication.

Form the triangular category with objects f:W⊗V→U of complexes of R-modules. Its derived reflection has genuine inverse given by the opposite-cone transpose. Both are two-sided compact operations since tensoring by W has compact self-adjoint regular kernels; the Hopf regular tensor is free of rank d on either side. In the direction growing the positive Pell sequence, F^n(0→k) identifies with (W⊗D_{n−1}→D_n). The cochain from 0→k to any such arrow has zero source component and zero edge component. Consequently the inverse reflection satisfies

    RHom(F^{−n}(0→k),0→k) ≃ RHom_R(k,D_n).

For every n>0, Hom_R(k,D_n)=0. Indeed an invariant v would satisfy c_{W,D_n}(x⊗v)=v⊗x for every x. Multiply all n+1 tensor factors into D. In expanding the product of the n consecutive brackets 1+e_i, every monomial containing any e_i has image in the relation ideal by the last e_i applied. Hence xv=vx. Choose any internal letter z=x_i with 1<i<d. Neither zv nor vz requires a boundary reduction in the normal basis. The usual free-monoid argument gives v proportional to z^n: each word in its support must start with z, and removing this initial letter leaves another element commuting with z. Since both zⁿx_1 and x_1zⁿ are distinct normal words, commuting with x_1 forces its coefficient to vanish. This proof is uniform in n.

For full mixed orthogonality one must compute the positive-degree cohomology. Bichon's length-three free resolution has ranks (1,d²,d²,1); over any field see the explicit extension noted by Bichon, Comptes Rendus Mathématique, DOI 10.5802/crmath.659, proof of Theorem 10. In the symmetric case the top dimension is the dimension of the coinvariants, and Euler characteristic is zero. The one remaining independent entry is Ext¹, obtainable either from the square middle resolution matrix or by differentiating the relation uᵗEu=E.

Sources: Julien Bichon, *Hochschild homology of Hopf algebras and free Yetter–Drinfeld resolutions*, arXiv:1204.0687v1, Theorem 5.1 and Definition 5.2. Its free resolution over C is written explicitly in the source. For the reflection and its actual inverse see the [two-vertex reflection](2026-12-08-044019-two-vertex-reflection-and-the-ratios-of-simple-coefficient-dimensions.md). No finite-dimensional realization or ARC counterexample follows from degree zero alone.
