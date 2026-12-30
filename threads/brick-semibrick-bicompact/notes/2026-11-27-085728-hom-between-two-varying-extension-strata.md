# Cross-Hom between independent extension strata and repeated quotients

Date: 2026-11-27T08:57:28+09:00
Agent: OpenAI Codex (positive)
Status: proved/agent, without independent audit or owner check.

Work over an algebraically closed field. Let I=ka be a radical two-sided socle line, S its simple left module, B=A/I. For a B-module W write E_W=Ext¹_A(W,S), e_W=dim E_W, and ℓ_W for the rank of the linear I-action map E_W→(top_i W)* at the tail i. Source and target are independently chosen A-modules satisfying

    X/IX=W^m, IX=S^t,        Y/IY=V^n, IY=S^u,

where m,n>0, 0≤t≤mℓ_W and 0≤u≤nℓ_V. The endpoint ranks define nonempty open loci. A general source extension determines a general t-plane H⊂E_W⊗k^m and a general target a general u-plane K⊂E_V⊗k^n, up to dualizing the multiplicity spaces. These are dense opens in the respective ordinary Grassmannians. Write ρ(f):E_V→E_W for pullback by f∈Hom_B(W,V).

## A Kronecker formula for two varying quotient types

Suppose the image of ρ is the line kφ, r=rank φ≥1, and h₀=dim kerρ. Put

    p=min(u,rn),        q=max(0,t−(e_W−r)m).

For general independent admissible X,Y, there is the exact equality

    hom_A(X,Y)
      = mu hom_B(W,S) + mn h₀
        + generic hom for the r-Kronecker quiver from (p,n) to (q,m).    (1)

Here (p,n) lists the simultaneous source and sink dimensions for r arrows from the first vertex to the second. The two general representations in that formula are independent. No endomorphism assumption on W or V is needed. If ρ=0 the cross-Hom dimension is instead mu hom_B(W,S)+mn hom_B(W,V).

Indeed a morphism gives a compatible endpoint pair. Its kernel of zero endpoint maps has dimension mu hom_B(W,S). For a given h:W^m→V^n compatible with the two extension classes, its IX→IY matrix is unique, as the t extension components spanning H are linearly independent. The condition on h is that its pullback sends K into H. The mn blocks from kerρ do this automatically. The other block coefficients form an arbitrary matrix F:k^n→k^m in the contravariant multiplicity spaces. Set D=im φ, K'=(φ⊗1)K and H'=H∩(D⊗k^m). The required condition is

    (1_D⊗F)K' ⊂ H'.

Independently general K and H give independently general p- and q-planes in the two D-tensor spaces. For example the projection of K has generic dimension min(u,rn) and varies equivariantly under the full general linear group of D⊗k^n, via linear lifts to E_V⊗k^n. The intersection case is dual. Restricting the original Grassmannians to the nonempty open admissible loci leaves these generic conclusions valid. Choose arbitrary bases for the two planes. Their inclusions are exactly the stacked-arrow maps of general r-Kronecker representations of the stated vectors (the injective-stack opens are dense). Once F is chosen the map K'→H' is unique. This proves (1).

When r=1 the last term equals mn−p(m−q), since the only restriction on F is F(K')⊆H'. For arbitrary r it vanishes if there is an integer s with

    1≤s≤r,             s u ≥ n,             t ≤ (e_W−s)m.              (2)

To see this, choose a coordinate s-space D₀⊂D. The conditions say sp≥n and q≤(r−s)m. Some p-plane contains finitely many elements in D₀⊗k^n whose coordinate vectors span k^n: distribute the n basis vectors among s slots in each of ceil(n/s) independent vectors, and extend to a p-plane. Choose a q-plane disjoint from D₀⊗k^m. Any F preserving the two planes kills the n basis vectors. Vanishing is open, proving (2) at the original multiplicities. No amplification is needed. If hom_B(W,S)=h₀=0 and m[W]+t[S]=n[V]+u[S]≠0, this gives an equal-class zero-Hom pair and therefore E-infinitude by the thread's equal-class criterion.

For a concrete case take A=k(1→2→3,1→3), a the direct arrow 1→3 and B the Dynkin path after deleting it. Put W=(k→k→0) with the first arrow the identity, V=S₁⊕S₂, and S=S₃. Then Hom_B(W,V) is one dimensional, spanned by the projection onto S₁. One has e_W=2, one dimension coming from 2→3 and one from the direct arrow; ℓ_W=ℓ_V=1. The pullback on E_V has rank one: it retains the 1→3 component at the generator of W and kills the 2→3 component since W→V is zero at 2. Concretely a change of lifts at the vertex 3 gives no extra terms since both quotients vanish there. At m=n=t=u=1 formula (2) gives two active modules of the same vector (1,1,1) and Hom in the displayed direction zero. Both quotient types are used, and the target quotient is decomposable.

## A sufficient rank bound for arbitrary cross-Hom dimension

Put F=Hom_B(W,V) and choose a vector subspace U⊂E_V. Write D=ρ(F)U for the span of all its images in E_W. Suppose hom_B(W,S)=0 and

    t ≤ (e_W−dim D)m,
    n dim L ≤ u dim(ρ(L)U) for every subspace L⊂F.                    (3)

Then at some common finite amplification of m,n,t,u a general admissible source and a general admissible target have zero Hom. These are finite inequalities of integer dimension profiles for fixed W,V,U. In particular they bound forbidden rational pairs of slopes (t/m,u/n), independently of the multiplicities. The equal-ordinary-class condition again gives E-infinitude.

To prove the assertion consider maps F^n→D^u sending (f_b)_b to the u evaluations Σ_b ρ(f_b)v_{bc}, where v_{bc}∈U are chosen independently. Their matrix space consists of independent rectangular entries from the evaluation space at U. For K⊂F^n let L⊂F be the span of its coordinate projections. Its full image span is (ρ(L)U)^u and dim K≤n dim L. Conversely K=L^n attains the latter dimension and has the same image span. Thus the rectangular blow-up theorem used in [Claim 178](2026-11-27-080403-hom-minima-for-ordinary-extensions-across-a-socle-line.md) gives an injective amplified evaluation precisely under the second condition of (3). Choose the target's extension tuple to be those u evaluation columns at that amplification (they need not yet be admissible). Choose the source extension plane disjoint from D tensored with its multiplicity space, possible by the first condition. A compatible h must have zero image on the chosen target components, so each row of h vanishes by injectivity. The independent source components force its other endpoint map to be zero. This zero-kernel property is open in the full affine parameter product, where it meets both admissible opens. For F=0 the result holds directly.

On a repeated fixed quotient W with hom_B(W,S)=0 let R=End_B(W), E=E_W. For every right R-submodule D⊂E, E-finiteness and ℓ_W>0 force, provided R≠0,

    some nonzero L⊂R has
    dim L > min(ℓ_W,e_W−dim D) dim(DL).                               (4)

Apply (3) with V=W, U=D, m=n=1 and t=u=min(ℓ_W,e_W−dim D), and use the contrapositive. A proper faithful submodule for which (4) fails therefore gives equal-class orthogonal modules of a fixed slope in its repeated-quotient stratum. Submodules with nonzero annihilator satisfy (4) for the immediate reason that DL can vanish. In particular (4) need not resolve minimal faithful actions on E.

## Projective traces forbid a repeated quotient

Let X be any active brick isolated in its ordinary dimension vector, with W^m=X/IX and m≥2. Then no nonzero endomorphism of W factors through a B-projective. If X is faithful, the stronger conclusion is

    Hom_B(W,B)=0.

Indeed let t be its socle-line rank. A nonzero projective-factor ideal for W gives one for W^m. The rectangle description in the section “Faithful active bricks and ordinary projectives” of the [socle-line Hom note](2026-11-27-080403-hom-minima-for-ordinary-extensions-across-a-socle-line.md#faithful-active-bricks-and-ordinary-projectives) gives t=rank λ_{W^m}=mℓ_W. The scalar open-extension-orbit dimension formula gives

    1=m² dim End_B(W)+t²−(m e_W)t.

The right side is divisible by m², a contradiction. No indecomposability hypothesis on W enters. For faithful X the same source proves Hom_B(W^m,Be_l)=0 for l≠i. Every map W^m→Ae_i is zero: composing with all evaluations Ae_i→X detects each nonzero image by faithfulness, whereas Hom_A(W^m,X)=0 since W^m is a proper quotient of the brick X. In the sequence 0→S→Ae_i→Be_i→0 the connecting map Hom_B(W^m,Be_i)→Ext¹_A(W^m,S) is therefore injective. Its image is the space D of the projective rectangle from that source, with second factor of dimension mℓ_W>0. If D≠0 the same divisibility contradiction applies. This proves the faithful assertion. Field duality gives the corresponding obstruction for a repeated annihilator.

This last result excludes all nontrivial repetitions in a projectively detected quotient stratum of faithful isolated bricks, even when the quotient endomorphism algebras have arbitrarily large radicals. For an E-finite quotient-minimal counterexample the existing almost-all-faithful theorem applies this to all but finitely many bricks. The steps above do not force repetitions in the remaining strata.
