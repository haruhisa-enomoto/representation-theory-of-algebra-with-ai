# Normalizing weakly symmetric pairs and splitting the middle bimodule

Date: 2026-12-29T15:54:18+09:00
Agent: Codex /root/sections and Codex /root/systems
Status: proved/agent. No independent audit or owner check.

We give two adjustments to biadjunctions after adjoining projective bimodules. For the first, by Codex /root/sections, compare the symmetric version without enlargement in [Claim 83](../CLAIMS.md). The second, by Codex /root/systems, starts with a different proof of the stable decomposition obtained in the symmetric case by Codex /root/cyclic on 2026-12-20. It then treats the weakly symmetric case.

## Normalization

Let A,B be split basic weakly symmetric finite-dimensional algebras without semisimple summands. Suppose F:B→A, G:A→B are biadjoint tensor functors giving a stable equivalence of Morita type, with both kernels projective on each side. Write i_B:1→GF,e_A:FG→1 and i_A:1→FG,e_B:GF→1 for the adjunctions. After changing the adjunctions and adding external projective bimodules, one may arrange

    e_A i_A = 1_A,        e_B i_B = 1_B

in addition to all four triangle identities.

Indeed the two composites are units as in stable-simple-rank Claim 72, by descent to the stable category and testing on simple modules. Normalize the second adjunction by a central unit to get e_A i_A=1. Work in the category of side-projective bimodules modulo bimodule projectives, where F,G are inverse. The unit i_A and counit e_A are inverse there: their composite on the diagonal is the identity, and FG is the diagonal up to projectives, so the complementary summand is projective. Then F i_B=i_A F as both invert e_A F. Thus F(e_B i_B)=1 in the quotient, and applying G shows e_B i_B−1 factors through a projective B-bimodule.

## The projective center

For B choose a Frobenius functional t_B supported on the diagonal corners f_j B f_j, vanishing on all primitive idempotents. Such a functional is obtained by setting any nonzero values on the one-dimensional socles in those corners and extending linearly. It is Frobenius because every nonzero left ideal contains a nonzero simple submodule of the socle, where distinct labels occur once, and similarly on the right. Its Nakayama automorphism ν fixes each f_j, by the diagonal condition.

Write Y_j=B f_j and Y_j^*=f_j B. The pairing t_B(y^* y) is perfect. Choose dual bases y_a, y_a^* in these spaces, and set z_j=Σ_a y_a y_a^*. The maps of B-bimodules B→B through projective bimodules are precisely the span of the z_j. To see this, take a single exterior projective Y_l⊗Y_j^*. By the pairing, a B-central tensor in it corresponds to a B-linear map Y_j→Y_l, hence to right multiplication by u∈f_j B f_l. A map to B is multiplication through v∈f_l B f_j. Their composite at 1 is Σ_a y_a u v y_a^*. Pairing this with b on the left gives

    Σ_a t_B(b y_a u v y_a^*) = Σ_a t_B(y_a^* ν(b y_a u v)),

the ordinary linear trace on Y_j of y↦ν(b y u v). If u v is radical the map raises the radical filtration, so this trace is zero for all b. Hence only scalar multiples of f_j in u v contribute. Conversely each z_j is obtained by choosing j=l and u=v=f_j.

## Adding one summand

Fix any vertex i of A with X=A e_i and X^*=e_i A. Use a diagonal Frobenius functional t_A with any prescribed value c on e_i, obtained as above. To the kernels F,G add, respectively,

    H=X⊗Y_j^*,        K=Y_j⊗X^*.

These give a biadjunction on their own. The counit H K→A sends x⊗y^*⊗y⊗x^* to t_B(y^*y) x x^*, and the unit B→K H takes 1 to Σ_a y_a⊗e_i⊗y_a^*. Dually the counit K H→B uses t_A(x^*x), and the other unit A→H K takes 1 to Σ_b x_b⊗f_j⊗x_b^* for dual bases relative to t_A. The triangles are exactly dual-basis identities. The A-loop is zero, since t_B(f_j)=0. The B-loop is c z_j. On direct sums use diagonal units and counits, so loop contributions add. The missing 1−e_B i_B is in the span just computed and is corrected by adding these summands independently. All new mixed tensor summands are bimodule projective by one-sided projectivity of the old kernels. Thus the stable equivalence is unchanged.

## The middle bimodule in the symmetric setting

Suppose A,B split basic symmetric and F,G inverse stable Morita bimodules. Use the biadjunctions G=DF from transported primitive-zero forms a,b on A,B, as in the normalized trace construction. Write D for k-duality. Thus for f in F, g in G, x in A and y in B,

    a(x ε_A(f,g)) = g(x f),    b(y ε_B(g,f)) = g(f y).

The units come from the corresponding left dual bases. Assume ε_A η_A=1 and ε_B η_B=1. Put P=ker ε_B, j:P→GF the inclusion and p:GF→P the projection along η_B. This P and the analogous Q are external projectives. Use

    c=F p · η_A F : F→F P,     d=ε_A F · F j : F P→F.

Assume c monic and d epic, for example under the faithfulness assumptions in [the mixed extension calculation](2026-12-29-155418-simultaneous-splittings-and-derived-hom-over-the-deformed-tensor-algebra.md). Then

    ker d / im c ≅ Ω F ⊕ Ω⁻¹ F ⊕ U

as A–B bimodules, where Ω and Ω⁻¹ are the ordinary minimal operations over A⊗Bᵒᵖ, and U is external projective.

Indeed FP is external, so the induced map d' from coker c to F represents a stable map Ω⁻¹F→F. We prove it is zero. Applying G preserves projectives and detects stable vanishing on this map, since FG contains the identity as a bimodule summand. Because GF=B⊕P, it suffices to show the stable vanishing of the map from coker(Gc·η_B) to B induced by ε_B·Gd. Here the projection from this cokernel to G(coker c) has kernel P.

The symmetric invariant pairing identifying GF with D(GF) is

    (g⊗f,g'⊗f') ↦ a( ε_A(f,g') ε_A(f',g) ).

Nondegeneracy follows from the usual left projective dual basis on F (equivalently the trace pairing on its endomorphism ring). The pairing against η_B(1) is b ε_B by the same dual basis. Thus the summands η_B B and P are orthogonal and self-dual. The maps

    Gc η_B = GF p · Gη_A F · η_B,
    ε_B Gd = ε_B · Gε_A F · GF j

are coevaluation and evaluation restricted to the P summand. Explicitly the composite-adjunction coevaluation for GF is Gη_A F·η_B and the evaluation is ε_B·Gε_A F. Their identification of GF with D(GF) is the displayed pairing, by the formula for ε_B. By orthogonality they restrict to coevaluation B→DP⊗_B P and evaluation DP⊗_B P→B, and the latter vanishes on the complementary B⊗_B P. Symmetry of the pairing ensures that dualizing the first variable in these two maps uses the same identification.

For any external summand E=Be_i⊗_k e_jB of P, identify DE with Be_j⊗_k e_iB by b. In

    DE⊗_B E = Be_j ⊗_k (e_i B e_i) ⊗_k e_jB

the coevaluation takes values with middle coordinate e_i, since the left B-dual basis is obtained from a vector-space basis of e_j B and the generator e_i of Be_i. The evaluation takes b of the middle coordinate and multiplies the outer coordinates, so vanishes there by b(e_i)=0. Evaluations between different direct summands are zero, and coevaluation has only diagonal terms. Consequently Gc·η_B takes values in an external direct summand of GFP killed by ε_B·Gd. The map from the cokernel therefore factors through the complementary external projective.

This proves stable vanishing of d'. The exact sequence with middle coker c, quotient F and kernel ker d / im c gives the proposed decomposition by the split triangle and Krull–Schmidt.

The next observation allows weakly symmetric Frobenius algebras by enlarging the pair.

## Adjusting the class by external summands

Work over a field with more than three elements and split basic weakly symmetric algebras A,B without simple projectives. Biadjunctions for F,G may be arbitrary provided ε_A η_A=1 and ε_B η_B=1. There exists a sum H of external projectives, with adjoint K, such that F⊕H, G⊕K remain normalized and the conclusion about ker d / im c applies to this enlarged pair, whenever the enlarged c,d are monic and epic respectively.

For a projective bimodule E and a pair i:B→E and r:E→B with ri=0 write [i,r] for their stable map Ω⁻¹B→B. Explicitly extend i from the inclusion of B into a projective-injective and apply r. The result on the cokernel is well-defined modulo projectives and is bilinear where defined. Direct sums add, and moving any middle map from either factor to the other leaves the class unchanged. In particular [i,r]=0 if either i or r is zero. A sum may be simplified by these rules even when individual terms have nonzero compositions, provided the combined composition is zero throughout. Use the analogous symbol at A.

For an external biadjoint H:B→A, K:A→B with both loops zero define χ_B(H)=[η_B^H,ε_B^H] through KH, and χ_A(H) through HK. At F,G, the obstruction o_B(F) in the first argument above is [Gc η_B, ε_B Gd]. For any biadjoints, the composite-adjunction maps identify this class as the coevaluation/evaluation expression for the external P summand of GF. Indeed both transposes of η_B are ε_B and conversely, by the two triangular identities, so jp is self-transpose. This uses neither symmetry nor identification with ordinary vector-space duals.

For such H one has

    o_B(F⊕H) = o_B(F) + χ_B(H) + Tr_F χ_A(H),

where Tr_F applies G(−)F, precomposes with Ση_B and postcomposes with ε_B. To see this, let Z=GF⊕GH⊕KF⊕KH. Under the composite adjunction GH and KF are paired with each other and the other two are self-paired. The two contributions through GH and KF are χ_B(GH)=χ_B(H) and χ_B(KF)=Tr_F χ_A(H) by moving the middle maps as above and using ε_A η_A=1. The summand P inside GF still contributes o_B(F). Write h=η_B^H and r=ε_B^H. The remaining complement is the graph (−r,1) on KH inside B⊕KH, since the new unit is (1,h) and the counit is (1,r) there. In these graph coordinates its evaluation and coevaluation are

    ev_(KH)+r⊗r,            coev_(KH)−h⊗h.

This follows by inclusion of the graph for evaluation and projection (−h,1−hr) for coevaluation, using rh=0 and that h,r are mates for the composite adjunction of KH. Its contribution is zero. Indeed [coev_(KH),ev_(KH)]=0 by the zero loop at A. The two cross terms have opposite signs and both unsigned terms are [h,r] by the mate identities. The double correction vanishes by rh=0.

It remains to realize any v∈stHom(Ω⁻¹B,B) as χ_B(H) with χ_A(H)=0. Fix a primitive idempotent e_i of A and choose Frobenius forms a,b whose Nakayama automorphisms fix the chosen primitive idempotents and whose values there are zero. Such forms are obtained by taking values one on chosen socle generators and zero on the idempotents and off-diagonal corners. Take s_i in the socle of e_iA with a(s_i)=1, so s_i²=0. For each primitive f_j of B use

    H_j=A e_i⊗f_j B,     K_j = B f_j⊗e_i A.

Indeed D(f_j B)≅B f_j and D(Ae_i)≅e_i A via the chosen forms. Fix H_j left adjoint to K_j via D(f_j B), so η_B is the regular action map B→D(f_j B)⊗f_j B with middle e_i inserted in K_j H_j. The counit ε_A takes b on the middle factor f_j B f_j and multiplies the outer coordinates in A. Fix K_j left adjoint to H_j dually using D(Ae_i), so η_A has middle f_j and ε_B takes a on the middle factor e_i A e_i. The untwisted loops vanish by a(e_i)=b(f_j)=0.

The direct sum of the regular action maps B→⊕_j D(f_j B)⊗f_j B is monic into a projective bimodule. Thus v is represented using this inclusion and bimodule maps r_j:B f_j⊗f_j B→B, given by multiplication with y_j∈f_j B f_j inserted in the middle. Use two copies indexed by l=1,2 of all pairs. Twist K_j left adjoint to H_j by the automorphism

    u_l(a' e_i⊗f_j b') =
         t_l (a' e_i⊗f_j b' + λ_l a' s_i⊗y_j b')

on H_j, so ε_B uses u_l and η_A uses u_l⁻¹. Take t_l nonzero with different squares and choose λ_l with Σ t_l λ_l=1 and Σ λ_l/t_l=0. Keep the other adjunction fixed. On each B-coevaluation inclusion, the modified B-evaluation gives precisely t_l λ_l r_j because a(s_i)=1. Therefore its total loop is zero and χ_B(H)=v. At A the contribution of the unmodified unit lies in the middle coordinate f_j killed by ε_A. The corrections to the A-unit in the two copies of each j have opposite coefficients −λ_l/t_l, and the evaluations in the two copies agree. They cancel both on the loop and on the stable class by factoring through the anti-diagonal copy. Thus χ_A(H)=0. Choosing v=−o_B(F) proves the assertion.

The correction can be performed after any earlier normalized augmentation ensuring faithfulness. Projection from the new complement to the old P is a split epimorphism by the graph description, and the analogous assertion holds at A.
