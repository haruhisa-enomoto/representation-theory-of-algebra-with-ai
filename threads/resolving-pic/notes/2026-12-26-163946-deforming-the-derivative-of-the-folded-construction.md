# Moving the third-extension scalar of the folded construction

Date: 2026-12-26T16:39:46+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

This concerns the original [three-simple twisted construction](../../self-orthogonal-pathologies/notes/2026-12-05-030336-a-three-simple-self-orthogonal-semibrick-in-every-characteristic.md).


Write H for the Kronecker algebra in the left-module convention there
and R_s for the regular simple at a finite slope s. Thus

    T = ⊕ᵢ R_{bᵢ} ⊗ₖ D R_{aᵢ},          B = H ⋉ T,

where all the displayed slopes are distinct. The mark X_i has underlying
H-module R_{aᵢ}⊕R_{bᵢ} with the i-th evaluation action. Let f fix
the marked slopes, P_f the H-bimodule of its derived pushforward,
and U the B-bimodule of the lifted functor Φ. Under any chosen
identification Φ X_i ≅ X_i the operator on the one-dimensional
Ext³_B(X_i,X_i) is multiplication by

    q_i = f′(aᵢ) f′(bᵢ).

Indeed the [diagonal calculation](../../self-orthogonal-pathologies/notes/2026-12-05-014734-small-algebras-with-self-orthogonal-semibricks.md#three-simples-by-folding-the-two-pencils)
identifies the third extension with

    Ext¹_H(X_i,R_{aᵢ}) ⊗ Ext¹_H(R_{bᵢ},X_i).

The crossing map of the lifted functor first applies pushforward
to a map T ⊗ᴸ_H X_i → X_i, then precomposes with the transformation
from T ⊗ᴸ_H F(X_i) to F(T ⊗ᴸ_H X_i), for F derived pushforward.
In the displayed tensor formula these are precisely the maps of F on
the second and first factors respectively, by the defining dual-Hom
formula for the transformation. Identify the two pushforwards of
skyscrapers using their residue fields. Then the evaluation action
is unchanged, and pushforward on a first extension at s multiplies
by f′(s). This follows from the action of a target uniformizer
on the quotient of the local ring by the square of its maximal
ideal. Independence of the identification follows from scalar
endomorphisms.

For the rational function in the construction write f(z)=z+P(z)/Q(z).
Replace Q(z) by Q(z)+t over k[[t]]. The same points stay fixed and
the morphism keeps its degree, since the leading coefficient and
the invertible values at the simple roots of P are preserved. At
each marked s the derivative is now

    (Q(s)+t+P′(s))/(Q(s)+t),

nonzero at the generic point, even when the original derivative
was zero at both members of a pair. Thus all q_i become nonzero.
The same variation is available over the open parameter line where
the denominators at the marked points stay nonzero.

Here are details that this variation gives deformations of the
ordinary algebra and marked modules. The map of projective lines
over the parameter ring is finite flat of unchanged degree. In
the Kronecker model, the pushforward bimodule on the two projectives
is formed from the spaces of sections of O(−1) and O and their
twists by f*O(1), by adjunction. These section spaces are free and
the action maps are substitution and multiplication using the two
homogeneous polynomials of the family. There are no first cohomology
groups in these degrees. The marked skyscrapers push forward
identically and the lifted bimodule is computed on B by the same
relative construction. Explicitly the underlying H-B bimodule is

    U = P_f ⊗_H B,

with no higher tensor since the only other left H-inputs are the
marked regular simples. The T-action is obtained by the dual-Hom
transformation of the original construction, using the two-term
Kronecker resolutions. These operations work over the parameter
ring and specialize to the prescribed ones. Equivalently the
ordinary left action on this bimodule is the degree-zero evaluation
of that transformation, since all entries of U are in degree zero.

The same external products of two first extensions at the marked
points give the Hochschild class with coefficients in U via
P_f ⊗_H T ≅ T. The embedding U → I₀ = V₀ ⊗ D W₀, for W₀=B e
and V₀=U e as in the original construction, remains a split injection
of underlying free modules by a minor. Here D uses the base-ring
dual. The class lifts to HH²(B;I₀/U) since HH³(B;I₀)=0 by projectivity
of W₀. One can prescribe the special-fiber cocycle modulo coboundary,
since HH²(B;I₀) vanishes as well. This follows either by the long
exact sequence or by lifting the cochain solving the coboundary
equation. The ordinary crossed extension is thus flat of unchanged
rank. The inflated X_i are constant on the quotient B. These
arguments also work on an open set of the affine parameter line,
by shrinking for the finitely many required minors.
