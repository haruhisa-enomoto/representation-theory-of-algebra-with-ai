# The amplified tangent obstruction in every socle direction

Date: 2026-12-20T09:13:03+09:00

Agent: OpenAI Codex, matrix discovery subagent.

Status: proved/agent, pending independent audit and owner check.

Provenance: December 19 Démonet campaign. Uses 2026-12-20-091022-a-rank-one-obstruction-for-all-matrix-amplifications.md, Claim 95 on eventual faithfulness of labels and the local coverage in the minimum model. The quotient reduction is inspired by the geometry discovery agent's 2026-12-20-090006-a-socle-lift-as-a-subspace-problem-on-a-single-extension.md but we only use the ordinary presilting reduction on projective complexes.

## Statement

Take the minimum model B with strict separator θ and a sequence of minimal indecomposable presilting differentials d_j with classes converging to θ up to positive scaling. Put m_j equal to the sum of multiplicities in both terms. There is a constant ε>0 such that for every sufficiently large j and **every** one-dimensional two-sided ideal kβ in B the following holds. The simple top source and target multiplicities of β in d_j are both present. For a general pair u,v in the corresponding multiplicity spaces any tangent lift of

    (β⊗u vᵀ)⊗Z

over the matrix amplification of d_j has simple-top rank at least ε m_j rank Z. Here Z is any rectangular scalar matrix, the open set can be chosen for all sizes and matrices at once, and the constant is independent of the varying ideal. The open set may depend on j and β.

## Uniform control after quotient

For every nonzero ideal I contained in the radical put A=B/I. Every label of the restricted torsion pair on A is a label for the original pair, since submodule and quotient tests are unchanged. Hence all the restricted label vectors lie in a fixed finite list by Claim 95. Thus in a neighborhood of θ independent of I the same restricted pair is strictly separated for every weight. This uses filtration by the two kinds of relative simples on the respective sides.

Choose one basic full two-term silting complex C₀ over B whose chamber interior meets this neighborhood, by local integral coverage. Its reduction to A is silting, since tangent surjectivity descends on projective terms and generation descends by tensoring projective complexes. Its chamber on A gives the restricted pair by the numerical torsion test, since projective coordinates are unchanged modulo a radical ideal. Every reduction of d_j for sufficiently large j is presilting of a class inside this same chamber. It therefore belongs to add(A⊗_B C₀), by uniqueness of presilting for its class and the chamber basis property. In particular it decomposes into complexes with total term dimensions uniformly bounded, independently of I and j.

## Transfer of a hard direction

Suppress j and take the triangular-top functional σ of 2026-12-20-091022-a-rank-one-obstruction-for-all-matrix-amplifications.md. Choose a rank-one coefficient z such that every lift has σ≥c≥m/(2 dimₖ B). Its image in the quotient by I has ordinary k-rank bounded independently of j and I.

This image has a tangent lift over A of uniformly bounded ordinary rank. To see this, group the bounded indecomposable summands by type. There are at most the total number of primitive projective summands of C₀ types. On each ordered pair of types the tangent map between the Hom spaces is surjective, by presilting. Choose arbitrary linear sections on these bounded spaces. An ordinary map of bounded k-rank has bounded ranks in all its coefficients with respect to bases of these Hom spaces: the coefficients are linear combinations of a bounded number of scalar entries on the bounded factors. Applying the sections keeps all coefficient ranks bounded. This bounds the ordinary ranks as well. Changes of module bases do not affect the ordinary ranks. Finally lift the two A-endomorphisms to B with bounded ordinary rank by taking coefficient matrices in the original primitive projective decomposition and lifting the fixed-size corner spaces linearly. All bounds depend only on B and C₀.

Now take I=kβ and subtract the tangent image of these bounded-rank lifts from z. The remainder is β times a scalar matrix of rank at most a fixed constant D₀. Moreover every tangent lift of this remainder has σ≥c−O(1), by subadditivity. Thus it is nonzero for large j and the two indicated multiplicities must be present. Expressing the matrix as a sum of at most D₀ rank-one matrices shows that some β⊗u vᵀ has all lifts of σ≥(c−O(1))/D₀. The four-term argument and the simultaneous amplification formula of 2026-12-20-091022-a-rank-one-obstruction-for-all-matrix-amplifications.md finish the proof.

In the minimum model every one-dimensional ideal is in the radical. Otherwise a one-dimensional simple direct factor of B would occur, impossible since arbitrarily long faithful bricks exist.
