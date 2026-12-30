# A single bipartite flow test for all semistable dimensions

Date: 2026-12-16T06:55:56+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Work over an algebraically closed field with a basic algebra A.
Use the [projective orbit and evaluation conventions](2026-12-16-065220-recovering-stable-modules-from-a-projective-base-change-orbit.md).
Let L be a minimal two-term presilting complex of full support
weight g=(p,−q) with p,q strictly positive on the two nonempty
parts I,J. Use projective classes in the indecomposable projective
basis and module vectors in the simple basis. Put

    W = category of finite g-semistable A-modules,
    Z₁,…,Z_t = its simple objects,
    C = Σ_i ℝ_{≥0} [Z_i].

A subpresentation will mean a two-term subcomplex with both
inclusions split as maps on projective terms.

## Statement

There is an integer m≥1 and a representative D in the projective
orbit of L^{⊕m} with the following property. Take the **ordinary
bipartite graph** on the individual projective copies, with an
edge for each nonzero entry of D. For a real vector d on the
original vertices the following are equivalent.

1. d∈C.
2. The graph admits nonnegative real edge weights with incident
   sum d_v at every copy of vertex v.
3. The transposed coefficient representation of D is semistable
   at (d_I,−d_J).

For integral d these are also equivalent to the existence of a
g-semistable A-module of dimension d, and the edge weights can
be taken integral. One and the same graph works for every d.
Every representative of every positive multiple has 1⇒2 and
1⇒3. We give a bound for a simultaneous choice in terms of two
silting completions.

There is a related integral description valid for any projective
class x. The conditions

    x[Z_i] ≥ 0         for i=1,…,t

are equivalent to x+a g being the class of a subpresentation
of L^{⊕b} for some a≥0 and b≥1 integral. This describes the
dual cone on the lattice up to translation by g.

## Subpresentations from the two completions

Write u₁,…,u_r for the classes of the distinct indecomposable
summands of L and g=Σ n_l u_l. Use the Bongartz completion and
the opposite completion. Denote their additional classes by
v₁,…,v_t and w₁,…,w_t respectively. We use the standard
[completion and semistable category pairings](2026-12-06-213112-nonnegative-hereditary-roots-on-presilting-rays.md#finiteness-for-real-and-isotropic-coefficients).
In the completion with maximum torsion class the extra simple
objects in the tilted heart are the modules Z_i, while in the
minimum one they are Z_i[1], after reordering. Indeed the maximum
torsion class is the nonnegative quotient test and the minimum is
the strict positive quotient test, with common reduction category
W. Equivalently, use the Bongartz projective–simple pairings and
the opposite version by duality. Thus t=n−r and

    u_l[Z_i]=0,      v_j[Z_i]=δ_ji,     w_j[Z_i]=−δ_ji.

Both completions use only the given signs by sign coherence and
full support of g. In the lattice write

    v_i + w_i = Σ_l c_li u_l.

For each i choose m_i≥1 large enough that m_i n_l≥c_li for
every l. Then y_i=m_i g−v_i is a nonnegative integral combination
in the minimum completion, with the single extra summand w_i.

The presilting differential V_i of class v_i occurs as a
subpresentation of L^{⊕m_i}, with quotient the presilting
differential Y_i of class y_i. To see this, the cokernel of
Y_i belongs to the minimum torsion class and hence to the
maximum one. Thus Hom(V_i,Y_i[1])=0 by the silting torsion test.
In common sign supports consider block differentials with first
diagonal block on the terms of V_i, second diagonal block on the
terms of Y_i, and lower left block zero. Take the two open orbits
on the diagonal. The map from this parameter space times the
projective change of bases group to all differentials of class
m_i g has surjective tangent map at the direct sum. The only
missing block is supplied by the off-diagonal base changes by
the Hom vanishing just proved. The map is therefore dominant,
so some such differential belongs to the open orbit of L^{⊕m_i}.
Transport the split inclusions of its first block back to L^{⊕m_i}.

If x[Z_i]≥0, the maximum completion expresses x integrally with
these coefficients at v_i and arbitrary integers at u_l. Adding
a large enough multiple of g makes the latter nonnegative too.
Take direct sums of the constructed subpresentations and the
individual summands of L to get the assertion about x. Conversely,
for every subpresentation the evaluation at Z_i is a quotient
of the full evaluation in both degrees. Its differential is
surjective, and hence its class evaluates nonnegatively at Z_i.
This proves the integral description.

## One graph

Take the direct sum of L with one block upper triangular choice
for each i as in the proof above. Thus m=1+Σ m_i suffices. For
each stable Z the transposed coefficient representation is
semistable at its signed dimension vector by invertibility of
evaluation. This proves 1⇒3 for arbitrary orbit representatives.
Invertibility also gives 1⇒2. Expand a nonzero determinant term
of the evaluation at Z, and count its matched scalar entries over
each graph edge. Take nonnegative combinations for general d.

Conversely, under either test, each connected block summand of the
displayed direct sum has net signed weight zero. For the
representation test use the direct summands and their complements.
In particular u_l[d]=0 for all l, from the separate summands in L.
The first diagonal block in the summand for i has no entries
from its negative projective copies to the other positive ones.
Thus its positive slots have at least as much total assigned
weight as its negative slots. Equivalently the transposed
coefficient representation on this first block is a quotient,
so semistability gives the same inequality v_i[d]≥0. It follows

    d = Σ_i v_i[d] [Z_i].

This proves both converses, integrality and the ordinary module
assertion. The proof uses the extra freedom of a projective base
change on the multiple when imposing all of the inequalities at
once. It does not give a universal choice among the trees for
one copy.

## Canonical implications

This adds the flow test and the integral subpresentation description
to Claim 84, without assuming E-finiteness elsewhere in the fan.
