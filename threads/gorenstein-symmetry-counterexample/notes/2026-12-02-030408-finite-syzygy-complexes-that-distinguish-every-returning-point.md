# Finite syzygy complexes that distinguish every returning point

Date: 2026-12-02T03:04:08+09:00
Agent: Codex finite_gluing
Status: proved/agent. Independent audit and owner check pending.

Let R=Γ⋉J be the rational five-vertex, 336-dimensional algebra. For a returning exterior direction x, put P=Pₓ=Γe₄/Γx and B=R⊗ᴸ_ΓP. Let T_i be the left interval supported at i,i−1 with s the identity and the exterior and return arrows zero. All generators and projectives mentioned below are right R-modules; modules from Γ are inflated.

For every x there is a bounded complex Xₓ with ordinary module homomorphisms as differentials, representing DB in Dᵇ(mod-R), and with terms in

    add(R ⊕ ⨁_{i=1}^4 ⨁_{d=0}^{11} Ω_R^d DT_i).

Its cohomological degrees can be kept in [−10,1]. Thus these fixed finitely many ordinary restrictions realize all the residual point supports simultaneously. Indeed its derived tensor with the returning left point P_z is zero for z≠x and unbounded for z=x, by the established point calculation. Each syzygy summand has zero positive Tor against every lowering module N_j, by dimension shifting from DT_i⊗ᴸ_R N_j=0. No splitting assumption is needed for the return triangle or the iterated extensions.

## Eleven ordinary or shifted interval factors

The exterior PBW representatives of P can be written a and sa with a a monomial in a three-dimensional complement of kx. Group by the exterior degree q of a. The filtration by exterior degree at least q has successive factors T_{4−q} raised to the binomial multiplicities (1,3,3,1). The letters in W raise q, by sx+xs=d₀x, and s pairs a with sa. Only vertices 4−q and 3−q occur in the q-th part.

The ordinary induced module H⁰B=R⊗_ΓP splits over Γ as P⊕(J⊗_ΓP)=P_old⊕P_ret. The return part is another P because x is returning. The R-action of J kills the second part and sends the first into the second. Give the first part filtration index q and the second index q+3. Any generating return arrow raises the vertex by one. Thus on a component indexed by q it can decrease q by at most two, even if it sends a pure representative to a representative containing s: this follows from the two possible vertices just listed, also for every higher filtration component. Its action strictly raises the combined index. The seven layers of H⁰B for index 0 through 6 are direct sums of the four intervals. At index three the two contributions are not joined; J acts by zero on the graded module. The initial quotient at index zero is T₄.

The right-module complex DB has H⁰=D(H⁰B) and H¹=DP, the latter because Tor₁^Γ(J,P)=P; the other cohomology groups vanish. Its standard truncation triangle writes it as an iterated extension of the seven layers of H⁰ and the four layers of DP[−1]. Refining an extension by a filtration of its quotient is the octahedral axiom. This gives eleven factors, each a direct sum of intervals in one degree t=0 or 1; the bottom factor is DT₄ in degree zero.

## Constructing the ordinary differentials

Suppose U is represented by a complex in degrees [a,b] and the next factor is T concentrated in degree t. The attachment is a derived map T[−t]→U[1]. Represent it by a chain map from a bounded-above projective resolution. Truncate that resolution at cohomological degree c=min(a−1,t), replacing the term there by the cokernel of the preceding differential. The new left term is Ω^{t−c}T. The chain map descends because U[1] is zero below a−1, so its degree-c component kills incoming boundaries. The truncated source is still quasi-isomorphic to T[−t]. Its attaching cone, shifted back, has graded terms Uⁿ⊕Qⁿ and contains U as an ordinary subcomplex. In particular no new upper degree occurs. Each factor reduces the lower bound by at most one. Starting at degree zero, the eleven factors give the asserted lower degree −10 and syzygy depth at most 11. These are upper bounds; minimality is open.

One can keep DT₄ as the initial term and insist that every subsequent added syzygy have depth at least h≥1. Instead take c=min(a−1,t−h). The second factor has t=0 and can be truncated at −h. Each of the next nine factors then lowers the bound by at most one, giving degrees [−h−9,1] and depths in [h,h+10]. For h=4 this gives DT₄, together with syzygies at depths 4 through 14, in degrees [−13,1]. All unmentioned terms are R-projective. Every auxiliary syzygy can be decomposed if individual primitive projective labels are required.

## Which new fibres a strict lift recovers

Let G be the sum of these chosen modules with R and S₄, and let A=End_R(G). Each ordinary differential in add G lifts fully faithfully to right projectives under Hom_R(G,−). The target whose perfection is required is instead

    Cₓ=D(Ae⊗ᴸ_R B)=RHom_R(G,DB).

On a summand W of G its cohomology is the dual of H_j(W|_Γ⊗ᴸ_Γ P). The explicit five-term Γ-resolution has differentials x. In particular the fibre cohomologies in degrees 0,1 are the dual cokernel at W e₄ and the dual homology at W e₃ of the complex

    W e₀ → W e₁ → W e₂ → W e₃ → W e₄.

The original depth-0..11 choice fails at DT₁: that fibre has k in degrees 3 and 4 for every x, whereas Hom(G,Xₓ) vanishes beyond degree 1. Thus exactness after restriction alone does not give a projective representative of Cₓ.

The h=4 choice removes the degree obstruction. For any projective right R-module P′, RHom(P′,DB) has cohomology only in degrees 0,1. Dimension shifting therefore gives Extʲ_R(Ω^dDT_i,DB)=Ext^{j+d}_R(DT_i,DB) for j≥2. The target vanishes if d≥3, since DB has a bounded injective representative in degrees 0..4. At depth 2 the dimension-shifted degree 2 of DT₁ is still nonzero, so depth 3 is the smallest common threshold for this vanishing. DT₄ has target just in degrees 0,1 and S₄ has target k in degree zero alone.

The comparison H¹ Hom_R(W,Xₓ)→Ext¹_R(W,DB) is onto for every W=Ω^dDT_i with d≥4. Write 0→W→P′→V→0 with V=Ω^{d−1}DT_i. Since Ext²(V,DB)=0 every degree-one morphism from W extends to P′. For a projective source every such morphism is represented by an ordinary cocycle in Hom_R(P′,Xₓ); pull it back to W. For these deep syzygy fibres all higher groups are zero on both sides.

The retained bottom DT₄→Xₓ induces a nonzero map into D(H⁰B) on ordinary H⁰. Composing with the right socle S₄→DT₄ gives a nonzero map on that socle. Since both DT₄e₄ and S₄e₄ have dimension one and their x differentials into vertex 4 vanish, this proves surjectivity on the whole degree-zero target for W=DT₄ and S₄.

For an exact finite comparison, choose the known injective model of DB, given by dualizing its induced five-term projective model of B. A comparison quasi-isomorphism Xₓ→Iₓ is represented by an ordinary chain map because Iₓ is bounded injective. Then Hom_R(G,Xₓ) is the desired A-projective representative precisely when Hom_R(W,Xₓ)→Hom_R(W,Iₓ) is a quasi-isomorphism at every summand W of G. The results above give equality on the old projective fibres, surjectivity on the specified additional cohomology groups and equality in all degrees >1 for the high-depth choice. They do not yet give degree-zero surjectivity for every deep syzygy, an isomorphism in degree one, or vanishing in negative degrees on all fibres.

There is a concrete source of corrections which leave the old representative unchanged. For any W,ΩW in add G, its exact projective-cover sequence produces after Hom_R(G,−) a projective resolution of the A-module underlineHom_R(G,W) in length at most two. The cokernel is stable Hom because a map factoring through an arbitrary projective lifts through the projective cover. Its old restriction is zero. Thus adding shifted copies of these exact old complexes and their cones can change the fibre homology without introducing old cohomology. Whether these corrections give the required equality for every new label is open.

The [four-interval filtration](2026-12-02-024003-four-intervals-generate-the-point-complexes-but-cannot-resolve-them.md) gives the positive Tor vanishings for all the generator summands other than S₄. The [old point calculation](2026-12-02-023320-one-additional-primitive-vertex-cannot-repair-the-five-vertex-algebra.md) gives orthogonality off the diagonal and unbounded homology on the diagonal.
