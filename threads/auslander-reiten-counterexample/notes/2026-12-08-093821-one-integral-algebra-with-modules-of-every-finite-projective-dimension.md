# A single integral endomorphism algebra and a module of each finite projective dimension

Date: 2026-12-08T09:38:21+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent, without independent or owner review.

There is one unital ring C free of finite rank over ℤ and, for each n≥1, one finite free abelian group L_n with a left C-action such that for every nonzero commutative unital ring T,

    pd_(C_T)(T⊗L_n)=n,           Extⁿ_(C_T)(T⊗L_n,C_T) ≅ T
    Extⁱ_(C_T)(T⊗L_n,C_T)=0    for 0<i<n,

where C_T=T⊗ℤC. The top group is the right augmentation module for a single fixed character of C. Thus the little finitistic dimension on the left is infinite simultaneously over every field, with the same finite projective resolutions defined over the integers. The character itself is a right module with zero regular Ext in all degrees, including zero, over every such T.

## Producing the character of infinite grade

Take the [finite free augmented ℤ-algebra A with a universal scalar witness](2026-12-08-093025-one-integral-algebra-and-augmentation-for-all-fields.md). Choose the right-module convention by taking opposites if needed. Let M=ℤ with the augmentation action, V=A⊕M and C=End_A(V), e=id_A. The four additive blocks of C are A, M, ℤ and M*=Hom_A(M,A). The integral bar cochain for Hom_A(M,A) is split homotopy equivalent over ℤ to M* in degree zero, as shown in [the base-change proof](2026-12-08-092920-ordinary-algebras-in-families-by-shortening-the-lowest-degree.md). Thus M* is finite free over ℤ, and M*⊗T≅Hom_(A_T)(M_T,A_T) for every T. In particular C is finite free, with rank rank A+rank M*+2, and C_T≅End_(A_T)(V_T) compatibly with e and composition.

Over ℚ every composite M_ℚ→A_ℚ→M_ℚ is zero since M_ℚ is a nonprojective brick. Its integral counterpart is an integer and hence zero. It follows that the M,M component defines a character C→ℤ, with C/CeC=ℤ. Its base change gives the right character S_T=T. The proof by coinduction over a field in [the endomorphism algebra construction](2026-12-08-093821-a-simple-of-infinite-grade-and-its-koszul-dual-singular-endomorphisms.md) applies verbatim to arbitrary T: the unit C_T→RHom_(A_T)(V_T,V_T) is an isomorphism because the positive Ext vanish over T. For a right C_T-module Y the exact functor Y↦Ye has right adjoint RHom_(A_T)(V_T,−) on the derived category. Thus RHom_(C_T)(Y,C_T)=RHom_(A_T)(Ye,V_T). Substituting S_T with S_T e=0 proves the assertion on its grade.

## One infinite resolution gives all the finite ones

Let P_•→S_ℤ be the normalized augmented right C-bar resolution of the integral character. Each term is finite free as a right C-module because the augmentation ideal is a direct summand of a finite free abelian group. This resolution stays a resolution after every base change: the augmented complex is split contractible over ℤ. Apply (−)*=Hom_C(−,C). Since RHom_C(S_ℤ,C)=0, its dual is an exact sequence of finite free left C-modules

    0 → P₀* → P₁* → P₂* → ⋯ .

Its images are free abelian groups, so every short exact sequence between the cycles and terms is split over ℤ. In particular L_n=coker(P_(n−1)*→P_n*) is finite free over ℤ. The first n+1 terms give a length-n projective resolution of L_n on the left that stays exact over every T. Duality for finite free modules commutes with base change. Dualizing that resolution for its regular Ext therefore recovers the first n+1 terms of P_•⊗T in reverse order. Exactness at P_j⊗T for j>0 gives the stipulated intermediate vanishings, and the final cokernel at P₀⊗T is S_T=T. Nonvanishing of this group gives the matching lower bound on projective dimension.

At each fixed field the dual truncation already appears in the [terminal regular Ext theorem](2026-12-05-041417-terminal-regular-ext-and-graded-detection.md). The integral result constructs one order and one functorial choice of the entire resolution tower before the residue characteristic or the projective dimension is prescribed. The algebra C has a one-dimensional right simple of infinite grade on every field fibre, so the same operation turns the Auslander–Reiten examples into generalized Nakayama and finitistic dimension examples without a Frobenius extension.
