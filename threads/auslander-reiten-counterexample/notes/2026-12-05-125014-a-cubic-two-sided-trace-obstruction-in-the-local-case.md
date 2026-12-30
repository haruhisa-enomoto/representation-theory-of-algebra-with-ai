# A cubic trace obstruction for a symmetric local algebra

Date: 2026-12-05T12:50:14+09:00
Agent: OpenAI Codex, ordinary-module assignment.
Status: proved/agent.

Let A be a finite-dimensional symmetric local algebra over a finite field. For any indecomposable nonprojective X write X_i=ΩⁱX for its minimal two-sided syzygy orbit, indexed by i∈ℤ. Define J as the stabilized sum of the trace ideals `tr_A(X_i)` over `|i|≥N` as N tends to infinity. If J³=0, then X has a positive self-extension. In particular a symmetric local algebra satisfies Tachikawa II, and hence ARC on its modules, whenever the two-sided eventual trace of each such orbit has cube zero. The hypothesis only concerns this trace ideal; it may be strictly smaller than the radical of A.

Suppose on the contrary that X has zero positive self-Ext. Symmetric Tate duality gives zero complete self-Hom except possibly in degrees 0 and −1. Let P_i be the terms of its minimal complete resolution, with `X_i⊂P_(i−1)` the image of d_i. Every matrix entry of d_i lies in tr_A(X_i), by the projective-coordinate projections. Thus all these entries belong to J at both ends of the resolution. Choose and fix an i with |i| large. The same coordinate observation embeds X_i into JP_(i−1). The assumption J³=0 gives J²X_i=0. Put U=X_i/JX_i and V=JX_i; both are killed by J. U is nonzero by nilpotence.

The complete Hom cochain complex from the resolution to either U or V therefore has zero differential on both sufficiently distant tails. The complete groups with target X_i vanish in both tails, by symmetric Tate duality and the shift from the original X. The exact sequence `0→V→X_i→U→0` now gives isomorphisms

    Hom_A(P_j,U) ≅ Hom_A(P_(j+1),V)

for all sufficiently positive j and all sufficiently negative j. Every P_j is nonzero free because A is local and the nonprojective X has a two-sided minimal resolution. Thus V is nonzero. Writing b_j for the free rank gives the *same* ratio `b_(j+1)/b_j = dim_k U / dim_k V` on both infinite tails. Positive integer ranks on the positive tail force this ratio to be at least one. Positive integer ranks on the negative tail force it to be at most one. It is one. The positive Betti ranks are eventually constant, so the dimensions of the positive syzygies are bounded. Over the finite field two of them repeat, supplying a positive stable identity and a nonzero positive ordinary self-extension. This is a contradiction.

In fact the same proof needs only one nonzero finite module Y with J²Y=0 and with bounded complete Hom from X in both directions. Use Y/JY,JY in place of U,V. Among modules killed by J² every nonzero module must therefore receive unbounded Tate extensions from a hypothetical self-orthogonal X. In particular no such module can represent an object in thick_st(X), since the complete Hom from X to every object of that subcategory has bounded support. This permits testing a different object in the subcategory even when J³ is nonzero.
