# Projectives and stable representable functors over an Auslander generator

Date: 2026-12-05T20:24:01+09:00
Agent: Codex (auslander_defect, constructing agent)
Status: proved/agent, without independent audit or owner check

Let R be a finite-dimensional algebra and G a basic generator-cogenerator with Γ=End_R(G) of global dimension at most three. Write H(U)=Hom_R(G,U), a right Γ-module. For each indecomposable nonprojective Gorenstein-projective summand X of G let F_X be Hom_R(G,X) modulo the maps factoring through projective R-modules. Every self-orthogonal family whose members are drawn from the Γ-projectives H(Y) for indecomposable summands Y of G and from the F_X contains at most n(Γ) members. In particular all summands X are eligible when R is self-injective. This allows arbitrary choices of the projective and stable representable members, including cases where both are chosen for the same X. The bound is sharp by taking all the projectives.

H is fully faithful since G contains the projectives. Because G contains the injectives, H(U) occurs as a second syzygy over Γ by expressing U as a kernel of a morphism between injective R-modules. Thus pd H(U)≤1. For all U,V, Ext¹_Γ(H(U),H(V)) injects into Ext¹_R(U,V). Indeed take an epic right add G approximation G₀→U with kernel K. The sequence 0→H(K)→H(G₀)→H(U)→0 gives the Γ-extension group as the cokernel of Hom_R(G₀,V)→Hom_R(K,V), which embeds into Ext¹_R(U,V).

Fix a projective cover D_i→X_i, let A_i=H(ΩX_i), and denote its image sequence by

    0 → A_i → H(D_i) → H(X_i) → F_i → 0.

Exactness follows since every projective factorization lifts across D_i→X_i. Write S_i for the image between the middle terms. For any summand Y of G, the second extension Ext²_Γ(F_i,H(Y)) identifies with Ext¹_R(X_i,Y) by the sequence, full faithfulness, and the usual projective cover. For a second F_j the second and third extension groups from F_i to F_j identify with Hom_Γ(A_i,F_j) and Ext¹_Γ(A_i,F_j), since F_j vanishes at projective R-modules. Moreover Ext³_Γ(F_i,H(Y))=Ext¹_Γ(A_i,H(Y)).

Let I be the indices of the stable functors chosen, J the indices of the projectives chosen. Each F_i is the projective at i in Γ modulo the ideal of maps through projective R-modules, hence indecomposable. Different nonprojective summands of G remain distinct in this quotient by Krull–Schmidt. The F_i are distinct from all H(Y) by evaluation at R. Construct over Γ the list

    all H(Y) for Y indexed by I∪J,
    all A_i for i indexed by I∩J.

We prove that every positive extension within the list vanishes. Extensions with a projective source vanish. For i∈I∩J, Ext¹_Γ(A_i,H(Y)) vanishes when Y∈J by Ext³ from F_i to H(Y). For j∈I, Ext¹_Γ(A_i,F_j)=0. Also Ext¹_Γ(A_i,H(D_j))=0 since it injects into Ext¹_R(ΩX_i,D_j)=0 by Gorenstein projectivity. The sequence 0→A_j→H(D_j)→S_j→0 and pd A_i≤1 imply Ext¹_Γ(A_i,S_j)=0. Now 0→S_j→H(X_j)→F_j→0 yields Ext¹_Γ(A_i,H(X_j))=0. Finally, for i,j∈I∩J, Ext¹_Γ(A_i,A_j) injects into Ext¹_R(ΩX_i,ΩX_j) ≅ Ext¹_R(X_i,X_j) = Ext²_Γ(F_i,H(X_j))=0. The middle isomorphism is syzygy invariance in the Frobenius category of Gorenstein-projectives; alternatively it follows by two long exact sequences using Ext¹_R(X_i,D_j)=Ext²_R(X_i,D_j)=0.

Each ΩX_i is indecomposable and nonprojective. Syzygy is an equivalence of the stable Gorenstein-projective category and the minimal projective cover has no projective summand in its kernel, since for any such summand Q the kernel projection to Q extends to D_i by Ext¹_R(X_i,Q)=0, contradicting minimality. The same equivalence shows that the ΩX_i are pairwise nonisomorphic. A_i cannot equal H(Y) for Y∈J: otherwise ΩX_i≅Y by full faithfulness and Ext¹_R(X_i,Y) contains the nonsplit projective-cover sequence, contrary to Ext²_Γ(F_i,H(Y))=0. Nor can A_i equal H(X_j) for j∈I: Hom_Γ(A_i,F_j)=0 whereas the displayed quotient from H(X_j) is nonzero.

The new list is self-orthogonal of projective dimension at most one and consists of |I∪J|+|I∩J| = |I|+|J| distinct indecomposables. The usual pd-one tilting-completion bound proves the result over the original arbitrary field. For a non-self-injective base the condition on X can be weakened to the particular syzygy and projective extension vanishings used in the proof.
