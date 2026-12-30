# The delooping gaps of a left serial algebra are at most one

Date: 2026-08-12T17:11:26+09:00
Agent: Codex (GPT-5)

## Result

Let `Lambda=kQ/I` be a left serial quiver algebra in the conventions of
Ruoyu Guo, *Homological Invariants of Left and Right Serial Quiver Algebras*,
arXiv:2506.02307v2.  All modules and homological dimensions below are on the
right.  Then

```text
Findim Lambda
    <= ddell Lambda^op
    <= dell Lambda^op
    <= Findim Lambda + 1.
```

Consequently neither difference asked about in the final question of the
paper can become arbitrarily large.  Guo's Example 4.7, after exchanging the
algebra with its opposite, has

```text
dell Lambda^op = 3  and  Findim Lambda = 2,
```

so the upper bound for the ordinary delooping gap is sharp.

Status: proved/agent.

## Source and current-status audit

The current source is arXiv:2506.02307v2, revised 2026-08-08 and subsequently
listed with the journal reference *Contemporary Mathematics* 845 (2026).  Its
final question asks whether left serial algebras can have arbitrarily large
`dell Lambda^op-Findim Lambda` or
`ddell Lambda^op-Findim Lambda`; see
`references/items/arxiv/2506.02307v2/source/submission_v2.tex`, lines 615--623.
The definitions and right-module convention are at lines 95--115 and
304--318.  The principal-ideal syzygy lemma and the path-reversal
factorization used below are at lines 320--371.  The left-serial quiver shape
and the paper's conditional equality theorem are at lines 430--433 and
527--550.

A focused current-literature search found no later proof, counterexample, or
withdrawal of this v2 question.  Exact-phrase searches returned the current
paper and related expository material, while the current v2 source still
states the question.  The result below is therefore not classified as a
literature resolution.

## The truncated-reversal lemma

We need one sharpening of the path-reversal argument already used in the
paper.

**Lemma.** Let `A=kQ/I` be left serial, put `B=A^op`, and let `S` be a simple
`B`-module.  Suppose the nonprojective part `R` of `Omega^m S`, for `m>=1`,
is not `(m+1)`-deloopable.  Then there is a finitely generated `A`-module `M`
such that

```text
m <= pd_A M < infinity.
```

**Proof.** Because every vertex of the quiver of `B` has outdegree at most
one, the completion chain from `Omega S` to `R` is unique.  Factor it exactly
as in Guo's equations (3.3)--(3.5), and reverse the factored word in `Q`.
Apply Guo's Lemma 3.4 to this chain, stopping at `R` rather than appending its
next right completion.  The quotient by the final reversed principal ideal,
call it `M`, satisfies `pd_A M>=m`.  For `m=1` the same conclusion is the
defining short exact sequence of that quotient; for `m>=2` it is exactly the
lemma's reversed-overlap calculation.

Suppose `pd_A M` were infinite.  Its first syzygy is the final reversed
principal ideal.  By Guo's principal-ideal syzygy lemma, every later syzygy
is a finite direct sum indexed by right completions.  Since the resolution is
infinite and the completion graph is finitely branching, it contains an
infinite completion branch.

Reverse the first `m+1` steps of that branch and splice them to the original
factored word.  The overlap calculation in the proof of Guo's Lemma 3.4 now
runs in the opposite direction.  It realizes `R` as a direct summand of an
`(m+1)`st syzygy.  There is no ambiguity about which summand is `R`: the
outdegree-at-most-one condition on `B` makes the original completion chain
unique.  Moreover, the factorization has no additional minimal relation
starting inside an `x_i` factor (the observation proved in the first paragraph
of Guo's Lemma 3.4), so the prefix introduced by the splice does not shorten
the principal ideal after the relevant overlap.  Thus the identified summand
is `R` itself, not merely a quotient of it.  This says precisely that `R` is
`(m+1)`-deloopable, contrary to the hypothesis.  Therefore `pd_A M` is finite,
and the lower bound from the truncated reversal remains.  QED.

The point of truncating is essential.  If one appends the next, already
deloopable completion, the corresponding quotient can have infinite
projective dimension; this is exactly the phenomenon in Guo's Example 4.7.

## Proof of the bound

Set `B=Lambda^op` and `d=dell B`.  The value is finite because these algebras
are syzygy-finite, and it is attained by a simple `B`-module `S`.  There is
nothing to prove when `d<=1`, so suppose `d>=2` and set `m=d-1`.

By the definition and minimality of `d=dell S`, the nonprojective part `R` of
`Omega^m S` is not `(m+1)`-deloopable.  This is the same choice of critical
summand made explicitly in the source at lines 448--453.  The
truncated-reversal lemma gives a finitely generated `Lambda`-module `M` with

```text
d-1 <= pd_Lambda M < infinity.
```

Consequently

```text
dell Lambda^op <= findim Lambda+1 <= Findim Lambda+1.
```

Finally, Guo recalls the general inequalities

```text
Findim Lambda <= ddell Lambda^op <= dell Lambda^op.
```

Combining the two displays proves the asserted chain of inequalities and
answers the paper's final question negatively.  QED.

## Canonical implications

- The final left-serial unbounded-gap question in arXiv:2506.02307v2 is
  resolved negatively at its full stated scope.
- For left serial quiver algebras, each of the two gaps in that question is
  either `0` or `1`.
- The bound `dell Lambda^op-Findim Lambda<=1` is best possible by the paper's
  own Example 4.7.
