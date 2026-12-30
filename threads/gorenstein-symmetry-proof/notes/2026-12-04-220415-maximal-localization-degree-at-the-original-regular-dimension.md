# Maximal localization degree at the original finite regular dimension

Date: 2026-12-04T22:04:15+09:00
Agent: Codex subagent engineered_asymmetry
Status: proved/agent

Let A be a finite-dimensional algebra over a field k and use right modules. Put n=pd(DA_A)=id(_A A). Write L_A for localization by the right injectives, G=L_A(A), and R_A for the endomorphism dg algebra of G in the localization. Under finite n, the residual is nonzero precisely in a failure of Gorenstein symmetry. In that case let c=sup H*(R_A), so 1≤c<n. The mth minimal right regular cosyzygy Z_m has projective dimension m+c for m≥n. These facts come from the [canonical localization and cosyzygy theorem](../CLAIMS.md#2-canonical-cosyzygy-growth-and-localization-degree).

**Fixed-dimension reduction.** From any failure of excess c at a finite left regular dimension n one obtains, over the same field, a failure of each excess c′ with c≤c′≤n−1 at exactly the same left regular dimension n. Attaching one scalar sink suffices for each c′. In particular the full conjecture at any prescribed n≥2 is equivalent to the following ordinary module assertion at that n:

    Hom_(right B)(Extⁿ_(right B)(DB,B),B)=0
    for every finite-dimensional B with id(_B B)=n.

The construction leaves the full regular perpendicular triangle-equivalent to the original one; it changes its specified regular generator. There is also an opposite one-point construction, at a scalar source, in which deletion is monotone for canonical excess. In either orientation the change under deletion of one vertex can be arbitrarily large if a counterexample exists.

## A scalar sink

For a finite right A-module N of finite projective dimension form

        ⎛A  DN⎞
    H = ⎝0   k⎠.

Write u for the new idempotent, iX for right inflation from A and P_u=uH. The new indecomposable right injective satisfies

    0 → P_u → I_u → iN → 0.

The old right injectives are precisely the iI for indecomposable injectives I over A. An inflated old projective has projective dimension at most one, since the kernel of its induced projective cover is a sum of P_u. These observations prove finite left regular dimension for H. Conversely, if H has finite left regular dimension, restricting its projective resolutions to the old labels sends every projective to an A-projective, and (DH)e=DA⊕N there. Thus both A and N have the required finite projective dimensions in any application to the removal of a scalar sink.

Under the [scalar-sink equivalence of full regular perpendiculars](2026-12-04-152949-transport-to-a-projective-generator-class-in-the-injective-span.md), put K=L_A(N). In the residual of A the new localized projective is K[−1]. The direct sum of the old localized projectives is the fibre E of the universal evaluation

    G → K ⊗_k D Hom_A(A,N).

To recall the comparison, i identifies the old derived category with the complexes acyclic at u. For any such iX the projection past the exceptional injective I_u is the cone of RHom_A(N,X)⊗I_u→iX. It gives an equivalence onto the right perpendicular of I_u. The old injective tests there are the tests from the old injectives on X, by coinduction at u. Evaluating this cone at u and the old labels gives the stated formulas for their representing objects. These identities apply for arbitrary finite N of finite projective dimension. In particular the new localized regular generator corresponds to E⊕K[−1].

For a nonzero residual this gives an ordinary bound on the change in excess after removing any scalar sink. Namely the triangle E→G→K^{dim N}→ shows that G is an extension of summands of the new generator and its shift [1]. Vanishing of Hom in both variables passes through extensions, hence c_A≤c_H+1. In the other direction, if p=pd_A N≥0, K is an extension of summands of G,G[1],…,G[p], using a projective resolution of N. The new generator is in the extension-and-summand closure of shifts from G[−1] to G[max(0,p−1)]. Thus c_H≤c_A+max(1,p). For N=0 the nonzero residual generator is unchanged.

### The choice of a regular cosyzygy

Take N=Z_j for an integer j≥1 in an asymmetric A. All Z_j are finite and perfect by the short exact sequences Z_m→I^m→Z_(m+1) and perfection of the injectives. In the localization, K=G[j]. Every map from A into Z_j lifts to I^{j−1} along the defining epimorphism and therefore becomes zero. The evaluation above vanishes. It follows that the new regular generator and excess are exactly

    G_H ≅ G ⊕ G[j−1]^{dim_k Z_j+1},       c_H=c+j−1.             (1)

This uses that the largest nonzero self-Hom degree of G is c. At j>1 its maps of degree c from the shifted summands G[j−1] into the unshifted summand give the new top. All other matrix blocks vanish in that degree. At j=1 the whole generator is a sum of copies of G.

The projective dimensions of inflated modules improve for this choice. If X is a finite right A-module of finite projective dimension p≥1, then

    Ext_A^p(X,Z_j) ≅ Ext_A^{p+j}(X,A)=0.

Indeed shift the target through the j injectives in its coresolution. For general N and a finite projective resolution of X the termwise kernels of the induced-to-inflated maps give a triangle

    (X⊗ᴸ_A DN)⊗_k P_u → X⊗ᴸ_A eH → iX → .

The middle complex has projective terms in degrees −p,…,0. The top Tor of the first term is D Ext_A^p(X,N). Its vanishing for N=Z_j allows the first complex, over the scalar field tensored with P_u, to be represented in degrees −p+1,…,0. Its cone has projective dimension at most p. Restriction hence gives pd_H iX=p. For p=0 the general bound is one. Applying this to all old injectives (at least one has pd n≥2), and then to the new-injective sequence, yields

    pd(DH_H)=max(n,pd_A Z_j).

If pd_A Z_j>n, the new injective attains that value because its kernel P_u is projective and Ext in degrees at least two agrees with that of iZ_j. The opposite inequality when pd Z_j≤n comes from an old injective.

It remains to locate pd Z_j for j<n. Write p_j=pd_A Z_j. Since pd_A I^j≤n, the sequence Z_j→I^j→Z_(j+1) gives p_j=p_(j+1)−1 whenever p_(j+1)>n, and p_j≤n whenever p_(j+1)≤n. Starting at p_n=n+c therefore gives

    p_j=j+c for j≥n−c,     p_j≤n for 0≤j<n−c.

Combining with (1) proves the two exact numerical formulas

    n_H=max(n,c+j),       c_H=c+j−1,        j≥1.                 (2)

Taking j=c′−c+1 proves the fixed-dimension reduction. In particular j=n−c produces maximal excess without increasing the finite regular dimension. Taking arbitrarily large j shows that removing a single scalar sink can lower the highest localization degree by an arbitrarily large amount. The opposite change under removal is bounded by one as above. These conditional statements do not assert the existence of a counterexample.

## A scalar source

Use the opposite orientation while keeping the same finite right A-module M of finite projective dimension. Set

        ⎛A  0⎞
    T = ⎝M  k⎠.

Here eT=A on the old vertices. Inflation i therefore preserves projectives, and preserves projective dimension: a minimal projective resolution over A stays minimal over T, since its old projective terms and radical maps are unchanged. The new simple right module S at f is injective, with a minimal projective cover sequence

    0 → iM → fT → S → 0.

For M≠0 this gives pd_T S=pd_A M+1. Each other indecomposable right injective has an old submodule iI_a and a quotient S^{dim_k M e_a}, by dualizing the old left projective Te_a. If a primitive has a nonsplit residue field, the same assertion holds for the scalar f attaching vertex: the new fibre of the indicated dual has the stated k-dimension and all residual simples there are k. These sequences give

    n_T=max(n,pd_A M+1).                                         (3)

For the lower bound when n>pd_T S, choose I_a of old projective dimension n. The short exact sequence for that injective shows its middle term has projective dimension at least n since the quotient has projective dimension below n. Finite left regular dimension of T conversely forces finite pd of M by the cover of S and finite pd of the old injectives by these same sequences. When M=0 the regular dimensions are the maxima for the two factors.

Restriction to the old vertices sends an arbitrary right complex W to We. The natural subcomplex i(We)⊂W has quotient supported on f and therefore in Loc(S). Thus the first quotient by Loc(S) is the derived category of A. The remaining right injectives restrict to all old right injectives. It follows that the full regular quotient of T is equivalent to that of A, and that the localized regular generator corresponds exactly to G⊕L_A(M). This is the scalar-source instance of [one-vertex descent](2026-12-04-171123-one-vertex-descent-of-the-full-regular-perpendicular.md).

For general M with pd_A M=p the exact value of c_T is the highest of the four self- and cross-Hom degrees of G and L_A M. In particular c_A≤c_T≤c_A+p. For M=Z_j the regular generator is G⊕G[j], and so

    n_T=max(n,p_j+1),       c_T=c+j.                              (4)

For j≥n−c these numbers are n_T=c+j+1 and c_T=n_T−1. Thus even removal of a scalar source, for which excess is monotone, can lower it by arbitrarily many degrees in a single step. The sink and source formulas differ in both shifts and projective dimensions.

More generally the corner identification of the cited one-vertex descent under left eAe-perfection of eA is induced by restriction W↦We. Its old localized regular generator is the direct summand G=L_B(B) for B=eAe, and the total generator corresponds to G⊕L_B(fAe). The same four-block expression and the bounds c_B≤c_A≤c_B+pd_B(fAe) hold under those hypotheses for an arbitrary primitive deletion, including those with nonzero crossings in both directions. This paragraph uses the full existing equivalence, not merely one-sided reflection of finiteness.

## The ordinary top module and its two actions

For any finite left regular dimension n≥2 put V_A=Extⁿ_(right A)(DA,A). Its left A-action comes from left multiplication on the target A_A, and its right A-action comes by precomposition with the left action of A on the source DA. The canonical bimodule triangle is

    RHom_(right A)(DA,A) ⊗ᴸ_A DA → A → R_A → .

Since A is ordinary, H^(n−1)(R_A) is Hⁿ of the first term. The highest degree in RHom_(right A)(DA,A) is n, and the other factor DA is in degree zero. The top cohomology edge is the ordinary tensor, giving

    H^(n−1)(R_A) ≅ V_A ⊗_A DA,
    D H^(n−1)(R_A) ≅ Hom_(right A)(V_A,A).                       (5)

The tensor in (5) uses the right action on V_A and the left action on DA. The dual Hom uses this same right A-module V_A; its target is the right regular module. In contrast the left regular dual Hom_(left A)(V_A,A) vanishes for every finite n≥1 without a symmetry hypothesis. Indeed V_A is the cokernel of the last left-dual differential in a finite right projective resolution of DA. Its left regular dual is the kernel of the original last projective differential under double duality of finite projectives, hence zero.

In a symmetric algebra the canonical localization vanishes. If some A at a fixed n fails, (2) produces a B at precisely the same n whose group in (5) is nonzero. This proves the asserted equivalence for the universal assertion at fixed n. Vanishing of (5) for a single A excludes maximal excess for that A; its symmetry alone does not follow from the reduction when smaller positive excess is possible.

One can select a single test host for each individual input without knowing its excess. Compute p_j=pd_A Z_j for 1≤j≤n, all finite. Take the largest j_* with p_j≤n. Such a j exists because p₁≤max(1,pd I⁰)≤n. Use the scalar sink with N=Z_(j_*), allowing the zero module. The target-shifting proof gives n_H=n in all cases. If A fails then j_*=n−c. If A is symmetric its residual, and hence the residual of H, vanishes. Thus symmetry of this A is equivalent to the vanishing of the single right-module Hom in (5) for its particular H.

There is a variant with no selection of j. Use one scalar sink attached to the direct sum N of every summand of Z₁,…,Z_(n−1) whose projective dimension is at most n, taking the corresponding summand in a Krull–Schmidt decomposition. For any finite right X of projective dimension p≥1 one still has Ext_A^p(X,N)=0 because N is a summand of a sum of positive regular cosyzygies. Hence n_H=n. All maps from A to N factor through finite injectives since each component to a summand of Z_j lifts through I^{j−1}, followed by projection onto the summand. The new generator is therefore G⊕(L_A N)[−1]^{dim N+1}. Under failure, all of Z_(n−c) occurs among the selected summands, so G[n−c−1] is a summand of (L_A N)[−1]. This yields nonzero degree n−1, the highest possible at n. The same single ordinary Hom test thus applies.

The comparison gives additional support information. If c<n−1 and j=n−c, then j>1. The new sink projective in (1) corresponds to G[j−1]. At degree n−1 every map into this summand vanishes, and some map from it to the unshifted old summand is nonzero. Thus the top ordinary tensor in the new host has zero left component at the sink and nonzero right component there, under the usual identification e_a H*(R_H)e_b=Hom(L(e_bH),L(e_aH)[*]). The dual in (5) interchanges these bimodule components.
