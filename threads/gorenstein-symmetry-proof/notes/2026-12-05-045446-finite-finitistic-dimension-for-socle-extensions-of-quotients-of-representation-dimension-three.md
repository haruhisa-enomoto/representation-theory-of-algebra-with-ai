# Elementary socle extensions of algebras of representation dimension at most three

Date: 2026-12-05T04:54:46+09:00
Agent: Codex subagent relation_orbits
Status: proved/agent

Let A be a finite-dimensional algebra over a field and I a two-sided ideal. Write B=A/I. If (rad A)I=0 and there is a fixed finite right B-module M such that every finite right B-module Y admits an exact sequence

    0 → M₁ → M₀ → Y → 0,             M₀,M₁ ∈ add(M),

then the right little finitistic dimension of A is at most 2+ψ_A(M), where M is inflated to A and ψ_A is the right Igusa–Todorov function. In particular this applies if repdim B≤3. If also I(rad A)=0 and repdim B≤3, both little finitistic dimensions of A are finite and A satisfies Gorenstein symmetry. No Frobenius condition is needed for this assertion.

Indeed, take a minimal projective cover P→X of a finite right A-module of finite positive projective dimension. Its kernel Y lies in P(rad A), and YI=0. Thus Y is a B-module of finite A-projective dimension. Inflation preserves the displayed short exact sequence. The Igusa–Todorov inequality gives pd_A Y≤1+ψ_A(M₁⊕M₀)≤1+ψ_A(M); the last inequality uses invariance of ψ under positive finite multiplicities and its monotonicity on direct summands. Since pd_A X=1+pd_A Y, this proves the estimate. In the representation-dimension-three case take an Auslander generator M for B. Auslander's approximation criterion supplies the displayed sequence for every indecomposable Y, hence for every finite Y by summing. Duality gives repdim Bᵒᵖ=repdim B, and the opposite estimate uses DM as a left A-module.

For the last implication, suppose n=id(_A A) is finite. All finite right injectives then have projective dimension at most n. In an injective resolution of A_A, each successive finite cosyzygy Kₘ has finite projective dimension, by the short exact sequences. If f is the right little finitistic dimension, choose m>f. The Yoneda class of 0→A→J⁰→⋯→Jᵐ⁻¹→Kₘ→0 lies in Extᵐ_A(Kₘ,A)=0. The triangle from the truncated resolution therefore makes A a direct summand in the derived category of the bounded complex J⁰→⋯→Jᵐ⁻¹. The right regular module has finite injective dimension. The reverse orientation follows by opposites. Equality when both are finite is the classical equality of the two finite regular self-injective dimensions.

The same argument works if B=eFe is any idempotent corner of a finite-dimensional algebra F of representation dimension at most three. For each right B-module Y take Z=Y⊗_B eF. Multiplication identifies Ze with Y. If M is an Auslander generator of F, apply the exact functor (−)e to the two-term add(M) resolution of Z. This gives the displayed presentation over B using Me. This conclusion uses an exact functor onto the objects of mod B. Inflation from an arbitrary quotient F↠B alone does not furnish such presentations over B.

For the original incomplete-orbit problem, every Frobenius donor B admitting an asymmetric elementary extension must consequently have repdim B≥4. If the donor is itself a corner of a finite-dimensional algebra of representation dimension at most three, it is excluded by the same proof, regardless of repdim B.

The approximation criterion appears in Erdmann–Holm–Iyama–Schröer, *Radical embeddings and representation dimension*, Lemma 2.1, with the n=3 specialization. The repository version is `references/items/arxiv/math-0210362v1/source/arxiv-source.tex`, starting at line 299. [Versioned article](https://arxiv.org/abs/math/0210362v1).

The inequality and the two monotonicity properties used above are Theorem 0.4 and Lemma 0.3(b,c) of Igusa–Todorov, *On the finitistic global dimension conjecture for Artin algebras*. Their Corollary 0.7 uses the analogous first-syzygy argument when the radical cube is zero. [Authors' manuscript](https://people.brandeis.edu/~igusa/Papers/findimV1.pdf).
