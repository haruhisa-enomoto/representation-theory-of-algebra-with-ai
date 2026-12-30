# Shorter polytope proofs and the sharp nonsemisimple bound

Date: 2026-09-06T22:53:24+09:00
Agent: codex
Status: proved/agent; not independently reviewed or novelty-certified

The owner requested proof simplification before the approved manuscript
integration. This note replaces three proof routes with shorter arguments.
The third also strengthens the factorial equality result. No manuscript
file is changed at this checkpoint.

Throughout, b_A(M) counts actual brick chain filtrations, including the
one-step filtration when M is homogeneous. Module conventions are right
modules; the assertions transport to left modules by taking opposites.

## 1. A uniform proof of the integral-polytope counting lemma

Let d be a vector of nonnegative integers, and let P be an integral
polytope contained in the coordinate box [0,d], with vertices 0 and d.
The number of coordinatewise increasing edge paths from 0 to d is at most

    (sum_i d_i)! / product_i d_i!.

For each increasing edge [u,v], choose a linear functional theta whose
maximum on P is attained exactly on that edge. If P itself is a segment,
theta=0 is allowed. Replace the edge by a coordinate unit-step path:
take v_i-u_i copies of e_i, placing the steps with theta(e_i)>0 first,
those with theta(e_i)=0 next, and those with theta(e_i)<0 last. Fix an
order within these groups once for each edge.

Since theta(v-u)=0, every partial sum of these step values is nonnegative.
Indeed, before the negative steps this is immediate; during the negative
steps the partial sum is the negative of the sum of the remaining steps.
Thus every intermediate point x satisfies theta(x)>=theta(u). Every
vertex of P other than u and v has strictly smaller theta-value. A proper
intermediate point is different from the endpoints, so the replacement
path meets no other vertex of P.

Concatenate these fixed replacements along an increasing edge path.
The polytope vertices visited by the resulting unit-step path recover
the original edge path, proving injectivity. There are exactly the
displayed multinomial number of unit-step paths. When d=0, both sets
consist of the empty path.

This proof needs neither a normal-cone dimension argument nor a
perturbation. It also treats edges on coordinate axes and
lower-dimensional polytopes without separate cases. The key is that
weak inequality along the replacement path suffices to avoid all other
vertices; it is unnecessary to force intermediate points outside P.

## 2. Complete torsion chains give the filtration-edge correspondence

Let A be tau-tilting finite over any field. Use the submodule polytope
P(M) in the basis of simple classes. Ringel's complete-chain theorem and
the Newton-polytope contraction theorem give a shorter proof of the
correspondence in Claim 24.

Every brick chain extends to a complete brick chain, and complete brick
chains correspond to maximal chains of torsion classes. These chains
are finite here. Evaluating their torsion parts on M and deleting
repetitions gives the unique filtration induced by the complete brick
chain. Conversely, a given filtration is this induced filtration for
any complete refinement of its type.

For precision, if T'<T is a cover with label B, then
T'=T intersect left-perp(B). Ringel's homogeneous-factor construction
applied to X=t_T(M) gives a submodule X' in T' with X/X' in Filt(B).
The vanishing Hom(T',Filt(B))=0 implies X'=t_T'(M). Thus consecutive
nonrepeated torsion parts have homogeneous quotients with the cover
labels, exactly as required.

The contraction theorem identifies the torsion-class Hasse quiver,
after identifying equal torsion parts, with the oriented edge graph of
P(M). Consequently each nonconstant step of an evaluated maximal chain
is an increasing edge. Conversely, an increasing edge lifts to a
torsion-class cover; extend that cover to a maximal chain and evaluate
on M. This proves both directions for individual consecutive pairs.

A vertex class determines its submodule uniquely: if distinct U,V had
the same vertex class x, then

    2x = [U intersect V] + [U+V]

would express x as the midpoint of two distinct points of P(M). Therefore
actual filtrations inject into increasing edge paths. The assertion does
not say that an arbitrary whole edge path lifts to a maximal torsion
chain; the length-four Nakayama example in the preceding note still
shows that surjectivity can fail.

### Exact literature inputs

- C. M. Ringel, *Brick chain filtrations*, Sections 11.1 and 11.2,
  together with the torsion-part formula in Section 2.2 and the
  homogeneous-factor construction in Section 6.1. Local source:
  `references/items/arxiv/2411.18427v4/source/bricks5.tex`, lines
  1592–1655 for complete chains and their induced filtrations,
  and 289–293 for the torsion-part formula.
- T. Aoki, A. Higashitani, O. Iyama, R. Kase, and Y. Mizuno,
  *Fans and polytopes in tilting theory I: Foundations*,
  *Compositio Mathematica*, to appear. Section 5.3, theorem labelled
  `normal fan is coarsening`, especially part (c). Local source:
  `references/items/arxiv/2203.15213v4/source/arxiv-source.tex`,
  lines 3370–3428. Its hypothesis is g-finiteness, equivalent here to
  tau-tilting finiteness; its vertex assignment is the torsion part.

The previous independent audit records the field and side checks:
[audit](2026-09-06-215011-multinomial-bound-independent-audit.md).

## 3. Deleting arrows increases the multiplicity-free filtration count

Assume k is algebraically closed and M is multiplicity-free. By Morita
equivalence work over a basic bound quiver algebra. Each nonzero vertex
space of M is one-dimensional. Let G have these vertices and the arrows
whose maps on M are nonzero. It is acyclic: a directed cycle of nonzero
scalar maps would have nonzero iterates of arbitrary length, contrary
to nilpotence of the radical.

Submodules of M correspond to subsets closed under these arrows. Hence
its filtrations correspond to ordered partitions of the vertices whose
initial unions are closed under arrows. A nonzero homogeneous factor
must itself be a brick, since all its simple multiplicities are at most
one. The endomorphisms of a factor are scalars constant on each connected
component of its nonzero-arrow graph. It is therefore a brick exactly
when this graph is connected. Distinct factors have disjoint simple
supports, so the required forward Hom-vanishing is automatic.

It follows that b_A(M)=f(G), where f(G) counts ordered partitions into
nonempty blocks such that:

1. each block induces a connected underlying undirected graph;
2. each arrow between different blocks points from a later block to an
   earlier block.

This is the graph form of the description in
[the multiplicity-free note](2026-09-05-113811-multiplicity-free-order-cones-and-brick-coarsenings.md).

**Arrow-deletion lemma.** For every arrow e:x->y of a finite acyclic
directed graph G, one has f(G)<=f(G-e).

Proof. Given an admissible ordered partition for G, keep it unchanged
if its blocks remain connected after deleting e. Otherwise precisely
one block disconnects, and it splits into two connected components C_x
and C_y containing x and y. Replace this block by the consecutive blocks
C_x,C_y, in that order. No remaining arrow joins these components.
All arrows to other blocks still satisfy the ordering condition, so the
result is an admissible partition for G-e.

The map is injective. In an unchanged image the block of x occurs at
or after the block of y. In a split image it occurs strictly before the
block of y. Thus the two kinds of image are disjoint; a split image is
recovered by merging the consecutive blocks containing x and y. This
also covers parallel arrows, since deleting an arrow parallel to a
remaining one cannot disconnect a block. QED.

This is a comparison of graph counts. We do not claim that replacing
one arrow map by zero preserves the relations of the original algebra.
The proof requires no such assertion.

## 4. A sharp bound for nonsemisimple modules

**Theorem.** Let A be a tau-tilting-finite finite-dimensional algebra
over an algebraically closed field, and let M be nonsemisimple of length
m>=2. Then

    b_A(M) <= m!/2 + (m-1)!.

This bound is attained for every m>=2. For multiplicity-free M, the
inequality holds without assuming tau-tilting finiteness.

Proof. If a simple multiplicity is at least two, the multinomial bound
gives b_A(M)<=m!/2. Otherwise use the graph G above. Nonsemisimplicity
means G has at least one arrow. Delete all but one arrow. By the
arrow-deletion lemma, f(G) is at most the count for one arrow x->y
and m-2 isolated vertices.

In this graph an admissible partition either consists of singleton
blocks with y before x, giving m!/2 possibilities, or has the single
nonsingleton block {x,y}, giving (m-1)! possibilities. This proves the
inequality.

For sharpness, take the linearly oriented Dynkin quiver A_m and the
representation with dimension one at each vertex, one arrow acting as
the identity, and every other arrow acting as zero. Its nonzero-arrow
graph has exactly one arrow, so its count equals the bound. The algebra
is representation-finite. The module is the direct sum of a nonsplit
length-two module and m-2 pairwise nonisomorphic simple modules with
disjoint supports. QED.

The sharpness witnesses are decomposable when m>=3. Thus this is the
optimal universal bound for nonsemisimple modules, not a determination
of the optimal bound for indecomposables.

For m>=3 the displayed bound is strictly smaller than m!. Combined
with the repeated-multiplicity estimate and the count m! for a sum of
m distinct simples, this immediately proves the existing equality
criterion: b_A(M)=m! exactly for multiplicity-free semisimple M.
For m=2 a nonsplit extension of distinct simples can also attain 2!.

## Canonical implications

- Claim 23 gains the sharp nonsemisimple bound over algebraically closed
  fields. Its existing multinomial bound retains its arbitrary-field
  scope.
- Claim 24 is unchanged; Section 2 supplies a shorter proof of its
  filtration-edge input.
- The prospective manuscript can replace the normal-cone argument,
  the per-step torsion-class construction, and the factorial-equality
  case analysis by these proofs. Integration remains pending.
- No computation or external independent review is claimed. The new
  counting lemma and arrow-deletion argument are explicit agent proofs.
