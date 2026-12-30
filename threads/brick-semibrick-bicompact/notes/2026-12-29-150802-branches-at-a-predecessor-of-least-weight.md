# Branches at a predecessor of least weight

Date: 2026-12-29T15:08:02+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use the minimum model, with t,f strictly separated by θ, and
p(X)=|θ[X]|. Fix a sufficiently long negative label U and put
r=p(U). Consider the list of all negative labels V such that

    U embeds properly in V, and every proper negative sublabel
    of V has p at least r.                                         (1)

Thus U is a predecessor of least weight, allowing ties. In the
weight procedure these are new minimal negatives after passing
r, restricted to those containing the specified U. We do not
assume that the two upper torsion classes at this event differ
by a cover. All the labels used in the equal-class tests below
belong to 𝒦 by cutoff or sign.

## The two semibricks at an event

For each such V take any embedding and put Q_V=V/U. These are
positive labels by [the nearest partner argument](2026-12-20-105500-integral-exchanges-of-comparable-labels-at-equal-cost.md).
In fact no nonzero proper submodule L of V has p(L)<r. Otherwise
a negative sublabel of L in a filtration in f would violate (1).
The inverse image of a proper t-submodule of V/U would therefore
give a contradiction. We have

    hom(U,V)=hom(V,Q_V)=ext¹(Q_V,U)=1,    hom(U,Q_V)≤1.            (2)

Indeed all embeddings have isomorphic cokernel by the equal-class
test on positive labels. A pencil of independent monomorphisms
would give on the projective line a sequence
0→U⊗O(−1)→V⊗O→Q_V⊗O(a)→0 for an integer a, by the
[pencil argument](2026-12-29-135725-finite-chains-of-new-exact-simples-after-one-mutation.md).
Thus [U]=a[Q_V], with a positive by dimension and negative by
weight. This proves hom(U,V)=1. Consequently the class η_V of
the sequence induces an injection Hom(U,Q_V)→Ext¹(U,U)
by pullback. The [mixed-products test](2026-12-20-050812-independent-entries-in-the-trace-pairing-of-two-bricks.md)
gives extension dimension one, the bound on hom(U,Q_V), and
injectivity of pushout to Ext¹(Q_V,Q_V). Equivalently one may use
the same argument as for [the shortest compatible successor](2026-12-29-124702-orthogonal-lists-and-the-shortest-compatible-successor.md).
The latter injectivity implies hom(V,Q_V)=1.

The V form a semibrick by (1), and the Q_V form a semibrick as
well. Indeed a nonzero Q_V→Q_W for distinct V,W pulls η_W back
to a nonsplit extension since Hom(Q_V,W)=0. This gives a map
V→W restricting to a nonzero multiple of the identity on U,
which is impossible.

There are at most three such V. Apply the
[four-line argument](2026-12-29-120841-bricks-after-removing-a-full-negative-trace.md)
to their orthogonal Q_V and the η_V. Its hypotheses are exactly
the two mixed injectivities just obtained and simultaneous
infinitesimal trace injectivity on the semibrick of Q_V.
In particular after choosing one least-weight predecessor for
every long negative, the resulting forest has at most three
children at each sufficiently long vertex.

## When a quotient has no cheaper predecessor

The following condition on an individual branch will be useful.

    Q_V has no proper positive-label quotient of p<r.             (3)

This holds if V has the least p among negative labels of
dimension at most |V|. Indeed a proper epimorphism Q_V→P with
p(P)<r has nonzero kernel K∈f of p(K)=p(P)−p(Q_V)<p(V).
A negative factor of K is shorter than V and has strictly
smaller p. The same argument shows that any nonzero submodule
A⊊Q_V with p(A)<p(V) contradicts (3). Use the positive label
quotient of Q_V/A from a filtration in t.

## Two branches

Take distinct V₁,V₂ on the list and put Q_i=Q_(V_i). Push the
embeddings of U into V₁,V₂ out against each other, forming

    E = (V₁⊕V₂)/{(u,−u):u∈U}.

Thus we have sequences

    0 → U → E → Q₁⊕Q₂ → 0,
    0 → V_i → E → Q_j → 0           for {i,j}={1,2}.

The first class has components η_i. Their pullbacks from U
are jointly injective by the same infinitesimal trace argument
as for the four-line test. Hence hom(U,E)=1 and E is a brick,
since any endomorphism is determined by restriction to U by
Hom(Q_i,E)=0. To check this vanishing, a map Q_i→E projects
to a scalar in Q_i and zero in Q_j. The scalar must be zero
since η_i is nonsplit, and Hom(Q_i,U)=0.

Both other sequences are nonsplit. Thus E is in t or f according
as p(Q₁)+p(Q₂) is greater or less than r, with equality impossible
by [the mixed sign test](2026-12-16-094454-simultaneous-gaps-in-size-and-weight-and-nesting-of-largest-stages.md).

If E∈t, then E is a positive label. Indeed a nonzero proper
t-submodule A would project onto each Q_j, since V_i∈f. Thus
each V_i surjects onto C=E/A∈t. Its kernel K_i is nonzero
since V_i∈f, and proper since C≠0. But

    p(K_i)=p(V_i)+p(C)<p(V_i)+p(E)=p(Q_j)<r,

contrary to (1). This proves the assertion unconditionally.

If E∈f and is not a negative label, there is a nonzero proper
kernel K of a nonzero f-quotient of E, of p(K)<p(E). Its maps to
both Q_i are monic, since each V_j maps nontrivially to the
quotient by the signs of Q_i and hence monically by negativity.
Thus each Q_i has a nonzero proper submodule of p<p(E)<p(V_i).
In particular E is negative if at least one of the Q_i satisfies
(3).

More precisely, under (3) on just one of the two branches, the
least p of a strict predecessor of E is

    min(p(V₁),p(V₂))          if E∈f,
    min(p(Q₁),p(Q₂))          if E∈t.

For the first assertion, a smaller-p negative sublabel Y would
embed into both Q_i. A zero projection would put Y inside V_j,
impossible by (1) and p(Y)<p(V_j). A non-monic projection
onto Q_i would have nonzero kernel of p(Y)+p(Q_i)<r inside
V_j, again impossible. This contradicts (3). For the second,
a positive quotient P with p(P)<min(p(Q₁),p(Q₂)) would receive
a nonzero map from each V_i, since it cannot be a quotient of
Q_j alone by the p inequality. Each map must be monic since a
nonzero kernel would have p(V_i)+p(P)<r. Thus the nonzero
kernel K of E→P embeds into both Q_i and satisfies

    p(K)=p(P)−p(E)<p(V_i)         for both i,

again impossible by (3). In either case the displayed minimum
is attained by the canonical maps.
