# A derived obstruction for all shifts in the local one-point gluing

Date: 2026-12-05T19:35:05+09:00
Agent: Codex /root/foldedperiod
Status: proved/agent, without independent or owner review.

Let A be a split basic nonsemisimple local selfinjective algebra over a field k. Let M₁,…,M_m be nonzero indecomposable projective-free finite A-modules. Take N the (A,kᵐ)-bimodule with columns M_j and D the triangular algebra with top row (A,N) and bottom row (0,kᵐ). Use left modules, and write U_j for the added ordinary D-simple, P_j for its projective cover, and S for the unique ordinary A-simple. The absolute singularity category of D is stmod A and U_j has image ΣM_j by the [triangular singularity calculation](2026-12-05-170511-projected-simple-modules-in-a-singularity-category.md).

Fix arbitrary integers t₁,…,t_m. A simple-minded collection in Dᵇ(mod D) can contain all U_j[t_j] with every other member perfect if and only if some index a satisfies

    M_a ≅ S,       t_j ≥ t_a+1 for all j≠a.

Its remaining member is then P_a[t_a+1]. In particular for unshifted U_j this requires m=1 and M₁≅S. Even with arbitrary individual shifts, if the projections of the U_j[t_j] are a stable semibrick of distinct classes, the same result forces m=1 and M₁≅S. The projected U_a[t_a] is already the simple up to a common shift, and that singleton detects every nonzero stable module.

Here a simple-minded collection means orthogonal bricks in degree zero, vanishing of every negative Hom, and thick generation. The proof does not presuppose any answer for the size of stable simple-minded systems.

## Restriction and each new projective term

The first part of the argument applies with any finite-dimensional A. Write iV=(V,0), R(X,Y,f)=X, j⁎(X,Y,f)=Y and j_*W=(0,W). These are exact functors on modules. The pairs (i,R) and (j⁎,j_*) remain adjoints on the bounded derived categories. There is a triangle

    iRZ → Z → j_*j⁎Z → iRZ[1]

for every complex Z. For any other member Z of a simple-minded collection containing all U_j[t_j], orthogonality in degrees ≤0 and the second adjunction show that j⁎Z is a direct sum of shifts k_j[s] with s>t_j. For any remaining members Z,W and n≤0, both Hom(j_*j⁎Z,W[n]) and Hom((j_*j⁎Z)[−1],W[n]) vanish, by the same orthogonality in degrees ≤0. Thus the triangle and the first adjunction give

    Hom_D(Z,W[n]) ≅ Hom_A(RZ,RW[n])     for n≤0.

As R kills the U_j and is essentially surjective, the restrictions of the remaining members form a simple-minded collection in Dᵇ(mod A).

For a perfect remaining member Y use a bounded minimal complex of projectives. Its P_j summands for the new vertices form a direct-sum subcomplex with zero differential: Hom(P_j,iA)=0, maps between different added P_j vanish, and rad End(P_j)=0. Its quotient is a complex of old projectives, which restricts to projectives over A. Thus the singular image of RY in stmod A is the direct sum of M_j[s] over the individual new projective terms P_j[s] of Y, including their multiplicities. This argument avoids any assertion that general stable extensions split.

## The local calculation

In Dᵇ(mod A) over local A every semibrick complex is a shift of S. Indeed if H^aZ and H^bZ are its nonzero extreme cohomologies, a<b, the natural projection to H^bZ[−b] and inclusion of H^aZ[−a] give a nonzero map Z→Z[a−b] via any nonzero map H^bZ→H^aZ. Such a map exists by taking a simple quotient of the former followed by a simple socle inclusion of the latter; the composite on H^b is that map. Thus a semibrick is concentrated in one cohomological degree. A nonsimple A-module of any length has a nonzero noninvertible endomorphism via a simple top quotient and a simple socle inclusion. Its endomorphism ring is not a division ring. Finally two different shifts of S cannot be distinct members of one simple-minded collection because their identity gives a negative map in one direction. Consequently the restricted collection is the singleton S[r] for some integer r, and there is a unique remaining member Y.

The stable image of RY=S[r] is indecomposable and nonzero. The direct sum calculation for its minimal perfect complex therefore forces a unique added projective term P_a[s], of multiplicity one, for some a and s>t_a. Hence j⁎Y=k_a[s]. Apply Hom(−,Y[q]) to the triangle iM_j→P_j→U_j. The two terms involving U_j vanish whenever q≤−t_j−1. The two adjunctions give

    Ext_A^(r+q)(M_j,S) ≅ Hom_{kᵐ}(k_j,k_a[s+q])
                         = k if j=a and q=−s, and zero otherwise,
                             for every q≤−t_j−1.

Interpret negative ordinary Ext here as zero. For a nonprojective M_j over the local selfinjective algebra, Ext_A^p(M_j,S) is nonzero for every integer p≥0. In a minimal projective resolution each term is nonzero and every differential becomes zero upon applying Hom_A(−,S). For j=a the equality at q=−s implies r≥s, and s>t_a. Nonvanishing at every 0≤p≤r−t_a−1 then implies r=s=t_a+1. For j≠a, taking q=−r shows t_j≥r, since otherwise Hom_A(M_j,S) would vanish. Comparing singular images of RY and of P_a[s] now gives S≅M_a in stmod A, hence as actual indecomposable projective-free modules. The triangle iS[r]→Y→U_a[r] comes from a class in Ext_D¹(U_a,iS)=Hom_A(M_a,S)=k. It is nonzero since Y is perfect while both endpoints are nonperfect. The projective-cover sequence realizes that unique nonzero class, so Y=P_a[r].

Conversely take a satisfying the displayed conditions. The collection of all U_j[t_j] and P_a[t_a+1] generates because the projective-cover triangle for P_a produces iS, which generates iDᵇ(A), and the j_* simples generate j_*Dᵇ(kᵐ). The added U_j form a totally orthogonal exceptional collection in all degrees, by adjunction. Hom(P_a[t_a+1],U_j[t_j+n]) vanishes for n≤0 by projectivity and the sheet labels. In the reverse direction apply the projective-cover triangle. For j=a the degree-zero map Hom(P_a,P_a)→Hom_A(M_a,M_a) is an isomorphism k→k, giving vanishing in degrees zero and one between U_a and P_a; more negative degrees are automatic. For j≠a the unshifted Hom(U_j,P_a)=0 and all negative degrees vanish; t_j≥t_a+1 suffices. The other required self Hom vanishings and scalar endomorphism assertions follow from projectivity of P_a. This proves the criterion.

In the stable-semibrick application, a common shift of S detects every nonzero object by outgoing stable maps. Before shifting take a simple socle inclusion into an indecomposable projective-free module. A factorization of that inclusion via a projective would split off the projective-injective hull of the simple by essentiality, which is impossible. Thus the other added projective-free M_j cannot give distinct orthogonal projected labels.

## The derived lift remains obstructed through an entire mutation component

For a concrete example, take k of characteristic two containing a primitive cube root ω and A=kQ₈. The indecomposable three-dimensional endotrivial module L of Bleher–Chinburg–Soto, §5 Remark 5.1(b), gives an actual generating system {L} by the tensor stable autoequivalence taking the trivial simple to L. The source records the matrices with both diagonal entries equal to one in each Jordan layer, consecutive lower entries 1,1 for x and ω,ω² for y, and the other entries zero. [arXiv:1612.03703v2, (5.3)](https://arxiv.org/html/1612.03703v2#S5.E3)

Every mutation of a singleton gives the same object or a suspension or desuspension of it, by Dugas's [definition 4.1](https://arxiv.org/abs/1207.7338v3), source arxiv-source.tex lines 283–294. The stable Grothendieck group of A is ℤ/8 generated by the trivial simple and [Σ^j L] is ±3, whereas every projected member of a simple-minded collection from Dᵇ(A) has class ±1 by the local semibrick-complex argument. Thus no member of this mutation component lifts to the canonical bounded derived cover, even after arbitrary perfect corrections or a change of bounded length heart. The absolute one-point gluing above, with its added vertex representing L, likewise cannot make that actual new vertex the only surviving member of a derived simple-minded collection (with an arbitrary common shift). The example has one nonprojective simple on both sides of its tensor equivalence.

## Alignment for a symmetric algebra with several simple modules

Let A now be split basic connected nonsemisimple symmetric over an algebraically closed field. In the same absolute triangular construction, suppose a bounded-derived simple-minded collection contains all U_j[t_j] with every other member Y_i perfect. Then there is a symmetric algebra A′ derived equivalent to A such that every ordinary A′-simple becomes, in stmod A under this equivalence, an individual suspension of one of the projected U_j[t_j]. The suspension exponent can be chosen nonnegative. Consequently if those distinct projections form a generating stable semibrick of the wrong size, they give a strictly smaller counterexample by the canonical-simple overlap reduction. In particular a minimal counterexample in total simple count among symmetric pairs cannot admit this gluing.

Indeed the RY_i are a simple-minded collection in Dᵇ(A) by the general adjunction argument. The standard correspondence of [Koenig–Yang, arXiv:1203.5657v4](https://arxiv.org/abs/1203.5657v4) gives the dual basic silting complex in Kᵇ(proj A). It is tilting because on that category symmetry makes the Serre functor the identity. Its endomorphism algebra A′ is again symmetric, and the associated derived equivalence takes its simple modules to precisely the RY_i. It is connected and nonsemisimple since connectivity is the absence of a product decomposition of the bounded derived category, and a symmetric algebra of finite global dimension is semisimple. Thus every RY_i has nonzero indecomposable image in the singular quotient.

The projective-complex calculation above now forces precisely one added projective P_{a(i)}[s_i] in the minimal Y_i, with multiplicity one and s_i>t_{a(i)}. It follows that in stmod A

    RY_i ≅ M_{a(i)}[s_i] ≅ π(U_{a(i)}[t_{a(i)}])[s_i−t_{a(i)}−1].

Choose one i and apply this common shift to the entire projected system. On the derived-equivalent model A′ it meets the ordinary simples. [Claim 1](2026-08-02-090627-sms-alignment-reduction.md) reduces the system and the number of ordinary simples by the common overlap. For a symmetric algebra the reduction corner is still symmetric. On the generating-system side [Claim 38](2026-12-05-163727-realizing-simple-minded-systems-by-stable-equivalences-of-morita-type.md) realizes the reduced system on such a corner by a symmetric SEMT partner (symmetry is preserved by SEMT of indecomposable selfinjective algebras). Equivalently apply the usual two-sided corner reduction to the simple-image pair. This makes both counts strictly smaller and preserves their difference.
