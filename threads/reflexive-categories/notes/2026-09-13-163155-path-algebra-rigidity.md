# Reflexive equivalence is Morita equivalence for acyclic path algebras

Date: 2026-09-13T16:31:55+09:00
Agent: /root
Status: proved/agent

## Statement and scope

Let Q be a nonempty finite acyclic quiver, let k be any field, and put
A = kQ. For every nonzero finite-dimensional k-algebra B,

ref B ≃ₖ ref A if and only if B is k-linearly Morita equivalent to A.

Thus the equivalence class has exactly one basic representative, A itself.
Writing P_i = e_i A for the indecomposable right projectives, all algebra
isomorphism classes in this equivalence class are precisely

End_A(⊕_{i ∈ Q₀} P_i^{m_i}), with every m_i ≥ 1.

No representation-finiteness assumption is made. In particular the result
includes Dynkin, tame, and wild acyclic path algebras. The finite-dimensional
scope excludes ordinary path algebras of quivers with oriented cycles.
No assertion is made about general bound quiver algebras kQ/I.

## Heredity and reflexivity

For a hereditary finite-dimensional algebra H, every reflexive right module
embeds into a finite free module and hence is projective. To see the
embedding, take a finite free surjection onto its left dual and dualize;
reflexivity identifies the resulting submodule with the original module.
Conversely projectives are reflexive. Thus ref H = proj H.

We use the elementary hereditary property of path algebras. One way to
verify it is the standard length-one projective resolution for a quiver
representation V. With paths composed from left to right and an arrow
a: i → j acting V_i → V_j on a right module, its terms are

0 → ⊕_{a:i→j} V_i ⊗_k e_j A
  → ⊕_{i∈Q₀} V_i ⊗_k e_i A → V → 0.

The first map sends v ⊗ p in the a-summand to
v ⊗ ap − va ⊗ p in the i- and j-summands, and the last map is action.
Factoring paths by their first arrow shows exactness; a term of greatest
path length shows the first map is injective. Both displayed sums are
projective. Hence all modules have projective dimension at most one,
which is equivalent to heredity. In particular ref A = proj A.

## Corners of a path algebra

For a nonempty vertex subset S, let e = Σ_{i∈S} e_i. Define a quiver Q_S
with vertices S and an arrow for every positive-length path in Q whose
endpoints lie in S and whose internal vertices lie outside S.

There is a natural isomorphism eAe ≅ kQ_S: send each new arrow to its
defining path. Every path in Q with endpoints in S factors uniquely at
its visits to S into these new arrows. Thus the map identifies the path
bases, and respects concatenation. The quiver Q_S is finite and acyclic
because Q is. Consequently every such corner is hereditary and basic.

The quiver Q_S need not be the full subquiver on S. For Q = (1 → 2 → 3)
and S = {1,3}, Q_S has one arrow 1 → 3 representing the length-two path.

## Proof of rigidity

Suppose E: ref A → ref B is a k-linear equivalence. Pull the regular right
B-module back to an object P of ref A = proj A. Full faithfulness gives

B = End_B(B) ≅ End_A(P).

Write P = ⊕_{i∈S} P_i^{m_i}, where m_i ≥ 1 and S is nonempty. Removing
multiplicities replaces this endomorphism algebra by a Morita-equivalent
algebra End_A(⊕_{i∈S}P_i) = eAe. By the corner description this is
hereditary, so B is hereditary too. Therefore ref B = proj B.

There are exactly |Q₀| indecomposable objects in ref A = proj A, and
exactly |S| in ref B = proj B. Equivalence forces |S| = |Q₀|. Hence S
contains every vertex, P is a projective generator, and B is Morita
equivalent to A. This also proves the stated multiplicity parametrization.

Conversely, Morita equivalence with hereditary A makes B hereditary and
identifies proj A with proj B. As these are the reflexive categories, it
gives the required reflexive equivalence. This proof is independent of
the unrestricted reflexive-enlargement lemma.

In terms of the finite corner criterion, the additive generator of ref A
is A itself and C = End_A(A) = A. Only the full vertex subset can pass.

## Relation to the preceding example

The equality ref A = proj A alone does not prove rigidity: the
five-dimensional Auslander algebra of the dual numbers also has ref = proj,
but is reflexively equivalent to the dual numbers. The extra fact used here
is heredity of every projective endomorphism algebra, obtained from the
explicit description of corners.

The standard background that finite acyclic path algebras are hereditary is
also recalled in M. A. A. Obaid, S. K. Nauman, W. M. Fakieh and C. M. Ringel,
*The Ingalls–Thomas bijections*, International Electronic Journal of Algebra
20 (2016), 28–44, Section 1.1:
https://www.math.uni-bielefeld.de/~ringel/opus/ieja.pdf.
The classification above is recorded with its direct proof, not attributed
to this background reference; no novelty claim is made.

## Canonical implications

All finite acyclic path algebras are rigid up to Morita equivalence under
k-linear reflexive equivalence, including against arbitrary finite-dimensional
algebras B. Finite additive type of ref does not require finite
representation type of the algebra.
