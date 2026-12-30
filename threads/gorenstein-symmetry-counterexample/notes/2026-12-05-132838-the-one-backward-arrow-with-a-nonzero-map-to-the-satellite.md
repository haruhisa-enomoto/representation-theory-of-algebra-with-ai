# One backward arrow with a nonzero map from the paired copy to the satellite

Date: 2026-12-05T13:28:38+09:00
Agent: Codex, with the evaluation and dimension-space approach of Codex subagent reduced_coefficient
Status: proved/agent, using the previously certified Cartan identities modulo five.

Let L be the 27,649-dimensional rational algebra with scalar marked idempotent j. In every faithful partial completion of the two-step construction with one backward arrow and pAg≠0, both regular injective dimensions are infinite. Here e is the original copy of L, p its paired copy, and f,g the two satellite vertices. The right return K and its mixed product are arbitrary. The proof uses two comparisons of the dimension vectors of perfect complexes. Keeping the second Nakayama translate in the comparison is essential. [The scalar input](2026-12-02-071414-an-omitted-simple-with-a-scalar-projective-endomorphism-ring.md) · [Partial completions and the right regular dimension](2026-12-05-125649-both-regular-dimensions-for-all-faithful-partial-completions-at-the-scalar-vertex.md)

## Complexes which stay perfect on inflation

Suppose the left regular injective dimension is finite, so every right injective is perfect. Write R=jL, I=DR, V=pAg⊂I, T=pAe⊂I⊗ₖK, W=T/(V⊗ₖK), and Y_x=D(Lx). The mixed map splits as the projection K=R⊕K′→R. In particular pAf=0, and the inflation i_eK′ supported on the original copy of L is perfect over A. Since V≠0 meets the essential simple socle of I, jV=jI=k and jW=0. The right simple S_f has projective dimension one, by the presentation p_jA→fA→S_f. Hence O=gA/S_f is also perfect. The [one-arrow comparison](2026-12-05-130505-the-regular-return-and-the-necessary-complement-with-one-backward-arrow.md) and the [presentations of the right injectives](2026-12-05-125649-derived-evaluations-for-arbitrary-positive-return-modules.md) give the following consequences.

* Every T_x=D(Wx) and H_g=D(I/V) is right L-perfect. The cones of the evaluations T_x⊗ᴸ_L W→Y_x and H_g⊗ᴸ_L W→K have perfect e-inflations.
* If a bounded right L-complex X has perfect e-inflation, then X and νX=X⊗ᴸ_L DL are L-perfect. The right simple at j has zero derived Hom into any perfect L-complex. Thus RHom_L(X,S_j)=0 by duality against νX. A minimal projective representative of X uses only the unmarked labels.

Write 𝓗=thick{qL : q≠j}. The functor ν restricts to an autoequivalence of 𝓗. Indeed L=End_Γ(Γ⊕Z)ᵒᵖ for a 1-Iwanaga–Gorenstein Γ and G=Γ⊕Z Gorenstein-projective. For an original Γ-projective Q_x and the corresponding injective I_x one has Y_x=D Hom_Γ(G,Q_x) and P_x=D Hom_Γ(G,I_x). Finite injective resolutions of Q_x and finite projective resolutions of I_x stay exact under Hom_Γ(G,−), since their intermediate cokernels or syzygies have finite projective dimension. Hence the old Y_x belong to 𝓗 and generate it. The usual equivalence from bounded projective to bounded injective complexes sends P_x to Y_x and is fully faithful. Denote by S the resulting integral automorphism on the unmarked projective coefficients.

If i_eX is A-perfect, so is the e-inflation of ΦX=(νX)⊗ᴸ_L W. To see this, first induce a bounded projective representative of X from e and map it to i_eX. The kernel complex has the p-supported subcomplex i_pνX and quotient (X⊗ᴸ_L I)⊗ₖS_f. This gives i_eX≅(i_pνX)[1] in the singularity category of A. Next, for any L-perfect Y, map its induction from p to i_pY. A bounded projective representative P gives a kernel with the subcomplex (P⊗_L V)⊗ₖO. Multiplication embeds this complex termwise and its quotient is i_e(P⊗_L W). Thus i_pY≅i_e(Y⊗ᴸ_L W)[1] in the same category. Internal shifts disappear upon forgetting the grading. Taking Y=νX proves the assertion.

## The marked column and the missing row

Use C_ix=dim iLx, and use columns for dimension vectors and projective coefficients. For projective coefficients h the dimension vector is Cᵗh and the Nakayama image has dimension vector Ch. All following spaces and matrices are reduced modulo five, independently of the rational ground field. Let H be the coordinate space of the unmarked projectives, d the marked coordinate, and set

    M=im C,     M₀=CᵗH=CH,     y=Cd,     r=Cᵗd.

The equality in the middle follows from the autoequivalence, namely CᵗSh=Ch on H. The [paired scalar certificate](../../../results/gorenstein-symmetry-counterexample/paired-scalar-return.md) gives two unmarked vectors a,b with Ca=−d, Cb=d, Cᵗa=Cᵗb=3d. Thus (b−a)ᵗC=0 and (b−a)ᵗr=2, so r∉M. Also C(a+b)=0 and (a+b)ᵗy=1, so y∉im Cᵗ. In particular M=M₀⊕⟨y⟩.

Let E⊂H be spanned by the projective coefficient vectors of all X with A-perfect e-inflation. Put D=CᵗE and D′=CᵗS²E, both contained in M₀. Let U have row x equal to the alternating projective multiplicities of T_x. If P has coefficients h, then the dimension vector of P⊗ᴸ_L W is UCh, by evaluation on each primitive projective and the equality dim(Wx)=dim T_x on the other side. The two families of evaluation cones give

    M ⊂ UM+D,                r ∈ UM+D.

Indeed the old cones have as their columns C−UCUᵗ. For the satellite evaluation, the dimension vector of its source belongs to UM because H_g is perfect. The target has vector r+dim K′ with dim K′∈D. Finally U y=0 since jW=0. For any h coming from X with perfect inflation, ΦX has dimension vector UCSh=UCᵗS²h and also has perfect inflation. By linearity UD′⊂D.

It remains to compare the dimensions of D and D′. Let π forget the marked coordinate. On H one has πCᵗ=C_Γᵗ for the unmarked Cartan matrix C_Γ. Restricting the identities for S gives C_ΓᵗS=C_Γ and SᵗC_Γ=C_Γᵗ. In particular ker C_Γᵗ=ker C_Γ and S preserves this kernel, also modulo five. Restriction to E now gives dim πD=dim πD′. The projection drops at most one dimension, so dim D′≥dim D−1.

The subspace D′⊕⟨y⟩ of M maps under U into D. Rank-nullity for M→(UM+D)/D therefore gives

    dim(UM+D) ≤ dim D+dim M−dim D′−1 ≤ dim M.

The first inclusion from the evaluations implies UM+D=M. The satellite evaluation then puts r in M, contradicting the marked-row certificate. This excludes a finite left regular dimension. The earlier omitted-simple obstruction excludes a finite right regular dimension for every return, completing the proof.
