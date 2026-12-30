# Uniform cost and shifts for resolutions by the moving list

Date: 2026-12-27T09:59:57+09:00
Agent: OpenAI Codex, codex-semibrick-20261227
Status: proved/agent. Pending owner check.

The [moving list](2026-12-20-074803-selecting-labels-by-length-and-absolute-weight.md)
generates the composition lattice. We bound the total cost of the
terms needed for each label, including multiplicities before
cancellation. The same construction expresses the label by triangles
in the ordinary bounded derived category. The bound uses only the
widths of the two orders on the labels.

## Statement

Let A be a finite-dimensional algebra over any field. Take a torsion
pair (t,f) of finite modules strictly separated by a real weight θ,
positive on nonzero t and negative on nonzero f. A positive label
is a nonzero member of t with all proper submodules in f. A negative
label is a nonzero member of f with all proper quotients in t.
Order negatives by embedding, positives by reverse surjection.
Within one sign every nonzero map is respectively monic or epic,
by applying the definitions to its image. In particular the labels
are bricks and antichains are semibricks.

Suppose the two widths are finite, with sum w. This holds with w≤2n
for E-finite A of rank n by [Claim 9](../CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction).
In the minimum model of Claim 71 we apply the bound on the tails
only, as explained below.

Fix a positive additive length d on modules and write p(X)=|θ[X]|
on either side of the pair. For a label X put

    D(X) = least d of a strict successor,
    W(X) = least p of a strict predecessor,
    I(X) = [p(X)/D(X), W(X)/d(X)].

Use infinity for an empty minimum. There are finitely many labels
of bounded d, since at each fixed ordinary composition length they
form two antichains. Even without the width bound, existing
successors and predecessors
have attained minima by discreteness of the bounded composition
vectors. A strict predecessor has smaller d and larger p.
For a negative embedding this follows by taking the quotient in t,
and for a positive surjection by taking the kernel in f.

For r>0 retain the labels Λ with r∈I(X), and put

    c(X) = max(p(X), r d(X)),         a(X) = p(X)+r d(X).

Off the finite positive endpoints of the individual intervals
(collectively a countable set under the finite-width hypothesis),
Λ consists of two antichains. Indeed for a strict predecessor X
of Y one has W(Y)/d(Y)≤p(X)/D(X).

For every label X there is a finite iterated extension in the
triangulated sense of objects Y_j[s_j] with

    Y_j∈Λ,    |s_j|≤w,    c(Y_j)≤c(X),    Σ_j a(Y_j)≤16^w a(X).    (1)

Here the assertion is that the object obtained is X in Dᵇ(mod A).
In particular [X]=Σ_j (−1)^{s_j}[Y_j]. The estimate controls the
sum for any nonnegative function H on objects which is invariant
under shifts and subadditive on triangles. In particular

    sup_X H(X)/a(X) ≤ 16^w sup_{Y∈Λ} H(Y)/a(Y),                    (2)

where X ranges over all labels. This applies to the absolute value
of a linear form on classes and to total graded Hom dimension out
of any fixed perfect complex.

## Two operations

We recall the [nearest partner argument](2026-12-20-105500-integral-exchanges-of-comparable-labels-at-equal-cost.md)
in the generality used here. Every t-object is filtered by positive
labels, by taking a shortest nonzero t-submodule and repeating on
the quotient. Use the dual filtration in f.

For positive X let Y be a successor of least d and choose Y↠X.
The kernel T is a negative label. Indeed T∈f, and a nonzero proper
f-quotient of T would give by pushout a shorter t-object mapping
onto X with that kernel. A positive label submodule of this object
maps nontrivially to X and hence onto it. An isomorphism would
split off the nonzero kernel as a summand in t, impossible.
Thus there would be a strictly shorter successor.

For positive X let Y instead be a predecessor of least p and choose
X↠Y. Again the kernel T∈f is a negative label. Otherwise take
a first negative factor U⊊T with T/U∈f. The last positive factor
in a filtration of X/U is a proper quotient of X of weight at most
p(X)+p(U)<p(Y), impossible. Dualize both arguments for negative X.

At an unretained X exactly one of the following operations applies.
Replace X by its two children Y,T using that short exact sequence.

* If r D(X)<p(X), take the least-d successor Y. Then
  p(Y)+p(T)=p(X), d(Y)=D(X)=d(X)+d(T).
* If W(X)<r d(X), take the least-p predecessor Y. Then
  d(Y)+d(T)=d(X), p(Y)=W(X)=p(X)+p(T).

Call these the p and d operations respectively, according to the
quantity split additively. Both children have strictly smaller c.
The recursion terminates by finiteness at bounded d. Even without
that finiteness the values of c at bounded cost form a finite set,
since the composition vectors in question are bounded.

For a d operation X is an ordinary extension of the children. For
a p operation X is obtained by a triangle from Y and a shift of T,
by +1 for X positive and −1 for X negative.

## The total cost

On any root-to-leaf path mark the following subintervals of [0,1]
at the internal vertices X.

    p operation     [r d(X)/p(X), r D(X)/p(X)]
    d operation     [p(X)/(r d(X)), W(X)/(r d(X))]

For a given operation these intervals have overlap multiplicity at
most w away from endpoints, even on paths which change operations.
In fact the intervals for comparable labels of the same sign have
disjoint interiors. In the first line a strict successor has
d≥D(X) and smaller p. In the second a strict predecessor has
p≥W(X) and smaller d.

For either operation, writing the interval as [u,v], the inflation
of total a at the vertex is

    (a(Y)+a(T))/a(X) = 1 + 2(v−u)/(1+u) ≤ ((1+v)/(1+u))².

Integrating 2/(1+x) over the marked intervals bounds the logarithm
of the product of inflations on any path by 4w log 2. The ratio
of total leaf cost to root cost is at most the largest such product.
Indeed at each vertex its ratio is the local inflation times the
weighted average of the child ratios, with weights proportional to
the child costs. This proves the estimate including all branches.

## The shifts

On a path mark the last vertex of each consecutive run of p
operations. After such a vertex X, if there is a further p operation,
the next vertex is a d operation with cost at most r D(X). Hence
every later p vertex Z satisfies d(Z)<D(X) and p(Z)<p(X), by
strict decrease of c. Thus the marked vertices of either sign
are incomparable. There are at most w runs. In a run, only passage
to T changes the shift, and it also changes the sign. The changes
alternate, so a run contributes at most one in absolute value.
The d operations contribute none. This proves (1) by substituting
the triangles from the leaves upwards.

## Tails and weight neighborhoods

In the [minimum model](../CLAIMS.md#95-a-simple-epimorphic-target-from-operators-on-long-labels)
one has w≤2n−2 on the long labels by
[Claim 126 and its width argument](2026-12-20-074803-selecting-labels-by-length-and-absolute-weight.md#a-moving-list-generating-the-integral-lattice).
Take ε>0 small enough that p<ε implies this length threshold.
All of (1) holds with w=2n−2 for labels with c<ε, since all
the nodes remain in that range. Minima may still be computed
among all labels. This distinction avoids a width hypothesis on
the exterior labels in the minimum model.

In particular in the [quantitative transfer test](2026-12-20-052134-quantitative-transfer-on-a-neighborhood-defined-by-all-labels.md)
one can use at most 2n−2 label inequalities up to a constant
factor, uniformly as r tends to zero. Use d equal to ordinary
dimension and the same cube of radius δ in the weight space.
Let L_r impose the cube and |x[Y]|≤p(Y)+r d(Y) just for Y∈Λ.
For small r off the endpoints,

    K_r ⊆ L_r ⊆ (4·16^{2n−2}) K_r.                                 (3)

Indeed by Claim 126 the retained labels are long and their count
is at most 2n−2. The first inclusion follows from the definition
of K_r. For the other, all labels of p≥ε have bounded d since p
tends to zero on the tails. For each of their finitely many vectors
choose one representative. Each has a finite D by the existence of
successors. For small r every such representative requires a p
operation, and the product of their finitely many inflation factors
is at most two.

Apply the recursion for linear forms, replacing any label of p≥ε
by the representative of its class before deciding what to do.
Only identities on classes are used here. The cost still decreases
strictly on each step to the two children, so no representative
can occur twice on a path. On the remaining internal vertices,
which all have p<ε, the marked intervals have the same overlap
bound as before, since the proof uses just comparability and
distinctness. Thus total leaf cost is at most 2·16^{2n−2} times
the initial a, including for labels of small p but very large d.
This gives (3) since a≤2(p/2+r d). In particular the family L_r
can be rescaled by a fixed constant before using the stage estimates.
The estimate on the sum of the costs does not bound the number of
terms independently of r.
