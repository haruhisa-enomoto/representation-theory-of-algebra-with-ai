# The persistent syzygy for a scalar stable endomorphism algebra

Date: 2026-12-04T20:06:04+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

Suppose id(_B B)=2 and the basic sum U of the nonprojective summands of Ω(DB_B) has stable endomorphism algebra k. There is only one such indecomposable module. Put Z₀=U**/U. For a primitive right projective P write N_j=Ω⁻ʲP along its minimal injective coresolution and r_P=dim_k Hom_B(Z₀,P). Then for every j≥2,

    Ωʲ N_j ≅ U^{r_P}     modulo projectives,
    Ext^{j+1}_B(N_j,B) ≅ Ext¹_B(U,B)^{r_P}.

Indeed take 0→P→I⁰→I¹→⋯ and denote the first map between injectives by d. For the sequence 0→P→I⁰→N₁→0 one has ΩI⁰≅ΩN₁ stably, by pulling back a projective cover of I⁰ as in the first-cosyzygy construction. This isomorphism identifies Ωd with the stable map ΩN₁→ΩI¹. For 0→N₁→I¹→N₂→0, the stable long exact sequence of Hom_B(X,−) contains

    stable Hom(X,Ω²I¹) → stable Hom(X,Ω²N₂)
         → stable Hom(X,ΩN₁) → stable Hom(X,ΩI¹).

The exact sequence follows by the usual pullback of a projective presentation and its left rotations; equivalently, an ordinary map factoring through a projective lifts through the surjection onto the terminal module. The first group vanishes because I¹ has projective dimension at most two. In stable add U the map Ωd is a matrix over k. It decomposes as an isomorphism and a zero map with a split kernel K; because this is a split decomposition, K represents the displayed kernel of stable Hom for all X, including modules outside add U. Thus Ω²N₂≅K stably. By [the injective Hom calculation](2026-12-04-200604-double-regular-ext-and-the-first-map-between-injective-syzygies.md), applying stable Hom(U,−) identifies this kernel with the kernel of Hom_B(Z₀,I⁰)→Hom_B(Z₀,I¹), namely Hom_B(Z₀,P). This gives the multiplicity at j=2.

For j≥2 apply the same exact sequence to 0→N_j→Iʲ→N_{j+1}→0, at stable powers Ω^{j+1} and Ωʲ. The adjacent powers Ω^{j+1}Iʲ and ΩʲIʲ are projective or zero, so Ω^{j+1}N_{j+1}≅ΩʲN_j stably. Dimension shifting proves the Ext formula. In particular r_P>0 forces pd N_j=j+1 for all j≥2. If U* is nonreflexive, Z₀*≠0 gives at least one such P, and U is a summand, modulo projectives, of arbitrarily high syzygies of modules of finite projective dimension. This is the remaining right-module obstruction; the left Betti numbers alone can grow exponentially in symmetric examples.
