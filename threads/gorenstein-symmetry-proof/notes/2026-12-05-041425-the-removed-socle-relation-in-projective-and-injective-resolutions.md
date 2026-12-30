# One socle relation and the stable Nakayama condition

Date: 2026-12-05T04:14:25+09:00
Agent: Codex subagent finite_singularity
Status: proved/agent

Let A be a split basic finite-dimensional algebra and let I=kz be a line in its radical, with e_s z e_t=z and rad(A)z=z rad(A)=0. Put B=A/I, and write S_i for the right simple at i. In particular I=D S_s⊗ₖ S_t. There is no hypothesis of an algebra section.

Suppose every right injective A-module is perfect. For i≠t, the B-injective I_i^B=D(Be_i) belongs to thick_{D^b(B)}(B,S_t). For i=t define W=D(Ae_t)/S_t, where S_t is the simple socle of this injective. Then W also belongs to thick(B,S_t). There is an exact sequence of B-modules

    0 → I_t^B/S_t → W → S_s → 0,                                  (1)

and the splice with 0→S_t→I_t^B→I_t^B/S_t→0 represents the original square-zero extension class in Ext²_B(S_s,S_t), up to the sign of convention. Consequently DB belongs to thick(B,S_s,S_t). In particular if S_t has finite B-pd then I_i^B is perfect for i≠t and I_t^B≅S_s[−1] in D_sg(B).

Indeed, tensor a finite minimal right A-projective resolution P of D(Ae_i) with B. The terms in PI are copies of S_t and its differential is zero because the resolution is minimal. The reduced complex has homology in homological degrees j≥2 equal to P_(j−1)I, and first homology the kernel of P₀I→D(Ae_i)I. Degree zero is D(Ae_i) for i≠t and W for i=t; precisely at the latter index multiplication by z spans the injective socle. All homology above zero is a sum of S_t's. The reduced perfect complex and its finite Postnikov filtration therefore give the assertions about the degree-zero term. Sequence (1) follows by quotienting 0→I_t^B→D(Ae_t)→S_s→0 by the shared socle. If S_t is perfect, (1) and perfection of W identify its kernel with S_s[−1] in the singularity category.

For an explicit description of the relation class simultaneously at the projective source, there is an exact sequence of B-modules

    0 → S_t → rad(e_s A) → rad(e_s B) → 0.                         (2)

Splicing with 0→rad(e_sB)→e_sB→S_s→0 identifies its class with the class of A. Choose a k-linear section B→A of the quotient, fixing the vertex scalars; its multiplication defect c(b,b')z represents this Hochschild extension in HH²(B,Homₖ(S_s,S_t))=Ext²_B(S_s,S_t). The first syzygy of the semisimple-relative bar resolution of S_s is covered by S_s⊗_K rad B⊗_K B, with K the diagonal vertex algebra. Lift this cover to rad(e_s A) using the chosen arrow/radical representatives. On a composable pair from the next bar term, the difference between multiplying the representatives and taking the representative of the product is exactly c(b,b')z. This proves the description from (2). On the injective target, extend the canonical socle functional corresponding to z to a functional on Ae_t vanishing on the chosen section of Be_t. Its action by the first radical element, evaluated on a second one, gives c(b,b'); this calculates the class of the spliced (1) in the same bar resolution, with the sign determined by the connecting-map convention. These formulas are unaffected by changing the section since the cocycle changes by a coboundary.

## A nonsplit obstruction

Assume the following conditions on the B-modules.

1. RHom_B(S_t,B)=0 and RHom_B(S_t,S_s)=0, in both cases including degree zero.
2. The projective dimension of S_s is finite and Ext_B^i(S_s,S_s)=0 for all i>0.
3. Ext_B^i(S_t,S_t)=0 for i≫0.

Then id(_A A)=∞ for any value of the socle relation class compatible with these modules. This includes nonzero Hochschild classes. In condition 2 it suffices directly that rad(e_sB) be perfect after inflation to A.

For i≠s the projective e_iB equals e_iA as an A-module since e_iI=0. A minimal B-resolution of S_t uses only these projectives by the second part of condition 1. Its maps, originally B-linear, are exactly maps of the inflated A-modules and retain exactness and minimality, so it also resolves S_t over A. In particular its positive self-Ext over A equals that over B and pd_A S_t=∞, since a nonzero perfect object cannot have zero total regular Ext over B. The resolution of rad(e_sB) also uses only these unchanged projectives by condition 2, and is finite. Sequence (2), now read in mod-A, gives

    S_s ≅ S_t[1]                   in D_sg(A).                      (3)

In fact its middle term is Ω_A S_s and its quotient is perfect.

By the resolution comparison and condition 1, RHom_A(S_t,B)=0. The ideal triangle then identifies, as complexes of left A-modules,

    RHom_A(S_t,A) ≅ RHom_A(S_t,I) = D S_s ⊗ₖ RHom_B(S_t,S_t).

Suppose id(_A A)<∞. For all large m let G_m=Ω^m_A S_t. The regular Ext of G_m is zero in positive degrees by this formula and condition 3. Since left A has finite injective dimension, a right semi-Gorenstein-projective is Gorenstein-projective. The simple S_t is nonperfect and so is each G_m.

The stable endomorphism ring of G_m over A is k for large m. The modules G_m and their syzygies are the same as over B. A factorization between G_m and itself through any A-projective induces a B-projective factorization, because every map e_sA→G_m factors through e_sB. Conversely the only B-projective type which needs lifting is e_sB; a map G_m→e_sB lifts across e_sA→e_sB because Ext¹_A(G_m,S_t)=Ext_A^(m+1)(S_t,S_t)=0 for m large. Thus the stable end rings agree. Over B the regular orthogonality of S_t gives full faithfulness on maps from S_t of the passage to the singularity category and full stability under syzygy. Hence this ring is End_B(S_t)=k.

Put E^j=Ext_B^j(S_t,S_t). In D_sg(A) the finite right Gorenstein-injective module νG_m is isomorphic to

    ⊕_(j≥0) S_s[j−m]^(dim E^j).

Indeed the derived dual of S_t computed above is bounded, and applying derived ν to the finite truncation of its projective resolution up to G_m only adds perfect terms νP_i, since right injectives have finite pd. By (3) every displayed summand is a shift of the nonzero S_t. On the other hand ν carries the stable Gorenstein-projectives fully faithfully to the stable Gorenstein-injectives, which embed fully faithfully into the right singularity category under finite left id. Thus νG_m has division endomorphism ring k. Since E⁰=k, all E^j for j>0 must vanish. We are now in the case of no positive self-Ext at all. Formula (3) gives νG_m≅G_m[1] in D_sg(A). The uniform-syzygy periodicity theorem makes G_m periodic, which would give positive self-Ext of S_t in large degrees (sigularity/Ext comparison from sufficiently high Gorenstein-projective syzygies, or the preceding case E^j=0 implies S_t itself is Gorenstein-projective). This contradicts condition 3 and proves the assertion.
