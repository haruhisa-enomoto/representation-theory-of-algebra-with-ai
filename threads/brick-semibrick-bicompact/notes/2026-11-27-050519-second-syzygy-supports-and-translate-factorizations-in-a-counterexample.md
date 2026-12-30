# A finite bimodule factorization test for Demonet

Date: 2026-11-27T05:05:19+09:00

Agent: Codex, homological-obstruction discovery agent

Status: proved/agent, pending independent audit and owner check.

We use the [quadratic translate-Hom estimate](2026-11-27-050519-quadratic-translate-hom-and-rank-loss-of-projective-presentations.md).

Work over an arbitrary field, with A finite-dimensional basic. D denotes vector-space duality. Fix any projective A-bimodule resolution of the diagonal through degree 2, with all terms finite:

    P₂ → P₁ → P₀ → A → 0.

Set Uᵢ = DA ⊗ₐ Pᵢ and d:U₂→U₁ the induced map. This single bimodule map controls maps into the Auslander–Reiten translate that factor through injectives. More precisely, write I(X,τX) for their span. Whenever d factors as U₂→L→U₁, one has for every finite X

    dim I(X,τX) ≤ dim Homₐ(X,L ⊗ₐ X).                            (1)

If L admits a right-A-split bimodule embedding into H and H has a finite filtration by twisted regular bimodules A_σ whose automorphisms preserve the isomorphism classes of the simple modules, then Demonet holds for A. The hypotheses also suffice for Aᵒᵖ in place of A, by duality. Taking L=H suffices. In particular for a given finite list of such twists there is an explicit sufficient finite linear algebra test:

    d ∈ Σσ span{ v u : u: U₂→A_σ, v:A_σ→U₁ bimodule maps }.       (2)

The test needs no bound on the global dimension and no Euler positivity hypothesis. It includes the hereditary case by the zero differential when a length-one diagonal resolution exists. I do not know a new named nonhereditary class satisfying it. The failure test below explains why the scope matters.

## Proof of (1)

The bimodule resolution splits as right A-modules, including its augmentation, so Qᵢ=Pᵢ⊗ₐX form a projective A-resolution of X through degree 2. Put ν=DA⊗ₐ−. Its restriction on projectives is the equivalence to injectives. The module Z=ker(νQ₁→νQ₀) contains the ordinary minimal translate τX as a direct summand. Indeed, a nonminimal projective resolution decomposes over the finite-dimensional algebra into a minimal one and contractible projective terms; in the kernel only additional injective summands can occur. Fix an inclusion τX→Z for this splitting. For an indecomposable injective νP and any map νP→Z, its composite into νQ₁ corresponds under the equivalence to a map P→Q₁ killed by Q₁→Q₀. Projectivity lifts this to Q₂. Consequently each injective factor X→νP→τX, after composing with τX→νQ₁, belongs to the image of

    Hom(X,νQ₂) → Hom(X,νQ₁).

These sum to I(X,τX), and the inclusion into νQ₁ induces an injection on Hom out of X. Since this displayed map factors through Hom(X,L⊗ₐX), (1) follows. This proof does not suppose that arbitrary maps out of X to a quotient lift. One may take L=im(d)=DA⊗ₐΩ²_{Aᵉ}A because the original resolution splits on the left as well. More generally factoring d through L avoids having to split the module of syzygies after tensoring with X.

## Bounding the one-simple projective generators

Suppose A is E-finite. Each brick B is stable at some integral weight. Any simple-class-preserving algebra automorphism preserves that weight and sends B to another stable brick of the same ordinary class. If the twist were different, the two Hom spaces would be zero, contradicting the equal-class Hom test for E-finiteness. Thus every such twist fixes B up to isomorphism. It preserves the full wide category Filt(B), hence also fixes its unique indecomposable projective Y=P_B. By Claim 153, Ext¹(Y,Y)=0, so AR duality gives Hom(Y,τY)=I(Y,τY). All the filtration factors of H are projective as right modules. Tensoring with Y is exact on its filtration, and the assumed right-split embedding persists. If r is the filtration length, (1) and left exactness give

    dim Hom(Y,τY) ≤ r dim End(Y).

The quadratic translate estimate from quadratic-tau-defect.md gives a_A>0 with dim End(X)+dim Hom(X,τX)≥a_A(dim X)² for every X. If Y has B-filtration length m, then dim Y=m dim B and dim End(Y)=m dim End(B). Therefore every brick satisfies

    a_A m (dim B) e(B) ≤ 1+r,   e(B)=dim B/dim End(B).

This bounds all brick dimensions. E-finiteness gives finitely many per ordinary dimension vector over every field, so brick-finiteness follows. Alternatively Claim 153 gives a sequence Y with dim End(Y)/dim Y→0 if brick-finiteness fails, directly contradicting the quadratic bound.

## An explicit obstruction to applying the test universally

For the split basic algebra k(1→2→3)/(the path of length two), use the standard minimal bimodule resolution of the monomial quadratic relation, equivalently its Koszul resolution (the only chain of length two is the forbidden path and there are no chains of length three). On evaluation at S₁ its resolution is the minimal P₃→P₂→P₁→S₁. Thus d⊗S₁ is I₃→I₂ and has image S₂: I₃ is the length-two extension with top S₂, socle S₃, and I₂ has socle S₂. For any proposed H above, H⊗S₁ is filtered entirely by S₁. If the factorization existed, the image of d⊗S₁ would be a subquotient of H⊗S₁ and would have only S₁ composition factors. This is impossible. In fact this excludes every projective bimodule resolution for this A: evaluation yields another projective resolution of S₁, which splits as the minimal one and contractible terms, so its induced map νQ₂→νQ₁ still has an S₂ composition factor in its image. This algebra is representation-finite, and is an explicit false negative. The obstruction applies to any i and j≠i for which the image of νd₂ in a minimal resolution of Sᵢ contains Sⱼ.

## Ordinary syzygy sizes in a counterexample

Over every field, for any module X with Ext¹(X,X)=0 the translate Hom dimension equals the rank of the restriction

    Hom(P₁,X) → Hom(Ω²X,X)

for the minimal projective resolution. Indeed its kernel is Hom(ΩX,X), and rigidity makes this kernel the image of Hom(P₀,X); the presentation description identifies the quotient dimension with dim Hom(X,τX). Thus dim Hom(X,τX)≤(dim X)(dim Ω²X), and the dual inequality uses Ω⁻²X. In a counterexample the one-simple projective generators Y have dim End(Y)=o((dim Y)²), so both Ω²Y and Ω⁻²Y have dimension at least a fixed positive multiple of dim Y. A class on which the minimum second syzygy or cosyzygy dimension is o(dim Y) for the high-dimensional, free-over-End, ordinary rigid indecomposables consequently satisfies Demonet. Syzygy finiteness alone only bounds the list of possible indecomposable summands and does not control their multiplicities.

## A second finite test, using only resolutions of ordinary simples

For Sᵢ simple let H⁺_{ji}=[Ω²Sᵢ:Sⱼ] and H⁻_{ji}=[Ω⁻²Sᵢ:Sⱼ], using minimal resolutions. In a counterexample over any field there must be nonempty vertex sets T,S,U satisfying all the following conditions. In the list p→q means e_q A e_p≠0 and includes p=q.

1. T and S are disjoint subsets of U. Every h∈U has t→h and h→s for some t∈T and s∈S.
2. Some H⁺_{si} with s∈S, i∈U is positive, and some H⁻_{tj} with t∈T, j∈U is positive.

Consequently the absence of any such triple proves Demonet for A. All inputs are computable from the algebra and resolutions of its ordinary simples; there is no enumeration of bricks. In particular this proves Demonet whenever there is one fixed simple S₀ such that every Ω²Sᵢ and every Ω⁻²Sᵢ has only S₀ composition factors (zero is allowed). This criterion does not assume the second syzygies of arbitrary modules are semisimple. More generally one checks all disjoint top and socle supports, permitting different simple labels on different modules.

Here is the stronger quantitative statement supplying the test. For the sequence Y=P_B of Claim 153 let N=dim Y, xᵢ=[Y:Sᵢ]/N, tᵢ=[top Y:Sᵢ]/N, sᵢ=[soc Y:Sᵢ]/N, and hᵢ=dim End(Sᵢ). On a subsequence all these coordinates converge (write x,t,s also for the limits). U,T,S are their positive supports. All three limit vectors are nonzero: the projective cover and injective envelope bound N above by a constant times the size of the top and the socle respectively. Their coordinatewise bounds give (1) of the list except disjointness, which follows from

    Σᵢ hᵢ tᵢ sᵢ ≤ dim End(Y)/N² → 0.

Indeed Hom(top Y,soc Y) embeds in End(Y). A composition series and the horseshoe construction give [Ω²Y:Sⱼ]≤Σᵢ H⁺_{ji}[Y:Sᵢ]. At each short exact sequence the horseshoe kernel is an extension of the two kernels and the minimal syzygy is its direct summand, so cancellations do not harm this inequality. The same holds dually. Applying a composition series to Hom(Ω²Y,Y) gives an upper bound Σⱼ [Ω²Y:Sⱼ] dim Hom(Sⱼ,Y). The preceding translate lower bounds, and their dual, now give an algebra-dependent constant a>0 with

    Σᵢⱼ H⁺_{ji} hⱼ xᵢ sⱼ ≥ a,       Σᵢⱼ H⁻_{ji} hⱼ xᵢ tⱼ ≥ a

in the limit. This proves (2) including positive normalized proportions, over every field. Qualitative support intersections without the lower bounds also follow directly on unnormalized Y from mixed non-τ-rigidity and the two Hom filtration bounds.

As a small check for the three-vertex algebra above, H⁺ has only the entry (3,1), H⁻ only (1,3). Therefore 1∈T and 3∈S. The only nonidentity path starting at 1 stops at 2, so 2∈S; the only nonidentity path ending at 3 starts at 2, so 2∈T. This contradicts disjointness. Thus the simple-resolution test proves the conclusion on the explicit false negative of the bimodule factorization test. Neither test is asserted necessary for E-finite algebras to be brick-finite.
