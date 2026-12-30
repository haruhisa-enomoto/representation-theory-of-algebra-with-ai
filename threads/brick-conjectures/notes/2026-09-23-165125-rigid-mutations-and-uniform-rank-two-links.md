# Rigid mutation coefficients and uniform rank-two links

Date: 2026-09-23T16:51:25+09:00
Agent: /root
Status: proved/agent

Let A be finite-dimensional over an algebraically closed field of
arbitrary characteristic. Use finite right modules. The
[rank-two theorem](2026-09-23-161823-cofinite-ordinary-rigidity-in-rank-two.md)
proves ordinary rigid-brick finiteness for at most two simple classes.
This note tests what its mechanism supplies in arbitrary rank.

## Uniformly finite rank-two reductions

Suppose A has n simple classes and exactly r nonrigid bricks, with
r finite. Let (U,P) be a basic support tau-rigid pair with n-2
indecomposable summands in total. Then the set of basic support
tau-tilting pairs containing (U,P) has at most

    2r+6                                                    (1)

members. Its mutation graph, retaining the fixed summands, is a finite
polygon. In particular, if every A-brick is rigid, each such polygon
has four, five or six vertices.

Here and below, nonrigid means Ext^1(B,B) is nonzero, not failure of
tau-rigidity. All assertions are about isomorphism classes.

To prove (1), first remove the projective part P by the corresponding
idempotent quotient. The surviving module category is a Serre
subcategory of mod A. Jasso reduction of U then gives a finite
algebra Gamma with exactly two simple classes and an exact fully
faithful functor

    mod Gamma -> mod A.                                    (2)

The rank is two because the Bongartz completion has one summand for
each remaining algebra simple, and the reduction removes those
corresponding to U. The support tau-tilting pairs containing (U,P)
correspond to all support tau-tilting Gamma-pairs, compatibly with
mutation.

The functor (2) preserves bricks and their distinct isomorphism
classes. It also takes a nonsplit self-extension to a nonsplit
self-extension: any splitting after applying (2) lifts by fullness.
Consequently Gamma has r_Gamma<=r nonrigid bricks. The rank-two
theorem makes Gamma brick-finite with at most 2r_Gamma+4 bricks.
Its proof identifies the bricks with the nonzero proper functorially
finite torsion classes. Thus Gamma has exactly two more support
tau-tilting objects than bricks, proving (1).

In the finite rank-two case the exchange graph is connected and
2-regular, hence a polygon. It has at least four vertices, from zero,
the whole category and the two simple-generated torsion classes.
This gives the last assertion when r=0. It does not assert that
the whole rank-n exchange graph is finite or connected.

## Coefficients at a rigid mutation are zero or one

The following assertion only needs brick-discreteness: finitely many
bricks of each fixed dimension. Cofinite ordinary rigidity implies
this property by openness of rigid module orbits.

Let a two-term simple-minded collection have positive module objects
D,S_1,...,S_p and shifted module objects U_1[1],...,U_q[1]. Suppose
D is rigid. Then its left mutation at D is obtained by the following
operations, whose coefficients are all zero or one:

1. Replace D by D[1].
2. For each S_i, either leave S_i unchanged, or replace it by the
   nonsplit extension 0->D->Y_i->S_i->0.
3. For each U_j[1], either leave it unchanged, or take the unique
   nonzero map U_j->D up to scalar. If this map is monic, replace
   U_j[1] by its cokernel; if epic, replace it by its kernel shifted
   by one.

Indeed, D and S_i are Hom-orthogonal bricks. A two-dimensional
Ext^1(S_i,D) would give a projective line of pairwise Hom-orthogonal
brick middle terms of one dimension, by the extension-pencil argument.
Hence

    dim Ext^1(S_i,D)<=1.

The canonical boundary morphism-pencil argument likewise gives

    dim Hom(U_j,D)<=1,

and every nonzero map U_j->D is monic or epic. Rigidity makes
Filt(D)=add(D). In Asai's simple-minded mutation formula, the minimal
left approximations of S_i[-1] and U_j therefore have targets
D raised to the respective dimensions of these two vector spaces.
This proves the displayed description. An isomorphism U_j->D is
excluded by the canonical cross-Hom vanishing, so the indicated
nonzero kernels or cokernels really are nonzero when they occur.
Right mutation has the dual description.

One dimension-decrease statement does survive in arbitrary rank.
Suppose V has the singleton positive label {B}, B is rigid, and its
unique lower mutation W is nonzero and again has a singleton
positive label {C}. There are no other positive objects to extend,
so C is a cokernel B/U_j for some nonzero proper submodule U_j.
Thus

    dim C < dim B.                                        (3)

Every consecutive downward path through such singleton-positive,
rigid vertices is finite. Its length is bounded by the starting
brick dimension. This is not a uniform bound on all such paths:
their starting dimensions may be unbounded, and paths can enter
vertices with several positive labels.

## Positive total dimension need not decrease

The stronger proposed measure, total positive dimension, fails even
in a representation-finite hereditary category. This elementary
boundary check is needed before trying to use (3) globally.

Take the quiver with arrows 1->0 and 2->0 and its path algebra.
Start from the ordinary simple collection {S_0,S_1,S_2}. All its
objects are rigid. Left mutation at S_0 gives

    {S_0[1],P_1,P_2},

where P_1 and P_2 are the two length-two projectives. This follows
from the two nonzero spaces Ext^1(S_1,S_0) and Ext^1(S_2,S_0), each
one-dimensional. Consequently the sum of positive dimension vectors
changes from

    dimvec S_0 + dimvec S_1 + dimvec S_2

to

    2 dimvec S_0 + dimvec S_1 + dimvec S_2.

It strictly increases under every linear weight that is positive on
ordinary simple dimensions. In particular, neither total positive
dimension nor any such fixed weighted dimension is a decreasing
quantity at all rigid mutations. This is a check on a proposed proof
mechanism, not a counterexample to any campaign conjecture.

## Checked sources and resulting route decision

Jasso, *Reduction of tau-tilting modules and torsion pairs*,
[arXiv:1302.2709v4](https://arxiv.org/abs/1302.2709v4), was checked in
`sections/main-results.tex`: lines 8--23 construct the quotient
endomorphism algebra, 147--203 establish the exact perpendicular
equivalence, and 495--537 give the support tau-tilting bijection and
mutation compatibility. Removing a prescribed projective part first
is the idempotent-quotient step above.

Asai, *Semibricks*,
[arXiv:1610.05860v5](https://arxiv.org/abs/1610.05860v5),
`arxiv-source.tex`, lines 2914--2960, supplies the exact mutation
formula. The fixed-dimension morphism and extension pencils were
proved in the linked rank-two note, the
[morphism-pencil proof](../../brick-semibrick-bicompact/notes/2026-09-05-115621-morphism-pencils-and-yoneda-injectivity.md),
and the
[extension-pencil proof](../../brick-semibrick-bicompact/notes/2026-08-11-031923-canonical-facets-and-extension-pencils.md).

The rank-two theorem therefore gives uniform local finiteness throughout
a putative higher-rank counterexample, and rigidity makes the relevant
mutation coefficients small. These facts have been proved, but there
is no global finiteness theorem here. In particular (3) cannot be
extended by summing positive labels, and finite rank-two polygons do
not supply a bound on their number. A successful continuation needs
to control the vertices with several labels, or extract additional
bricks from an infinite collection of locally finite reductions.

The generic-brick alternative was also rechecked at its existing
finite Hom witness. A fixed witness need not have infinitely many
finite rank-one realizations; the recorded Weyl example already
rules out that step. No use of a minimal witness eliminating that
obstruction has been established.

## Canonical implications

Strengthen the rank-two consequence in Claim 50 by (1), and retain
the mutation description and the failed dimension measure in the
active route record. The latter are proof-mechanism evidence rather
than additional claim-catalog entries. All eight full targets remain
unresolved. No computation or data output is used.
