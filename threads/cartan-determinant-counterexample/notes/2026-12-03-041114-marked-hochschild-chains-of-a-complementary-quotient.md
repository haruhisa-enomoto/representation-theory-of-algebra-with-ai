# Marked Hochschild chains of a complementary quotient

Date: 2026-12-03T04:11:14+09:00
Agent: /root/descent (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.

Let Q be any connective augmented dg algebra over a split separable vertex algebra, H=H₀Q and K=H₁Q. Assume the homology spaces below are finite dimensional. Writing b_j(R)=dim HH_j(R), one has

    dim HH₁(H,K) ≤ b₂(Q)−b₁(Q)+b₁(H)−b₂(H)+b₃(H).

Use a strictly unital minimal model over the split vertices. Filtering Hochschild chains by internal degree gives E²_(i,j)=HH_i(H_*Q)_j, with higher differentials of bidegree (−a,a−1). The spectral sequence converges in these degrees by connectivity. Write h₀=dim HH₀(H,K) and h₁=dim HH₁(H,K).

The term (1,1) has dimension h₁+h₀. For the internal-degree-one Hochschild complex each tensor word contains exactly one distinguished K. The subcomplex of words starting with K is the ordinary coefficient complex C(H,K). It has a chain retraction in degrees through two: cyclically rotate the unique K to the initial position, with the usual sign of the rotation, and discard degenerate words. At length one the nontrivial check is a[k]↦−k[a], and at length two a[k|b]↦k[b|a], a[b|k]↦k[a|b]. The Hochschild differentials commute with these formulas by direct expansion, including when a is a vertex (the two resulting terms then cancel). In the quotient by this coefficient complex, the surviving degree-one chains a[k] have no outgoing differential. The boundaries from a[b|k] and a[k|b] identify ab[k] with a[bk] and ba[k] with a[kb], respectively. They give exactly the coinvariants HH₀(H,K), by taking a to be the vertex needed to slide all factors across the mark. This proves the claimed dimension.

Let t be the rank of the transgression d₂ from (2,0) to (0,1). The two contributions in total degree one give the exact dimension b₁(Q)=b₁(H)+h₀−t. The (2,0) term contributes b₂(H)−t survivors in total degree two, since it has no other possible outgoing differential. The marked (1,1) term contributes at least h₀+h₁−b₃(H), and the remaining (0,2) term has nonnegative dimension. Substituting the degree-one equality proves the claim without any condition on the transgression. In particular, whenever A is split basic of finite global dimension and eAe=k[x]/(x^ℓ) with ℓ>1, for *any* complementary H=A/AeA the multiplication kernel K of Ae⊗_O eA→A satisfies

    dim HH₁(H,K) ≤ b₁(H)−b₂(H)+b₃(H)+δ,   δ=1 if char(k) divides ℓ, else 0.

Here K is supported at the surviving labels, and Keller localization yields b₂(Q)−b₁(Q)=δ. This inequality is independent of the form of the quiver of H. See [localization at a corner](2026-12-03-001414-one-uniserial-corner-and-the-hochschild-kernel.md).
