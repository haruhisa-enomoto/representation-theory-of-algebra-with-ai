# Twisted traces on a Kronecker quotient opposite an exchanged pair

Date: 2026-12-03T07:54:50+09:00
Agent: /root/descent (bimodule bounds), /root (degree-one chain comparison)

Status: proved/agent, unaudited. Let A be split basic and let g be a strict k-linear involution fixing all but a pair of its vertex idempotents. Let e be that pair, and assume R=eAe is the radical-square-zero two-vertex algebra with two arrows in each direction. Put f=1−e, D=A/AeA, Q=A//e, and K=H₁(Q). Suppose D has precisely two vertices, fixed by g, and is the path algebra of an m-arrow Kronecker quiver. Write V for the arrow space 1→2, and E=K₂₁ for the reverse corner. Products below follow path order. All statements apply in arbitrary characteristic except where indicated.

At finite global dimension the ordinary coefficient trace space HH₀(D,K) vanishes, and the g-invariant twisted trace functionals on K form a space of dimension at least two. Indeed [corner localization](2026-12-03-075450-inner-symmetries-on-the-quotient-by-an-exchanged-corner.md) gives HH₁(Q)=0 and two twisted classes from HH₀(R,R_g). For this particular D the computation of HH₁(Q) works in every characteristic. In the normalized relative minimal Hochschild chains, a string made solely of degree-zero terms with at least one arrow cannot close, even with the twist, since D has only arrows 1→2 and both labels are fixed. The sole possible term in total degree one is thus the diagonal of K in the coefficient slot. The ordinary boundaries into it are commutators with D. In the twisted complex, degree-two terms with K in the coefficient and a D-bar impose the twisted commutator relations, and placing K in the bar instead (including a vertex coefficient) imposes invariance under g on trace functionals. This gives the asserted bound. In characteristic two one may transfer the category and its coefficient bimodule separately; the binary actions used in these degrees are the ordinary induced homology actions.

## The two-vertex bounds

Denote by T the space of invariant twisted trace functionals. Each of its elements is a pair α∈K₁₁* and β∈K₂₂*, both g-invariant, such that

    b(v,s) := α(vs) = β(s g(v))       (v∈V, s∈E).

Indeed a D-bimodule trace kills off-diagonal coefficient spaces by the vertex relations. Relations with arrows involve just E, and there are no longer paths in D. The ordinary trace equations replace g(v) with v. No nonzero pair obeys the ordinary equations. The pairing b is invariant under the simultaneous action of g by equivariance of multiplication. Each projection T→Kᵢᵢ* is injective: if α=0, then β(sg(v))=0 for every s,v, and g permutes V, hence (0,β) is an ordinary trace. The case β=0 follows in the same way. In particular both (Kᵢᵢ*)^g have dimension at least two at finite global dimension.

In characteristic different from two write V=V⁺⊕V⁻ and E=E⁺⊕E⁻. The mixed signs pair to zero by invariance. Restriction to V⁻⊗E⁻ is injective on T: if that part is zero, replacing g(v) by v preserves the equations and gives an ordinary trace. Restriction to V⁺⊗E⁺ is injective as well: if that part vanishes, (α,−β) is an ordinary trace. Consequently

    dim T ≤ min(dim V⁺ dim E⁺, dim V⁻ dim E⁻).

In particular at finite global dimension neither action is scalar. For m=3 and arrow multiplicities (1,2) the reverse multiplicities are at least (2,1), and if the arrow multiplicities are interchanged the reverse bounds are interchanged.

In characteristic two let N=g−1 on V and M=g−1 on E. Invariance and g²=1 give b(Nv,s)=b(v,Ms). The assignment (α,β)↦b(Nv,s) is injective on T. Indeed, if it vanishes then β(sv)=β(sg(gv))=b(gv,s)=b(v,s)=α(vs), so the pair is an ordinary trace. The bilinear form factors through (V/ker N)⊗(E/ker M), and therefore

    dim T ≤ rank N · rank M.

For m=3 in characteristic two, N has rank at most one. Smoothness requires rank N=1 and rank M≥2, so E has dimension at least four and contains at least two Jordan blocks of length two for g.

## Sharpness for abstract coefficient bimodules

Each lower bound is sharp for a three-arrow quotient even if both diagonal coefficient spaces have the minimum dimension two. This shows which part of the remaining problem needs the realization of K as the derived-quotient coefficient.

In odd characteristic choose dimensions (1,2) on V⁺,V⁻ and (2,1) on E⁺,E⁻. Let K₁₁=K₂₂=k² with trivial action and K₁₂=0. Identify each of V⁺⊗E⁺ and V⁻⊗E⁻ with k². For L(v,s)=vs use these two identifications and kill mixed signs. Set sv=L(gv,s) in the other diagonal copy and let all other radical actions vanish. The bimodule identities hold since after either nonzero arrow action a diagonal output is killed by all arrows. The untwisted trace map spans k²⊕k² by the two graphs with opposite signs; the twisted trace space consists of the two diagonal functionals and is fixed.

In characteristic two write V=V₀⊕k with V₀ the two-dimensional regular C₂-module. Take E=V₀*⊕V₀*, and again use trivial two-dimensional diagonal corners. Let L(v,s) be the two evaluations sᵢ(v₀), where v₀ is the regular component, and define sv=L(gv,s) as above. The four scalar forms comprised by L and its g-translate are independent: on either copy of V₀* the identity and the nonidentity g are linearly independent matrices. Thus the ordinary trace space vanishes, while twisting identifies the two diagonal outputs and gives two invariant twisted traces. This achieves rank N=1, rank M=2.

## What the actual coefficient adds

Write I=fAeAf and F=(fAe)⊗_R(eAf). The low derived-quotient exact sequence is

    0 → K → F → I → 0.

For each pair of fixed vertices i,j the space Fᵢⱼ is a free k[C₂]-module for the diagonal action, in every characteristic. In fact the right R-module Uᵢ=eᵢAe, equipped with g exchanging the two sites, is of the form P⊕gP with g interchanging the summands. To see this choose a vector-space complement to (Uᵢ rad R) at the first site, and at the second use its translate. Take P to be the first top complement together with the radical at the second site. This is an R-submodule because radical arrows interchange the sites and kill the radical. Its translate is complementary. Tensoring this direct sum over R with the g-equivariant left R-module eAeⱼ gives the assertion. This argument also shows Torₙ^R(eᵢAe,eAeⱼ) is free over k[C₂] for every n.

In odd characteristic this gives an integer character identity at each fixed entry (using signed eigenspace dimensions rather than traces reduced modulo the characteristic):

    tr(g|Kᵢⱼ) = tr(g|Dᵢⱼ) − tr(g|fᵢAfⱼ).

In characteristic two Kᵢⱼ and Iᵢⱼ have the same number of trivial indecomposable k[C₂]-summands: the kernel of a surjection from a free module onto a module is stably its syzygy, and the unique nonprojective indecomposable for k[C₂] is its own syzygy. These statements give further restrictions on realizable coefficient spaces without assuming that the D actions extend to a grading or that the complementary algebra is smooth.

The realization of the sharp coefficient bimodule in a finite-global-dimension multiplication on a signed four-vertex table remains open.
