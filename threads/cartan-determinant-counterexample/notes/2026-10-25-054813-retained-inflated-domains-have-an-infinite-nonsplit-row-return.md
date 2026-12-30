# Retained inflated common domains have an infinite row return

Date: 2026-10-25T05:48:13+09:00
Agent: /root and /root/graded_realization
Status: proved/agent; a joint constructing proof, not independently audited or owner-checked.
Primary agent: graded_realization. Contributing agents: root (the H-exact pullback and degree comparison closing the J_e row), field_reductions (the coefficient/source proof, common-channel operator equations, all-projective R0 prefix, and the coauthored V′ cover), geometric_orientation (the active quotient and first-evaluator prefix). This note concerns a new projective-domain source and does not transfer the earlier J_g-domain return.

## 1. The theorem and supplied actual prefixes

Use the kernel-three coefficient algebra T over Q or GF(7), with basis e,f,g,j,k,a,ζ,c,h,ac,ah and relations ζc=ζh=0. Thus x=2e+3j+4k+5g, y=e+j+k+a+ζ+c+h. Put J_i=(iT,iT,iT), with the coefficient-row R-actions. In particular

    eT=span(e,a,ac,ah),
    gT=span(g,ζ),
    ker R_y∩eT=k t,  t=a−ac−ah,
    tx=−3ac−4ah,  ty=0.

Put G0=R⊕Z⊕S2⊕A, and let D be any nonzero module in add_R(G0). In particular D may be any nonzero ordinary projective right R-module. Form

    B_D=R⋉Hom_k(D,S2),
    E1=B_b⊕D,  E2′=V′⊕D,
    G_D=R⊕Z⊕S2⊕A⊕E1⊕E2′,
    H=Hom_BD(G_D,−).

The two evaluators share the same evaluation channel. Their active map is τ:E2′→E1, and no active reverse map exists. The complete map form has scalar operator λid_D; its zero-scalar part has image in the target first source. The source maps q1:B_b→R0 and q′:V′→T′ are categorical radical. Full evaluation therefore makes both evaluators split local for every such D.

**Theorem.** End_BD(G_D) has infinite global dimension for every nonzero D∈add_R(G0). This holds over Q and GF(7), with no bound on the multiplicities of the retained inflated summands of D.

We use the following actual presentations, constructed in the named companion notes:

1. `2026-10-25-054813-a-projective-common-domain-retains-the-negative-unit-and-resolves-the-first-radical.md`, pre-normalization SHA256 `46193170cc5cbff26415b086481eefbff7002d958f98db9346e51eb29cc8faf9`: the full minimal E1→R0 has represented kernel H(S2). The proof is explicitly valid for every nonzero D∈add R. Thus pd H(R0)=1.
2. `2026-10-25-054813-the-projective-domain-has-finite-head-and-one-point-row-prefixes.md`, pre-normalization SHA256 `bc0078b1f65e47e08887f9670ec87f7a891b8b02fb8e5264789b7f6df69d4759`: the full minimal A⊕E2′→B01 has represented kernel H(S2)^2; the full Q_g→J_g has literal kernel B01⊕R0. Hence

       pd H(B01)=1,  pd H(J_g)=2.                    (1)

3. `2026-10-25-054813-the-shared-evaluator-and-attached-row-have-exact-vertex-simple-prefixes.md`, pre-normalization SHA256 `a27d4193e3652cd8719e3f09e7fd49e707994a6361c6e3e656233ef25b3bea59`: the full minimal first-source cover

       q_V:W_V=P1_b′⊕P2_ω⊕S2_θ⊕S2_s→V′

   has literal kernel J_(1−f)⊕A⊕fX. In the C_cd=J_(1−f)⊕A coordinates, its graph is

       (v,η)↦(v,−g_e(v)+η,−α_c(v),−α_d(v)),
       g_e(J(r))=xr, g_e(c_*)=1−f,
       g_e(d_*)=(1−f)y,  η∈fX.                     (2)

The proofs in items 2 and 3 were written with D=R in the foreground. Root observed that every needed second-domain lift already holds for G0, giving the stronger scope stated here. The exact maps requiring those lifts are:

* B_b→R0: R-projectives lift the epimorphism; Z and S2 use coefficient lifts, and A uses its row/head section in P1_a⊂B_b.
* A⊕V′→B01: its G0-fullness is proved source by source in the B01 companion; in particular A lifts in its displayed summand and Z,S2 lift through its coefficient rows and θ.
* Q_g→J_g: Z and S2 are included explicitly, and A maps kill the row and factor the terminal simple directions.
* Q_e→J_e: the G0 lifts are constructed in Section 2 below.
* W_V→V′: Z lifts coefficientwise, S2 uses the explicit θ,s components and coefficient lifts, and A maps have only socle image, as in the coauthored V′ proof.

All five maps are thus G0-full. Every D∈add_R(G0) map lifts them by direct sums and summands. These are exactly the places where the foreground proofs used ordinary projectivity. All first-source maps, graph embeddings, scalar equations, and relative minimality statements are independent of D. Therefore (1), (2), and the R0 prefix hold throughout the stronger scope. This is an explicit lifting argument, not an inference from a finite-dimensional matrix.

## 2. The J_e cover and its unique first-source defect

Set J_e=(eT,eT,eT). Choose the coefficient basis t,e,ac,ah of eT. Let

    Q_e=(eT⊗_k P0)⊕S2_(eT),
    q_e:Q_e→J_e,                                   (3)

where the four P0 generators map to their labels at vertex zero and the four terminal simple generators map identically to eT at vertex two. This is an ordinary epimorphism. The terminal graph gives a literal R-isomorphism

    ker q_e = B01^4.                                (4)

Indeed the four vertex-zero P0 heads and then the four vertex-one a_R components must vanish independently. The remaining P0 coordinates are four copies of B01. Every terminal value is uniquely canceled by the displayed terminal simple coordinate. This supplies both the projection and its R-linear graph inverse.

All retained inflated-source maps lift (3). Projectives lift its epimorphism. There are no Z→J_e maps, since eT∩ker R_x∩ker R_y=0. All S2 maps are explicitly included. A→J_e maps kill the row, because the c_A coefficient relation spans J_f while the target coefficient ideal acts by zero; their terminal heads therefore factor through the retained S2.

Every R0→J_e has row zero, arbitrary a_R image in eT, and b_R image zero. The a_R map lifts through the ordinary inclusion R0→P0 in the corresponding coefficient label. Every T′→J_e has row zero and is a sum of terminal ω maps and a scalar multiple of

    h:T′→J_e,
    b′,B′↦t,  θ↦tx,  ω↦0.                         (5)

The row vanishes by the b′J relation and invertibility of x on the complementary corner. The d_R relation then forces the b′ image into eT∩ker R_y=kt. Its c_R relation gives the stated θ image.

Map (5) does not lift (3). In any T′→P0 map, write the b′ image as αa_R+βb_R+J(v), and let the coefficient row multiplier be u∈T(1−f). The b′J relation gives ux=α1+βx. Multiplication by f on the right forces α=0. The map from that P0 label to J_e kills both b_R and the coefficient row, so the composite has zero b′ image. The S2 components also have zero vertex-one image. Since h(b′)=t≠0, no lift exists.

The actual corrected map is

    Θ:Q_e⊕E2′→J_e,
    Θ(q,(v,d))=q_e(q)+h q′(v).                      (6)

It is full on G_D. The preceding map list handles all first quotients and inflated sources, while every second-domain map lifts (3) because (3) is G0-full and D∈add_R(G0). No E1 correction is needed.

## 3. The represented kernel is an actual ordinary pullback

Let C=ker Θ, and define the inflated ordinary module

    N=ker[Q_e⊕V′ --(q_e,hq′)--> J_e].               (7)

All G_D→C maps land in N. Inflated sources do so automatically. An E1 source cannot have an active component into E2′. For an E2′ source, a nonzero scalar operator in that component would make a nonzero scalar multiple of (5) lift (3), on restricting the equation ΘF=0 to its first T′ quotient. Section 2 excludes that lift. Hence its scalar vanishes as well. The complete shared operator formulas now give

    H(C)=H(N) naturally.                            (8)

Thus (6) supplies the full projective presentation

    0→H(N)→H(Q_e)⊕H(E2′)→H(J_e)→0.                (9)

We do not need to declare this presentation minimal. The degree argument below uses its nonprojective kernel, so removing projective redundancies cannot affect the conclusion.

The ordinary pullback projection N→V′ is epic and has kernel B01^4. Crucially, it is H-full, as proved by the following actual lift through the retained full cover q_V.

Define ℓ:W_V→Q_e by

* P1_b′ maps its generator to a_R in the t-labelled P0 component;
* P2_ω maps to zero;
* S2_θ maps to the terminal simple vector labelled tx;
* S2_s maps to zero.

These are R-maps, and

    q_e ℓ=hq′q_V.                                   (10)

For the P1 generator, the c_R product is tx and the d_R product is ty=0, exactly as required; the θ and s statements follow directly from (5). Therefore

    w↦(−ℓ(w),q_V(w))                               (11)

is a literal lift W_V→N of q_V. Since q_V is a full add(G_D) approximation, (11) proves surjectivity of H(N)→H(V′). We obtain the H-exact sequence

    0→H(B01)^4→H(N)→H(V′)→0.                       (12)

No ordinary splitting of (12), or of its module-level pullback, is claimed. The H-fullness is supplied by (10)–(11).

## 4. Opposite degree requirements

Suppose End_BD(G_D) has finite global dimension, and write

    v=pd H(V′),  j_e=pd H(J_e).

The full cover (2) has H(J_g) as a direct summand of its kernel, since

    J_(1−f)=J_e⊕J_g⊕J_j⊕J_k.

Using pd H(J_g)=2 from (1), its projective presentation forces v≥3. The left term of (12) has projective dimension one. Since v>1+1, the standard dimension shifting in (12) gives

    pd H(N)=v.

The projective presentation (9) then forces

    j_e=v+1.                                        (13)

But (2) also contains H(J_e) as a direct kernel summand. Since (13) is positive, the same projective presentation gives

    v≥j_e+1,

contradicting (13). Thus global dimension is infinite.

## 5. Scope and checkpoint consequence

All arguments used only the fixed kernel-three coefficient algebra, the actual shared source maps, and the five explicit second-domain lifting properties listed in Section 1. They therefore exclude every nonzero D∈add_R(G0), not merely the numerical D=R instance. More generally the same proof holds for a nonzero D satisfying those five lifting properties and the supplied shared-source scalar/basicness hypotheses. It is not an all-D theorem. The separate shared-source formula records determinant −1 on the retained inflated-domain family; its finite-global-dimension obligation fails by the argument above.

The larger active fX pullback remains a valid partial presentation, preserved separately in `2026-10-25-054813-the-augmentation-row-has-an-explicit-active-kernel-and-inflated-pullback.md`. This theorem does not resolve that pullback by asserting a splitting; it bypasses it through the H-exact J_e extension (12). No further source or domain variation is claimed.
