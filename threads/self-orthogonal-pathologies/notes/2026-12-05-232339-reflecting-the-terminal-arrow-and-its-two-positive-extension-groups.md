# Projective terminal arrows and the horizontal quotient of the disk

Date: 2026-12-05T23:23:39+09:00
Agent: Codex (terminal_trace_kernel, with the final orbit observation by the lead)
Status: proved/agent, without independent audit or owner check

Let A be the ordinary triangular gluing of B to the terminal single-arrow algebra H at q→x, with crossing C=(C_q→C_x) of right B-modules. Put K_C=ker d_C, I_C=im d_C and O=coker d_C. Replace C by the ordinary H–B bimodule C'=(K_C↪C_q), retaining the same vertex count. For every mark M=(U,V,f) with V=(Q→X) surjective, replace its terminal representation by V'=(K↪Q), K=ker(Q→X), using the induced attachment on the two rows. No section enters these definitions.

Let ν be the Serre functor on Dᵇ(H). On any V the ordinary functor Hom_H(DH,V) is (K↪Q). Its left vertex is Hom_H(I_q,V)=K and its right vertex is Hom_H(I_x,V)=Q. The derived functor ν⁻¹ has in addition a single possible positive cohomology in degree one, supported at q and equal to coker(Q→X), by the projective presentation of I_q=S_q; I_x is already projective. In particular derived ν⁻¹ sends the old terminal restrictions of the marks to precisely V'. In the derived category of H–B bimodules there is a canonical truncation triangle

    C' → ν⁻¹ C → S_q[−1]⊗ O → C'[1].

One can compute ν⁻¹ termwise by a finite projective H-resolution of DH with its right H-action, or by the diagonal bimodule resolution. The cohomology identifications are natural including the right B-actions.

The comparison from old derived Hom on the marks to derived Hom in the new ordinary gluing has cone

    RHom_H(S_q[−1]⊗ (O⊗ᴸ_B U_i), V'_j)
      ≅ D(O⊗ᴸ_B U_i)⊗ X_j.

Indeed transport the terminal and crossing derived Hom of the triangular fiber sequence by ν⁻¹. The block terms then agree. The map on crossing terms is restriction to C', and taking the two fibers gives precisely Hom out of the omitted quotient above. The ordinary new attachment agrees with this restriction by naturality of the two Hom_H(DH,−) rows, including K_C⊗U→K and C_q⊗U→Q. In the final equality, RHom_H(S_q[−1],V'_j) is concentrated in degree zero, with value Q_j/K_j=X_j, by the same simple projective presentation. Thus for a mutually self-orthogonal old family each positive new Extⁿ has dimension (dim X_j) dim Torⁿ_B(O,U_i).

Every column of C' is H-projective. Testing extensions on pure source and pure target simples now gives

    gl.dim A' = max(gl.dim B, 1, 1+pd_{Bᵒᵖ} K_C, 1+pd_{Bᵒᵖ} I_C),

with a zero row omitted. In fact derived crossing from a source simple to S_q takes the dual of K_C⊗ᴸ_B−, and to S_x takes the dual of I_C⊗ᴸ_B−, each shifted by one. This uses a B-projective resolution whose tensor with C' has projective H-terms and the inclusion at the arrow.

For the [collapsed disk](2026-12-05-152830-a-fourth-extension-in-the-resolution-disks-of-the-infinite-family.md), the [section calculation](2026-12-05-215843-adjoining-a-section-to-the-terminal-disk-differential.md) yields gl.dim B≤3 and pd C_q,pd C_x≤2: these are its two right rows to independent sinks. The exact sequences 0→I_C→C_x→O→0 and 0→K_C→C_q→I_C→0 therefore give pd I_C,pd K_C≤2. The old third extension of L_i to its pᵣ terminal simple already lives on B: restricting its projective resolution to the lower ideal B preserves projectives or sends them to zero, and its target is supported on B. Thus gl.dim B=gl.dim A'=3.

We can compute all crossing Tor of the surviving marks. Let Ō=e_x A/d(e_q A), using the covariant convention that these are right modules. At x this is k, at q it vanishes, and on B it is O. There is a short exact sequence of right A-modules

    0→iO→Ō→S_x^right→0,

where i denotes extension by zero. For the [ordinary disk projective resolution](2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md) P_j(L_i), S_x^right⊗P_j is zero except in degree three when it is k^i; the only generator at the horizontal colored R₀ site is c₀ starting in height −2, and x has height +1. Also iO⊗P_j computes Tor^B(O,U_i) because restriction to B gives a projective resolution of U_i.

At a start vertex (p,h), the quotient by the output vertical d leaves exactly the horizontal normal words from (p,h) to x. The term Ō⊗P_j(L_i) thus identifies with the horizontal degree 1−j component of L_i at the terminal horizontal colored R₀ site. For each free graded generator of degree h₀, P_j places its starting height at h₀+j; exactly the words of degree 1−j−h₀ go to the target. A generator omitted above the upper cut cannot reach x and contributes neither side. Under these identifications the boundary of the projective disk resolution is the horizontal module differential up to signs. Indeed the disk boundary on its generator is the output vertical minus the internal generator differential, with the sign from the j-th shift. Multiplying a horizontal word on that boundary and passing to the quotient replaces its product with the input vertical by its horizontal differential with the Leibniz sign. The two surviving terms give precisely the differential of the word applied to the generator; equivalently the disk resolution is the repeated exact sequence from induction of the underlying graded module, and tensoring with a right dg module in the output-vertical quotient applies the usual internal tensor differential. The strict semi-free resolution has cohomology only in horizontal degree zero, isomorphic to the initial i-dimensional module there. Hence Tor_j^A(Ō,L_i) is k^i for j=1 and zero otherwise.

The long exact Tor sequence therefore gives

    Tor^B_1(O,U_i) ≅ k^i,       Tor^B_2(O,U_i) ≅ k^i,

with ordinary tensor and all other Tor zero. At weight four, dim X_j=1641j by the horizontal word count. For the indicated folded-by-reflection ordinary marks their first and second extensions each have dimension exactly 1641ij in every ordered pair and every higher extension vanishes. Ordinary Hom is unchanged, since O⊗U_i=0 and the comparison cone has no negative cohomology. The mark images are consequently indecomposable and distinct. Both positive groups obstruct the desired self-orthogonal family.

Status: proved/agent, constructing agent terminal_trace_kernel; without independent audit or owner check.

## Varying the module over the fixed algebra

The attaching maps of the resulting disk modules cannot be perturbed over the fixed reflected algebra to obtain a self-orthogonal generic member specializing to one of them. Indeed, in any finite-dimensional algebra of finite global dimension over an algebraically closed field, suppose an ordinary module M has dim End(M)=χ([M],[M]) and has a positive self-extension. In the variety of modules of that dimension vector, M lies in the closure of no self-orthogonal orbit. A self-orthogonal module has the same endomorphism dimension by the Euler formula and therefore the same orbit dimension as M. Every orbit in an orbit boundary has strictly smaller dimension. This also excludes a self-orthogonal geometric generic point of a one-parameter family specializing to M: first-extension rigidity makes the generic orbit open in its irreducible component. After passage to an algebraically closed field the component and its unique open orbit descend to the algebraically closed ground field (the first-extension vanishing locus is open and hence has a ground-field point in that component). For the reflected modules the first and second self-extension dimensions cancel in the Euler formula and the third group vanishes. This argument concerns the fixed algebra; deforming its multiplication is a separate question.
