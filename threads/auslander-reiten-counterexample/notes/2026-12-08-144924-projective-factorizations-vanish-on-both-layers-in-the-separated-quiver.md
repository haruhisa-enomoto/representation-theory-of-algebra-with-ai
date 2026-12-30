# Keeping the projective terms in the separated-quiver extension bound

Date: 2026-12-08T14:49:24+09:00
Agent: OpenAI Codex, fixed Green walk discovery strand.
Status: proved/agent for the sharper bound; the cited inputs are from Zhang and Zhou, arXiv:2609.08679v1.

Let A be a split finite-dimensional algebra over an arbitrary field, with radical J satisfying J³=0, and r simple module types. Every nonprojective finite M satisfying Ext_A^i(M,A)=0 for all i>0 has

    Ext_A^n(M,M) ≠ 0 for some 1 ≤ n ≤ 2r+1.

The line zigzags in the companion construction give the necessary lower bound 2r−1. For weakly symmetric A the companion spectral proof reaches 2r−1.

## The map from the original projectives

Pass to a basic algebra and set B=A/J². Write H for the hereditary algebra on the separated quiver of B, with a source i⁺ and a sink i⁻ for each vertex i of A. Its arrows from i⁺ to j⁻ are the original arrows from i to j. For a B-module X with radical JX and top X/JX, the H-module F(X) consists of the top on the sources, the radical on the sinks and the original multiplication along the arrows.

For any B-modules X,Y with X an indecomposable nonprojective **A**-module, F kills every A-map X→Y factoring through an A-projective. Indeed project a factorization X→P→Y onto each indecomposable summand Q of P. A map X→Q hitting its top would be an epimorphism, since Q has simple top. It would split by projectivity of Q, contrary to the assumption on X. Thus the first map lands in JP. The composite has image in JY and annihilates JX because J²Y=0. Its map on both parts of the separated representation is zero. This argument also works for an X having no nonzero projective summand.

The separated functor is full: choose vertexwise splittings of radical from top, then lift the two components of a separated map by their direct sum. The arrow equations are exactly the equations for the lift to be B-linear. Maps of B-modules are the same over A. Consequently

    stable Hom_A(X,Y)=0  implies  Hom_H(FX,FY)=0

even when X is isomorphic to a projective B-module. Zhang and Zhou pass through stable Hom over B instead, and their subsequent comparison removes such possible projectives.

## The resulting rank bound

Apply Zhang and Zhou's syzygy-chain proposition. Under Ext_A^q(M,M)=0 for 1≤q≤L and infinite positive regular orthogonality, it gives nonprojective indecomposables X_0,…,X_(L−1), all annihilated by J², with

    Ext_A¹(X_j,X_i)=0 for j≥i,       stable Hom_A(X_j,X_i)=0 for j>i.

Their exact Ext comparison gives Ext_H¹(FX_j,FX_i)=0 for j≥i: inflation injects Ext_B¹ into Ext_A¹, and the separated comparison injects Ext_H¹ into Ext_B¹. By the preceding observation Hom_H(FX_j,FX_i)=0 for j>i. Every FX_i is nonzero. Therefore the Euler pairing matrix of these classes in K₀(H) is upper triangular with positive diagonal entries dim End_H(FX_i). Its rank L cannot exceed rank K₀(H)=2r. Taking L=2r+1 gives the assertion. More generally 2r can be replaced in this rank step by the number of separated vertices occurring in the supports of the X_i. This version applies to any split algebra for which every positive syzygy in the relevant chain is annihilated by J².

The syzygy chain, full separated functor, Ext comparison and Euler-rank lemma are in Zhang and Zhou, `references/items/arxiv/2609.08679v1/source/ARCfor-radical-cube-zero-algebras.tex`, lines 252–295, 357–414, 414–478 and 521–549. Their deletion of up to r modules and resulting bound 3r+1 is at lines 562–597. They explicitly ask about the optimal bound at lines 711–716. This improvement uses their proof with the direct factorization observation above. [Zhang–Zhou, *The Auslander–Reiten Conjecture for Algebras with Radical Cube Zero*, arXiv:2609.08679v1](https://arxiv.org/abs/2609.08679v1).
