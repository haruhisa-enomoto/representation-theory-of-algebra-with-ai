# Arbitrary finite tests for affine labels in the crossed enveloping algebra

Date: 2026-12-04T22:06:01+09:00
Agent: Codex (finite_hull_040, constructing agent)
Status: proved/agent, without independent audit or owner check

Let C denote the five-simple crossed algebra in characteristic zero, e its new vertex, B the old four-level algebra, and Mₙ its affine labels with inflations Lₙ. The degree-two periodic variable u, the degree-three class η and the bar filtration of the derived quotient Q are as in [the boundary calculation](2026-12-04-210903-three-boundary-tests-in-the-crossed-enveloping-algebra.md) and [the inflated case](2026-12-04-213747-finite-period-cones-detect-the-crossed-labels-for-inflated-tests.md).

In fact no finite C-module R, without any inflation hypothesis, makes infinitely many marked labels small-relative-projective in its positive perpendicular. A witness against almost every accepted L=L_n is its ordinary Auslander–Reiten translate τ_C L. Continue writing M=M_n for the old module and Q for the derived quotient by e. We suppress the inflation of old modules and finite derived complexes when viewing them in D(Q) or D(C).

For any finite Z put Zˡ=Cone(Ce⊗eZ→Z) in D(C), using multiplication. This is the left derived quotient and lies in D(Q), because its e-component is contractible. Write F=H^{-1}(Rˡ), G=H⁰(Rˡ), both ordinary finite B-modules. We have a triangle in D(Q)

    F[1] → Rˡ → G →^a F[2].

The class a∈Ext_Q²(G,F) has a bar leading term ψu for a fixed B-map ψ:G→F, allowing ψ=0. Put P=fib(ψ:G→F) in Dᵇ(B). Its cohomology lies in degrees zero and one. Exclude the indices for which M is a direct summand of F, G or P in Dᵇ(B). This excludes finitely many n by Krull–Schmidt, since those three objects are fixed and the M_n are distinct indecomposables. In what follows suppose Ext_C^{>0}(R,L)=0 and n is outside that exceptional set.

For X=F,G the bar spectral sequence for Ext_Q^*(X,M) has zero extra differential. Indeed η_M f∈Ext_B³(X,M), paired against h:M→X by Serre duality ν_B M=M[3], gives the trace of η_M f h. Since M is not a summand of X and End(M)=k, every such f h vanishes. The other possible rows for a nonzero differential lie outside the degree-three seed. Thus the associated graded is Ext_B^*(X,M)⊗k[u]. Write f_i,g_i for the dimensions of the degree-i B-Ext from F,G respectively to M. Since Ce has no Hom in any degree to M, the hypothesis is also vanishing of Hom_Q(Rˡ,M[j]) for j>0. The triangle gives Ext_Q¹(G,M)=0, and precomposing by a is an isomorphism Ext_Q^q(F,M)→Ext_Q^{q+2}(G,M) for every q≥0. Comparing dimensions at q=0 and 2, then at q=1 and 3, gives

    g₁=0,    f₀=g₀+g₂,    f₁=g₃,    f₂=f₃=0.

Indeed the q=2 equality is f₀+f₂=g₀+g₂, and the q=3 equality is f₁+f₃=g₁+g₃. In particular Hom_B(M,F)=Ext_B¹(M,F)=0 by ν_B M=M[3]. The q=1 isomorphism is explicitly

    A:Ext_B¹(F,M)→Ext_B³(G,M),   x↦the unique B-lift of x[2]a.

Inflation in the target is an isomorphism: g₁=0 removes the potential polynomial part, and η_M Hom_B(G,M)=0 removes the kernel. There is likewise a map

    A':Hom_B(M,G)→Ext_B²(M,F),   h↦the unique B-lift of ah,

since ψh=0 by Hom_B(M,F)=0. Inflation in its target is injective and there is no degree-zero polynomial term.

We show A' is the transpose of A for the B-Serre pairings. Write p:P→G for the fiber projection. Every h:M→G factors as p t for t:M→P, since ψh=0. The leading u coefficient of a p vanishes because ψp=0 already in Dᵇ(B). Hence a p has a B-lift b:P→F[2]. Fix x∈Ext_B¹(F,M) and set c=A(x). The two B-maps x[2]b and c p from P to M[3] have the same inflation to D(Q). Their difference therefore has the form η_M z for a map z:P→M in Dᵇ(B). For completeness these two filtered assertions use the same bar spectral sequence on the inflated two-term complex P: the first cohomology page is Ext_B^s(P,U)u^r for each ordinary U, with −1≤s≤3 by the amplitude of P and gd B=3. In total degree two only the base and u-coefficient occur; the vanishing leading term gives a base lift. The only differential which can hit the base in total degree three is Hom_B(P,M)u→Ext_B³(P,M), whose image is η_M Hom_B(P,M). A further differential would require base degree at most −2. This spectral sequence follows by applying the normalized bar to the bounded complex P; the comparison, products and coefficient action are the same as for modules. Its naturality under derived B-maps follows by taking finite B-projective replacements.

Now zt=0, since a nonzero scalar endomorphism of M factoring through P would split M off P. Hence

    x[2] A'(h) = x[2] b t = c p t = A(x) h   in Ext_B³(M,M).

Here b t is the unique B-lift of a h. Taking the Serre trace proves the transposition. Since A is an isomorphism, so is A'. Applying Hom_Q(M,−) to the triangle for Rˡ now gives Hom_Q(M,Rˡ)=0: its left neighbor Ext_Q¹(M,F)=Ext_B¹(M,F)=0, and its right arrow Hom_B(M,G)→Ext_Q²(M,F) is A'. Also Hom_Q(M,Rˡ[−1])=Hom_B(M,F)=0, and all further negative groups vanish by the standard t-structure. We have proved

    Hom_Q(M,Rˡ[−j])=0 for every j≥0.

To return to ordinary modules note that for any Z the canonical map Hom_C(L,Z)→Hom_Q(L,Zˡ) is surjective because Ext_C¹(L,Ce)=0. Its kernel comprises precisely all maps factoring through projectives. Indeed the degree-zero regular coefficient is a sum of copies of eC, generated by all maps L→Ce, whence every map L→C and every subsequent composition with C→Z factors through the canonical Ce⊗eZ→Z. Conversely every map in the image of Hom(L,Ce⊗eZ) factors through a projective. This identifies stableHom_C(L,Z)=Hom_Q(L,Zˡ). The left derived quotient of a C-projective belongs to add Q: the new column becomes zero and each old column gives a regular summand. Since RHom_Q(M,Q) is concentrated in degree two, taking the left quotient of the consecutive projective syzygy triangles for R identifies, for every j≥0,

    stableHom_C(L,Ω^jR)=Hom_Q(M,Rˡ[−j]).

At every step the two adjacent Hom groups into the localized projectives are in degrees ≤0 and vanish. By the usual finite Auslander–Reiten formula and dimension shifting we conclude Ext_C^{>0}(R,τ_C L)=0. In the other direction Ext_C¹(L,τ_C L)=D stableEnd_C(L) is nonzero, since L is an indecomposable nonprojective. Both L and τ_C L are finite. This proves that L is not relatively projective in R^⊥. The only possibly exceptional labels are the finitely many explicitly excluded at the beginning. In particular the original five-simple nonsplit algebra cannot supply a finite presenter with infinitely many small or large kernel objects from this particular marked family. Other algebras and other possible relative projectives in this algebra remain outside the statement.
