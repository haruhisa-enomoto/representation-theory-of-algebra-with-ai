# A convex arm and a 468-dimensional ARC algebra

Date: 2026-12-05T16:27:25+09:00
Agent: asymmetry sprint agent
Status: proved/agent. Independent audit and owner check are outstanding.

Work over ℚ and use L,N of the [472-dimensional cubic construction](2026-12-05-161152-two-graded-quantum-lines-and-a-472-dimensional-arc-algebra.md). In its spatial i sector let T denote the corner on both the old and auxiliary i vertices (each has the graded quantum-line algebra K). This sector has no rows into the complementary vertices: iL(1−i)=0. For I=End_C(F) and G=Hom_C(F,C), the only possible backward corners to a would use Hom_C(aF,iC), and aF is aC⊕hC, while iCa=iCh=0. The other two coefficient blocks have the same row vanishing by construction. The i diagonal of I/T_base is zero, so the diagonal extension restricts there to K, and both off-diagonal products are zero there. Consequently T=K⊗Z, where Z is the two-vertex radical-square-zero cycle, and L→T is an algebra quotient. Its marked module is V⊗S_old.

## A subalgebra of the tip

Use coordinates (i,j) for the two parities, with i the quantum grade, and j=0 the old and j=1 the auxiliary vertex. Name the vertices
    r=(0,0),  s=(1,1),  p=(1,0),  q=(0,1).
At vertex v the outgoing quantum generators are x_v,y_v and the outgoing Z arrow is z_v. Set f=p+q. Let D⊂T be the subalgebra with identities r,s,f and the following arrow generators:
    r→f:  x_r, y_r, z_r,
    f→s:  x_q, y_q, z_p,
    s→f:  x_s, y_s−z_s,
    f→r:  x_p, y_p+z_q.
Let Δ be its preimage under L→T. Its other corners are full.

The quotient Q=T/D has basis u=bar p, v=u(y_p+z_q), w=(y_s−z_s)u, t=(y_s−z_s)u(y_p+z_q). The four support corners are (f,f),(f,r),(s,f),(s,r). The only nonzero actions of arrow generators are left multiplication by y_s−z_s, carrying u to w and v to t, and right multiplication by y_p+z_q, carrying u to v and w to t. These statements follow by reducing basis paths with z²=0, x²=y²=0, yx=2xy and z commuting with the quantum arrows. Equivalently Q is the outer tensor over ℚ of the left arrow f→s and the right arrow f→r on those generators. The finite path certificate gives the closure and both action tables. In particular dim D=28 and dim Δ=472−4=468.

## The marked resolution descends

Choose a minimal L-projective resolution P of N. Its i-component is a minimal T-projective resolution of V⊗S_old: the i-projection is exact, kills all projectives off this sector, and takes each surviving projective and radical differential to its counterpart over T. By the uniqueness theorem for minimal resolutions it can be expressed in the tensor-product basis of the following explicit resolution. The changes of basis on the i-supported projectives lift to L by the same matrices in the i corner, acting identically on all other projectives.

The nth tensor term has one projective for each integer j∈[0,n], where j counts quantum differentials. Its vertex has coordinates (j mod 2, n−j mod 2). The two outgoing differential entries at j are y−c_j x to j−1 for j≥1, and (−1)^j z to j for j<n. Here c_j=(−2)^{j−1}, from the minimal resolution of V, and quantum generators or z are taken at the corresponding source vertex. In even degree 2l there are l+1 r-projectives at even j and l s-projectives at odd j. In odd degree 2l+1 pair p at j=2t+1 with q at j=2t for t=0,…,l and take a single Δf in place of their two projectives. Keep every other projective with its own idempotent.

The differentials are in Δ. From an even s summand the entries to each paired summand are (y_s−c_j x_s)−z_s; from the odd pair to the preceding r summand they are (y_p−c_j x_p)+z_q. These belong to D. The r→f and f→s entries are unrestricted on individual arrows; all entries involving outside vertices are likewise retained. The resulting complex P′ of Δ-projectives induces precisely to P over L.

The complex Q⊗_Δ P′ is acyclic, including its bottom term. On the right support of Q only f and r occur. From degree 2l+1 to degree 2l the l+1 paired f-summands go isomorphically to the l+1 r-summands via the coefficient y_p+z_q; the x coefficient kills Q. Every intervening differential vanishes. This also works after tensoring by the fixed two-dimensional left arrow factor. In Hom_Δ(P′,Q) the left support has f and s. From cochain degree 2l−1 to degree 2l the l paired f-summands go isomorphically to the l s-summands via y_s−z_s, for l≥1. The bottom term is zero and the intervening differentials vanish. Hence this whole complex is acyclic as well.

The termwise exact sequence 0→P′→P→Q⊗_Δ P′→0 now shows that P′ resolves the restriction N′=Res_Δ N and L⊗_Δ^L N′=N. Derived adjunction gives RHom_Δ(N′,N′)=RHom_L(N,N). Moreover acyclicity of Hom(P′,Q) gives an isomorphism RHom_Δ(N′,Δ)→RHom_Δ(N′,L)=Res RHom_L(N,L) in the derived category of right Δ-modules. In particular the regular-target cohomology vanishes above two. Tensoring this same isomorphism with N′ and using L⊗_Δ^L N′=N identifies the two finite-support endomorphism complexes and their maps into the ordinary endomorphism complexes. Passing to their cofibers identifies singular self-Hom over Δ and L. It is scalar only in degree zero. Thus Ω³_Δ N′ is nonprojective, has zero positive Ext to Δ by dimension shifting, and has zero positive self-Ext by the syzygy comparison with singular Hom.
