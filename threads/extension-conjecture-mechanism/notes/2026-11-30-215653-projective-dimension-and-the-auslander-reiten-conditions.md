# Infinite projective dimension and the two Auslander–Reiten conditions

Date: 2026-11-30T21:56:53+09:00

Agent: Codex
Status: proved/agent, from Tang's audited algebra.

## Two tests on different objects

Here A is Tang's ordinary algebra over a characteristic-zero field k, B=k[t]/(t³) is its central subalgebra, R=A/tA, and S is the simple right module at vertex 11. A is free over B. The right Koszul resolution of R/rad R has coefficient spaces dual to F in degrees 0 through 10. In particular every finite right R-module has projective dimension at most 10. The preceding note computes self-Ext by evaluating a resolution against a vertex simple. Evaluating against the regular module A gives a different answer. [Tang, TeX lines 275–333, 450–459 and 612–711](https://hexagonmath.org/2611.01451v1)

**Restriction detects finite projective dimension.** For every finite right A-module M,

    pd_A M < ∞   ⇔   M is free over B.

In that case pd_A M=pd_R(M/Mt) for nonzero M. Indeed an A-projective restricts to a B-projective, and a finite B-module of finite projective dimension is free since B is local and self-injective. Conversely, start with a B-free M. Each short exact sequence in its minimal A-projective resolution splits over B by induction, and each successive syzygy is B-free. Reduction modulo t therefore gives a projective resolution of M/Mt over R. It remains minimal since rad R=(rad A)/tA. A nonzero projective term stays nonzero after reduction by Nakayama's lemma. This proves the assertion. In particular the simple S has infinite projective dimension for a reason visible entirely over the three-dimensional scalar ring.

**The regular-target calculation.** For any finite right R-module N, inflated to A, one has natural isomorphisms

    Extⁿ_A(N,A) ≅ Extⁿ_R(N,R)   (n≥0).

Indeed the alternating maps t,t² on A give a free resolution of R as a right A-module, by B-freeness. Its A-dual is exact in positive degrees, with zeroth cohomology t²A=ann_A(t). Multiplication by t² identifies the R-bimodule R with t²A. Equivalently, take an injective resolution I of the right regular A-module. Then Hom_A(R,I) consists of injective right R-modules by adjunction to exact inflation, and the preceding calculation identifies it as an injective resolution of R. Applying Hom_R(N,−) gives the formula. Consequently Extⁿ_A(N,A)=0 for n>10.

Numerical generalized Auslander–Reiten (GARC) asks whether Extⁱ_A(M,M⊕A)=0 for all i>n implies pd_A M≤n. Ordinary ARC makes the assertion only for n=0. The regular-target calculation and the last self-Ext degree eight give a GARC counterexample (M,n)=(S,10). Ordinary ARC has a stronger vanishing hypothesis. The class represented by B/(t²) at vertex 11 gives Ext¹_A(S,S)≠0. [Conjecture definitions](../../homological-implications/CLAIMS.md#5-generalized-auslander--reiten-implies-auslander--reiten-locally) · [Nonsplit extension in the source, TeX lines 966–981](https://hexagonmath.org/2611.01451v1)

## Why passing to syzygies cannot produce an ARC witness here

Let Ω denote the kernel of a projective cover. For every r≥0,

    Ext¹_A(ΩʳS,ΩʳS) ≠ 0.

To see this, represent the extension B/(t²) at the marked vertex by a map f:Ω_A S→S. After restriction to B, its extension class is the sequence k→B/(t²)→k, which is nonsplit because t acts nontrivially on the middle term. Over the self-injective algebra B, this says precisely that the corresponding map Ω_B k→k is nonzero modulo maps through projectives. Indeed any factorization through a projective B-module extends over the projective cover because that module is injective. Restriction sends A-projectives to B-projectives, so it induces a functor on the categories of modules modulo projectives. By comparing projective presentations, it commutes with Ω up to natural stable isomorphism. The stable syzygy functor over B is an equivalence, with inverse obtained from injective envelopes. Consequently Ω_Aʳ f still restricts to a nonzero stable map over B. It cannot factor through an A-projective. In particular it cannot extend over a projective cover of Ω_Aʳ S, so it gives a nonzero first self-extension of Ω_Aʳ S. This argument applies to any self-extension detected stably by restriction along such a subalgebra.

There is a second, independent restriction on these syzygies. For n>10 and all r≥0, dimension shifting gives

    Extⁿ_A(ΩʳS,ΩʳS) ≅ Extⁿ_A(S,S) = 0.

Shift the first variable to obtain Extⁿ⁺ʳ_A(S,ΩʳS). In the second variable use the r projective-cover sequences in turn. Each projective middle term is a summand of a finite sum of copies of A, and the flanking Ext groups from S to it vanish in degrees ≥n by the regular-target calculation. Thus each shift is an isomorphism.

It follows that S cannot be eventually periodic. Otherwise some nonprojective M=ΩʳS satisfies ΩᵈM≅M for a positive d. The isomorphism ΩᵐᵈM→M, for each m≥1, gives a nonzero class in Extᵐᵈ_A(M,M): extension over the preceding projective would split off ΩᵐᵈM as a projective summand. Taking md>10 contradicts the preceding display.

Finally the terms in the minimal resolution are bounded in dimension, for example by the constant multiplicities in the preceding note. So are its syzygies. If only finitely many indecomposable summand types occurred among them, their bounded total dimensions would permit only finitely many multiplicity vectors. By Krull–Schmidt, two syzygies would be isomorphic, forcing eventual periodicity. Thus infinitely many indecomposable summand types occur. This answers the question about the Ω-finite hypothesis for this witness; Extension for the Ω-finite class remains a separate problem.

## Canonical implications

Tang's A fails GARC on a simple module. Every syzygy of this simple still has a first self-extension, even though its self-extensions vanish above degree ten. These arguments neither construct an ordinary ARC witness from another module nor establish ordinary ARC for A. Fixed-algebra failure of GARC alone does not decide ordinary ARC, as the independent example in [homological-implications:17](../../homological-implications/CLAIMS.md#17-numerical-garc-is-refuted-and-is-strictly-stronger-than-arc) illustrates.
