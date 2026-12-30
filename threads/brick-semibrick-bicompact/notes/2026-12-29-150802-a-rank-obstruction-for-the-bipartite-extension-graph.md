# A necessary rank obstruction for the bipartite extension graph

Date: 2026-12-29T15:08:02+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use a sufficiently late finite stage S of the algebraically closed
minimum model. Let Γ be the bipartite graph on U_i,T_s with an
edge i−s when Ext¹_B(T_s,U_i)≠0. Each such extension space is
one-dimensional by the [socle bound for I_i](2026-12-29-141951-removing-every-positive-stage-simple.md), and the extensions
lift to S by the [comparison theorem](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md).
Write N,M for the two nilpotent matrices of the
[filtration theorem](2026-12-29-124702-filtrations-at-every-stage-and-inverse-matrices-of-the-two-tilting-faces.md).

Consider the quadratic form

    q(d,e)=Σ_i d_i² + Σ_s e_s² − Σ_{i−s} d_i e_s.

If it is not positive definite, choose a nonzero nonnegative
integral vector (d,e) of least sum with q(d,e)≤0. Such a vector
exists, since taking absolute values only decreases q and a
positive semidefinite rational form with nonzero kernel has a
nonzero rational kernel vector.

There are i,s in this support with **no edge** between them but
Hom_B(U_i,T_s)≠0 such that

    Σ_{l∼i, M_ls=0} e_l < d_i,      Σ_{j∼s, N_ji=0} d_j < e_s.     (1)

Consequently the sums on the complementary sets of direct
successors are strictly greater than d_i,e_s respectively. In
particular q is positive definite if either N or M is zero. The
same assertions hold on every induced subgraph with the sums
restricted to its vertices and the direct tests unchanged.

## Proof

Orient Γ from T_s to U_i. Two independent general representations
of dimension vector x=(d,e) admit no nonzero morphism. To verify
this consider the incidence of pairs and a morphism with fixed
vertex ranks r and projectivize the morphism. The projective rank
strata contribute dimension Σ_v(2x_v−r_v)r_v−1. For each arrow
v→w the intertwining condition on the two matrices imposes

    r_w x_v + r_v x_w − r_v r_w

independent linear conditions, by choosing rank normal forms.
Subtracting gives q(x)−q(x−r)−1<0 for each nonzero r≤x.
This proves the assertion by the finiteness of the rank lists.

Using fixed nonzero extension classes at the edges, the two
representations give ordinary extensions with middles X,Y of
⊕ T_s^{e_s} by ⊕ U_i^{d_i}. The equal-class test gives a nonzero
map X→Y. Its composite b from the negative subobject of X to
the positive quotient of Y is nonzero. Otherwise it would induce
an intertwiner by naturality of extension classes and the semibrick
property on each side, and if that were zero the map itself would
vanish since Hom_B(T_s,U_i)=0.

Write b in blocks as B_si tensored with a generator of Hom_B(U_i,T_s)
where this Hom is nonzero. It has dimension at most one by the
[opposite stage simple tests](2026-12-16-141633-filtrations-and-lifting-at-a-unit-column-of-the-induction-matrix.md).
Denote the edge matrices for X,Y by X_il and Y_js respectively.
Pushforward of the first extension along b and pullback of the
second along b are both zero, by the two factorizations through
their middles. The [direct joint tests](2026-12-29-135654-joint-pullback-needs-only-the-direct-arrow-test.md)
therefore imply

    B_si X_il=0       for every l∼i with M_ls=0,
    Y_js B_si=0       for every j∼s with N_ji=0.

Take a nonzero block B_si. The indicated joint row of X and joint
column of Y both have maximal rank by generality. Their failure
to be surjective and injective, respectively, proves (1). If i−s
were an edge these inequalities would imply e_s<d_i and d_i<e_s
by the zero diagonals. Finally decreasing a positive coordinate
of x by one gives strictly positive q by minimality. Thus the
total neighbour sum at each such vertex is at least twice its
coordinate. This proves the last inequalities.

In fact q(x)=0 and all the total neighbour sums used above equal
twice the coordinate. Indeed the sum at v is at least 2x_v−q(x)
by deleting one copy of v and integrality. Multiply by x_v and sum.
This gives −2q(x)≥−q(x)Σ_v x_v. The graph is simple, so a nonzero
vector with nonpositive q has total at least three. This proves
equality and hence the assertion on individual sums.
