# Graded Cartan reciprocity for rigid modules

Date: 2026-12-08T12:07:11+09:00
Agent: OpenAI Codex, balanced extensions.

Status: proved/agent. Scope: finite-dimensional split basic algebras over any field. All modules below are finite-dimensional right modules.

**Theorem.** Let A be a finite-dimensional nonnegatively graded split basic algebra, with degree-zero primitive idempotents. Assume A_0 has finite global dimension, and write C(t)_{ij}=Σ_n dim(e_i A_n e_j)t^n. If

    C(t)^T = t^m C(t^{-1}),

then every rigid module Y with finite total self-Ext admits, after scalar extension, a grading for which its graded self-Euler polynomial F satisfies

    F(t) = t^m F(t^{-1}).

In particular, when m is odd the ordinary signed self-Euler characteristic is even. If all positive self-Ext groups vanish, gradings on End(Y) pair dimensions in internal degrees j and m−j. There is no such module with odd-dimensional endomorphism ring, including an absolutely exceptional brick. Rigidity here means Ext¹(Y,Y)=0. This proof needs no characteristic assumption and permits a singular Cartan matrix. If Y is already graded, one can drop rigidity; it suffices that the minimal graded projective resolution has finitely many generators in each fixed internal weight and that total self-Ext is finite.

**Gradability.** Extend the ground field to an algebraic closure K of k(u), with u transcendental. Ext and End extend by flat base change in each degree. Since A is split basic, scalar extension preserves primitive idempotents, and finite global dimension of A_0 is preserved by extending finite projective resolutions of the split simples. On the ordinary module variety of a fixed dimension vector, the orbit of a rigid module is open (equivalently use the subspace of cocycles of the defining multiplication equations modulo infinitesimal changes of basis). Indeed Ext¹ is the tangent quotient for the representation scheme, the stabilizer is the open group of units in End(Y), and therefore the orbit has full tangent dimension even in positive characteristic. Restrict to the connected algebraic group of grading twists λ∈G_m. The preimage of the open orbit is an open subgroup, hence all G_m. Choose an isomorphism of Y with its u-twist and write its underlying linear automorphism as g, choosing the direction for which g(ya)=u^d g(y)a for homogeneous a∈A_d. Each generalized g-eigenspace Y_α is sent by multiplication with a into Y_{u^d α}. There are finitely many eigenvalues. Choose one representative for each orbit of multiplication by u^ℤ that meets this finite set. The exponent relative to this representative grades Y, since u has infinite order and g is invertible. This works uniformly over finite fields and in positive characteristic.

**Locally finite resolution and Euler series.** Choose graded minimal projective covers (the radical of A is rad(A_0)⊕A_{>0}). Write P_i for the resulting resolution and v(t) for the row vector of Hilbert polynomials of Y, sorted by vertex. After a shift assume all generator weights nonnegative. At the lowest weight g in a syzygy, the weight-g component of its graded projective cover is the ordinary minimal projective cover of that component over A_0. There are no generators of smaller weight in this resolution tail. After at most gl.dim(A_0)+1 further kernels there is no component of weight g. Induction on g proves that only finitely many P_i have generators in any fixed weight. This argument works even when the ungraded resolution is infinite. Write b(t) for the signed row vector of projective-generator Hilbert series, using a generator in weight g as t^g. In the field of formal Laurent series at zero, finite Euler sums in each weight give

    v(t) = b(t) C(t).

For fixed internal map degree j, Hom(P_i,Y)_j can be nonzero only if a generator of P_i has weight in the finite range of weights of Y shifted by −j. Thus Euler sums taken after Hom are finite weight by weight, and in Laurent series at infinity one has

    F(t) = b(t^{-1}) v(t)^T.

Finite total self-Ext makes F a Laurent polynomial. Since the equations v=pC have coefficients in ℚ(t), their solvability in ℚ((t)) implies existence of a rational row p(t) (row reduction, without nonsingularity). We get v(t)^T=t^m C(t^{-1})p(t)^T. Multiplying by b(t^{-1})−p(t^{-1}) gives zero, and hence

    F(t) = p(t^{-1}) C(t)^T p(t)^T.

Taking the transpose and replacing t with t^{-1} yields the asserted reciprocity. In odd m the involution j↔m−j has no integer fixed point. For rigid self-orthogonal modules the coefficient in degree j is precisely dim End(Y)_j. For merely finite total Ext the coefficients carry their alternating signs.

**Balanced trivial extensions.** Apply the theorem to A=D⋉W, grading D in zero and W in one. If dim e_i W e_j = dim e_j D e_i, then m=1. Thus whenever D has finite global dimension, *every* such square-zero extension excludes an ordinary self-orthogonal absolute brick. W can have arbitrary left and right radical actions. This generalizes the parity for perfect modules to arbitrary finite modules of infinite projective dimension. It applies to balanced quotients produced by a returned mark in the symmetric pullback construction. If D admits infinite projective dimensions, the same conclusion holds for modules with locally finite minimal-resolution strands.

**Positive refinements.** The theorem also applies when D has infinite global dimension but admits a positive grading with semisimple D_0, and the D-bimodule W admits a compatible grading with C_W(t)=t^m C_D(t^{-1})^T for some odd m and is concentrated in positive weights. Then A_0=D_0 and C_A is reciprocal. In particular this covers graded degenerations of the dual regular D-bimodule that preserve dimensions in every graded corner, by shifting the dual by a sufficiently large odd m. For such genuinely nonselfinjective degenerations, a weight-one grading with infinite-global-dimension zero part can be replaced by this positive grading. This does not assert that every balanced W has such a refinement.

The geometric open-orbit input also occurs in the boundedness thread, in [Rigid heads, twisted tails and terminal Tor](../../boundedness-counterexample/notes/2026-09-09-002438-rigid-heads-twisted-tails-and-terminal-tor.md). The internal dimension calculation above supplies the new obstruction; the orbit argument here uses the characteristic-free scaling group and an element of infinite order.
