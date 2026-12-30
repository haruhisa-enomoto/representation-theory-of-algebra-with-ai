# A hereditary Hom cycle that arrow gradings cannot remove

Date: 2026-09-13T16:49:11+09:00
Agent: /root
Status: proved/agent for the six-module construction and grading obstruction;
verified-computationally over GF(2) for the recorded larger Hom tables

## Why this source differs from the closed graded family

The graded ordering theorem in claim 110 closes its complete source
family. The following construction deliberately introduces a cycle of
nonzero Hom maps with no Ext in the same direction. Such a cycle
prevents a strict ordering by the highest nonzero Hom degree. Moreover,
the quiver here is a tree: changing arrow degrees cannot give the
cycle a nonzero total internal degree.

This is an obstruction to those ordering certificates, not evidence
that Boundedness is false and not an impossibility theorem for other
Euler-matrix arguments. The actual counterexample test is a tensor
square of the explicit larger source pool below.

## Six exceptional modules over a tree quiver

Over any field k, let H be the path algebra with vertices 0,...,5 and
arrows

    a:2→0, b:3→0, c:0→1, d:1→4, e:1→5.

There are no relations. H has dimension nineteen, six simple modules,
and global dimension one. Its underlying graph is affine D_5, but no
classification of affine representations is needed for the calculations
below. All modules are right modules with row-action matrices.

Put A=S_0, B=S_1, and let R have dimension one at every vertex with
every arrow acting by one. These are Hom-orthogonal exceptional modules.
Their only nonzero cross Ext groups are

    Ext¹(A,B)=Ext¹(B,R)=Ext¹(R,A)=k.                    (1)

Indeed, a map from either central simple into R is killed by an
outgoing arrow, while a map from R onto it is killed by incoming
arrows. End(R)=k because the underlying tree is connected and all its
arrow scalars are nonzero. For right representations of an acyclic
quiver the Euler formula is

    dim Hom(M,N)−dim Ext¹(M,N)
      = Σ_i dim M_i dim N_i − Σ_(i→j) dim M_i dim N_j.

It follows directly by applying Hom to the usual two-term projective
resolution of a quiver representation. Substitution gives (1), zero
self-Ext, and zero reverse cross Ext, over every field.

Let Y_AB,Y_BR,Y_RA be the nonsplit extensions with sequences

    0→B→Y_AB→A→0,
    0→R→Y_BR→B→0,
    0→A→Y_RA→R→0.                                    (2)

Explicitly, Y_AB is one-dimensional at vertices 0 and 1 with c=1.
Y_BR has dimension (1,2,1,1,1,1), with

    a=b=[1], c=[1,0], d=[1,0]^T, e=[1,1]^T.

Y_RA has dimension (2,1,1,1,1,1), with

    a=[1,0], b=[1,1], c=[1,0]^T, d=e=[1].

These matrices exhibit the submodules and quotients in (2). In Y_BR,
the two distinct outgoing functionals prevent a complementary central
simple; dually, the distinct incoming lines in Y_RA prevent a split
extension. The extensions are therefore nonzero representatives of
the one-dimensional spaces in (1).

Each middle term has endomorphism ring k. In general, an endomorphism
of a nonsplit extension of two Hom-orthogonal bricks acts by scalars
on its submodule and quotient; preservation of the nonzero extension
forces the scalars to agree. The Euler self-pairing of each sum of two
successive classes in (1) is one. Hence each middle term has zero
self-Ext and is exceptional.

The inclusions and quotients in (2) give a six-step cycle

    B → Y_AB → A → Y_RA → R → Y_BR → B.                (3)

Every displayed Hom space is one-dimensional, and Ext¹ in the same
direction is zero. For example, applying Hom(B,−) and Hom(−,A) to
the first sequence in (2), using the reverse Ext vanishing in (1),
gives the assertions for its two maps. The other four maps follow by
the cyclic permutation A→B→R→A.

Consequently the highest nonzero Hom degree on each edge of (3) is
zero. Inequalities d(X,Y)>φ_Y−φ_X would sum around (3) to 0>0.
This excludes the strict highest-Hom ordering for any pool containing
these six objects. Individually shifting the objects cannot repair it:
the changes of Hom degree telescope around the cycle.

## Why arrow gradings do not repair this cycle

Let Q be any finite tree quiver and assign arbitrary integer degrees
to its arrows. There are vertex weights λ_i with

    deg(i→j)=λ_j−λ_i.

Choose one vertex weight and solve recursively along the unique paths
in the underlying tree. Regrading the vector space at vertex i by
−λ_i makes every arrow degree zero.

A graded representation of this regraded quiver is a direct sum of
its internal-degree representations. If its underlying ungraded
module is indecomposable, only one such summand can occur. Thus every
graded lift of a fixed indecomposable is, after this vertex regrading,
concentrated in one degree, say b_X. Every nonzero Hom from X to Y
then has internal degree b_Y−b_X.

The sum of these degrees around any Hom cycle is zero. The same is
true of the cohomological degrees after individually shifting the
objects. It follows that no strict potential inequality formed from
a fixed linear combination of internal and cohomological Hom degrees
can hold on all edges of (3): its left side sums to zero, as does the
potential difference on the right.

This concerns arrow gradings with the primitive vertex idempotents in
degree zero and graded lifts of these modules. It does not exclude
unrelated reference categories, arbitrary fitting matrices, or a
different proof of Boundedness.

## The actual tensor-square test

The larger pool consists of all twenty-eight thin modules supported
on nonempty connected subtrees of this six-vertex tree, with all
supported arrow maps one, together with Y_BR and Y_RA. All thirty
are exceptional over every field: a thin connected-tree module has
End=k and Euler self-pairing |vertices|−|edges|=1; the other two were
checked above.

Over GF(2), QPA computed all 900 ordered-pair Hom and Ext¹ dimensions.
All higher Ext vanish by heredity. The complete unshifted tensor-square
graph has 900 vertices and 250,832 edges. A clique of size thirty-seven
would give an explicit basic self-orthogonal module over H⊗H, which
has thirty-six simples and global dimension two. Each word has End=k
by Künneth, so indecomposability is automatic. Pairwise nonisomorphism
would still be checked before promoting any witness.

At the original checkpoint that exact decision was unfinished. There was
no thirty-seven-module witness and no negative certificate yet. The
[computation record](../../../results/boundedness-counterexample/hereditary-hom-cycles.md)
contains the source presentations, finite completed comparisons, and
regeneration commands. Live process state is recorded separately in
`ACTIVE.md`, not treated as mathematical evidence.

Follow-up, 2026-09-13: the [short-tensor proof](2026-09-13-171252-short-tensor-bounds-and-a-cyclic-self-orthogonal-family.md)
now covers this pool through tensor length three with arbitrary shifts
over GF(2). The square search was interrupted after that proof, not
completed by the graph solver. The source construction and its
grading obstruction above are unchanged.

## Canonical implications

Universal Boundedness remains unresolved. The thirty-module tree-quiver
pool escapes the specific ordering mechanisms that closed the earlier
square-zero source. It is therefore a genuinely different test, but
failure of those certificates does not establish rank excess.
