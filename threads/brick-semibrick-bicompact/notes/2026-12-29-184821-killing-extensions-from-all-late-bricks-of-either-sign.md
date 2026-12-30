# A fixed enlargement killing extensions from all late bricks of either sign

Date: 2026-12-29T18:48:21+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

This strengthens Claim 122, using its construction of a finite obstruction list but choosing a prescribed composite at a maximal member of that list. No escape hypothesis. In fact for each sufficiently long negative label U there is a proper embedding a:U→Y into a fixed negative label, such that

    a_* Ext¹_B(V,U) = 0

for **every** sufficiently long label V of either sign. More generally this holds for every B-brick V admitting a sufficiently late fixed genuine stage of F, and for every such stage module with Ext¹_B(V,V)=0. There is a dual assertion.

Here genuine stages are the finite algebras inside the simple target F of the minimum model, with the usual two signs. This does not claim the stronger upper interval property in Claim 124. The finite interval algebras before taking their images in F need not be genuine stages.

## Prescribed composites

For fixed U and a positive label P, every b in the prescribed composite space

    P(U,P) ⊆ Hom_B(U,P)

of 2026-12-12-161135 kills Ext¹_B(V,U) by pushout, and kills Ext¹_B(P,V) by pullback, for all B-bricks V admitting a sufficiently late fixed stage, or for such stage modules without B-self-extensions. Here the threshold can be chosen independently of b. Explicitly the space is spanned by maps specified by

    d(bu)=λ(ψ(d)φ(u)),

where φ:U→F, ψ:DP→F are linear over B on the respective sides and λ:F→k is linear.

For each b in a fixed basis of this space every matrix of the form b⊗I_m factors through V as a map U^m→P^m. Here m may be any preassigned fixed integer, enlarging the stage once. Indeed choose one stage C containing all image elements needed to express b. For any fixed r there are vectors v_j∈V and functionals w_i∈DV realizing arbitrary pairings

    w_i(xv_j)=λ_ij(x)       (x∈C, 1≤i,j≤r).

For this take the stage for V late enough to ensure every nonzero x∈C has rank at least r dim C on V. This is possible by simplicity of F and the uniform openness proof on the projective space of C in the cited note, which gives rank at least ε_C dim V for all such nonzero x on every module over a fixed later stage. The minimum dimension of a nonzero module tends to infinity along the stages. Now choose v_j with C v_j independent regular copies by the projective incidence argument there, and prescribe the w_i on their sum. This realizes the desired factorization by using a separate index for each term of the matrix and the prescribed λ on the corresponding diagonal, zero elsewhere. The assertions are trivial for V=0.

Take m>dim B. For a brick V the mixed-products calculation of 2026-12-20-050812 gives

    codim {h∈Hom(U,V) : h_* Ext¹(V,U)=0} ≤ dim B.

It applies since all modules over a fixed sufficiently late genuine stage lie in the testing torsion class 𝒦 by their simple factors. In the indicated factorization take h_j:U→V and p_i:V→P with p_i h_j=δ_ij b. Some nonzero linear combination h of the h_j belongs to that kernel. For a suitable i the composite p_i h is a nonzero scalar multiple of b. Thus b kills all the extensions by pushout. The pullback argument uses instead a nonzero linear combination of the p_i and the other mixed-products radical for V,P. If Ext¹_B(V,V)=0 both arguments are immediate from factorization alone, with no brick assumption.

## Enlarging the negative label

As in Claim 122, let Σ consist of the positive labels T for which P(U,T)=0. It is nonempty by the visible positive label theorem, finite by prescribed-composite growth, and has all lengths sufficiently large when U is taken sufficiently long by the dual growth. Choose T of largest ordinary dimension in Σ.

The opposite common kernel theorem of Claim 118 supplies a nonsplit ordinary exact sequence

    0 → J → C → T → 0,        0≠J∈f,       C∈t,

such that every V→T lifts to C, for every module V over a sufficiently late fixed genuine stage. In detail apply the common-kernel enlargement to DT on the opposite side, taking a lower torsion class large enough that the finite enlargement is proper. Use its vanishing on all sufficiently late finite stage modules and dualize.

Let P be a shortest nonzero t-submodule of C. It is a positive label. Its map to T is epic by the signs and is not invertible by nonsplitting. By maximality of T, there is a nonzero b∈P(U,P). Its composite U→P→T belongs to P(U,T), which is zero. Thus b induces a nonzero map b':U→J.

For every V of either type in the statement, the map

    Ext¹(V,J) → Ext¹(V,C)

is injective by the lifting property above. Since the image of b'_* Ext¹(V,U) there vanishes by the prescribed-composite argument, it already vanishes in Ext¹(V,J). Take a negative label quotient Y of J on a submodule in a filtration in f, ensuring that the map on U stays nonzero as follows. Choose the first term J_i in a fixed negative-label filtration containing b'(U), then use J_i/J_(i−1). To see that pushout vanishing descends to J_i, note that Hom(V,J/J_i)=0 on all sufficiently late stages, since their simples are long labels and all maps from those to the fixed module in f vanish. Hence Ext¹(V,J_i)→Ext¹(V,J) is injective. The resulting U→Y is monic by negative relative simplicity and is not invertible by nonvanishing of Ext¹(V,U) for long positive V.

In particular on such a stage all the indicated V satisfy the natural boundary isomorphism Hom(V,Y/U)≅Ext¹(V,U). In a chain of m such arrows the composite kills extensions from all modules filtered in at most m layers by sums of the tested bricks or rigid modules, by the ordinary long exact sequence. This last bound uses m fixed before selecting the stage.
