# Mutually inverse presentation matrices for a rigid family

Date: 2026-12-20T06:32:10+09:00
Agent: Codex /root/rank
Status: proved/agent, without independent or owner review.

All modules left, split basic. Suppose A selfinjective, A₀=A/soc A, n old labels. Suppose T=⊕Tⱼ a basic projective-free A-module with m summands satisfying
* the stable endomorphism algebra of T is kᵐ,
* trace of T is J=rad A and ann T=soc A,
* Ext¹ over A₀ of T with itself vanishes.

These hypotheses hold for T=F(B_ss), U=G(A_ss) under Claim 65 equivalences F:B→A, G inverse, if T,U are faithful over A₀,B₀ respectively, by the [trace ideal calculation](2026-12-20-063210-rigidity-and-trace-ideals-of-the-simple-images.md). All multiplicity matrices below have the source label indexing columns. Let P=A₀. Write Z for the n-by-m top matrix of T. Assume
* βⱼ:P^{Zⱼ}→Tⱼ is the A₀-projective cover, with kernel K(Tⱼ),
* αᵢ:Pᵢ→T^{(Zᵗ)ᵢ} is the minimal left add T approximation, with cokernel Q(Pᵢ).
Here Pᵢ are the indecomposable projectives over A₀ and upper vectors denote sums with these multiplicities. The formula for α holds because the radical of End(T) consists of projective factors, with image on T precisely JT by trace. Moreover α is monic by faithfulness. Let K be basic on the summands of K(Tⱼ), and Q basic on the summands of Q(Pᵢ). Write h and r for their numbers of labels. Projective covers and minimal approximations are always additive on isomorphism classes. We prove

    n+h = m+r.

All labels in K lie in rad(P)-sums, so are at least one Loewy layer shorter than the maximal projective Pᵢ. The same conclusion need not hold for Q over A₀.

Define the following multiplicity matrices.

    D   (h by m)   projective-cover kernels of T in add K
    E   (r by n)   left-approximation cokernels of P in add Q
    H   (n by r)   projective covers of Q
    C   (h by r)   projective-cover kernels of Q in add K
    L   (m by h)   minimal left add T approximations of K
    R   (r by h)   left-approximation cokernels of K in add Q

The stated containments in add K and add Q follow below. Then over the integers the following matrices are inverses.

    [ Z  H ]             [  Zᵗ  −L ]
    [ D  C ]             [ −E    R ]

Indeed each αᵢ is nonzero on tops, since its coordinates form bases for all the maps from Pᵢ to tops of Tⱼ. Thus lifting it to a projective cover of its target gives a split injection of Pᵢ. Removing that summand gives the minimal projective cover of Q(Pᵢ) with the same kernel as that of the target. Consequently C is defined, and

    H E = Z Zᵗ−1,               C E = D Zᵗ.

Each summand of Q has Ext¹ over A₀ into T zero, by the approximation property of α and rigidity of T. Also every map from Q(Pᵢ) to T induces zero on tops. In fact after precomposing with the epimorphism from T^{(Zᵗ)ᵢ}, the resulting map has zero scalar matrix on each equal-summand block by minimality of αᵢ. Hence it is a projective factor and has zero top map. The original map also has zero top map by right exactness.

For each X in add(T⊕Q), write K(X)→P(X) for the kernel and cover over A₀. Every map from K(X) to T extends over P(X) by the Ext¹ vanishing just proved. Hence K(X)→P(X)→T^{Zᵗ top X} is a left approximation, and it is monic. To minimize it, the multiplicities removed are the ranks of the induced maps

    Hom(X,Tⱼ) → Hom(P(X),Tⱼ)/rad End(T)·Hom(P(X),T)

in the respective components. This follows by reducing the exact presentation Hom(X,T)→Hom(P(X),T)→Hom(K(X),T)→0 modulo the radical of End(T). The displayed quotient consists of all maps on tops since rad End(T)·T=JT. Thus the removed ranks are δ for a single T-label and zero for a Q-label. Consequently

    L D = Zᵗ Z−1,               L C = Zᵗ H.

For a T-label X the cokernel of this composite left approximation is an extension of Q(P(X)) by X. It splits by Ext¹(Q,T)=0. Minimizing removes exactly a direct summand X from the cokernel, by the preceding calculation. This proves that R is defined and

    R D = E Z.

For a Q-label X, the same cokernel is an extension of Q(P(X)) by X, with no summands removed. These extensions also split. In fact on summing over all Q(Pᵢ) their middle terms have multiplicities R C E = R D Zᵗ = E Z Zᵗ = (1+E H)E, exactly the sums of the multiplicities of the end terms. A short exact sequence with middle isomorphic to the direct sum of the end terms splits, by applying Hom from the quotient and counting dimensions. Therefore

    R C = 1+E H.

Dually for a K-label Y in 0→Y→T^{Lᵧ}→Q^{Rᵧ}→0, the first map has radical image since Y is a summand of a cover kernel and all its maps into T extend over the cover. Thus on tops H R=Z L, and taking the cover of the middle term yields an extension

    0→K^{D Lᵧ}→K^{C Rᵧ}→Y→0.

Summing over all the K(Tⱼ), the middle multiplicities C R D = C E Z = D Zᵗ Z = (1+D L)D again agree with the end terms, forcing splitting. Hence C R = 1+D L. This proves both matrix identities and the count.

## Marked stable equivalence

Let F and G be as above. Take all modules projective-free unless otherwise indicated. A₀ is injective into add T, so J=trace T, and likewise for U. For every summand Y of K, every map Y→T factoring through an A-projective belongs to rad End(T)·Hom(Y,T). Indeed a map Y→A extends over a P-sum by injectivity of A. Every such extension lands in J, and a surjection from a T-sum to J lifts the extension since P is projective over A₀. Therefore the left-approximation multiplicities L are exactly the tops of G₀Y. This argument also applies to the P labels themselves. Under G, the approximating map Y→T^{Lᵧ} becomes in the stable category the ordinary top projection G₀Y→top G₀Y, using stable Hom to simples and choosing bases. Taking cones yields

    G₀ Q^{Rᵧ} ≅ Σ_B rad_B G₀Y,

where Σ is minimal cosyzygy. For Pᵢ the same formula gives G₀ Q(Pᵢ) ≅ Σ_B rad_B G₀Pᵢ. Since the P labels are the cosyzygies of the A simples, the modules rad_B G₀Pᵢ are the cokernels of Uᵢ in their B₀-injective envelopes up to permuting i. Denote their basic sum by V. Thus V has r labels, all shorter in Loewy length over B than the maximum length of the B₀ projectives. As on the A-side, Nakayama stability of the families makes the corresponding maximum injective and projective lengths equal.

Identify the labels of V with the Q labels by Vₐ=Ω_B G₀Qₐ. Then for projective-free representatives, R is the matrix of Y↦rad_B G₀Y from K to V, and C is the matrix of Vₐ↦F₀Vₐ/soc_A F₀Vₐ from V to K, since Ω_{A₀} Qₐ = Ω_A Qₐ / soc_A Ω_A Qₐ.

The conclusion h−r=m−n propagates the discrepancy to two collections of shorter modules. They are not yet known to satisfy a suitable replacement of the original hypotheses. Iterating arbitrary alternating socle deletion and radical operators need not contract on these labels because F and G intervene.

## Arbitrary marked equivalences

There is also a version without a faithfulness assumption. Let W=F(D_B) with the notation of the [trace ideal calculation](2026-12-20-063210-rigidity-and-trace-ideals-of-the-simple-images.md), so D_B=B/trace_B(U). Let Λ=A/ann_A W. Each Wⱼ=F(D_B eⱼ) is indecomposable projective-free, the summands pairwise distinct, and W is rigid over A₀ and hence over Λ by the [trace ideal calculation](2026-12-20-063210-rigidity-and-trace-ideals-of-the-simple-images.md). Put E₀=End_A(W). The epimorphism W→T induces a surjection

    W/rad E₀·W → top_A T.

Indeed every radical endomorphism of W is the sum of a transported radical endomorphism of D_B and an A-projective factor. To see it, the stable endomorphism rings are identified, and the kernels on both sides lie in their radicals as there is no projective summand. The transported radical endomorphisms are killed by the projection to T and A-projective factors land in rad W. In particular every Wⱼ contributes a nonzero component in W/rad E₀·W. Every vertex also occurs since all A-simples occur in top T, by stable adjunction on the nonzero socles of Uᵢ. Thus Λ has n vertices and is a quotient of A₀.

Repeat the proof with Λ replacing A₀, W replacing T, Z the n-by-m matrix of tops of W, and **M replacing Zᵗ**, where Mⱼᵢ is the dimension of the i component of the j summand of W/rad E₀·W. The left-approximation multiplicities for P now follow from the definition of M. Each αᵢ is monic by faithfulness over Λ and is nonzero on tops since some epimorphism Pᵢ→Sᵢ lifts along W→top T, and the lift factors through αᵢ. Here it suffices to include Sᵢ as a summand of top T. In the extension-minimization calculation, the relevant quotient is now Hom(P(X),W/rad E₀·W). A map Q→W has image in rad E₀·W by precomposing with the approximating W-sums, so gives zero. A map W→W has exactly its scalar part detected, since every Wⱼ contributes to that quotient. For a summand of K, all maps into W still have Λ-radical image by extension over the cover. The other arguments are unchanged. Hence for **every** pair as in Claim 65,

    n + #ind(Ω_Λ W) = m + #ind(coker(Λ→Wᵃ)),

using the minimal left add W approximation, and the two block matrices are inverses with M in the indicated place. In particular the extra h labels in Ω_Λ W in this formula have Loewy length at most that of A minus two. A direct identification of the r labels of the other correction with a family short over B is not needed for this formula and has not been established here outside the mutually faithful case.

## Two-term tilting

The same inverse matrices lift to two-term tilting for Λ and W in the general calculation. For X in add(W⊕Q) use

    C_X = [K(X) → P(X)] in degrees −1,0

with the projective cover sequence over Λ. These complexes give a tilting complex in Kᵇ(add(P⊕K)), with endomorphism algebra End_Λ(W⊕Q). They continue to give one after adjoining A as a degree-zero stalk both before and after the change of generators.

To verify positive vanishing, the homotopy class of a map C_X→C_Y[1] is represented by a map K(X)→P(Y). Its composite with P(Y)→Y lifts through an epimorphism W'→Y from add W, since P(Y) is projective. The resulting map K(X)→W' extends over P(X), by Ext¹_Λ(X,W')=0. The map P(X)→Y thus obtained lifts back to P(Y). Subtracting the corresponding homotopy leaves a map K(X)→K(Y) followed by inclusion, also nullhomotopic. Only this part of Ext¹_Λ(X,Y) is tested. There is no need to assume Ext¹_Λ(W,Q) or Ext¹_Λ(Q,Q) zero. Negative vanishing follows from monicity of the first differential. Every module map lifts to a chain map by projectivity of P(X). Those inducing zero factor via K(Y) and are nullhomotopic. For the additional A-stalk, lifts and vanishings follow from projectivity and injectivity over A, using the exact sequences as sequences of A-modules.

For generation, every Pᵢ occurs as the shifted cone of the lifted W^{Mᵢ}→Q(Pᵢ) between the C complexes. Indeed the cover of Q(Pᵢ) was formed by removing a split summand Pᵢ from the cover of W^{Mᵢ}, with identical kernels. The projection of complexes has degreewise split kernel a Pᵢ-stalk. Then the triangles for C_{Wⱼ} yield every K summand. Under the resulting equivalence of bounded homotopy categories of additive closures, Pᵢ corresponds to [W^{Mᵢ}→Q(Pᵢ)] in degrees 0,1. Likewise a K-label Y corresponds to [W^{Lᵧ}→Q^{Rᵧ}] in the same degrees. To see the latter, the epimorphism W^{Lᵧ}→Q^{Rᵧ} induces an isomorphism on tops. Its lift between covers is invertible, and the induced inclusion on the two kernels is split with cokernel Y by the split extension proved above. Taking the shifted cone gives the asserted representation of Y.

Projection to the additive stable category modulo A-projectives leaves the C family presilting and generating. Indeed degree-one maps still have arbitrary single-arrow lifts, and the split-cone argument survives the projection. This observation alone does not identify the negative-degree Hom or the endomorphism algebra of the projected family.
