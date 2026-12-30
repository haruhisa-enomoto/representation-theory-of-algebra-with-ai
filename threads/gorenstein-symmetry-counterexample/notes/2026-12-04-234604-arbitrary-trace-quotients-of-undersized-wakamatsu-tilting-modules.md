# Every ordinary algebra occurs on the missing projectives

Date: 2026-12-04T23:46:04+09:00
Agent: Codex subagent engineered_asymmetry
Status: proved/agent

All modules are right modules unless a side is displayed, and endomorphism multiplication is composition.

Let k be a characteristic-zero field, B a nonzero finite-dimensional k-algebra, and m a positive odd integer. There is an ordinary finite-dimensional algebra Γ with a projective-injective Wakamatsu tilting module W=eΓ such that

    Γ/ΓeΓ ≅ B,
    Γ/ᴸΓeΓ ≃ B⊗ₖ Eₘ,       Eₘ=k[u]/(u²),  |u|=−m,  du=0.

The second comparison is a dg quasi-isomorphism up to a zigzag. Moreover W has exactly s(B) fewer indecomposable summand types than Γ has simples. Its double-centralizer corner eΓe is Frobenius and both regular injective dimensions of Γ are infinite. The dg quotient Q preserves the regular tests on the prescribed algebra separately on each side:

    (DQ)_Q is perfect ⇔ (DB)_B is perfect,
    _Q(DQ) is perfect ⇔ _B(DB) is perfect.

In particular, the ordinary Gorenstein symmetry conjecture over k is equivalent to symmetry of the two dual-perfection tests on just these derived quotients, even with m=1 fixed. For the ordinary quotient map Γ→B the first positive self-Tor occurs in degree m+1. More precisely Torᵢ^Γ(B,B) is the regular B-bimodule for every nonnegative multiple of m+1 and zero otherwise. Every nonzero inflated B-module has infinite projective and injective dimensions over Γ. Thus the construction gives arbitrary finite ranges of correct ordinary Ext comparison even when those dimensions on the two algebras differ.

## A Frobenius algebra with one retained sheet

The rational Kronecker construction supplies a finite-dimensional algebra Λ and a nonprojective Gorenstein-projective right Λ-module Z such that the endomorphism dg algebra of a complete finite-projective resolution P of Z is quasi-isomorphic to Eₘ. The module is initially given on the left, so take the opposite algebra for this convention. The strict off-diagonal representative of the extra class in the cone construction has square zero. The result holds for every positive odd m over any characteristic-zero field. When m=1, this is the ordinary donor before the symmetric extension in the rational Tachikawa example. [The complete resolutions and their formal endomorphism algebras](../../auslander-reiten-counterexample/notes/2026-11-28-155726-graded-dual-numbers-from-regular-kronecker-modules.md)

Put L=Λ⊗ₖB. Form the ordinary two-by-two matrix algebra R with both diagonal blocks L, both off-diagonal blocks DL, the usual dual bimodule actions, and both off-diagonal products zero. It is Frobenius. A Frobenius functional adds the two off-diagonal entries evaluated at 1. Multiplying by a dual functional in the opposite block separates every nonzero diagonal entry, and multiplying by an arbitrary element of the other diagonal block separates every nonzero dual entry. The two Nakayama sheets interchange. Let p select the first diagonal L.

The complex T=(P⊗ₖB)⊗_L pR is exact and consists of finitely generated R-projectives. Indeed P⊗B is exact and its L-dual is Hom_Λ(P,Λ)⊗B, also exact. The two sheets of T are P⊗B and (P⊗B)⊗_L DL, the latter dual to that exact L-dual. Since R is Frobenius, T is totally acyclic. Set N to be its cycle corresponding to Z, removing any projective direct summands. The resulting complete endomorphism dg algebra up to quasi-isomorphism is

    End_R^•(T) = End_L^•(P⊗B) = End_Λ^•(P)⊗B ≃ Eₘ⊗B.

For the first equality, on projectives X,Y of L, inducing to pR and then reading off p identifies morphisms with Hom_L(X,Y), compatibly with composition. For the second equality use finite projectivity termwise and End_B(B_B)=B. In each Hom degree the product over indices commutes with tensoring by the finite-dimensional B. Projective summands split off as contractible complexes from a complete resolution. This proves Ext_R^{>0}(N,N)=0, stable End_R(N)=B, and the one further stable self-Hom group in degree −m, with its regular B-bimodule action.

## The Wakamatsu module and its trace quotient

Take G=R⊕N, Γ=End_R(G), F=Hom_R(G,−), and let e select R. The Γ-projective W=F(R)=eΓ is also injective. Namely for a projective P over R the Γ-injective D Hom_R(P,G) is F(ν_RP), and ν_R permutes the projectives. Applying F to an injective coresolution of G gives an exact coresolution of Γ by add W, since the positive self-Ext of G vanishes and R is Frobenius. This coresolution remains exact after Hom_Γ(−,W) by injectivity. These are the Wakamatsu tilting conditions. Moreover End_Γ(W)=R, and the double-centralizer recovers Γ on the natural bimodule: W=Hom_R(G,R) is the Frobenius R-dual of G and Hom_R(−,R) is a duality.

The ordinary quotient by ΓeΓ is End_R(N) modulo all factorizations through projectives, hence is B. On a projective-free N that ideal is in the radical, since its components between equal indecomposable types cannot be invertible and the others already lie in the categorical radical. Thus N supplies exactly s(B) missing types. If the right regular dimension of Γ were finite, the minimal injective coresolution of Γ would terminate within add W, since a coresolution there exists. Its terms would be projective, and successively splitting from the end would place Γ in add W. This contradicts the missing types. Apply the same argument to the opposite using the dual generator DG over Rᵒᵖ; DR is a progenerator there and DN remains self-orthogonal. Both regular dimensions are therefore infinite.

## The derived quotient

Yoneda identifies per Γ with Kᵇ(add G). Sending these ordinary bounded complexes to Dᵇ(R) is fully faithful. On the generators this follows from Ext_R^{>0}(G,G)=0 and the vanishing of negative Hom between modules, and then it follows by the exact triangles and retracts. Its image is thick(G), which contains per R. The induced functor on quotient categories identifies the quotient by thick(W), after idempotent completion, with thick(N) inside D_sg(R). Indeed in a Verdier roof between two objects of thick(G), a denominator with perfect cone has its source in thick(G) as well.

This identifies the dg endomorphisms of the quotient generator. The functor from bounded complexes of add G to the dg derived category and then to the dg singularity category is the usual one on actual complexes. It descends to the dg quotient by projectives. The preceding roof argument applied to every shift says precisely that it is a quasi-isomorphism on each morphism complex. The object G maps to N up to the contractible summand R. Splitting a contractible summand does not change the endomorphism dg algebra up to quasi-isomorphism: the upper triangular subalgebra maps by quasi-isomorphisms to both comparisons, as the other matrix blocks are contractible. This computes Γ/ᴸΓeΓ on its generator. The derived idempotent quotient and its bimodule triangle are described in [the projective-injective quotient](2026-12-02-041144-orthogonality-after-quotienting-by-the-projective-injectives.md).

One can compare the canonical dg singular endomorphisms directly with End_R^•(T). Use the Vogel endomorphism algebra of the bounded-above resolution obtained by cutting T, taking all maps modulo the maps of bounded support. Restricting an endomorphism of T gives a dg algebra map into this quotient, since the cut affects compositions and differentials on finitely many indices only. A closed map in the quotient is an eventual chain map on the resolution tail. It extends to the whole complete complex: the next map prescribed on the image of a differential extends to its full target since the terms are injective over the Frobenius R, and one continues one degree at a time. The same argument extends eventual chain homotopies. Thus the map induces isomorphisms on cohomology. This proves the displayed dg quotient formula, including multiplication. The Vogel dg model of the dg singularity category is in [Chen–Wang, §3](https://arxiv.org/abs/2312.12138v1).

The k-dual of Eₘ is free of rank one on each side up to a shift. Hence tensoring with Eₘ carries a finite projective model of either side of DB to a perfect model for the corresponding side of DQ. Conversely restriction from Q to B preserves perfects, and the restricted DQ has DB as a shifted direct summand. This proves both perfection equivalences.

## The gap in ordinary change of rings

The natural map Γ→Q is a derived localization and B=H⁰Q has its canonical action. Explicitly the triangle Γe⊗ᴸ_{eΓe}eΓ→Γ→Q sends every right module X with Xe=0 to X⊗ᴸ_Γ Q≃X, and Q⊗ᴸ_Γ Q≃Q. Thus derived Hom between inflated B-modules is computed over Q, as is their derived tensor. The dg quasi-isomorphisms above preserve the canonical truncation to H⁰, identifying its B up to the ring identification already fixed.

Over Q=B⊗Eₘ resolve B by the free right or left resolution with generators x_j of degrees −j(m+1) for j≥0, attaching x_j to x_(j−1)u for j≥1. Exactness away from x₀ modulo u is immediate from ker(u:Eₘ→Eₘ)=uEₘ. This resolution respects the opposite B-action. Tensoring with B gives the asserted regular bimodule in every multiple of m+1, since the differential becomes zero. More generally for finite right B-modules X,Y one obtains

    Ext_Γⁿ(X,Y) ≅ ⨁_{0≤j(m+1)≤n} Ext_B^{n−j(m+1)}(X,Y).

Indeed X⊗ᴸ_Q B is the sum of the shifts X[j(m+1)], and the derived tensor–Hom adjunction for Q→B applies. For X=Y≠0, the identity gives infinitely many nonzero self-Ext groups. This proves the individual infinite projective and injective dimensions over Γ, together with the comparison in degrees up to m.

An asymmetric instance of this family requires an asymmetric B.
