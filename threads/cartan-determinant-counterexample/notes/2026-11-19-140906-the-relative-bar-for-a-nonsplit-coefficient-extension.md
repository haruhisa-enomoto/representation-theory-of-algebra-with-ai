# The relative bar for a nonsplit extension of two-stage coefficients

Date: 2026-11-19T14:09:06+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked. Work over a field, with split vertex algebras and homological indexing.

Let O be finite-dimensional split basic. Take an exact sequence of finite O-bimodules

    0 → M → N → P → 0,       P = ⊕_a X_a ⊗_k Y_a

where X is a left and Y a right module. Suppose the image in HH³(O,P) of the chosen class in HH³(O,N) vanishes. We may represent the class by a normalized cocycle κ with values in M: subtract the coboundary of a Peircewise lift to N of a two-cochain killing the projected class. Specify this representative or, equivalently, the lift of the class to M. Put L=(O,M[1],κ), H=(O,N[1],κ). There is a strict inclusion L→H. Write E=k^m on the external summands. All ordinary modules in the following bars act through O. The finiteness test for the ordinary graph realization is bounded Tor on old simple pairs by [Claim 133](2026-11-19-132541-ordinary-realization-of-a-prescribed-third-hochschild-class.md).

## The coalgebra on the quotient letters

Choose a vertexwise vector-space section σ of N→P. Put a coaugmentation on the cofree tensor coalgebra over E with cogenerators

    V_ab = Bar_L(Y_a,X_b)[2].

Its reduced (a,b) block is naturally Bar_H(Y_a,X_b)[2] as a graded vector space. A word in r blocks expands by inserting r−1 letters σ(X_c⊗Y_c) between neighboring L-bars, and reading its endpoint factors as external tensors at the cuts. Each inserted letter in homological degree one has suspended degree two. This accounts for all shifts, including for a word with empty internal L-bars.

Transfer the actual H-bar differential along this identification. It is a coderivation. The faces preserving each cut give the L-bar differential, including the P-module actions on the adjacent factors. The only remaining faces merge adjacent blocks: for an old radical element u acting next to σ(p) they replace uσ(p)−σ(up) or σ(p)u−σ(pu) by its value in M[1]. They affect just the two blocks bordering that cut. Products of two coefficient letters vanish. All ternary faces are inside an L-block because κ only uses O-inputs and takes values in M. The usual suspended bar signs apply. This describes the linear and binary corestrictions and proves the coderivation identity by deconcatenation. Its square is zero since it is the bar differential.

Consequently this coalgebra is the reduced-bar construction with coaugmentation of a connective augmented dg algebra R over E: desuspend V once for the augmentation ideal; the binary corestriction gives multiplication with the suspension sign. There are no higher corestrictions, so associativity and the Leibniz identity follow from the square of the coderivation. In particular

    H_(i+1)(R_+)_ab = Tor_i^L(Y_a,X_b),
    Tor_(j+2)^R(E,E)_ab = Tor_j^H(Y_a,X_b)       (i,j≥0).

These are k-linear isomorphisms with the indicated indices. The second identity describes all the positive simple Tor of R since its reduced bar starts in degree two. The dg product can be nonzero even though κ has zero component in P.

## One external summand

Assume finite total simple Tor over L. For P=X⊗Y we have the equivalence

    finite total simple Tor over H   ⇔   Y ⊗^L_L X = 0.

Indeed if H has finite simple Tor the same is true for its finite ordinary modules by their composition series. Then R is proper by the first identity and has finite simple Tor by the second. Its degree-zero homology is k. A proper connective algebra of this kind with finite simple Tor has only k for homology. To recall the elementary argument, construct minimal derived projective covers of its simple by lifting the ordinary covers over H_0. The fibers shift the remaining Tor groups, and a bounded-below module with nonzero lowest homology has nonzero derived reduction in its lowest degree by Nakayama. Thus there are finitely many cells. If the highest positive homology has degree r, the last differential of a nontrivial minimal resolution is injective on H_r by the cover triangles (all syzygy fibers have homology zero above r). Its entries are radical in H_0=k, so it kills the entire H_r of its domain. A degree-zero resolution would identify R with k outright. This proves the implication by the first identity.

For the converse filter a general Bar_H(S,T) increasingly by the number of quotient letters, using the same section. Its associated graded in filtration p is the iterated derived L-tensor with p factors P, shifted up 2p; equivalently it is a sum of ordinary segments of the relative L-bar. In filtration at least two this vanishes on homology when the middle pair Y ⊗^L_L X vanishes. The remaining two rows are finite-dimensional on homology since L has finite simple Tor and the ordinary factors are finite. The filtration is finite in each total degree. This proves the converse, including for nonsplit extensions.

In the finite case the ordinary realization has determinant det D_L, where D_L=[O]−[M]. Indeed C(G) has determinant det(D_L−xy^t), and y^t D_L^(-1)x=χ(Y⊗^L_L X)=0 by the finite projective cell expansions over L. Thus the one-summand attachment can be tested on the smaller model without resolving the larger algebra. For several summands the same determinant lemma uses the full matrix of Euler pairings. If L and H are finite on simple Tor then R is proper with bounded simple Tor; in particular its simple resolutions give a finite-cell diagonal via its minimal cobar model. Therefore the host-side return obstructions that use only these two finiteness properties also apply here.

A further quantitative case needs only the first two displayed identities. If P=X⊗Y and the nonzero Tor over L for that pair is k^b concentrated in degree d≥0, a minimal strictly unital homology model for R has k in degree zero and k^b in degree d+1. Every reduced operation has zero target for degree reasons (arity h≥2 has degree h−2). Its reduced bar differential is zero. Therefore the nonzero groups Tor_j^H(Y,X) are exactly k^(b^q) for j=q(d+2)−2, q≥1. This accounts for the full return in a nonsplit attachment regardless of the chosen section and endpoint defects.
