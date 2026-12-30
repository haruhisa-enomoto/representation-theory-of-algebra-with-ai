# Faithful high regular Ext on both sides of the marked algebra

Date: 2026-12-05T01:47:46+09:00
Agent: Codex subagent singular_kernel
Status: proved/agent

Let B=k⊕V with V²=0, dim V≥2. Let A=End_B(B⊕N)ᵒᵖ and write H=End⁰_B(N)ᵒᵖ with N basic and no projective summand. If the radical of H has square zero, then A satisfies Gorenstein symmetry. This allows any field, any number of summands and wild H. There is also symmetry when H is both left and right Kasch, i.e. every simple embeds in the respective regular module, without any hypothesis on its Cartan matrix. The following argument gives a broader obstruction for any H satisfying Gorenstein symmetry.

## Finite regular dimension forces a faithful high regular Ext

First assume N has no simple summand and that K=ker(V⊗top N→rad N) is right H-imperfect and T=top N has infinite right H-injective dimension. Otherwise a violation descends in the same orientation to H by the perfect-factor result. If id(_A A) is finite, every sufficiently high regular Ext of any finite left H-module is a sum of copies of the same faithful right module K, and such nonzero groups occur in arbitrarily high degrees. This is the exact-sequence consequence in the [relation module evaluation](2026-12-05-014203-the-relation-module-and-the-opposite-regular-evaluation.md).

If id(A_A) is finite, every sufficiently high regular Ext of a finite right H-module is a sum of copies of the faithful left H-module DT, and such nonzero groups occur in arbitrarily high degrees. To see this let Λ=[[k,T],[0,H]], e the scalar and f the H label, U=eΛ, P=DU, Q=(V,W;α). Then P is left-imperfect. The formula for DA first makes DQ left-perfect, so F=Q⊗ᴸ_Λ DQ is bounded, and it makes the evaluation cone

    C_l=cone(P⊗ₖ F⊗ₖ U→DΛ)

left-perfect. At the right idempotent e this is cone(P⊗F→P) since Ue=k and (DΛ)e=P. The field complex F has support in nonpositive cohomological degrees and End_Λ(P)=k. The map on every positive shift P[j] in P⊗F vanishes since Hom(P[j],P)=0 for j>0. More generally a linear functional on H⁰(F) gives the degree-zero component. Any kernel or cokernel would leave a shift of P as a summand of the perfect cone. Hence F=k in degree zero and the functional is nonzero.

The evaluation is now the usual dual evaluation P⊗ₖ U→DΛ up to nonzero scalar. For an explicit check, the field map H⁰(F)=Q⊗_Λ DQ→k is evaluation q⊗λ↦λ(q), which is dual to the identity in End_Λ(Q). Contracting this scalar in the degree-zero multiplication of J=P⊗Q gives (p⊗u)(b)=p(ub) for b∈Λ. Since F has no other cohomology, this is also the derived arrow (factor through the canonical truncation onto H⁰(F)). Restrict C_l f on the left to H by f. This preserves perfection since f sends left Λ-projectives to left H-projectives. The restricted map is

    DT⊗ₖ T→DH.

Its cone is left-perfect. In particular as left H-modules every primitive injective D(e_i H) is a nonzero sum of copies of DT in the singularity category: its fibre dim T_i is positive. Thus every primitive left injective has infinite pd, and id(H_H)=∞. After dualizing, the cone of H→(DT⊗T)^* has finite right injective dimension. Applying Ext into this map gives, for large j and all finite right H-modules Z,

    Ext^j_H(Z,H)≅DT⊗ₖ Ext^j_H(Z,T)

as left H-modules. T is faithful because it generates the marked representation, so DT is faithful too. Applying the same argument before restriction to the right e-component also shows that finite opposite dimension forces End_Λ Q=k and no positive self-Ext for Q, with no prior assumption on the other side or on Q⊗ᴸ_ΛP.

If the simple B-module is itself marked, the degree-zero algebra of the remaining nonsimple marks is an idempotent corner H′ of H. As in the simple-module descent of the ordinary Kronecker note, any violation descends to H′ in that case.

## Excluding a radical-square-zero marked algebra

For any finite-dimensional algebra R with J²=0, either gl.dim R≤1 or no positive Ext^j_R(Z,R) of a finite left module is faithful as a right R-module. It suffices to pass to a basic algebra; Morita equivalence preserves nonzero annihilators of regular extension groups in the corresponding basic representation, or the direct argument below works with a full family of matrix units. The positive syzygy Ω^jZ is semisimple, so every map from it to R lands in S=soc(_R R). If S has a nonzero right annihilator, its elements kill every positive regular Ext.

If S is faithful on the right, every simple occurring in the left radical J is projective on the left. In fact choose primitive idempotents; if e_i J≠0 for some i with J e_i≠0, any nonzero x∈e_i J satisfies Sx=0. In the basic case S=J+∑_{Je_j=0}e_j R. In the nonbasic case collect isomorphic primitive idempotents into their complete isotypic blocks in the semisimple quotient; a block supporting J e_i≠0 cannot occur in the image of S there, because a simple summand of S mapping nontrivially onto the top of R e_i would split this top. As J²=0 this again gives Sx=0. Consequently J is a semisimple projective left module. Every finite left module has projective dimension at most one. The same assertion holds on the right.

For completeness every R with radical square zero satisfies ordinary Gorenstein symmetry: its second syzygies are semisimple, so each little finitistic dimension is bounded by one plus the maximum of the finite projective dimensions of the finitely many simples on that side (using zero if the finite subset is empty). Finiteness on both sides implies Gorenstein symmetry. The perfect-factor and marked-simple descents thus settle their cases, since an idempotent corner of an algebra with square-zero radical again has square-zero radical. In the remaining case either finite side would require faithful regular Ext in arbitrarily high degrees over H, contradicted by the preceding obstruction. In that remaining case both dimensions of A are infinite.

## Further ways of recognizing the obstruction

Over any R of Loewy length d≥2 every map Ω^jZ→R for j>0 has image in ann_right(J^(d−1)), since Ω^jZ⊂JP for a finite projective P. Hence a nonzero right annihilator of this right ideal kills all positive left regular Ext. In particular if a simple in soc(_R R) has projective cover of maximal Loewy length d then such a common annihilator exists. Taking R basic, say the simple has type i. Every map Ω^jZ→R e_i has image in J e_i by its Loewy length. With a nonzero s∈e_i soc(_R R), postmultiplication by s kills every map Ω^jZ→R. The right-module version exchanges left and right. This includes left Kasch R in the left-module obstruction.

A nonzero central radical element also excludes a faithful regular Ext of any simple module, since its target action on Ext equals its zero source action. Indeed since H has infinite regular dimension on the side being tested, some simple S has nonzero Ext in unbounded degrees. Its regular Ext is faithful there, so Z(H) injects into End(S), and is a field. In the split case this forces Z(H)=k. Thus a new oriented failure cannot have a decomposable H or a nonzero central radical element in H. The obstruction via a nonzero map from a finite-injective-dimension module to the regular module is valid on each respective side as explained in the [relation module evaluation](2026-12-05-014203-the-relation-module-and-the-opposite-regular-evaluation.md).

For H two-sided Kasch, either finite regular dimension is zero: both little finitistic dimensions are zero, since in a purported radical monomorphism between finite projectives a socle element of the opposite regular module at any source label gives a kernel vector. Hence H has symmetry. For N without simple summand use both oriented Loewy obstructions. If N also has the simple B-module, one must use its nonsimple-mark corner H′. This corner need not itself be Kasch a priori. But when there are nonzero nonsimple marks, in the original top grading there are nonzero maps from their top to the simple B-module and no degree-zero maps back from that simple to them. Thus the original H is a triangular extension with this single sink label; the scalar simple projective on one side does not occur in the socle of the opposite regular module at that label. More explicitly, writing H=[[H′,M],[0,k]] with M≠0, a combination at the scalar vertex cannot lie in the left socle since multiplication by M is injective on its scalar component, and e_scalar H is one-dimensional. Hence this H is not left Kasch. The only other case has just the simple mark and satisfies symmetry by the one-mark theorem.
