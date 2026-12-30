# When uniform two-sided growth and a third fixed point are undecidable on four simples

Date: 2026-12-24T14:35:11+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [one extra vertex theorem](2026-12-24-142656-one-extra-vertex-for-the-four-tests-of-total-acyclicity.md)
with W=0. For any presentation of a unital associative k-algebra
B by finitely many generators and relations, let A be the algebra
of the [three-simple construction](2026-12-24-042029-three-simples-arbitrary-relations-and-failure-of-both-numerical-approximation-tests.md).
Write R for the resulting connected split basic **symmetric**
algebra. There are four simples and the eighth radical power is
zero. Use T,c,r,λ and the two common fixed points h₊,h₋ from
the one extra vertex theorem, in particular λ>r+1. Modules
are finite and projective-free unless specified otherwise.
Size |−| means dimension over k.

## 1. Three properties of the presentation

The following table holds over every field. All rows are
equivalences, and the third row allows the isomorphism
ΩM≃M on actual modules.

| Property of B | Property of R |
| --- | --- |
| B≠0 | Some nonzero module of possibly infinite dimension avoids c throughout its minimal complete resolution |
| The relations have matrices with arbitrarily small relative rank errors, in positive finite sizes | Normalized syzygy has a third fixed point on the closed profile slice |
| B has a nonzero finite-dimensional module | There exists a nonzero periodic module |

The first two rows follow by applying the two cited results in
succession, with the identity matrix used for 1 in the second.
Every additional fixed point has size factor 1, by the retraction
and the rate assertion in the three-simple construction. Equivalently
one can approximate a fixed profile by varying finite modules M
whose ratios |Ω^j M|/|M| approach 1 for every fixed integer j,
with convergence of the normalized profiles to the same limit
for all these shifts. Here nets suffice, and sequences suffice
over countable fields.

If the third input holds there is a totally acyclic complex
of finite projectives of period one over A. Induction gives
a minimal exact complex of the same period over R missing
Rc in every term. Its middle cokernel M has ΩM≃M and

    Extⁱ_R(M,T)=Extⁱ_R(T,M)=0        for every i>0.

Indeed the first groups test tops, and the second test the
socles occurring in the other direction in the complete
resolution. A periodic indecomposable can also be extracted,
possibly with a larger period, since Ω permutes the finitely
many indecomposable summands up to isomorphism.

If the third input fails, even arbitrarily long exact windows
of avoidance on finite modules are impossible. In particular
neither end of a nonzero complete minimal resolution can avoid
c eventually. Thus a(M),b(M)>0 for every nonzero M, by the
[one-socle formula](2026-12-24-134900-adding-loops-at-one-socle-gives-a-common-limit-for-syzygies.md).
Every finite orbit tends to h₊ forwards and h₋ backwards.
For every ordered pair M,N of nonzero modules the dimensions
of Extⁿ_R(M,N) divided by λⁿ tend to a strictly positive limit.
This excludes periodicity. Consequently the third input is
also equivalent to existence of a pair with eventual vanishing
of Ext, or with infinitely many vanishing positive degrees,
or to failure of the indicated convergence on finite orbits.

## 2. A uniform growth inequality

The **failure** of the second input is equivalent to the
following integer inequality for some m≥1 independent of M,

    |Ω^m M| + |Ω^{−m} M| ≥ r^m |M|                  for all M.       (1)

Indeed if the face ℱ in the one extra vertex theorem is zero
then a+b has strictly positive minimum on the compact slice.
The [two uniform limits](2026-12-24-135505-two-fixed-points-and-every-orbit-avoiding-one-vertex.md)
evaluated at DR give (1) for all sufficiently large m. If
ℱ≠0, evaluating (1) on a fixed profile there by continuity
would give 2≥r^m. Thus even the restriction of (1) to
indecomposables cannot hold, by additivity. Also the absence
of the extra fixed point is equivalent to the two convergence
statements on the **whole closed slice**, each away from
the opposite fixed point.

Over ℚ and each finite field the three rows are separately
undecidable even with the other two answers fixed in a way
allowing both outcomes, by the same property of the
three-simple construction. In particular among examples
where every nonzero finite orbit has both common limits
and every pair has exponentially large high extensions, it
is undecidable whether (1) holds for some m. Among examples
where the third fixed point exists it is undecidable whether
any nonzero finite periodic module exists. These are
effective reductions on tables, with a marked simple
and an integer r supplied when used in a test.

## 3. Exact windows without a complete finite example

In general all four tests in the one extra vertex theorem
increase strictly in strength even with W=0. This follows
by the [strict separations for total acyclicity](2026-12-24-040935-four-tests-for-totally-acyclic-complexes.md).
In the [examples with exponential window cost](2026-12-24-041203-uniform-exponential-growth-of-all-high-left-syzygies-in-the-cm-free-examples.md),
one obtains a symmetric algebra where for every b one can
avoid Rc in [−b,b] with a nonzero finite module. The least
size of such a module grows at least exponentially in b,
by the size comparisons in §3 of the one extra vertex
theorem. No single nonzero finite module works for all b.
The four-simple bound in §§1–2 is not asserted for this
last separation.
