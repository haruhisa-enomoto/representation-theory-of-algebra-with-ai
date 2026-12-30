# A full fX cover with its active shared-channel kernel

Date: 2026-10-25T05:48:13+09:00
Agent: /root/graded_realization
Status: proved/agent for the displayed maps and presentations; the subsequent resolution is open. Constructing agents: graded_realization and root, who obtained the same two first-source maps and active τ correction. Source and shared operator equations are supplied by field_reductions. No independent audit or owner check has occurred.

Use the projective-domain source in `2026-10-25-054813-a-projective-common-domain-retains-the-negative-unit-and-resolves-the-first-radical.md`. Write X_f=fX and distinguish the coefficient arrows c,h from the R arrows c_R,d_R. Then

    (X_f)_0=span(c,h),
    (X_f)_1=(X_f)_2=span(f,c,h),
    w=f−c−h,  wy=0,  wx=−3c−4h.

All target coefficient-ideal products vanish. Put H=Hom_B(G,−).

## 1. Full approximation

Let g:R0→X_f send a_R to f and b_R to zero, with row zero. Let h0:T′→X_f have row zero and

    b′,B′→w,  θ→wx,  ω→0.

Their relations are exact: g uses right multiplication by x,y, while the T′ d_R relation is wy=0 and its c_R relation is θ↦wx. Define

    Q=P0_c⊕P0_h⊕E1⊕E2′⊕S2_f⊕S2_c⊕S2_h,
    q:Q→X_f,

using the two P0 label maps, gq1 on the first part of E1, h0q′ on the first part of E2′, and the three terminal identities. Both evaluator second coordinates map to zero.

This is a full approximation, not claimed minimal. The first-source image is already an ordinary epimorphism, so retained R-projectives and second-domain maps from D=R lift. A maps kill its row and factor its two terminal heads through S2. Z→X_f is zero, since fT∩ker R_x∩ker R_y=0. Every R0→X_f has row zero, b_R image zero, and arbitrary a_R image in fT. Its c,h components lift the two P0 labels; its remaining f component is g. Every T′→X_f has row zero, b′ image in fT∩ker R_y=kw, and an arbitrary terminal ω image. Thus h0 and the terminal copies provide all such maps.

## 2. The active kernel cannot be discarded

Let C=ker q and N=ann_M C. Ordinary first-source coordinates identify

    N=ker[P0_c⊕P0_h⊕B_b⊕V′⊕S2³→X_f].             (1)

Let ω*:T′→S2 select the ω head. The composition gq1j:V′→X_f is supported only on ω and sends it to f_2. Hence

    σ:E2′→C,
    σ(v,d)=(0,0,(jv,d),0,−f_2 ω*(q′v))            (2)

is an actual monomorphism. Here the final entry is in the terminal S2³ block. Its second coordinate is the active τ operator into E1.

Every G→C factors through C_vis=N+σ(E2′). To check this, a possible E1 scalar in the E1 component is detected by the augmentation of the a_R image under g; all competing ordinary-label images have augmentation zero, and the reverse evaluator has no active map. Thus that scalar is zero. For an E2′ source, its own scalar is detected by the augmentation of the b′ image under h0; the active cross component gτ has zero b′ image. Hence this scalar is also zero. The only allowed operator is a scalar multiple of (2). Subtracting it leaves an annihilator-valued map. Inflated sources already land in N.

This proves a natural H-isomorphism H(C_vis)→H(C), and the following H-exact comparison:

    0→H(V′)→H(N)⊕H(E2′)→H(C)→0.                  (3)

The first map is the graph of the restriction of σ to V′, with the opposite sign in N. The second map is addition. This comparison is full by the explicit scalar subtraction above. It retains the active E2′ source. In particular neither H(C)=H(N) nor a split H(E2′) summand is asserted.

## 3. An ordinary inflated quotient of C_vis

The quotient C_vis/σ(E2′) is inflated. It is the ordinary module

    Nbar=ker[P0_c⊕P0_h⊕V′⊕Btilde→X_f],            (4)
    Btilde=(B_b⊕S2³)/{(jv,−f_2ω*(q′v)):v∈V′}.

There is a literal R-module identification

    Btilde = Pbar⊕S2_c⊕S2_h,
    Pbar=P1/(J_(1−f)⊕k f_2).                       (5)

Indeed the graph removes the complementary row, identifies b_N=f_1, kills f_2 through θ, kills s, and identifies aa′−ac with the f-labelled terminal simple. The latter eliminates that simple rather than imposing a relation on the remaining three P1 terminal heads. The Pbar map to X_f sends its generator to f, its a_R′ head to f, its c_R head to zero, and its d_R head to c+h; it kills its coefficient row.

For additional ordinary structure, let F=P0_c⊕P0_h⊕Pbar⊕S2_c⊕S2_h with its displayed epimorphism φ:F→X_f. Then (4) is the ordinary pullback of φ along h0q′:V′→X_f, so

    0→ker φ→Nbar→V′→0.                              (6)

Its first kernel has the actual decomposition

    ker φ = rad_R(Y) ⊕ B01².                       (7)

One way to see (7) with maps is to start with the ordinary cover P0_c⊕P0_h⊕P1⊕S2³→X_f. Eliminating its terminal graph gives the literal kernel R1⊕B01². Quotienting the P1⊕S2_f part to Pbar by sending the simple to a_R′−c_R kills precisely the graph of

    J_(1−f)⊕k f_2⊕k(a_R′−c_R) ⊂ R1.

This is the previously supplied kernel of P1→Y. It lies wholly in the R1 graph summand. Therefore its quotient is rad_R(Y), proving (7).

For the current dimensions, Nbar has dimension vector (33,36,46), hence dimension 115. This finite presentation is independent of the large projective second-domain coordinate.

## 4. Exact frontier

The ordinary sequences (6) and 0→E2′→C_vis→Nbar→0 have not been proved H-exact. In particular, the sourcewise scalar subtraction proving (3) does not prove that maps into Nbar lift. The coupled head in Nbar is

    a_Pbar−b′_V′−a_P0c−a_P0h,

whose image in X_f is f−(f−c−h)−c−h=0. It prevents replacing (6) by a direct-sum assertion. The active kernel presentation (1)–(7), rather than an assumed annihilator return, is the current remaining obligation for H(X_f).

## Canonical implications

The [nonsplit row return](2026-10-25-054813-retained-inflated-domains-have-an-infinite-nonsplit-row-return.md) proves infinite global dimension
for every nonzero common domain in add(R+Z+S2+A), including D=R.
The exact constructions above remain valid; none proves finite global
dimension for the whole algebra.
