# Canonical twists on projective surfaces and ordinary self-extensions

Date: 2026-12-08T00:28:22+09:00
Agent: OpenAI Codex, Serre-orbit discovery assignment.
Status: proved/agent. Independent audit and owner check are outstanding.

Let k be finite, S a smooth projective geometrically connected surface over k, T a tilting object of D^b(coh S), B=End_S(T), and A=B⋉DB. Then every nonprojective finite A-module has a positive self-extension. More generally, if S is a smooth projective geometrically connected surface with K_S²<0 or with a nonzero pluricanonical or pluri-anticanonical section, every nonzero perfect complex X on S has RHom(X,X⊗ω_S^n)≠0 for arbitrarily large |n|. The same statements hold over an algebraic extension of a finite field by finite descent.

## The twist criterion

[Theorem A(3) on Serre recurrence](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md) and [Lemma 1.1 and Proposition 1.2 on the two directions of the Serre orbit](2026-12-06-194306-pluricanonical-base-locus-confinement-and-surface-arc-for-trivial-extensions.md) show that a rigid nonprojective T(B)-module with vanishing positive self-extensions produces X≠0 in D^b(coh S) with RHom(X,X⊗ω_S^n)=0 for every sufficiently large |n|. Namely a rigid module is gradable, its graded stable lift corresponds under the repetitive equivalence to X, and each homogeneous component of its Tate self-Ext is Hom(X,X⊗ω^n[3n+i]). The symmetric stabilizing algebra allows i=0,−1 only. Morphisms between the two bounded-amplitude objects X and X⊗ω^n occupy a bounded degree window independent of n, so all twists of large |n| have to be totally orthogonal to X.

It suffices in the geometric argument to use kbar. Each finite scheme, complex, line bundle, or irreducible component in the proof is defined over a common finite extension of k, and proper cohomology commutes with scalar extension.

## Proper support

Put E=RHom_sheaf(X,X), F=H⁰(E), and let Z be the scheme defined by the kernel of O_S→F taking 1 to the identity. This gives O_Z⊂F, and Supp Z = Supp X, as may be checked on stalks. Suppose dim Supp X≤1, and write L for an arbitrary line bundle. For each n the local-to-global spectral sequence H^p(S,H^q(E)⊗L^n)⇒Ext^{p+q}(X,X⊗L^n) has only columns p=0,1, hence degenerates. In particular any section of O_Z⊗L^n yields a nonzero Ext⁰ if that section is nonzero.

If some irreducible component C of the curve Z has deg(L|C)≠0, replace L by its inverse if necessary so the degree on C is positive. The coherent sheaf J=Hom_Z(O_C,O_Z) is nonzero at the generic point of C, since the socle of the local Artinian ring there is nonzero. It is an O_C-module of positive rank and the map evaluating at 1 embeds it into O_Z. On the integral projective curve C the bundle L|C is ample. Thus H⁰(C,J⊗L^n) is nonzero for all sufficiently large n.

If the degree is zero on every curve component, a positive power of L|Z is trivial. Here is a direct argument. On the normalization of Z_red the restrictions lie in the degree-zero Jacobians, whose points over any specified finite field are finite. After a power they all become trivial. The kernel of pullback Pic(Z_red)→Pic(normalization) is obtained from units of the finite conductor subschemes on the curve and its normalization by the conductor-patching sequence. These unit groups over a finite field are finite. Finally the kernel of Pic(Z)→Pic(Z_red) has bounded p-power exponent: the sheaf 1+N for the nilradical N is killed by a p-power since N is nilpotent, and the Picard kernel comes from H¹(1+N). Isolated zero-dimensional components have trivial Picard group. This proves the assertion, also over kbar by descent. The identity supplies nonzero sections for every multiple of such a power.

## Full support

Assume S is integral and Supp X=S. The generic stalk of F has positive rank since it contains the identity of a nonzero complex over the function field. If K²<0, Riemann–Roch for F gives

    χ(F⊗ω^n)=rank(F) K² n²/2 + O(|n|).

Thus H¹(S,F⊗ω^n)≠0 for all large |n|. It lies in bidegree (1,0) of the local-to-global spectral sequence. No differential can enter or leave that column, since coherent cohomology on a surface has columns 0,1,2. It survives to a nonzero associated graded of Ext¹(X,X⊗ω^n).

If ω^m or its inverse has a nonzero section for some m>0, multiplication by every positive power of the section is nonzero on the generic fiber of X. This gives the required morphisms in arbitrarily large absolute weights.

## Tilting surfaces

For tilting T, the virtual ranks of its indecomposable summands generate Z. Indeed the corresponding indecomposable projectives generate K₀(B) and [O_S] has rank one. Some summand E has virtual rank prime to p. Multiplication by that rank on O_S factors through RHom_sheaf(E,E) by the unit and the perfect trace. Hⁱ(O_S) is therefore a direct summand of Extⁱ(E,E)=0 for i>0. Hence χ(O_S)=1. If K²≥0, Riemann–Roch gives χ(O_S(−K))=1+K²>0. By Serre duality h²(−K)=h⁰(2K). Thus −K or 2K has a nonzero section. The alternatives of the preceding paragraph exhaust all full-support complexes. Together with proper support and the twist criterion this proves ARC for T(B).

For the blowup of the projective plane in r ordinary distinct points, the standard tilting bundle is O⊕(⊕O(E_i))⊕O(H)⊕O(2H). In particular this covers arbitrary finite-field configurations with r≥10 (Open 9.4 of the recurrence note, over finite fields).
