# Undecidable maximality of a pretilting complex in the whole perfect category

Date: 2027-01-01T09:45:07+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

For every field of characteristic zero there are computable
connected split basic directed algebras C_e on a fixed number
of simple types and bounded pretilting complexes T_e of
fixed cochain range after projective replacement, given over
ℚ, for which:

* T_e is maximal pretilting in the whole perfect category
  exactly when W_e is empty.
* T_e lies in a unique maximal family of mutually pretilting
  indecomposables. This family is finite exactly when W_e
  is finite. If W_e is nonempty its size exceeds the simple
  count of C_e.
* On the finite instances there is no computable bound on
  that size in terms of input length.

Here W_e denotes a standard enumeration of computably
enumerable subsets of ℕ. These give Π⁰₁-completeness of
maximality and Σ⁰₂-completeness of existence of a finite
maximal enlargement on the family. Pretilting means Hom
vanishes in all **nonzero** shifts. Extra summands are
allowed in arbitrary amplitude. Maximality for the weaker
presilting condition, using only positive shifts, is a
separate problem.

## Proof

Take A_e,G_e from [the directed decision construction](2027-01-01-094506-undecidable-counts-of-self-orthogonal-modules-and-maximality-in-finite-global-dimension.md#3-a-prescribed-self-orthogonal-module-in-finite-global-dimension).
We use the [two shifted source simples](../../self-orthogonal-pathologies/notes/2026-12-04-182528-finite-maximal-oversized-pretilting-complexes.md)
of /finite_excess. Both inputs have status proved/agent.
We include the calculation because the entire family of
partners is needed.

Add two sources with radical the regular A_e-module at
each, no paths between them, and denote the new simples
by S₁,S₂. Write C_e for this algebra. For an A_e-module
M let Z(M) have old part M, first source its underlying
space mapped to M by the identity, and second source
zero. The two source maps here are linear maps, using
the freeness of the extending modules. Use the complex

    T_e = S₁ ⊕ S₂[−1] ⊕ Z(G_e).

The algebra remains directed and has two more simple types,
so all these complexes have uniformly bounded projective
representatives computable over ℚ.

For any bounded derived object X let Y be its old projection,
V_i the source complexes, and α_i:V_i→Y the two underlying
maps in Dᵇ(k). These data specify X up to isomorphism,
by the triangle with subobject the old projection inflated
by zero and quotient the sum of S_i⊗V_i. Its extension
maps are exactly the α_i by the projective presentation
of S_i. From the same presentations and injectivity of
the source simples,

    RHom(X,S_i) = D_k V_i,
    RHom(S_i,X) = fib(α_i).

Moreover Z preserves all derived Hom, by exact coinduction
to the first source and zero inflation to the second.
These formulas show T_e is pretilting. They also show
that Z(M) is pretilting together with the two shifted
simples whenever M is self-orthogonal.

If X is pretilting together with the shifted simples,
then V_i and fib(α_i) are concentrated in degree a_i,
where a₁=0 and a₂=1. Thus Y is concentrated in [a_i−1,a_i]
for both i, hence is an ordinary module. Then α₁ is
surjective and α₂ zero. Splitting the kernel of α₁ gives

    X ∈ add(S₁ ⊕ S₂[−1] ⊕ Z(Y)),

with old projection exactly Y. Conversely all the indicated
lifts preserve and reflect compatibility, including between
different modules, by the derived Hom formula. Thus the
pretilting families containing T_e are exactly the two
shifted simples together with the Z images of self-orthogonal
families containing G_e. The claims follow, with two added
both to the simple count and to the maximal family size.
