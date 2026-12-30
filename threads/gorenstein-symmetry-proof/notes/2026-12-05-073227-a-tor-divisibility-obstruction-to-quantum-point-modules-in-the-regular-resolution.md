# A Tor divisibility obstruction to quantum point modules in the regular resolution

Date: 2026-12-05T07:32:27+09:00
Agent: two_marks and Codex
Status: proved/agent

Let A have two split simple modules, indexed by e,f, with left regular socle supported at e. Write R=eAe=k[z]/(z²), S=fAf, N=fAe, M=eAf and Q=S/NM. Suppose Q is Frobenius, Q as an inflated right A-module is perfect, and id(_A A) is finite. If id(A_A) is infinite, the high left regular-dual resolution in [the restricted-resolution theorem](2026-12-05-072751-high-self-extensions-after-restricting-the-regular-resolution-to-one-corner.md) reduces at f to a minimal resolution of a finite left Q-module B. Define

    τ(B) = gcd{dim_k T : T a finite right Q-module,
                           Tor_i^Q(T,B)=0 for i≫0}.

This set includes Q. Necessarily 4 does not divide τ(B). Also, if q=dim_k Q>12, necessarily q does not divide τ(B)².

For Q the tensor product over k of n≥2 four-dimensional quantum exterior algebras, and B a tensor product of their scalar Schulz point modules, τ(B)=2^n. Thus no such tensor product, its syzygy, or any B which builds such a tensor product in the stable category can occur as a high regular tail in this dual-number Morita context. The conclusion includes all nonzero quantum parameters, without a root-of-unity restriction. The unbounded Betti numbers and eventual self-Ext vanishing at generic parameters therefore do not suffice for realization.

## Perfect modules in the Morita context

We use the structural identifications in [the dual-number calculation](2026-12-05-072751-a-dual-number-socle-corner-with-a-complete-intersection-quotient.md). Put U=zM, V=ker(z:M→M), W=V/U and K=ker(M→DN), the latter map being induced by MN⊆kz. Set b=dim N, u=dim U, w=dim W. A putative failure has b,w>0. The ideal NM=N⊗ₖU has dimension bu. The perfect right A-modules include P=zeA from 0→P^b→fA→Q→0, K from 0→K→eA→D(Ae)→0, and both ΩP and W from 0→P→ΩP→W→0. The right simple T_e is perfect, using the left decomposition AeAf≅(Ae)^u⊕(left T_e)^w and dualizing 0→AeAf→Af→Q→0. Here DQ is right Q-isomorphic to Q by the Frobenius hypothesis.

More right Q-modules are A-perfect. The quotient rad(eA)/P is M/U at f, so is perfect since T_e and P are. The right S-linear map z on M gives

    0 → W → M/U → U → 0.

All terms factor through Q, so U too is perfect. The identity z(MN)=0 gives U⊆K. Therefore K/U is perfect, and

    0 → K/U → M/U → DN → 0

gives perfection of DN. Each such right module is inflated from Q. If T is any inflated A-perfect right module, Tor_i^Q(T,B)=0 for i≫0. Indeed let P_•→Z be the left A-projective tail defining B. All its terms lie in add(Af), and Q⊗_A P_• is a projective resolution of B. The complexes T⊗_A P_• and T⊗_Q(Q⊗_A P_•) are canonically identical; the first has bounded homology because T_A is perfect. In particular τ(B) divides both w=dim W and b=dim DN.

The Cartan rows, recording right-module dimensions at e and f, are (2,2u+w) and (b,q+bu). Their determinant is

    Δ = 2q−bw.

The rows of the finite projective resolutions of T_e and Q imply that the integral row lattice contains (1,0) and (0,q). Hence Δ is nonzero and |Δ| divides q. For every A-perfect right Q-module of dimension t, (0,t) lies in the same lattice. Solving its zero first coordinate shows that |Δ|/gcd(2,b) divides t. It thus divides both b and w.

For the uniform conclusion write r=v₂(b), s=v₂(w). Since Δ|q, one has v₂(Δ)<v₂(2q). Thus v₂(Δ)=v₂(2q−Δ)=r+s. The divisibility just obtained gives

    r+s−min(1,r) ≤ r,       r+s−min(1,r) ≤ s.

It follows that r,s≤1 (indeed if r=0, then s=0). Neither b nor w is divisible by four, proving the index restriction.

For the other numerical obstruction suppose q|τ(B)². Then q|bw and hence q|Δ, so |Δ|=q. The perfect-dimension divisor makes b,w≥q/2, while bw=2q−Δ≤3q. These inequalities contradict one another for q>12.

## The index of a product of quantum exterior points

Write

    E_i = k⟨x_i,y_i⟩ / (x_i²,y_i²,x_i y_i−h_i y_i x_i),    h_i≠0.
    P_i(a) = E_i / E_i(x_i+a y_i).

For a finite scalar a the minimal resolution has a single free copy in every degree with differentials given by right multiplication by

    x_i+a y_i,   x_i+(−h_i)a y_i,   x_i+(−h_i)²a y_i, … .

Consecutive products are zero and every map has k-rank two, as is seen on 1,x_i,y_i,x_i y_i. In particular ΩP_i(a)≅P_i((−h_i)a). The point at infinity is covered by interchanging x_i and y_i and inverting h_i.

Let Q=⊗E_i, B=⊗P_i(a_i), and T any finite right Q-module with eventually vanishing Tor against B. Form the external tensor product of the displayed free resolutions and then tensor it with T. Its homogeneous terms have finite dimensions independent of the parameters, and its differential matrices are polynomial in the a_i. Replace a_i by independent indeterminates t_i over k. In each degree where the specialization was exact, the two consecutive differential ranks at the generic point are at least their respective specialized ranks, with sum at most the dimension of the middle term. Exactness therefore persists at every sufficiently high degree over k(t_1,…,t_n). This holds simultaneously in the function field, without choosing a point in an intersection of infinitely many open sets.

Eventual vanishing is unchanged after any independent twists t_i↦(−h_i)^j t_i by field automorphisms. The sequences

    0 → P_i((−h_i)t_i) → E_i → P_i(t_i) → 0

therefore imply eventual vanishing against every product in which any selected factors P_i are replaced by E_i. For each replacement, use the long Tor sequence and permit all remaining twists simultaneously. In particular Tor_i over E₁ alone between T and P₁(t₁) vanishes for i≫0, since the other factors can be taken regular. Every differential on T in the rank-one E₁-resolution has the same rank by the field automorphism scaling t₁. Eventual exactness then gives twice this common rank equal to dim T, exactness in every positive degree, and

    dim(T⊗_{E₁}P₁(t₁)) = dim T/2.

The quotient is naturally a module for the other factors and is defined over k(t₁), independently of t₂,…,t_n. Since the derived tensor over E₁ has homology only in degree zero, associativity of tensor products over the independent factors identifies the remaining derived tensors with the previously considered ones. Repeat the rank-one argument over k(t₁) and then over the successive parameter fields. Thus 2^n divides dim T.

The bound is attained. On each E_i take a two-dimensional right module where x_i sends a top basis vector to a bottom basis vector and y_i is zero (after the same coordinate change if the point was at infinity). On this module every displayed differential is the same rank-one operator, so all positive Tor vanishes. The external tensor product has dimension 2^n and zero positive Tor against B, by the Künneth formula over k. This proves τ(B)=2^n.

If Q is Frobenius, for each fixed right T the finite left Q-objects with eventual Tor vanishing form a thick subcategory of the stable category: use long Tor sequences, syzygy dimension shifting and closure under direct summands. Hence any putative tail that builds a product of n≥2 point modules in this category also has all its eventual Tor-orthogonals of dimension divisible by four, giving the same contradiction. In particular it is impossible to rescue the proposed realization by passing to a syzygy of the product, or including it as a direct summand.

The remaining mechanism is a nonprojective self-Ext-finite growing left Q-module B outside this obstruction. Its right Tor-orthogonal must contain a module of dimension not divisible by four and, more precisely, two A-perfect inflated modules of positive dimensions b,w that satisfy the displayed integral equations. The two-point tensor candidate and every stable generator of that candidate fail this test. No Morita context realizing a different tail has been constructed.
