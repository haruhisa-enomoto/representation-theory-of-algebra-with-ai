# The common domain row returns through B_b

Date: 2026-10-25T05:35:11+09:00
Agent: /root/graded_realization
Status: proved/agent; constructing proof, not independently audited or owner-checked.
Primary constructing agent: graded_realization. Coauthor provenance: root prescribed the kernel-three coefficient source and the whole-algebra resolution task; field_reductions constructed its shared evaluation, basicness, and exact matrix; geometric_orientation constructed the active quotient prefix. The return below is a new map argument for the common domain D=J_g. It is not an application of the independent-channel annihilator theorem.

Source: `2026-10-25-053511-a-three-dimensional-coefficient-kernel-restores-the-negative-cartan-unit.md`, SHA256 `52d032504b651027625ef2fa3bf2fce5a7255b527efb051746a0d06a8740faa8`.

## 1. Fixed source and conclusion

Work over Q or GF(7), with exactly the coefficient algebra and the algebra R in the source note. Thus

    gT=span(g,ζ),  Tg=kg,
    gx=5g, gy=ζ, ζx=ζy=0,
    ker R_x∩ker R_y=kζ.

Put J=J_g=(gT,gT,gT), with identity a_R,a_R′, zero b_R, and right x,y on c_R,d_R. The square-zero coefficient ideal of R annihilates J. The common domain is D=J. The actual B-module source is

    G=R⊕Z⊕S2⊕A⊕E1⊕E2′,
    E1=B_b⊕J,  E2′=V′⊕J,
    B=R⋉Hom_k(J,S2_s),  H=Hom_B(G,−).

Both evaluators act into their named s line. Their active cross map is τ=(j,id_J):E2′→E1, and there is no active reverse map. All evaluator maps have the complete shared scalar-operator form supplied by the source proof.

We construct two full projective presentations:

    0→H(J_(1−f)⊕A)→H(P1²⊕S2)→H(B_b)→0,          (1)

and

    0→H(ker q_g)⊕H(B_b)→H(Q_g)⊕H(E1)→H(J)→0.    (2)

Since J is a literal direct summand of J_(1−f), these presentations contradict finite projective dimension. Consequently the actual split-basic eight-object algebra End_B(G), of dimension 536 and Cartan determinant −1, has infinite global dimension. The source note constructs it over Q and GF(7); this map proof works over both fields.

## 2. The full B_b approximation

Let

    π_b:P1_a⊕P1_b⊕S2_s→B_b

send the two projective generators to a_N,b_N and the simple generator to s. This is epic. Its literal kernel is C_cd=J(T)⊕kc_*⊕kd_*, embedded by

    J(t) ↦ (−J(xt), J(t), 0),
    c_* ↦ (−J_12(1), c_R, 0),
    d_* ↦ (−J_12(y), d_R, −s).

The coefficient products are c_*J(t)=J(ft), d_*J(t)=J(ht). Therefore C_cd=J_(1−f)⊕A as actual R-modules.

Here is fullness on the entire current G.

* The R-projectives lift because π_b is epic.
* A→B_b maps are the scalar section using the f row and the C,H heads, plus coefficient-terminal and s-valued corrections. The scalar section lifts through P1_a by the row fT and the c_R,d_R heads. The corrections lift through P1_a⊕S2_s. To see that no other row parameter occurs, the c_A coefficient relation puts the row multiplier in Tf∩span(1,x,f,h)=kf.
* Z→B_b maps have coefficient image kζ at vertices one and two; they lift through the coefficient row of P1_a. A map S2→B_b has coefficient-terminal image plus a possible s component, and lifts through P1_a⊕S2_s. Independence of 1,x,f,h excludes other directed socle vectors.
* Every R0→B_b is coefficient-valued and lifts P1_a, by the supplied first-quotient calculation. Every J→B_b is a coefficient-row map and lifts P1_a. Indeed the vertex-zero image is already coefficient-valued; the a_R,a_R′ relations determine the other components, and their x,y equations give the ordinary right-T-linear row map.
* The remaining first-source calculation is T′→B_b. Write its coefficient row multiplier as t∈T(1−f) and its b′ image as αa_N+βb_N+J(v). The b′J relation gives tx=α1+βx. Multiplication on the right by f gives α=0, and invertibility of x on the complementary corner then gives t=β(1−f). The d_R relation gives

        βs+J(βfy+vy)=0.

  The independent s line forces β=0 and vy=0. Thus the row map vanishes, b′ maps to J(v), B′ to J(v), θ to J(vx), and ω to an arbitrary coefficient-terminal vector plus a multiple of s. The latter description follows from independence of the four directed coefficient multipliers 1,x,f,h. All these maps lift coefficientwise through P1_a⊕S2_s.

Maps from either evaluator to the inflated target B_b factor its first quotient plus its second J. The preceding list therefore proves fullness of π_b on E1 and E2′ as well. Notice that the active τ cannot itself be used as a map to inflated B_b: it preserves the evaluation image. Its first quotient has instead been treated by the actual T′ equations above.

The full map π_b is right-minimal. Its P1_a,P1_b components are independent on the two ordinary vertex-one heads. The map S2_s does not factor through P1²: all S2→P1 maps have coefficient-terminal image, whose π_b image has no s component. Hence (1) is a minimal projective presentation and H(B_b) is nonprojective, since its kernel contains the nonzero H(A).

## 3. An explicit old-source cover of the common domain

Define

    Q_g=P0_g⊕P0_ζ⊕Z_ζ⊕S2_g,
    q_g:Q_g→J,

by sending the two P0 generators at vertex zero to g,ζ, the Z chain to ζ at vertices one and two, and S2_g to g at vertex two. This is an ordinary epimorphism.

It is full on R,Z,S2,A and on both first quotients R0,T′. The projective lifting is automatic. The only Z→J maps are scalar ζ chains, and all S2→J maps have terminal image in span(g,ζ), already lifted by Z_ζ⊕S2_g. A→J maps kill its row, because c_AJ spans that row while the target is annihilated by the coefficient ideal; they factor its two terminal-head quotients through S2.

For R0→J, the row again vanishes. Its a_R head can map to an arbitrary t∈gT; its b_R head must map to a multiple of ζ, because both its c_R and d_R products vanish in the target. The a_R map lifts through the ordinary inclusion R0→P0 followed by the g- or ζ-labelled P0 component. The b_R map factors R0→Z, sending b_R,b_Ra_R′ to the Z chain and the other coordinates to zero, followed by Z_ζ.

For T′→J, the b′J relation and invertibility of x on (1−f)T force the row map to vanish. The d_R relation forces the b′ image into ker R_y∩gT=kζ. Hence θ maps to zero, and the remaining ω image is terminal. These maps factor through Z_ζ and the two terminal directions already supplied. This proves the asserted first-source fullness.

The identity of J does not lift through q_g. A lift would make J an R-direct summand of Q_g. But End_R(J)=End_T(gT)=gTg=k, so J is indecomposable; its dimension vector (2,2,2) distinguishes it from P0,Z,S2, all split indecomposable. Krull–Schmidt therefore excludes such a summand. This is the actual nonlifting statement used below, rather than a dimension-of-defect inference.

## 4. Correcting the common-domain identity, with τ included

Consider the B-map

    Θ:Q_g⊕E1→J,  Θ(q,(b,d))=q_g(q)+d.              (3)

The second term is the second-coordinate identity. This is full on G. Section 3 handles the old sources and both first-quotient components. End_R(J)=k, so the only extra second-domain class is its identity. The second identity on E2′ factors (3) through the active τ:E2′→E1. This proves fullness without adding a redundant E2′ copy.

Let C=ker Θ. In ordinary coordinates it is Q_g⊕B_b, by d=−q_g(q), and its action is

    (q,b)θ=(0,−θ(q_g(q)))

in the s line of B_b. Thus

    ann_M C=(ker q_g)⊕B_b.                          (4)

Every map from a retained source into C has image in (4). Inflated sources do so automatically. A map E1→C, composed into Q_g⊕E1, has scalar operator λ in its E1 component. Restricting ΘF=0 to the second J coordinate gives q_g b+λ id_J=0 for an ordinary map b:J→Q_g. Nonlifting of id_J forces λ=0. For E2′ the same equation holds: its potentially active component is λτ, whose second coordinate is again λ id_J. Therefore its scalar also vanishes. This is where the shared active operator is explicitly used.

Consequently the inclusion (4) induces the natural equality

    H(C)=H(ker q_g)⊕H(B_b).

Applying H to the full map (3) proves (2). No ordinary or B-module splitting of C into its annihilator is asserted. We also do not need minimality of (3): it is an actual full projective presentation, and the nonprojective summand H(B_b) of its kernel cannot disappear by removing projective redundancies.

## 5. The degree contradiction

Suppose Γ=End_B(G) has finite global dimension, and put

    b=pd_Γ H(B_b),  j=pd_Γ H(J).

Section 2 gives b≥1. Since the nonprojective H(B_b) is a direct summand of the kernel of the projective presentation (2), finite projective dimensions force j≥b+1.

On the other hand,

    J_(1−f)=J_e⊕J_g⊕J_j⊕J_k

as actual coefficient-row R-modules. Thus H(J) is a direct summand of the kernel in (1). Since j≥2, the projective presentation (1) forces b≥j+1. The two inequalities are incompatible.

The proof is scoped to this actual common-domain source D=J_g. It neither asserts an all-D shared-channel theorem nor transfers the former independent-channel return. The separate fX and Y prefixes remain valid constructing results, but no further resolution of this candidate is needed for its infinitude conclusion.
