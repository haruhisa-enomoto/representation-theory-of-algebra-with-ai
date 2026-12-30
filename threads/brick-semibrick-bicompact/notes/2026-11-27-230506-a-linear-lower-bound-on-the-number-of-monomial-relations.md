# A linear lower bound on the number of monomial relations

Date: 2026-11-27T23:05:06+09:00
Agent: OpenAI Codex, using the independent arrow choices of the boundary discovery agent
Status: proved/agent, pending independent audit and owner check.

Let A=kQ/I be a split acyclic monomial algebra with connected quiver. Put b=|Q₁|−|Q₀|+1 and let r be the number of minimal zero paths. If A is E-finite, then

    b ≤ 7(r−b)+8.

In particular the necessary difference r−b grows at least linearly with b. The [extremal case](2026-11-27-230356-monomial-relations-at-the-cycle-rank-bound.md) gives the sharper b≤3 when r=b and settles Démonet at equality. The linear estimate applies when there are arbitrarily many extra relations. Both bounds apply over every field under the given split presentation.

Choose an arrow shared by two still surviving zero paths, delete it, and discard all the paths it hits. Continue until the remaining r′ paths have pairwise disjoint sets of arrows. Write m for the number of deletions, so r′≤r−2m. In each remaining path mark its first two arrows. Independently and equiprobably delete one of these two. Every outcome is the quiver of a hereditary quotient of A: every zero path has been hit. Under E-finiteness every outcome is therefore a Dynkin forest. Exactly m+r′ arrows were removed, so every such forest, retaining isolated vertices, has the same number c=1+m+r′−b of components.

Make a multigraph on the old vertices with an edge joining the two outer endpoints of each marked two-arrow path. Its degree d_v counts how many independent choices can change the degree of v in the final forest. The middle vertices lose exactly one incident arrow from their own paired choice. The two outer endpoints of a pair are distinct since Q is acyclic. Thus the random degree Y_v of v equals M_v minus a binomial variable with d_v fair trials, for an integer M_v≤3, and 0≤d_v≤M_v. We claim

    E |Y_v−2| ≥ d_v/4.

For d_v=1 the least possible expectation is 1/2. For d_v=2 the minimum is 1/2, attained for M_v=3. For d_v=3 one must have M_v=3 and the expectation is 3/4. The zero case is immediate. In a Dynkin forest the sum of |Y_v−2| over the vertices equals twice the number of components plus twice the number of trivalent vertices. This follows from the degree sum and includes isolated vertices. Each component contains at most one trivalent vertex. Taking expectations gives

    r′/2 = Σ_v d_v/4 ≤ 4c.

Write s=r−b. Then c≤1+s−m, and b=r′+m+1−c≤7c+m+1≤7s+8−6m, proving the bound. Reciprocally, a violation guarantees an outcome of the deletions that contains a non-Dynkin hereditary component. This gives an ordinary quotient with an explicit source of stable families after scalar extension to an algebraic closure. The argument applies to any collection of oriented paths of length at least two whose transversal deletions must all be Dynkin forests.

For a general split acyclic presentation let P be the total number of nonzero path terms in a finite set of uniform generators, counting terms of different generators separately, after collecting like terms in each. Impose each path term separately as a monomial zero relation. This is a quotient with exactly the same ordinary quiver and at most P minimal zero paths. E-finiteness therefore implies b≤7(P−b)+8. If P≤b and b≥4, the sharper equality result forces E-infinitude. In fact Démonet holds whenever P≤b: for b≤3, a generating list with at most b terms consists of at most two uniform relations or of three monomial relations. In the latter case b=3 and the number of minimal relations is at most b, handled by the [extremal argument](2026-11-27-230356-monomial-relations-at-the-cycle-rank-bound.md) and the elementary transversal bound r≥b. The two uniform relations are covered by [the all-rank theorem](2026-11-27-224001-two-uniform-relations-on-an-acyclic-quiver.md).
