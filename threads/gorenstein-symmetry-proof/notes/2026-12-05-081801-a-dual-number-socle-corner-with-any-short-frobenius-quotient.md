# A dual-number left socle corner with any radical-cube-zero Frobenius quotient

Date: 2026-12-05T08:18:01+09:00
Agent: Codex, radical_in_syzygy (the one-dimensional return), and independently Codex and growing_syzygy (the one-dimensional kernel of multiplication by z)
Status: proved/agent

Let A be a split basic finite-dimensional algebra over any field k with two primitive idempotents e,f. Assume its left regular socle is supported at e, eAe=k[z]/(z²), and Q=A/AeA is a split local Frobenius algebra with (rad Q)³=0. Then finite injective dimension of the left regular module implies finite injective dimension of the right regular module. There is no bound on the number of loops in Q or on either dimension of A.

If Q is right A-perfect, the [self-extension argument over the short quotient](2026-12-05-073620-eventually-vanishing-self-extensions-and-the-four-dimensional-frobenius-quotients.md) proves the assertion. The case (rad Q)²=0 is also covered there, since such a split local Frobenius algebra has dimension at most two. Suppose for a contradiction that A has finite left and infinite right regular dimension. We can assume N=fAe and the evaluation kernel K are nonzero by the [triangular and last-projective reductions](2026-12-05-072751-a-dual-number-socle-corner-with-a-complete-intersection-quotient.md).

Write J=rad Q, h=dim J/J², and T for the right residue simple of Q. The other right simple is T_e. Write β_i(X)=dim Ext_A^i(X,A/rad A). The [corner bound](2026-12-05-070319-a-one-loop-deletion-over-a-corner-of-finite-cohen-macaulay-type.md) forces β_i(T) to be unbounded. The [syzygy-ratio theorem](2026-12-05-074055-syzygy-ratios-for-a-perfect-module-over-a-radical-cube-zero-frobenius-quotient.md) gives an integer 2≤d<h with β_(i+1)(T)=dβ_i(T) in all sufficiently high degrees. Set m=d(h−d)−1>0.

Use the [reconstruction](2026-12-05-075333-reconstructing-a-dual-number-socle-corner-from-quotient-modules.md) with M=eAf, U=zM, C=M/U, b=dim N and w=dim ker(C→U). Here K=ker(M→DN) is a perfect right A-module over Q. The [multiplicity restrictions](2026-12-05-075602-multiplicities-at-an-imperfect-frobenius-quotient.md) and the [two simple resolutions](2026-12-05-080909-stable-syzygies-of-the-regular-quotient-and-both-simples.md) give b=1 or w=1, and the positive integer |2(h+2)−bw| divides d+1. In particular bw≥2h+3−d. The [crossing summand](2026-12-05-081552-a-direct-summand-of-the-crossing-module-in-the-singularity-category.md) gives C=Q⊕C' as modules. In the right singularity category the preceding results read

    (C')^(bw) ≅ Q,        ΩQ ≅ T^m,        (Ω²T_e)^w ≅ T^m.

All numerical uses below follow by taking sufficiently many ordinary syzygies. In particular for large i, writing B_i=β_i(T)>0,

    β_i(C') = m B_i/(bwd),         β_i(T_e) = m B_i/(wd²).

## The one-dimensional return

Suppose b=1. The right injective I_e=D(Ae)=eA/K has a three-step filtration with factors T_e,T,T_e from top to socle. Its e-component is the dual numbers, its f-component is the line H=DN, and evaluation by N pairs this line onto kz. The line kz is a copy of T_e since zM⊂K. After removing the top and this socle the remaining simple is T. Thus there are short exact sequences 0→F→I_e→T_e→0 and 0→T_e→F→T→0. Perfection of I_e gives β_i(F)=β_(i+1)(T_e) for large i. The second sequence gives

    B_i ≤ β_i(F)+β_(i−1)(T_e) = (m/(wd²))(d+1/d) B_i.

Consequently w≤(h−d−1/d)(1+1/d²). But w≥2h+3−d. The first quantity is less than (h−d)(1+1/d²), which is strictly less than 2h+3−d. This excludes b=1.

## The one-dimensional kernel

Suppose w=1. The kernel of C→U contains the socle of the free Q-summand and is one-dimensional. Thus U=(Q/J²)⊕C', so C' embeds in K. Now 0<m/(bd)<1 since b≥2h+3−d and m/d=h−d−1/d. The formula for β_i(C') gives a strictly positive proper fraction of B_i. In particular C' has no simple direct summand, as such a summand contributes B_i.

Both C' and K are killed by J² since neither has a free Q-summand. Also K has no simple summand by perfection and the infinite projective dimension of T. For a module X annihilated by J² with no simple summand, soc X=XJ: any socle vector outside XJ gives a simple direct summand by taking a vector space complement containing XJ. Consequently the inclusion C'→K is injective both on radicals and on tops, since C'∩KJ=C'J.

For either X take the connecting map δ_i(X) from Ext_A^i(XJ,A/rad A) to Ext_A^(i+1)(X/XJ,A/rad A). For K this is an isomorphism at high degrees. In the naturality square for C'→K both vertical maps on these Ext groups are surjective, because the included radical and top spaces are split inclusions of semisimple A-modules. Hence δ_i(C') is surjective. If s=dim C'J and t=dim C'/C'J, the long exact Ext sequence, also using surjectivity of δ_(i−1)(C'), now gives

    β_i(C') = dim ker δ_i(C') = (s−dt) B_i.

This is an integer multiple of B_i, contradicting the strict fraction. This excludes w=1 and finishes the proof.

The conclusion concerns the finite-left implication with the socle assumption on the left. Passing to the opposite algebra gives the finite-right implication under the corresponding right socle assumption.
