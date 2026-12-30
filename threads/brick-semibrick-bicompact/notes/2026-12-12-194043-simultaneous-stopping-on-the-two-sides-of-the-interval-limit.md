# Simultaneous stopping on the two sides of the interval limit

Date: 2026-12-12T19:40:43+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Work with the [exhaustion](2026-12-12-191553-building-the-interval-limit-by-extensions-and-radical-quotients.md)
and the [stopping tests](2026-12-12-193619-a-refinement-by-single-arrows-and-a-one-sided-stopping-test.md)
of Claim 92, with the conventions in those notes. Use the original
stages in R with admissible S/B, before inserting intermediate
algebras in the refinement. Each simple at such a stage restricts
to a relative simple over B. Signs + and − denote the t and f sides.

**Theorem.** One may choose cofinal stages at which both statements
hold at once.

* Every positive simple P has τ_S P restricting into t.
* Every negative simple N has τ_S⁻ N restricting into f.

On every exhaustion of the stated form infinitely many steps S⊂S'
have **both** tensor inputs nonsimple over S. More precisely S'/S
must infinitely often have a simple S-bimodule factor with negative
left simple and right simple dual to a positive one.

**Proof.** For a stage S with basic Cartan matrix C define

    c(S) = Σ_{i negative, j positive} C_ij.

The columns list the indecomposable projectives. For S⊂S' write
M for the nonnegative transition with columns the new simple classes
over S. Put a_j,b_j equal to the positive and negative multiplicities,
respectively, in column j. Let D₀ record the multiplicities in S'/S
of simple S-bimodules (column index for the dual of the right simple).
Restricting the regular bimodule gives

    M C' Mᵀ = C + D₀,             C'=C_{S'}.

Every new positive simple j has a_j≥1 and every negative one
has b_j≥1 by taking a simple quotient or submodule. If the
restriction is nonsimple, both a_j and b_j are positive. Indeed
every nonzero proper B-submodule is in f and every proper quotient
is in t. Thus

    c(S) + Σ_{i negative, j positive} (D₀)_ij
       = bᵀ C' a
       ≥ c(S') + Σ_j a_j b_j.

The diagonal terms do not occur in c(S') and C' has positive
diagonal. In particular c cannot increase when the indicated part
of D₀ vanishes, and drops strictly at every change of simple basis
in such a step. The minimum dimensions of simples tend to infinity
on an exhaustion. This proves the assertion about bimodule factors.
For an elementary step S'/S is a quotient of T⊗D U, so a contribution
there requires both inputs nonsimple.

Use now either of the one-sided extension tests whenever available.
If τ_S P fails its test we can take T=P, and if τ_S⁻ N fails its
test we can take U=N. The construction at the end of the cited
stopping note applies at each new stage. The indicated part of D₀
always vanishes in these choices. Therefore an infinite continuation
of this type would eventually have constant simple restrictions, up
to reordering. But on any inclusion the two numbers

    −θ[{}_B S],        θ[D(S_B)]

are positive and nonincreasing, by admissibility and the embeddings
into R on both sides. On a tail with constant simple restrictions,
a step using a positive simple T decreases the first by at least
θ[T], and one using a negative simple U decreases the second by at
least −θ[U]. Their sum would drop each time by a fixed positive
amount. Thus this process stops at a finite stage satisfying both
tests. Interleave these finite continuations with the cofinal sums
of tensor images as in Claim 92 to obtain the simultaneous assertion.
