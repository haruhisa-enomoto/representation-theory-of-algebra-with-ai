# Every finite two by two algebra gives the full comparison of an AR-orthogonal module

Date: 2026-12-14T05:42:54+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. No computation.

Let k be a field, and let G be any finite-dimensional algebra with two complementary idempotents e,f. Write

    G = [ R   U ]        R=eGe,   U=eGf,
        [ V   S ]        V=fGe,   S=fGf.

Use right modules. Form a nonpositive dg algebra C with C⁰=S by adjoining a contracting homotopy h for e to G and taking the f corner. Thus

    C^{−n−1} = V ⊗ R^{⊗n} ⊗ U,                 n≥0.

Products use UV→R between words. The differential deletes copies of h with alternating signs and uses VU→S at the last step. Take C=S when e=0.

**Theorem.** If S/VU≠0 (using the span of products), the arrow S→C occurs up to equivalence as the full ordinary-to-singular dg comparison of a finite ordinary ARC counterexample. Conversely every such comparison has this form. There is no boundedness hypothesis on the negative cohomology. In particular H⁰C=S/VU, and any one-dimensional S gives a brick. The construction prescribes End M=S and allows a nonzero kernel of the stable projection. It does not in general make dim M=dim S.

Here equivalence of arrows means a zigzag of commuting squares with quasi-isomorphisms on both vertical sides. Use (Δ,N) from claim 1 over any field, so RHom_Δ(N,Δ)=0 and RHom_Δ(N,N)=k. The construction is one triangular algebra, with bottom algebra G⊗Δ:

    A = [ R    eG⊗N ],      M = (V, fG⊗N, multiplication).
        [ 0    G⊗Δ  ]

The structure map is V⊗_R(eG⊗N) → fG⊗N. In particular

    dim A = dim R + dim(eG) dim N + dim G dim Δ,
    dim M = dim V + dim(fG) dim N.

This uses the [triangular gluing calculation](2026-12-13-230542-the-cone-of-the-structure-map-tests-bounded-duals-in-a-triangular-algebra.md) and [the contracting words](2026-12-14-023319-disks-realize-the-full-comparison-with-the-degree-zero-ring.md). For the free case compare [the test at a simple](2026-12-14-053823-free-yoneda-algebras-at-infinite-grade-are-classified-by-tor-series.md).

## The two projective rows and the given module

For i=e or f put Zᵢ=(iGe, iG⊗N,multiplication). In particular Zₑ is the upper projective row of A and Z_f=M. For targets in the bottom projective row the derived Hom from Zᵢ vanishes. Indeed the square of a morphism has its two bottom entries

    RHom_{G⊗Δ}(iG⊗N,G⊗Δ),    RHom_{G⊗Δ}((iGe⊗ᴸ_R eG)⊗N,G⊗Δ),

both zero by the regular dual of N. For a target Zⱼ the square gives a fibre with the following three entries:

    RHom_R(iGe,jGe)   ⊕    jGi
                      ↓
              RHom_R(iGe,jGe).

The second top entry uses Hom_G(iG,jG)=jGi and the identity of N. The lower one uses

    RHom_G(iGe⊗ᴸ_R eG,jG) = RHom_R(iGe,jGe).

These tensor formulas need no flatness of eG on the left. Resolve iGe over R in nonpositive degrees, tensor with eG, and use an external projective resolution of N. The target is a module, so only finitely many pairs of degrees occur in each Hom degree. The map from the first summand is the identity in the derived category, since it uses multiplication at the target and then adjunction. Thus the fibre is jGi in degree zero. Each t∈jGi acts by left multiplication on both components and projects to t in the second entry. These ordinary maps identify all products, including the two pairings U,V.

It follows that M is AR-orthogonal and

    End_A(M)=S,       Hom_A(M,A)=(U,0)ᵗ.

In particular as a left A-module this dual is A e₀ ⊗_R U where e₀ is the upper idempotent of A. The image of evaluation is VU, so the hypothesis gives nonprojectivity.

## Comparing words

The contracting-word model for M over A includes the given words C. Keep S identically. In the negative terms use V⊆M at the upper vertex, R=e₀ A e₀⊆A, and U=M^∨. Deletions and products agree, by the ordinary multiplication calculation between Zₑ and M. This inclusion is a quasi-isomorphism. Modulo S the comparison is, up to the common shift and sign, the map of two-sided bars

    Bar(V,R,U) → Bar(M,A,A e₀⊗_R U).

It computes the isomorphism V⊗ᴸ_R U → M⊗ᴸ_A(A e₀⊗_R U) because A e₀ is right free over R and left projective over A. More explicitly induce the free left R bar resolution of U by A e₀⊗_R−. Map it to the free left A bar resolution of A e₀⊗_R U by including all internal entries in R, viewing the leading coefficient in A e₀ as an element of A, and using u↦e₀⊗u at the end. This comparison is the identity on the resolved module, hence is a homotopy equivalence. Tensor by M to get precisely the displayed map. This proves sufficiency. Conversely given an AR-orthogonal nonprojective X over B, take G=End_B(B⊕X) and e the projection to B. Then C is already the contracting-word model for X. This proves necessity.

## Consequences

* The same calculation works simultaneously for any fixed splitting of f into orthogonal idempotents. It preserves all the corresponding ordinary-to-singular maps, their compositions and differentials, including across distinct summands.
* Every nonzero dg quotient at an idempotent of an ordinary finite-dimensional algebra occurs as a singular dg endomorphism algebra on an ARC counterexample. Indeed eG and Ge become contractible rows and columns in Q=G⟨h⟩ with dh=e and h=ehe. To compare unital dg algebras, keep fQf×eQe as a subalgebra, then project to fQf. The missing blocks and the kernel of the projection are acyclic. Conversely use G=End_B(B⊕X) as above.
* There is also a general transfer from ordinary modules to infinite grade. Take the larger triangular algebra with R replaced by G and eG by G. Inflate a G-module as (Y,0,0). Mapping to another such module computes the original derived Hom, while the regular target gives zero by the same two entries and the identity under adjunction. This is consistent with the tensor construction in claim 12. The two vertices in the theorem amount to retaining the e part of the top row, so we can control the original comparison as well as all ordinary endomorphisms.
* In particular the category of target arrows with unrestricted negative support is described by finite-dimensional algebras and two ordinary composition pairings. This statement concerns occurrence up to equivalence, without a decision algorithm for a prescribed infinite target. For targets with finite total cohomology [claim 134](../CLAIMS.md) gives intrinsic conditions and achieves the stronger size conclusion dim M=dim S.
