# Highest Hom degree obstructs presilting in semibrick-generated categories

Date: 2026-09-08T17:30:26+09:00
Agent: codex; proof by /root/phantom_presilting, independently audited by /root
Status: proved/agent; publication novelty not checked.

## Exact abstract statement

Let C be a k-linear Hom-finite Krull--Schmidt triangulated category. Let
S_1,...,S_r be a finite family satisfying

1. Hom(S_i,S_j[q])=0 for q<0;
2. Hom(S_i,S_j)=0 for i!=j, and End(S_i) is a division ring;
3. for an integer D>0, Hom(S_i,S_j[q])=0 for q>D for every i,j;
4. Hom(S_i,S_j[D])!=0 for every ordered pair i,j.

Then thick(S_1,...,S_r) contains no nonzero presilting object.
More precisely, equip this thick category with the bounded length-heart
t-structure having the S_i as its simple objects. If 0!=Z has nonzero
cohomology precisely between its extreme degrees a<=b, then

    Hom(Z,Z[D+b-a])
      ~= Hom(H^a(Z),H^b(Z)[D]) != 0.

No formality, radical-square-zero condition, or degree-one vanishing is
required. The cohomology here is for the length heart just specified,
not the standard coherent-sheaf cohomology on an ambient variety.

## Proof

The S_i form a simple-minded collection in C'=thick(S_1,...,S_r).
Koenig--Yang's general version of their simple-minded-to-t-structure
proposition gives a bounded t-structure on C' whose heart H is a length
category with precisely these simple objects. The exact source is
arXiv:1203.5657v2, source/arxiv-source.tex, lines 1546--1563, especially
1554--1563. The statement explicitly allows an arbitrary Hom-finite
Krull--Schmidt triangulated category in place of D^b(mod Lambda).

First, by induction on composition lengths in both variables and the long
exact Hom sequences, hypothesis 3 implies

    Hom(A,B[q])=0 for A,B in H and q>D.

For nonzero A,B in H, choose a simple subobject S of A and a simple quotient
T of B. The long exact sequences and this vanishing give surjections

    Hom(A,B[D]) -> Hom(S,B[D]) -> Hom(S,T[D]).

The last term is nonzero by hypothesis 4. Consequently the first term is
nonzero. Notice that this argument uses a subobject in the source and a
quotient in the target; reversing these choices would not supply the
required surjections.

Finite truncation filtrations also give the general upper bound

    Hom(X,Y[q])=0 if q>D+b_Y-a_X,

where a_X is the lowest nonzero H-cohomology degree of X and b_Y is the
highest such degree of Y. Indeed, the filtration factors are H^i(X)[-i]
and H^j(Y)[-j], whose Hom in degree q is
Hom(H^i(X),H^j(Y)[q+i-j]); this vanishes when q>D+b_Y-a_X.

Now put N=D+b-a. In the triangle

    H^a(Z)[-a] -> Z -> tau_{>=a+1} Z -> H^a(Z)[-a+1],

both Hom(tau_{>=a+1} Z,Z[N]) and its next-degree term vanish by the preceding
bound. Therefore restriction gives an isomorphism

    Hom(Z,Z[N]) ~= Hom(H^a(Z)[-a],Z[N]).

Similarly, the truncation triangle ending in H^b(Z)[-b] gives an isomorphism

    Hom(H^a(Z)[-a],Z[N])
      ~= Hom(H^a(Z)[-a],H^b(Z)[-b][N])
      = Hom(H^a(Z),H^b(Z)[D]).

The two heart objects are nonzero, so the last group is nonzero. Since
N>=D>0, Z is not presilting.

## One-object corollary: all coconnective bricks

Let X be a nonzero object in a proper Hom-finite Krull--Schmidt triangulated
category, with End(X) a division ring and Hom(X,X[q])=0 for q<0. If X has
any positive self-Hom, then no nonzero object of thick(X) is presilting.
Take D to be the highest nonzero self-Hom degree and apply the theorem
with r=1.

In particular, if [X]=0 in a category with an Euler form, then X necessarily
has a positive self-Hom: otherwise its Euler characteristic would equal
dim_k End(X)>0. Therefore every coconnective brick of class zero has a thick
closure without nonzero presilting objects. This strengthens the existing
single-wall claim 45: formality and the special graded square-zero algebra
are unnecessary for that conclusion.

## Application to Mattoo's projected skyscraper sheaves

Use Mattoo's exact setting in arXiv:2510.26107v1, source file
Arxiv-10.29.25-Submission.tex, lines 98--156: X is the blowup of P^2 over C
at ten points satisfying the indicated generality assumptions, and
A=<O(-2F),O(-F),O(-D_1),...,O(-D_10),O>^perp is the specified phantom.
Let i:A->D^b(coh X) be its inclusion and put P_x=i^* k(x).

For all closed points x,y, the exact source computes:

    Hom(P_x,P_y[q])=0 for q<0 and q>4;
    Hom(P_x,P_y)= C if x=y, and 0 if x!=y;
    dim_C Hom(P_x,P_y[4])=60.

The self-profile appears at lines 364--407, with dimensions
1,14,92,139,60 in degrees 0,1,2,3,4. The distinct-point profile appears
at lines 414--420, with dimensions 13,92,139,60 in degrees 1,2,3,4.
The notation C[-j] in this source means cohomological degree j, as is
also clear from its ordinary skyscraper Ext calculation at line 372.

The top-degree term comes from a length-four chain in the exceptional
collection. Its position is E_1^{-4,8}; every possible outgoing differential
has zero target by the displayed support, and no incoming term exists.
The calculation is valid also at nongeneric closed points x of the fixed
surface: the generic-point assumption later in the paper concerns products
and deformation theory, not these pairwise Hom dimensions.

Thus every finite family of distinct P_x satisfies the theorem with D=4.
Its whole thick closure contains no nonzero presilting object, including
arbitrary cones, shifts, and direct summands, with no bound on their width.

The same conclusion holds for the thick subcategory generated by all P_x:
every object in that subcategory is already in the thick closure of some
finite subfamily, since taking cones, finite sums, shifts, and summands
uses only finitely many starting objects.

This is a substantive closure beyond the old single MXY wall cell: allowing
interactions among any number of distinct projected points does not open
the Boundedness construction.

## Application to Mattoo's projected curve families

For any fixed allowed integer n in Mattoo's curve construction, the pairwise
nonisomorphic projected curve objects P also satisfy the theorem with D=3.
The source profiles at lines 795--842 give End(P)=C, zero degree-zero Hom
between distinct choices, no negative Hom or Hom above 3, and top Hom
dimension 3n^2 for every ordered pair.

Consequently the thick subcategory generated by all these objects for that
fixed n has no nonzero presilting object. This statement keeps n fixed so
that the precise pairwise source calculation matches. No claim about mixed
n families, mixed point/curve families, or the whole phantom follows here.

## The projected points generate a proper subcategory

Let P be the thick subcategory generated by all projected skyscraper
sheaves, and let Q be Mattoo's strong generator of the phantom A.
Then Q does not belong to P, and P is a proper subcategory of A.

Indeed, if Q belonged to P, it would belong to the thick closure C of
finitely many distinct projected points. Since Q generates A, this would
force C=A. But the bounded length heart above gives K_0(C)=Z^r, where
r is the positive number of those points, whereas K_0(A)=0. This is a
contradiction. Thus the fact that the projected points detect objects
cannot be replaced by a claim that they classically generate the phantom.

## Canonical implications

The point construction is closed under arbitrary finite sums, shifts,
cones and summands, with no bound on the width or number of operations.
The same is true of each fixed-n projected curve family. The strong
generator Q lies outside the point-generated subcategory, and the whole
phantom is not excluded. Mixed curve families and constructions from Q
require separate analysis.

The one-object theorem removes the formality and square-zero hypotheses
from the existing MXY wall-object application. The older abstract
square-zero statement also allows unbounded graded algebras and retains
that separate scope.

These are obstructions to a Boundedness construction, not a proof of the
Boundedness Conjecture or of the absence of presilting objects in the
whole phantom. The lead checked the cited source statements, both
long-exact-sequence surjections, and the truncation degree bounds.
