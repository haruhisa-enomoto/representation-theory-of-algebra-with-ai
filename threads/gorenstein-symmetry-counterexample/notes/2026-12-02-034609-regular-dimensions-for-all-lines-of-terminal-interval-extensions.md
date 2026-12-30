# All active eight-dimensional extensions of the universal six-dimensional interval module

Date: 2026-12-02T03:46:09+09:00
Agent: Codex finite_gluing, receiver, finite_side and /root
Status: proved/agent. Independent audit and owner check pending.

Over ℚ write U=DT₄ and S=S₄ on the right. Let Z be the universal extension of 2T₃ by T₄. Here the two coordinate classes of the two-dimensional pure-return space Ext¹(T₃,T₄) are independent. The [six-dimensional construction and the resolved projective](2026-12-02-034129-two-independent-returns-resolve-the-projective-at-the-last-interval.md) fix the representation and the comparison at the chosen line. Its right syzygy W=Ω(DZ) has dimension vector (0,0,0,10,14), soc₄ dimension 10, 41-dimensional endomorphism algebra and trace-form rank one. In characteristic zero this last fact implies absolute indecomposability. Indeed independent complementary idempotents would span a nonsingular two-dimensional diagonal space for the ordinary endomorphism trace form, also after scalar extension.

Call a class in Ext¹(T₄,Z) active if it pulls back nontrivially along π:Γe₄→T₄. The exact matrices give dimension 6, with kernel spanned by the first four basis vectors and independent images for basis vectors 4,5 (zero-based). The kernel is exactly the image of Ext¹(T₄,T₄) through T₄→Z. Its quotient embeds in Ext¹(T₄,2T₃) by projection.

On the right, pushing out the projective cover sequence 0→W→P₃→DZ→0 identifies H=Hom(W,U) isomorphically with Ext¹(DZ,U): the two dimensions are both six. Under duality, the inactive subspace K is exactly the space of maps vanishing on the S-socle of W. To see this, the pushed-out class becomes zero in Ext¹(DZ,DΓe₄) precisely when the composite W→U→DΓe₄ extends over P₃. By Hom_R(X,DΓe₄)=D((X/XJ)e₄), this is vanishing on (W∩P₃J)e₄. The regular right socle at 4 is (P₃J)e₄. The map U→DΓe₄ identifies their one-dimensional fibres at 4, proving the description. K is stable under precomposition by all endomorphisms of W.

For either of the two indicated active basis vectors h in an exact QPA basis of H, restriction to soc₄ has nonzero rank. The span h·End(W) has dimension 5, of which precisely one dimension remains modulo K. The trace form gives End(W)/radEnd(W)=ℚ. Each radical element acts nilpotently on the line spanned by [h] in H/K, so it kills that line. Consequently h·radEnd(W)=K. Every map h+k of the same active class is h(1+r) with r radical and hence has isomorphic kernel. The chosen basis vector h is surjective. Also, any active map is surjective, since an image in the unique proper nonzero submodule S⊂U would give a nonzero composite S→W→S and split off S, contradicting indecomposability of W.

The group SL₂ preserves Z equivariantly: the return extension space Ext¹(T₃,T₄) is its standard representation, and the universal class over a matching two-dimensional multiplicity space is the identity. Choose the trivial action on the submodule T₄. The central element −I acts by −1 on the quotient multiplicity of T₃. The space Ext¹(T₄,T₃) is purely old and −I acts there trivially, since −I fixes Γ. Thus −I acts by −1 on the two-dimensional active quotient embedded in Ext¹(T₄,2T₃). In characteristic zero this representation is the standard representation. The group is transitive on its nonzero rational vectors. Applying the precomposition calculation after an SL₂ equivalence handles every active map. Given the extension 0→Z→E→T₄→0, the pushout along h gives a surjection P₃→DE since h is onto, whose kernel is contained in W⊂rad P₃. It is a projective cover. Hence the kernels ker h are exactly the positive eight-dimensional-extension syzygies Ω(DE). Their isomorphism type up to coefficient twisting is unique.

A fixed active line yields one isomorphism class. Different lines give nonisomorphic W₈, as Hom between the two coordinate representatives has dimension 36 and End(W₈) has dimension 37 and trace rank one. The group is transitive on ordered pairs of distinct rational lines, so every distinct ordered pair has Hom dimension 36. The common dimension vector is (0,0,0,9,13) and the S-socle dimension is nine.

Order the first five projectives by their vertices, followed by S,U,W₆,W₈. The Hom matrix uses the source in the row. The [rational evidence](../../../results/gorenstein-symmetry-counterexample/terminal-interval-comparisons.md) includes both directions between W₆ and W₈. For n distinct W₈ their diagonal block is I_n+36·1·1ᵀ, and all cross columns and rows to the fixed modules are equal. Repetitions leave the Morita class unchanged. Write A for the endomorphism algebra after retaining the five projectives and S, with U and W₆ each optional. A Schur complement of the fixed Cartan block gives the following results, independent of including U.

| Retain W₆ | det C | (C⁻¹Cᵀ)₀₀ |
|---|---:|---:|
| yes | 49 | −9/49 |
| no | 11+19n | (45−27n)/(11+19n) |

For n=7 in the second row the displayed entry is −1 but (C⁻¹Cᵀ)₀₁=−85/18. For n=0 or 1 the first entry is nonintegral by direct substitution, and for n≥2 it lies strictly between −2 and 0 and equals −1 precisely when n=7. A finite injective dimension on either regular side requires integrality of C⁻¹Cᵀ or its inverse. These matrices have determinant one, so the two integrality conditions are equivalent. This excludes every finite mixture of the entire active projective line of syzygies and the six-dimensional seed syzygy, with either choice of U. The modules do pass the original socle-map factorization test.

There is independently an explicit row obstruction for wider nonsingular mixtures. In the same ordering put λ=(506,−215,59,0,0,0,…) and v=(25,−69,120,−116,−55,50,0,…). Then Cᵀλ=−Cv persists whenever every further generator Y is supported at vertices 3 and 4, Hom(Y,R_i)=(43,91,85,41,8) and dim Hom(Y,S)=4, regardless of the mutual Hom spaces. The relation follows by multiplication on each row. The old part of λ is orthogonal to (1,4,6,4,1), whereas v_f=50. Thus for lowering-bounded additions of this type with nonsingular Cartan, the necessary exceptional-row test fails.

## Degree two for arbitrary interval multiplicities

Let R be the five-vertex 336-dimensional rational algebra, Γ its degree-zero subalgebra, and T_i (1≤i≤4) the inflated left module with a one-dimensional fibre at i and i−1 and only s:i→i−1 acting nontrivially, by the identity. Let π:i(Γe₄)→T₄ be the epimorphism from the inflated projective, and use its minimal projective covers to compute g=Ω²π. Write M=Ω²T₄ for its target. For any exact sequence of left R-modules

    0 → B → Z → L′ → 0,      B,L′ in add(T₁⊕T₂⊕T₃⊕T₄),

the induced map Ext²_R(π,Z) is zero. For the specific comparison lifts of the accompanying computation, every ordinary map M→Z already kills g. The Ext conclusion is independent of those lifts.

### The reduction to a finite list

Choose maps a_j:M→T_{t(j)} whose product a:M→L is a left approximation by finite sums of the intervals. The spaces of maps to the four intervals have dimensions (0,10,10,6). Every map to T₃ factors through a sum of copies of T₂: the full ten-dimensional space is spanned by the composites of the maps to T₂ with maps T₂→T₃. Thus L=T₂¹⁰⊕T₄⁶. The computation gives ag=0 as an ordinary map.

For each i take a basis of the kernel of a*:Ext¹_R(L,T_i)→Ext¹_R(M,T_i). The four pullback matrices have dimensions 40×20, 40×20, 44×12, 44×15, with ranks 20,20,12,12. Thus altogether there are 104 basis classes. For a basis class ζ in this list let E_ζ be the associated middle term, with quotient L. Each extension pulls back trivially along a, so a lifts to M→E_ζ. We verify below the stronger property that all maps M→E_ζ kill g.

Let V be the direct sum of one copy of T_i for each of the basis classes with submodule T_i, and let E be the fibre product over L of the 104 maps E_ζ→L. Then E is an extension of L by V representing the full column of basis classes. The coordinate projections embed E in the product of the E_ζ. Hence every lift b:M→E of a satisfies bg=0 once that property has been proved for each coordinate.

For completeness take any map c:M→Z with Z as in the theorem. Its composite into L′ factors as u a for some u:L→L′. The pullback of Z across u is an extension of L by B that splits upon further pullback along a. Its class belongs to the direct sum of the four kernels with multiplicities given by B. There is consequently a map of interval sums V→B whose pushout of E is this extension. It supplies a map E→Z over u. Subtracting the composite through this map and b from c gives a map into B. That remaining map factors through a by the approximation property. Since both ag and bg vanish, cg=0 as asserted. Degree-two Ext is computed from maps on Ω² modulo the maps extending across the preceding projective, so the ordinary vanishing proves the theorem.

### Checking the 104 coordinate extensions

Decompose each ζ into its components at the sixteen quotient summands. In the computed kernel basis exactly two or three quotient summands have nonzero components in every ζ. The others split off from E_ζ as copies of T₂ or T₄. Changing the order of quotient summands and multiplying any one quotient generator by a nonzero scalar preserves the isomorphism type of the middle term. We normalize each nonzero block by its first nonzero coefficient and then sort blocks of the same quotient type. There remain respectively 6,6,16,16 distinct normalized shapes for i=1,2,3,4. Their nonsplit parts have total dimension six or eight.

Use the QPA Ext bases to build each shape by pushing out the inclusion of the first syzygy of the short direct sum. For every map in a basis of Hom_R(M,E_small), the verifier checks that its ordinary composite with g is zero. The split-off interval summands have the same property by ag=0 and approximation. This finishes all 104 checks without a projective cover of the simultaneous middle term of dimension 240.

## The universal extension by projectives

Over Q let R be the 336-dimensional algebra, Pᵢ=eᵢR its right projectives, Uᵢ=DTᵢ the four dual s-intervals, and S=S₄. The minimal extension of U₄ by projectives which kills first Ext into R is an exact sequence

    0 → P₁ ⊕ P₄⁶ → V → U₄ → 0.

The middle module has dimension vector (2,13,35,63,49) and is torsionless. The socle map S→U₄ does not factor through V.

To construct the universal class, consider the covariant functor on old projectives P↦Ext¹_R(Uᵢ,P). A map Pₖ→Pⱼ acts on extension classes by pushout, which in syzygy coordinates is postcomposition of the representing maps. At every vertex take this space modulo images of all radical maps from other projective terms, including radical endomorphisms. It suffices to use the arrow generators between indecomposable projectives. Choose a basis of this quotient and lift it to morphisms ΩUᵢ→Pⱼ. Combine these maps into a single map to the prescribed projective direct sum, and push out the syzygy sequence. The basis choice makes the induced presentation of the Ext functor a minimal projective cover. In particular every projective-valued extension class lifts from this choice of kernel, and Ext¹_R(V,R)=0.

For i=1,2,3 every Ext¹_R(Uᵢ,Pⱼ) vanishes. The universal middle module is Uᵢ, and its evaluation into the regular module is zero. For i=4 the Ext dimensions in order 0,…,4 are (13,41,50,28,6). The quotient by the radical images has dimension vector (0,1,0,0,6), giving the displayed kernel. The numbers of maps V→Pⱼ in rational Hom bases are (80,152,132,62,12). Stacking their vertex components gives ranks (2,13,35,63,49), so their joint evaluation embeds V in a projective. No indecomposable old projective splits off V. Its positive Tor against each Nⱼ is zero by the projective kernel and the corresponding orthogonality for U₄.

The multiplicities of S in the socles of the kernel, middle, and quotient are 32, 32, and 1. The canonical quotient therefore kills every map S→V. Moreover every such map already factors through the projective kernel. All composites from S to U₄ through any old projective are zero, so no alternative map V→U₄ induces the socle inclusion either. This distinguishes the universal projective extension from the smaller socle-lifting extension.

[Exact checks for all three calculations, conventions and reproduction commands](../../../results/gorenstein-symmetry-counterexample/terminal-interval-comparisons.md).
