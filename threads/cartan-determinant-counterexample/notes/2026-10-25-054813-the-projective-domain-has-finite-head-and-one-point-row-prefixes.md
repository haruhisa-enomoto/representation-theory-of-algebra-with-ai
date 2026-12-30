# The B01 and J_g prefixes for the projective common domain

Date: 2026-10-25T05:48:13+09:00
Agent: /root/graded_realization
Status: proved/agent; constructing, not independently audited or owner-checked.
Primary agent: graded_realization. Coauthor inputs: root proposed inspecting the literal J_g kernel after replacing its identity domain by R; field_reductions supplies the current source and pd H(R0)=1. The constructions below concern the new projective-domain source, not the closed J_g-domain source.

Use `2026-10-25-054813-a-projective-common-domain-retains-the-negative-unit-and-resolves-the-first-radical.md`, pre-normalization SHA256 `46193170cc5cbff26415b086481eefbff7002d958f98db9346e51eb29cc8faf9`. In particular D=R, E1=B_b⊕R, E2′=V′⊕R share their evaluation channel, and G=R⊕Z⊕S2⊕A⊕E1⊕E2′. Put H=Hom_B(G,−), e=1−f, and

    B01=ker[P0→(k,k,0;a_R=1,b_R=0)].

It has coefficient row J(T), b_R at vertex one, and all four directed terminal paths aa′,ac,ad,ba′. Its dimension is 38.

## 1. A full map A⊕E2′→B01

There is an actual monomorphism χ:T′→B01 given by

    J(eT)→J(eT), b′→b_R−f_1, B′→ba′−f_2,
    ω→aa′−ac, θ→f_2.

Its d_R equation is (b_R−f_1)d_R=J_2(ey), and its c_R equation is J_2(1)=J_2(e)+f_2. All coefficient and terminal relations follow from e=1−f and the source multipliers. The ordinary inclusion i_A:A→B01 uses the f row, c_A→ac and d_A→ad. Then

    A+χ(T′)=B01,   A∩χ(T′)=k f_2.                  (1)

Indeed the coefficient rows eT and fT account for the full row, χ supplies b_R after adding f_1, and χ(ω)+c_A supplies aa′. The only overlap is χ(θ)=f_2; all remaining directed heads and row components are independent.

Define the B-map

    Ψ:A⊕E2′→B01,  Ψ(a,(v,d))=i_A(a)+χq′(v).       (2)

Its ordinary first-source kernel is S2_f⊕S2_s, with generators (−f_2,θ) and (0,s). Its complete B-kernel is therefore this first kernel plus the second R coordinate, which evaluates into the s generator.

Map (2) is full. R-projectives lift through the epic first-source map A⊕V′→B01. Coefficient Z and S2 maps lift through the two coefficient rows and θ. A lifts through its own summand. Every R0→B01 is coefficient-valued: the source a_R,b_R relation and independence of x,x² prohibit a b_R-head image. Splitting its coefficient image by f and e gives lifts to A and V′. Every T′→B01 is a scalar multiple of χ plus a coefficient-valued map. Explicitly its row is λe, its b′ image is λ(b_R−f_1)+J(v), vy=0, its θ image is λf_2+J(vx), and its ω image is λ(aa′−ac) plus a coefficient-terminal correction. The scalar is supplied by (2), and the corrections lift through A⊕V′. Finally every second-domain map lifts because D=R is projective and the first-source map is epic.

Every G→ker Ψ is annihilator-valued. Only an E2′ source can have an active scalar in the E2′ component; the other evaluator has no active reverse map. A nonzero scalar would produce the b_R-head of χ, whereas the A component and zero-operator corrections cannot cancel that head. Thus its scalar is zero. Consequently

    H(ker Ψ)=H(S2)^2.

The map is right-minimal: χ's b_R-head cannot be supplied by A, and the vertex-zero f row of the A summand cannot be supplied by a map A→V′. We obtain

    0→H(S2)^2→H(A)⊕H(E2′)→H(B01)→0,
    pd H(B01)=1.                                    (3)

The nonzero kernel and right minimality are included; (3) is not merely an upper bound.

## 2. The literal J_g kernel

Let J_g=(gT,gT,gT), and take

    Q_g=P0_g⊕P0_ζ⊕Z_ζ⊕S2_g→J_g                    (4)

with the same label maps as in the preceding common-domain return note: e0 maps to g or ζ, Z maps to the ζ chain, and S2_g maps to g at vertex two. Its first-source fullness on R0,T′ and on R,Z,S2,A was proved there by actual maps. In the present source, all new second-domain maps also lift (4), because D=R is projective. Thus (4) itself is H-full; no evaluator correction is needed.

The actual ordinary kernel is

    ker(4) ≅ B01_(g label) ⊕ R0_(ζ label).           (5)

Here are explicit splitting coordinates. The projections to the two P0 components land in B01 and R0 respectively. For p_g∈B01 and p_ζ∈R0, choose the Z coordinate at vertex one to be minus the coefficient of a_R in p_ζ. At vertex two choose it to be minus the sum of the aa′ coefficient of p_ζ and the ad coefficient of p_g. Choose the S2_g coordinate to be minus the aa′ coefficient of p_g minus five times its ac coefficient. These formulas invert the two projections. They are R-linear: the ζ-labelled a_R chain accounts for the Z arrow, and the remaining terminal corrections are S2 maps; gy=ζ, gx=5g, ζx=ζy=0 are precisely the required equations.

Thus

    0→H(B01)⊕H(R0)→H(Q_g)→H(J_g)→0.               (6)

Together with (3) and the supplied pd H(R0)=1, this gives pd H(J_g)=2. The new projective domain therefore removes the earlier J_g/B_b contradiction at an actual map step: its identity now lifts the old-source cover (4). No infinitude conclusion follows from the former return.

## 3. Scope

The fX and J_e rows remain separate obligations. The full B_b cover still has kernel J_(1−f)⊕A, so the unresolved J_e row can control its projective dimension. Neither a split V′ summand in the fX kernel nor an annihilator-only replacement of that kernel is asserted here.

## Canonical implications

The [nonsplit row return](2026-10-25-054813-retained-inflated-domains-have-an-infinite-nonsplit-row-return.md) proves infinite global dimension
for every nonzero common domain in add(R+Z+S2+A), including D=R.
The exact constructions above remain valid; none proves finite global
dimension for the whole algebra.
