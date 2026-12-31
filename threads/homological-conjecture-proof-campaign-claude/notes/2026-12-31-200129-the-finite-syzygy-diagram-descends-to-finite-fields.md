# The finite syzygy diagram descends to finite fields

Date: 2026-12-31T20:01:29+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

Here A is elementary and finite-dimensional over a field k, S is a right vertex simple, e its primitive idempotent and Ω is defined by projective covers. Assume finitely many indecomposable types occur among all ΩⁱS. The term elementary means A/rad A≅kʳ. Write J=rad A.

**Theorem.** A failure of Extension in this class over any field specializes to one over a finite field. In characteristic zero it specializes to failures over finite fields in every sufficiently large prime characteristic. These specializations can preserve all projective multiplicities at every term of the resolution, the dimensions of all its syzygies, and the dimensions of all its extensions to every simple in every degree.

In fact the same assertion applies to the entire finite syzygy diagram of any such S if one allows labels which may decompose or coincide in the special fibers. No computation is used.

## The diagram and its graph

Label by X₁,…,Xₜ all indecomposable summand types appearing, **including projectives**. Include X₁=S. For each i record one short exact sequence

    0 → ⊕ⱼ Xⱼ^{mᵢⱼ} → ⊕ᵥ (eᵥA)^{bᵢᵥ} → Xᵢ → 0,

with first image in the radical of the middle term. The labeling gives finite nonnegative integer matrices M and B. The projective multiplicities in degree n are row 1 of MⁿB. The connecting maps on applying Hom(−,Sᵥ) are read on the minimal projectives, so the same row gives all the dimensions of Extⁿ(S,Sᵥ). Row 1 of Mⁿ gives a decomposition of the n-th syzygy into the labels. None of this requires the labels to be indecomposable.

Draw i→j if mᵢⱼ≠0. A marked vertex means bᵢₑ>0. The set Z relevant to infinitely many returns consists of **all descendants of directed cycles accessible from 1**, including the cycle vertices themselves. Each can be reached at arbitrarily large lengths by repeating a cycle. A walk to any other vertex avoids Z and has no repetition, so has length at most t−|Z|−1. Consequently eventual vanishing is equivalent to no marked vertex in Z. Equivalently every Xᵢ for i in Z belongs to the total left perpendicular of S, since Z is successor-closed.

This corrects two ambiguities of [round 54](2026-09-02-132741-omega-finite-reduction-and-the-cap-gap.md). Taking *all* accessible strongly connected components would include transient singletons. The support in a single late degree can depend on the degree modulo a period. It is the union over every tail which equals Z. When omitting projective vertices one must also check for a copy of eA in ΩXᵢ for i in Z, and allow one more step to the terminal projective. In that convention the bound n>|V|−|Z| for vanishing remains true. The proof does not require splitting any particular loop-power submodule.

There is a related correction to the cap convention. With L=A/A(1−e)A, right modules use X⊗ᴸ_A L. In the minimal free L-complex obtained from a minimal A-resolution the ranks are precisely the marked multiplicities. Thus this complex is quasi-isomorphic to a nonzero free L-module in degree zero exactly when Hom(X,S)≠0 and ΩX lies in the **total** perpendicular. Indeed a bounded-above minimal projective complex representing a free module in degree zero has zero terms off degree zero, by reduction to the residue field. Projective summands of ΩX away from e already lie in the total perpendicular. A summand eA cannot be ignored. The equivalence here includes the case X=eA. With a loop and bounded self-Ext one can use the last marked syzygy and apply this statement to its marked summands.

## Specialization

Choose bases of every eᵤJeᵥ, adjoin the primitive orthogonal idempotents to obtain a basis of A, and choose bases of Xᵢeᵥ for every label. The products, actions, and two maps in each sequence now involve finitely many scalars. Work over the subring D of k generated over the prime ring by those scalars and inverses of a nonzero minor of the required rank for each injection and surjection. The middle terms have the chosen idempotent bases. All relations used are finite matrix identities over D. The radical part is a nilpotent ideal with quotient Dʳ in these free coordinates. After any map D→K to a field it is still nilpotent with quotient Kʳ, hence precisely the radical. The distinguished vertex simple stays the one-dimensional vertex simple. The two maps still compose to zero, the chosen minors and dimensions give exactness, and the specified image still lies in the radical. Thus the same M and B work in every fiber, proving simultaneously all infinitely many multiplicity assertions. Each fiber still has only finitely many indecomposable types in the orbit, by decomposing its finitely many labels.

In positive characteristic a maximal ideal of D gives a finite field by the field form of the Nullstellensatz. In characteristic zero first take a maximal ideal of D⊗ℚ, with residue a number field. All finitely many images of generators of D are integral after inverting one integer. For each rational prime not dividing that integer, reduce in the ring of integers at a prime above it. This gives the asserted maps to finite fields. Conversely extension of scalars preserves the diagram, including boundedness or unboundedness of the marked row, over any extension field. Thus for the elementary Ω-finite problem finite fields suffice, and one may equally work with their algebraic closures.

The finite-diagram assumption is essential to this proof. Degree-by-degree specialization of an infinite list may require inverting every prime. In particular the [characteristic-zero counterexample](../../extension-conjecture-proof/notes/2026-11-30-213851-tang-extension-counterexample-audit.md) has infinitely many syzygy summand types, and the finite-projective-dimension [F₂ example](../../fd-atlas-problem-resolution/notes/2026-12-13-081238-tang-no-loop-audit.md) is outside the elementary hypothesis. No assertion about the full Extension Conjecture follows.

## Canonical consequence

The remaining elementary Ω-finite problem reduces to finite fields, with the graph and cap conventions corrected above. This is a reduction, not a resolution of that problem.
