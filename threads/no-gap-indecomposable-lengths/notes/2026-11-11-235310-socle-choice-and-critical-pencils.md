# Socle-ideal choice and critical extension pencils

Date: 2026-11-11T23:53:10+09:00
Agent: Codex, constructing agent
Status: proved/agent for the constructions and obstructions below; not independently audited or owner-checked. No novelty claim.

## Purpose and conclusions

The [socle-ideal realization](2026-11-11-230925-socle-ideal-subspace-realization.md)
raises a possible extraction strategy: find a family with IM simple and
M/IM indecomposable. This note tests that strategy in the critical cases
not handled by the strict dimension inequalities of Claim 34.

Two points are established.

1. The commuting-loop algebra A(4,4,2) admits such a family with a fixed
   indecomposable quotient Q of length 15. In fact Ext¹(Q,S) is
   nonuniserial for a simple S, but Hom(S,Q) has dimension two. Thus the
   earlier Hom-separated detector obstruction does not exclude this
   canonical-socle construction.
2. For a distributive minimal-infinite hereditary algebra of affine D₅
   type, one socle ideal admits only four modules with IM≠0 and
   indecomposable M/IM. Another ideal in the same algebra admits an
   infinite family with an indecomposable quotient. A fixed arbitrary
   socle ideal cannot be assumed to expose an infinite rank-one family.

Even the successful pencils have persistent gaps in the lengths of their
images. Consequently neither finding a pencil nor removing the
Hom-separation requirement resolves numerical no-gap. Varying the quotient
types and controlling their actual lengths remain necessary for this route.

All modules are finite-dimensional left modules over an algebraically
closed field k of arbitrary characteristic. Products denote ordinary
composition. No classification of minimal-infinite algebras is used.

## 1. A fixed indecomposable quotient in the commuting-loop example

Let C=A(4,4,2), with loops α,γ and arrow β from the α-vertex to the
γ-vertex, subject to

    α⁴=γ⁴=0,       βα=γβ,       βα²=0.

Use the [graded family](../../multiplicative-basis-conceptual-proof/notes/2026-09-09-121030-bridge-two-graded-family.md)
of length 16. Its source spaces in degrees 2,3,4,5 have dimensions
2,3,2,1, and its target spaces in degrees 0,1,2,3 have dimensions
1,2,3,2. Only the last source-arm map depends on the parameter:

    k²→k,       (u,v)↦λu−v.

Let I=kα³ and S be the simple at the source vertex. For every λ,
IM_λ is exactly the one-dimensional space in source degree 5. Indeed
the three successive source-arm maps, restricted to source degree 2,
compose to the nonzero functional (u,v)↦λu−v.

Delete the source degree-5 space and its incoming map. This gives the
same graded quotient Q=M_λ/IM_λ for every λ, of length 15, killed by I.
It is indecomposable. Here is the part of the graded endomorphism
calculation that matters: the commuting square identifies the maps on
the two copies of H=k²; the incoming target arm forces their common
map to be diagonal in e₁,e₂. The first outgoing source-arm map has
kernel k(e₁+e₂+s), so its preservation forces both diagonal entries
and the action on s to be equal. All remaining arm maps then have the
same scalar. The deleted last map was not needed for this conclusion.
Thus End_gr(Q)=k. The finite-grading argument in the cited note implies
that its ordinary endomorphism ring is local.

More generally put any nonzero functional (a,b) on the deleted last
map. The resulting module M_[a:b] has IM_[a:b]=S and quotient Q.
A degree-zero isomorphism induces a scalar on Q and a scalar on S;
compatibility with the last map makes (a,b) and (a',b') proportional.
Conversely proportional functionals give isomorphic modules. Each
degree-zero endomorphism ring is k. The same finite-grading argument
shows that forgetting the grading preserves both indecomposability
and the distinction between these projective parameters. This gives
a projective-line family of pairwise nonisomorphic modules with the
same indecomposable quotient Q and canonical simple kernel IM.

The pair is not Hom-separated. In Q the two-dimensional source
degree-4 space is killed by both outgoing actions. In source degree 3
the kernels of the loop map and of β intersect trivially, and the
degree-2 loop map is injective. Hence

    dim Hom_C(S,Q)=2.

Moreover Ext¹_C(Q,S) is nonuniserial under End_C(Q). If it were
uniserial, its unit group would have only finitely many orbits on
nonzero extension classes: in a uniserial module over a finite-dimensional
local algebra, two generators of the same cyclic submodule differ by
a unit, and there are only finitely many submodules. Canonicality of
IM means an isomorphism of middle terms induces automorphisms of both
S and Q, so the displayed infinitely many middle terms give infinitely
many such extension orbits. This is a contradiction.

This does not conflict with the
[Hom-separated detector refutation](../../multiplicative-basis-conceptual-proof/notes/2026-09-09-121030-corrected-extension-detection-is-not-universal.md).
Its Hom(S,Q)=0 hypothesis is exactly what fails here. We do not assume
that C is minimal infinite or that C/I is representation-finite; those
assertions are not supplied by this construction.

## 2. A fixed socle ideal can hide all infinite rank-one families

Let A be the path algebra with vertices x,y,a,b,c,d and arrows

    x→a,       x→b,       x→y,       c→y,       d→y.

There are no paths of length two. The underlying tree is affine D₅.
For λ∈k define M_λ by putting k² at x,y, k at each other vertex,
and taking the arrow maps to be

    x→y: id,      x→a: p₁,      x→b: p₂,
    c→y: 1↦(1,1),             d→y: 1↦(1,λ).

The identity identifies the two central endomorphisms. The two
projections make that common endomorphism diagonal, and the vector
(1,1) makes it scalar. The last vector then distinguishes λ from μ
under any isomorphism. Consequently End_A(M_λ)=k, and these are
pairwise nonisomorphic faithful modules of length eight. Faithfulness
also follows directly because every vertex and arrow acts nontrivially
and every primitive corner has dimension at most one.

A is distributive. Every nonzero ideal contains an arrow: a nonzero
corner gives an arrow or a vertex, and every vertex has an incident
arrow. Killing the central arrow leaves two Dynkin A₃ components;
killing any other arrow leaves Dynkin D₅ and an isolated vertex.
The classical Dynkin reflection theorem therefore makes every proper
quotient representation-finite. Together with the explicit family,
this proves minimal representation infinity. These finite Dynkin facts
do not use Bongartz's covering or finiteness criterion.

Now fix I=k(x→y). Then B=A/I is the disjoint union of the two A₃ forks.
Every indecomposable B-module lies on one component and is thin; this
also follows by elementary simultaneous decomposition of two subspaces.
For Q on the right component, Q_x=0, so no extension by S_y can have
nonzero I-action. For Q on the left component, an extension by S_y is
specified solely by the map Q_x→k on the restored central arrow.
Thus

    F(Q)=H(Q)=Q_x,

up to the natural dual identifications, and dim Q_x≤1.

There are exactly four indecomposable left-component modules containing
x: the thin modules supported on x together with any subset of {a,b}.
Each permits exactly one nonzero rank-one extension up to isomorphism.
These four middle terms have lengths 2,3,3,4. In particular there are
only four A-modules with IM≠0 and indecomposable M/IM for this I.

The infinite family above instead has dim IM_λ=2 and a decomposable
quotient: its left fork splits into the two branch modules, and its
right sources c,d survive as two simple summands. This is a failure of
rank-one extraction for a fixed socle ideal in a genuine distributive
minimal-infinite algebra, not an artificially weighted matrix category.

## 3. Moving the ideal repairs extraction but not length coverage

In the same algebra choose I'=k(x→a). It acts on M_λ with simple image
S_a. For λ∉{0,1}, the quotient Q_λ=M_λ/I'M_λ is indecomposable:
its endomorphism at x=y must preserve the three distinct lines

    ker p₂=k(1,0),       k(1,1),       k(1,λ).

A linear endomorphism of k² preserving three distinct lines is scalar.
Thus End(Q_λ)=k. These quotients all have length seven. They are
isomorphic: an invertible linear transformation carrying one ordered
triple of distinct lines to another gives an isomorphism, with the
necessary scalar changes at b,c,d. Fix one such quotient Q.

Since Q_a=0 and a is a sink, Ext¹_A(Q,S_a) is the two-dimensional
space of functionals Q_x→k. The ideal-action map is an isomorphism,
and End(Q)=k acts by scalars. Thus this choice of ideal gives a genuine
critical pencil, with the numerical data

    ℓ=7,       f=2,       h=2,       d=1.

It is exactly on the boundary f²=4d of Claim 34.

Replacing Q by Q^r and the kernel by S_a^t gives the ordinary
two-arrow matrix problem with actual length 7r+t. Its indecomposable
dimension pairs are (r,r), (r+1,r), and (r,r+1), with simple boundary
cases. Hence this fixed pencil supplies only residues 0,1,7 modulo eight.
The ambient hereditary algebra has modules of the missing lengths,
but they require other quotient data. This is an actual-algebra
instance of the weighted affine obstruction, with kernel weight one.

Similarly, the explicit terminal-map pencil in Section 1 has weights
15 and 1. Any indecomposable produced solely from that two-arrow
construction has length in residues 0,1,15 modulo sixteen. The complete
[affine E₇ construction](2026-11-11-230104-independent-affine-e7-bridge-no-gap.md)
uses other quotient configurations to fill the remaining residues.

## Canonical implications and next attack

Do not infer that the earlier Hom-separated detector obstruction forbids
all simple-socle extension pencils. The commuting-loop example explicitly
admits one after removing Hom separation and retaining the intrinsic
kernel IM. Conversely, do not assume that an arbitrary socle ideal
admits an infinite pencil with an indecomposable quotient.

Even a successful choice of ideal and quotient leaves a length problem.
The next useful step is to control changes among quotient types using
actual short exact sequences over A/I, while preserving the relevant
extension data. Merely proving existence of one critical pencil would
not complete the campaign. No universal extraction statement is proved
or adopted as a fact here.

This is symbolic constructing-agent work. No computation, data output,
independent audit, manuscript edit, or new proof of full no-gap resulted.
