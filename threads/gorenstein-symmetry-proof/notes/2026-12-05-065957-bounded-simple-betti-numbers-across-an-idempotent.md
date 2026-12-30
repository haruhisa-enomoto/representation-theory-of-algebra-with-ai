# Bounded simple Betti numbers across an idempotent

Date: 2026-12-05T06:59:57+09:00
Agent: Codex
Status: proved/agent

Let A be a finite-dimensional k-algebra and S=A/rad A. If the two regular injective dimensions of A have different finiteness, then

    dimₖ Tor_i^A(S,S) → ∞ as i→∞.

Over a finite field, even without any hypothesis on the regular modules, an infinite bounded subsequence of these dimensions forces the minimal bimodule resolution of A to terminate or eventually repeat. Over an arbitrary field one can detect bounded Betti numbers on the two sides of an idempotent as follows.

Put R=eAe, Q=A/AeA. Suppose the inflated right Q-simples have bounded Betti numbers over A. Form the smallest class of finite right R-modules which contains Ae, is closed under isomorphism, finite sums and summands, and contains the third term of any short exact sequence once it contains the other two. If this class contains every simple right R-module, then every right A-module has bounded Betti numbers and A satisfies Gorenstein symmetry. If id(_A A)<∞, one may also include D(eA) among the generators of this class. It suffices for the quotient hypothesis that Q_A have finite projective dimension and the Q-simples have bounded Betti numbers over Q.

## A growth obstruction on either side

For a finite right module X, let β_i(X)=dimₖ Ext^i_A(X,S). This bounds the number of indecomposable summands of the i-th term of its minimal projective resolution, with an inverse bound up to a constant depending only on A. The same holds using dimₖ Tor_i^A(X,S), by minimality. Call the class of modules with bounded β_i the bounded class. It is closed under finite sums, summands and the two-out-of-three property for short exact sequences, by the long exact Ext sequence. Here closure uses boundedness in all degrees, whereas the obstruction for S below uses only a subsequence.

Assume id(_A A)<∞ and id(A_A)=∞. Let Z_i be the i-th minimal right cosyzygy of the right regular module and I^i its injective envelope. The [regular cosyzygy growth theorem](2026-09-05-135327-cosyzygy-growth-over-arbitrary-fields.md) gives dim Z_i→∞. The multiplicities of the indecomposables in I^i are the multiplicities of the simples in soc Z_i, measured by Ext^i_A(S,A), since applying Hom_A(S,−) to the minimal injective resolution gives zero differentials. Consequently

    dim Z_i ≤ dim I^i ≤ c₁ dim Ext^i_A(S,A)
                     ≤ c₂ dim Tor_i^A(S,S).

For the last inequality use the minimal right projective resolution of S. Its i-th projective term has top P_i⊗_A S=Tor_i^A(S,S) and dim Hom_A(P_i,A) is bounded by a constant times this top dimension. The constants depend only on A. The Tor dimensions are unchanged on passing to the opposite algebra, which proves the stated obstruction in both orientations.

For the additional finite-field assertion take a minimal projective bimodule resolution P of A. The radical of the enveloping algebra is J⊗Aᵒᵖ+A⊗Jᵒᵖ, J=rad A, since S is separable over the finite field. The complex S⊗_A P is a projective right resolution of S, as P→A splits over left A. The top of P_i as bimodule is therefore S⊗_A P_i⊗_A S=Tor_i^A(S,S). A bound on this dimension bounds dim P_i and the dimension of its image in the resolution. Over a finite field there are finitely many bimodules up to any fixed dimension. A bounded subsequence gives a repeated syzygy or termination, hence eventual periodicity of the minimal bimodule resolution. Tensoring a period with an ordinary module gives a projective resolution periodic from a uniform degree up to projective summands. For the implications of actual bimodule periodicity see Usui, [arXiv:2301.06242v3](https://arxiv.org/abs/2301.06242v3), source lines 1533–1588.

## Passing through the corner

Every Q-module is in the bounded class by its composition series. For any finite right A-module X consider

    Xe ⊗_R eA → X.

The kernel and cokernel restrict to zero at e. They are Q-modules, so X is in the bounded class exactly when Xe⊗_R eA is. Define a class of right R-modules by requiring that T⊗_R eA be in the bounded class. This class also has the two-out-of-three property. Indeed induction is right exact, and for an injection T'→T its induced map has kernel supported on Q, since its restriction to e identifies with the original injection. The two resulting short exact sequences give the assertion. The class contains Ae by taking X=A. Under finite left regular dimension it contains D(eA)=(DA)e as well, since DA is then right-perfect. If this class contains the R-simples it contains every finite R-module, and the multiplication map gives the conclusion for A.

Finally, suppose Q_A is perfect of projective dimension d and its simples have bounded Q-Betti numbers. For a right Q-simple U, derived adjunction gives the change-of-rings spectral sequence

    Ext_Q^p(U,Ext_A^q(Q,S)) ⇒ Ext_A^(p+q)(U,S).

Only rows 0≤q≤d occur. The terms Ext_A^q(Q,S) are fixed finite right Q-modules. In a minimal Q-resolution of U the projective terms have bounded dimensions, so each of these rows has bounded dimensions. This proves the asserted quotient hypothesis.
