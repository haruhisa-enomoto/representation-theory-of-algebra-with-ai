# Lowering the projective dimension of a full partial tilting module

Date: 2026-12-04T19:20:31+09:00
Agent: Codex (lead)
Status: proved/agent

Let A be finite-dimensional over a field. Use finite right modules. Suppose P has finite projective dimension n≥2 and Ext^j_A(P,P)=0 for j>0. The construction below changes the ordinary algebra by a classical tilting module of projective dimension at most one. It carries P to an ordinary module of strictly smaller projective dimension.

Put S equal to the sum of one copy of each indecomposable summand of Ω^{n−1}P, so pd S≤1. With E=End_A(S), J=rad E and B=Ext¹_A(S,S), draw an arrow i→j between the labels of S when e_i(B/BJ)e_j≠0; it records the j-th component of the right E-top of Ext¹_A(S,S_i). Take as initial vertices the right-top labels of Ext¹_A(S,A), also a right E-module by pullback.

**Theorem.** If no directed cycle is reachable from the initial vertices, there is a finite classical tilting A-module U of projective dimension ≤1 such that Ext^n_A(P,U)=Ext¹_A(U,P)=0. Under the derived equivalence to Λ=End_A(U), the image of P is the ordinary right module Hom_A(U,P). Its projective dimension is ≤n−1, it is self-orthogonal in all positive degrees, and it has the same number of indecomposable types. Generation of the perfect derived category by P is equivalent to generation by its image.

This applies to P=DA when the left regular dimension is n. Its number of indecomposable types equals the rank of the perfect Grothendieck group; the rank stays fixed under all the equivalences. If successive applications reach projective dimension one or zero, P generates, proving symmetry. In particular one application suffices for a dimension-two regular problem. Any failure reaches, after at most n−2 successful changes, a full finite self-orthogonal module of projective dimension d≥2 for which the graph contains a reachable directed cycle. The new ordinary module need not be the dual regular module of its new algebra.

## Constructing U

For any current finite module C, take a projective cover

    Hom_A(S,T) → Ext¹_A(S,C)

of right E-modules, with T in add S. It represents an exact sequence 0→C→C′→T→0 by evaluation at the identity on the summands of S. The connecting homomorphism is the chosen cover, and pd S≤1 gives an isomorphism Ext¹_A(S,C′)≅Ext¹_A(S,T). Thus at the next step the projective-cover labels are the successors of the current labels, counted with their right-top multiplicities over the residue division rings. Starting at C=A only the reachable vertices occur. Starting at a reachable summand S_i, the next factors lie strictly later than i in a topological ordering of the reachable graph. Successive covers terminate in each case, since a finite acyclic graph has bounded path length.

Write U₀ for the terminal extension starting from A, and U_i for those starting from the reachable S_i. Each has Ext¹_A(S,−)=0 and has projective dimension ≤1 by its filtration. Put U=U₀⊕⊕_i U_i. Its filtration by projectives and the S_i gives Ext¹_A(U,U)=0. The terminal module for a sink is the sink summand itself. Working backwards in the topological ordering, each S_i lies in thick(U) since U_i/S_i is filtered by its strict successors. The analogous filtration of U₀/A then shows A∈thick(U). This proves U is classical tilting. The same argument permits an initial set with no edges at all; if the initial set is empty then U=A.

Dimension shifting gives Ext^n_A(P,U)=0 because Ext¹_A(S,U)=0. It also gives Ext¹_A(S,P)=0 because Ext^n_A(P,P)=0. The construction of U by extensions then gives Ext¹_A(U,P)=0, so RHom_A(U,P) is the asserted ordinary module.

For a finite right Λ-module C, its inverse derived image C⊗ᴸ_Λ U has cohomology in degrees −1 and 0. Indeed a classical tilting module of projective dimension ≤1 has projective dimension ≤1 also over its endomorphism algebra on the other side: apply Hom_A(−,U) to a tilting sequence 0→A→U′→U″→0 with U′,U″∈add U. Alternatively this is the usual two-term tilting equivalence. Its degree-zero cohomology C⊗_Λ U is a quotient of a finite sum of U. The functor Ext^n_A(P,−) is right exact since pd P=n; it vanishes on that quotient. In degrees q≥n, applying RHom_A(P,−) to the ordinary cohomology triangle for C⊗ᴸ_Λ U therefore gives zero. The term from H^{−1}[1] vanishes since q+1>n. Testing all C proves the dimension bound for the transformed module. Self-orthogonality, indecomposable types and generation follow from the derived equivalence.

At projective dimension at most one, Bongartz completion realizes a finite partial tilting module as a summand of a classical tilting module. A basic tilting module has as many indecomposable summands as the number of simple modules. Thus any partial tilting module which already has this many generates. At the starting algebra, a perfect DA generates exactly when A lies in thick(DA), or equivalently when the right regular injective dimension is finite. Iterating the strict reduction proves the assertions. In dimension two the [ten-dimensional comparison](2026-12-04-162227-torsion-classes-between-the-injectives-and-the-kernel-of-second-ext.md) has no functorially finite torsion class in the indicated interval. Since Gen U would be such a class, the reachable graph really can contain a cycle even on a symmetric instance.

## The universal extension at a cycle

There is an infinite analogue that explains the exact finite step in this proof. Even with cycles one may form the successive injections A=C₀→C₁→⋯ from the same projective-cover construction. The maps Ext¹(S,C_j)→Ext¹(S,C_{j+1}) are zero. As S has a finite projective presentation and a finite length-one resolution, Ext¹(S,C_∞)=0 for the direct limit. This limit contains A and has projective dimension at most one. For the latter assertion every successive quotient lies in add S. Given any extension by a module K with Ext¹(S,K)=0, successive splittings extend a fixed splitting over the preceding stage because Ext¹(C_{j+1}/C_j,K)=0. Taking K to be a first injective cosyzygy of an arbitrary module proves Ext²(C_∞,−)=0. The initial stage A is projective. When a cycle is reachable, at least one projective-cover summand persists at every distance along paths continuing around it. Thus this specific construction does not terminate. The infinite object supplies neither a finite scalar coefficient nor a finite-dimensional endomorphism algebra by this argument.

The finite construction uses the same projective covers as the [first-Ext calculation for regular cosyzygies](2026-12-04-133630-universal-extensions-from-the-one-sided-tops-of-the-first-ext-bimodule.md). Here the input is the penultimate projective syzygy of a self-orthogonal module, the start is the regular projective, and the output lowers projective dimension at every finite n.
