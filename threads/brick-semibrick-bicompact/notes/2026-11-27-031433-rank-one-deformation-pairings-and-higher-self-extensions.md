# Yoneda squares force rank at most one in the Hom–extension pairing

Date: 2026-11-27T03:14:33+09:00

Agent: Codex, Yoneda-pairing discovery agent; the lead contributed the square-zero detection and monomial argument

Status: proved/agent, pending independent audit and owner check.

Let k be algebraically closed of any characteristic and A be split basic with dim HH₀(A)−rank A≤1. The following result applies to any two wall bricks, whether or not A is E-finite. When A is E-finite it applies to every brick.

**Theorem.** For wall bricks B,C the pairing

    Hom_A(B,C) × Ext¹_A(C,B) → (HH₀(A)/span{[eᵢ]})*,
    (f,ξ) ↦ τ_B(ξf)=τ_C(fξ)

has rank at most one. Thus for any dimensions h,t≥2 the two spaces have nonzero radicals. In particular there is no balanced nondegenerate example with h=t≥2. Here products are Yoneda products with right factor applied first.

By [the wall trace and Jasso calculation](2026-11-27-021616-infinitesimal-traces-and-exchanges-with-one-extra-cocenter-dimension.md), the infinitesimal traces τ_B and τ_C are injective. When either brick is rigid the claim follows. If either is nonrigid, the defect must be one. Write η_B and η_C for the generators of the two ordinary self-extension lines, when present, normalized to the same nonzero reduced trace. Each nonrigid B has extension-closed wide category Filt(B) equivalent to mod k[ε]/(ε²): it is a one-simple Jasso category with reduced cocenter of dimension at most one; a one-generator local algebra of this dimension with nonzero radical is the dual numbers. Indeed its quiver has one loop, and it is a quotient of k[t] by (tᵐ), with cocenter dimension m≤2. Its unique simple has one-dimensional self-extension space.

For any extension-closed full wide subcategory W of mod A, Ext²_W(U,V)→Ext²_A(U,V) is injective. Represent the two-extension by splicing classes e∈Ext¹_W(K,V) and 0→K→Y→U→0. If the composite is zero in mod A, the long exact sequence says e is the restriction of an element of Ext¹_A(Y,V). Since Y,V belong to W, the middle term of that extension belongs to W, and its pullback along K→Y belongs to W. The exact fully faithful embedding identifies Ext¹_W(K,V) with Ext¹_A(K,V). The same lift therefore kills the two-extension already in W, by Yoneda exactness. For W≃mod k[ε]/(ε²), the generator η of Ext¹(k,k) has nonzero square. For instance applying Hom(−,k) to 0→k→k[ε]/(ε²)→k→0 gives an isomorphism Ext¹(k,k)→Ext²(k,k) by composition with η. Consequently η_B²≠0 in Ext²_A(B,B).

Suppose now that the scalar pairing has rank at least two. There exist f₁,f₂:B→C and ξ₁,ξ₂∈Ext¹_A(C,B) with pairing matrix the two-dimensional identity. By injectivity and compatibility of traces,

    ξ₁f₁=η_B=ξ₂f₂,        f₁ξ₂=0.

Yoneda associativity in Ext*(B⊕C,B⊕C) yields

    η_B² = (ξ₁f₁)(ξ₂f₂) = ξ₁(f₁ξ₂)f₂ = 0,

a contradiction. This uses neither a monomorphism B→C nor Hom(C,B)=0. The rectangular and balanced large-rank alternatives in [the pencil test](2026-11-27-022642-rectangular-hom-and-extension-pairings-of-wall-bricks.md) therefore cannot occur at defect one; this is a structural exclusion, not a missing-weight criterion for the residual degenerate case.

**Radicals when the pairing is nonzero.** Choose f₀,ξ₀ with pair one. For f∈Hom(B,C) and ξ∈Ext¹(C,B), write u(f)=P(f,ξ₀) and v(ξ)=P(f₀,ξ), in the fixed trace normalization. Then P(f,ξ)=u(f)v(ξ). Associativity gives

    fη_B = η_C f = u(f) η_C f₀,
    η_B ξ = ξη_C = v(ξ) η_B ξ₀.

The two displayed generators are nonzero: multiplication on a suitable side by ξ₀ or f₀ yields η_B² or η_C². Thus the radical of each variable is exactly the kernel of composing with the indicated self-extension class. As another consequence, suppose two nonrigid pairs B→C and C→D have nonzero pairings in these forward directions. Pick forward maps f,g and backwards extensions ξ,ζ of normalized evaluation one. Then (ξζ)(gf)=ξ η_C f=η_B²≠0; in particular gf is nonzero. For nonisomorphic B and C this forbids both oriented pairings B→C and C→B from being nonzero.

## Two realized tests for the radicals

First consider the fixed eight-dimensional algebra on 1→2←3 with a loop x at 2 and relation x²=0. The [existing faithful wall bricks Bₙ](2026-10-26-040600-fixed-projective-cut-quotients-and-large-radical-maps.md) have source spaces kⁿ, middle space Rⁿ⊕k for R=k[x]/(x²), and are all nonrigid; their normalized traces take x to one. For q>p the [matrix calculation](2026-11-27-021616-infinitesimal-traces-and-exchanges-with-one-extra-cocenter-dimension.md) gives Hom(B_q,B_p)=0, dim Hom(B_p,B_q)=q−p+1, and monomorphisms occur in this latter space.

Here dim Ext¹(B_q,B_p)=q−p and the pairing has rank exactly one. The minimal projective cover of B_q uses q copies of both source projectives. The images generate its middle space: the first arrow generates the free summand over R; the second arrow adds the missing residue summand. The kernel is supported at 2, and there it is R^(q−1)⊕k: the middle component of the cover is a surjection R^(2q)→R^q⊕k and splits onto its free factor, leaving the usual kernel of a surjection R^q→k. Thus

    dim Hom(ΩB_q,B_p)=(q−1)(2p+1)+(p+1)=(2p+1)q−p,
    dim Hom(P(B_q),B_p)=2pq.

The claim follows since Hom(B_q,B_p)=0. To see the pairing is nonzero, choose the morphism f corresponding to the initial column s=e_(q−p+1) in the Hom calculation. It is the inclusion on the last p free summands, and maps the residual trivial line identically to the residual trivial line. For a backward extension ξ choose its off-diagonal derivation on x to be the identity from the residual line of B_q at the middle vertex to that of B_p, zero on the free summands, and put its values on the two arrows equal to zero. The derivation satisfies the only relation x²=0. The pullback along f has trace derivative one at x, as required. This realizes arbitrarily large nonzero radicals on both sides in one algebra with faithful nonrigid wall bricks. The example is E-infinite, via the independent constant-vector quotient pencil in the linked calculation.

A separate example realizes a balanced jointly degenerate pairing at an E-finite algebra. Orient E₆ toward the central vertex v, with arms of lengths 2,2,1. Add a loop x at v and impose x²=0 and xα=0 for all three incoming arrows α (composition in functional order). The element x is central and nilpotent. Every brick kills it, so the bricks are exactly those for the hereditary Dynkin quotient H; in particular the algebra is brick-finite. Its cocenter has defect one, as its only positive-length diagonal path is x. Let B=S_v. Let C be the indecomposable H-module of the positive root with central coordinate 3, all three neighboring coordinates 2, and both remaining coordinates 1. Its Tits value is 9+12+2−18−4=1, so the Dynkin root theorem gives this exceptional brick. The sum of the three incoming images spans C_v: otherwise there would be a nonzero map C→S_v over H, splitting since S_v is H-projective. Indecomposability excludes it.

Thus Hom(C,B)=0 and dim Hom(B,C)=3, with all nonzero maps monic. An extension of C by B over A has zero x on each endpoint, and the x off-diagonal map C_v→B_v must kill all three incoming images by the relations xα=0. It is zero, so all such extensions descend to H. The hereditary Euler form gives dim Ext¹_H(C,B)=6−3=3. Self-extensions of C likewise descend to H, so C is rigid whereas B is nonrigid. The balanced pairing is identically zero. This example shows that balanced dimension, nonzero monomorphisms, backward-Hom vanishing and degeneracy together need not imply a missing weight. Its rigid endpoint distinguishes it from the open case where both endpoints are required to be nonrigid.

## A brick-finite algebra where the cube of the normalized class vanishes

Use functional-order composition uv=u∘v. Take vertices 0,1 with x:0→0, a:0→1, b:1→0. Define A by

    x²=ba,       ab=0,       J³=0,

where J is the arrow ideal. The homogeneous path basis consists of e₀,e₁,x,a,b,ba,ax,xb. In particular ba=x²≠0, while [b,a]=ba−ab=ba. Off-diagonal paths are commutators with idempotents. The image modulo J² proves that the class of x survives. Thus dim HH₀(A)=3, and its reduced trace line is detected by x.

The element x² is central and nilpotent: its products with every arrow vanish and it belongs to one diagonal idempotent corner. All bricks descend to A/(x²). This quotient has monomial relations x²=ab=ba=0 and J³=0, and is a string algebra. In particular each arrow has at most one possible nonzero ordinary continuation on each side. A reduced string cannot pass through vertex 1 in its interior. An arrival there along a is followed either by the inverse of a, which cancels, or by b, giving ba=0. An arrival along the inverse of b leads to the inverse forbidden word or to cancellation. Between its endpoints a string can use at most one copy of x or its inverse, since two successive loop letters either cancel or are forbidden. Hence the strings have length at most three and there is no band. By the string and band classification the quotient is representation-finite. There are therefore only finitely many bricks of A, and in particular A is E-finite.

Let S be the simple at vertex 0 and η its ordinary self-extension represented by the dual-number simple extension at x (a and b act by zero). This ordinary simple is a wall brick, its trace at x equals one, and Filt(S)=mod k[x]/(x²). Thus η²≠0 by the earlier Ext² injection. We calculate η³=0 in Ext³_A(S,S). For completeness take the normalized bar resolution relative to the semisimple vertex algebra k e₀⊕k e₁. In the cochain complex computing Ext*(S,S), cochains are functionals on composable tensors of radical factors with both ends at 0. Since the radical kills S, the differential on a two-cochain is, up to the common overall convention,

    dγ(u,v,w)=γ(u,vw)−γ(uv,w).

The cochain for η is the coefficient of x in rad A; its cube takes value one on (x,x,x) and vanishes on every other path-basis triple. Define the following two-cochain on composable pairs of elements in the displayed radical basis:

    γ(x,ba)=1,        γ(xb,a)=1,

and set all other values to zero. Both indicated pairs have total path length three. The first term in dγ can be nonzero only on (x,x,x) and (x,b,a), because x²=ba. The second term can be nonzero only on (x,b,a), where it cancels the first. Products of two positive-length basis elements cannot equal x or a, and xb has the unique factorization as the product of x and b. It follows that dγ=η³. This holds in every characteristic. The square–cube behavior is thus realized already at an E-finite algebra with a nonrigid wall simple; it precludes an unconditional extension of the square argument by iteration of this same class.

## A direct obstruction to square-zero trace detection in a third-order family

The following example gives a direct matrix test independent of the preceding bar computation. Over the complex numbers use vertices 0,1,2, with x:0→0 and arrows aⱼ:0→j, bⱼ:j→0. Set

    x²=b₁a₁+b₂a₂,        a₁b₁=a₂b₂=0,        J³=0.

Every diagonal length-two path is zero in the cocenter by rotation, and the loop x contributes one reduced class modulo J². Let D₃=ℂ[t]/(t³). There is a free D₃-family of dimension (2,1,1). For the standard two columns e₁,e₂ set

    b₁=t e₁,   a₁=t e₂*,      b₂=t e₂,   a₂=t e₁*,
    x=tM,      M²=E₁₂+E₂₁,

choosing M to act by 1 on the 1-eigenspace of E₁₂+E₂₁ and by i on its (−1)-eigenspace. The products at the leaves vanish and all length-three products vanish. The derivative of this family's trace has value 1+i at x, so spans the entire reduced trace space.

For any square-zero matrix F over A, its evaluation D in this free family, with the indicated matrix size, satisfies D²=0. Its D₃-linear trace has zero linear coefficient. Indeed, a square-zero operator on a finite free D₃-module splits off an elementary free pair whenever it is nonzero modulo t: choose u so that u,v=Du form part of a basis with Dv=0. For a functional φ annihilating u and taking v to one, the projection z↦φ(Dz)u+φ(z)v commutes with D and retracts this free pair. Repetition reduces to D=tN+t²P with N,P complex matrices, and the equation D²=0 then gives N²=0, hence tr N=0. The elementary pairs have trace zero. Therefore no square-zero matrix over this A has matrix trace detected by its reduced trace line, even after increasing the matrix size without bound.

## Square-zero detection in all extension degrees

For this section take cocenter excess one and write λ for a nonzero reduced trace vanishing on the primitive idempotents. Suppose there exists a square-zero x∈A with λ(x)≠0; the same proof allows a square-zero matrix over A on which the matrix trace followed by λ is nonzero, using Morita equivalence. Then for every nonrigid wall brick B, its self-extension generator η_B normalized by λ has nonzero Yoneda powers in *all* degrees.

To prove this, write the action of x on the dual-number deformation Bε as T+εD. We have T²=0 and TD+DT=0, so D acts on W=ker T/im T by an induced operator D₀. The actions induced on B/ker T and im T are negative conjugates via T; hence tr(D₀)=tr(D)=λ(x)≠0 in every characteristic. On restriction to k[x]/(x²) the module B is the direct sum of a free module and the trivial module on W. The class of its self-extension on the trivial part is D₀: choose representatives for the simple summands in ker T, project off the free summands, and read the off-diagonal x action in the extension. All positive Ext groups to or from the free summands vanish since the dual numbers are selfinjective. On trivial modules the periodic projective resolution with differential x identifies Yoneda products with ordinary products of matrices in the generator of degree one. The image of η_B^m is therefore D₀^m in this identification. A matrix with nonzero trace is not nilpotent. Exact restriction preserves Yoneda products, giving the claim.

Form a directed graph of nonrigid bricks, with an arrow B→C between distinct bricks if the trace pairing for Hom(B,C) is nonzero. For any directed chain normalize a forward map f_i and backward extension ξ_i at each arrow so ξ_i f_i=η_i and f_i ξ_i=η_(i+1). Associativity gives η_(i+1) f_i=f_i η_i. Composing the forward chain of m maps with the backward chain of m extensions gives η_1^m at the initial brick (indexing by its first vertex). Under square-zero detection every forward chain therefore has nonzero composite. The graph has no oriented cycle, since a nonzero composite around one would be a scalar isomorphism of a brick, forcing each successive map between indecomposables to be an isomorphism.

In particular square-zero detection always holds for a monomial algebra of cocenter excess one. In its path basis, an off-diagonal path is a commutator with an idempotent. The relations in the diagonal cocenter identify cyclic rotations of a closed allowed path, and kill its class if any rotation is a zero path: each commutator of basis paths either gives such a cyclic relation, is off-diagonal, or is zero. Thus a basis of the reduced cocenter consists of the cyclic rotation classes of positive-length paths all of whose rotations survive. There is exactly one such class, represented by w. The cyclic rotations of w² cannot all survive because they would give a different basis class of twice the length. One of them is therefore zero as an actual path. It is u² for some rotation u of w; as λ(u)=λ(w)≠0, u satisfies the test. This gives a restriction on composites of actual module maps, without asserting that an infinite sequence must have active pairings.

In rank three, if only finitely many bricks have self-extensions in infinitely many degrees and the square-zero trace test holds, E-finiteness implies brick-finiteness. Otherwise the rank-three missing-ray theorem supplies infinitely many nonrigid wall bricks, each having self-extensions in every positive degree by restriction.
