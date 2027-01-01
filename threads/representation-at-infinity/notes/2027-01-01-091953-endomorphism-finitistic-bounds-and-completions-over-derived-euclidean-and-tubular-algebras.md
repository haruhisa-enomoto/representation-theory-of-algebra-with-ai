# Endomorphism finitistic bounds and completions over derived Euclidean and tubular algebras

Date: 2027-01-01T09:19:53+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional algebra with a k-linear
triangle equivalence

    Dᵇ(mod A) ≃ Dᵇ(ℋ)

where ℋ is one of

* representations of a Dynkin or Euclidean quiver over any k,
* coherent sheaves on a domestic or tubular weighted
  projective line over an algebraically closed k.

This includes tame concealed algebras, all iterated tilted
algebras of Euclidean type, and tubular algebras. The
following bound holds for all finite nonzero modules G
on **both** sides.

    findim End_A(G) ≤ (c+2) length_A(G) − 1.                      (1)

Here c is a constant of the equivalence. Use the maximum
of the 1-norms of the images of the simple classes in
K₀ under dimension vector, or under (rank,degree) in the
tubular case. For the domestic case use the Euclidean model.
In particular this gives decidability for each fixed algebra
with effective matrices and ground-field tests as in
[the acyclic quiver result](2027-01-01-090908-a-decision-dichotomy-for-endomorphism-algebras-over-acyclic-quivers.md).

For the Dynkin, Euclidean and domestic cases we have the
stronger completion result. Every finite list of modules
is contained in add U for a generator-cogenerator U with

    gl.dim End_A(U) ≤ 3.                                           (2)

This includes every finite-length module heart of a bounded
derived equivalence as above. In particular the heart need
not be the one obtained from a preprojective tilting module.
It also gives rep.dim A⊗ₖ k[x]/(x³) ≤ 4 by the
[cubic-variable theorem](../../corner-global-dimension/notes/2027-01-01-084605-prescribing-summands-at-representation-dimension-three-and-adjoining-a-cubic-variable.md).
We do not need a completion statement for tubular (1).

## The bound

Indecomposable modules have images Z[t] with Z indecomposable
in ℋ, by splitting cohomology in a hereditary category.
Sort the summands by shifts, since Hom can only increase
the shift. In the quiver case, at each shift use the
directed and regular classes of
[the acyclic result, §§2–3](2027-01-01-090908-a-decision-dichotomy-for-endomorphism-algebras-over-acyclic-quivers.md),
including the [division ring argument](2027-01-01-091558-prescribing-summands-of-auslander-generators-in-finite-and-euclidean-type.md)
if needed. In the tubular case sort at each shift by
increasing slope, including slope infinity. Each fixed slope
is a direct sum of abelian uniserial length categories.
Thus in both cases we have a triangular decomposition.
A directed label is a diagonal block of global dimension
zero up to multiplicity. In a uniserial block let M be
the corresponding sum and l its length there. Its
endomorphism algebra has little finitistic dimension
at most l+1. Indeed, taking kernels in that category
expresses every second syzygy as a sum of Hom(M,K) from
at most l indecomposable possibilities K. Each such K
embeds into a single indecomposable summand of M by
testing the simple socle. Counting the projective
dimensions along any finite minimal resolution proves
the bound, as in §3 of the acyclic result. For the other
side use the opposite length categories, with the same
argument.

The block lengths used here are bounded by the sums of
the indicated K₀ norms of the **individual** indecomposable
images. For a tube of bundles use rank and for torsion use
degree, since every simple torsion sheaf has positive
integral degree. The norm for each indecomposable is at
most c times its original module length, by expansion in
the original simple basis. Summing gives total length
at most c length_A(G). Each triangular joining costs
at most one more, by the minimal resolution argument in
§3 of the acyclic result. There are at most length_A(G)
blocks. This proves (1).

For the weighted line inputs see Chao Sun,
[Bounded t-structures on the bounded derived category of coherent sheaves over a weighted projective line](https://arxiv.org/abs/1708.05274v3),
source arxiv-source.tex lines 1032, 1048–1078, 1090–1105,
1175–1177, 1192–1199, 1234–1253 and 2177. These give the
field, hereditary and torsion facts, rank and degree,
canonical tilting equivalence, slope order, domestic
equivalence, tubular semistability and uniseriality, and
the inclusion of tubular algebras. Compare
[antigravity's triangular reduction for the Cartan determinant](../../cartan-determinant-counterexample/notes/2026-11-21-230600-tame-hereditary-and-tubular-endomorphism-positivity.md),
proved/agent. Here the hereditary shift order avoids the
need to analyze ray and coray components of a module heart.

## Almost every indecomposable lies in one shift

Now take ℋ=mod H for a connected Euclidean path algebra H.
The Dynkin case has only finitely many module isoclasses
of indecomposables, since each indecomposable of ℋ can
supply at most one shift in the heart. We identify mod A
with the image heart and use the notation of
[the hereditary completion](2027-01-01-091558-prescribing-summands-of-auslander-generators-in-finite-and-euclidean-type.md).

A has finite global dimension since the finitely many
images of its simple modules have a common upper bound on
degrees of nonzero Hom into their positive shifts. Hence
the images of its indecomposable projectives span K₀.
Some projective therefore has image P[h] with P of
nonzero defect. We can assume the defect is negative.
Indeed, for positive P, the corresponding injective has
image the Serre translate of P[h]. On a nonprojective
indecomposable P this is Q[h+1], with Q of the same
defect. To see this, the Serre functor is derived tensor
with DH by the usual duality on projectives. The degree-zero
cohomology on P is dual to Hom(P,H), zero for a nonprojective
indecomposable by hereditariness. The Euler relation
⟨P,δ⟩=−⟨δ,Q⟩ gives the defect assertion. Positive P is
indeed nonprojective since ⟨P,δ⟩ is negative. Dualizing on
both sides now gives a projective over the opposite algebra
with negative defect in the reversed quiver. At the end
(2) returns under duality.

For an indecomposable H-module Z put

    w(Z)=dimₖ Hom_H(P,Z).

Only finitely many Z have w(Z)=0, and among negatives
there are only finitely many Z with w(Z) below any
fixed bound. In each fixed regular tube the latter
finiteness also holds. Here are details. The linear
form ⟨P,−⟩ is positive on δ and bounds w from below
in the sense that w(Z)≥⟨P,Z⟩. Both signs of nonzero
defect have q=1 by reflection to a simple. Their vectors
therefore lie in finitely many classes modulo δ by positive
definiteness on the quotient lattice. Every vector gives
at most one indecomposable in those classes, since it
determines the killing step. For regulars, the regular
simples of q=0 have vectors positive multiples of the
primitive δ, and each successive uniserial layer in such
a tube also has this vector. There are only finitely many
regular simples of positive q. Indeed each has finite
reflection orbit and the sum of its orbit vectors is
proportional to δ. Distinct simples with vectors congruent
modulo δ would have positive Euler pairing, impossible.
The q-values are bounded here also over a nonclosed
field. For clarity, start with any one positive-q orbit.
The vectors from distinct orbits have pairwise zero
Euler pairings, by the vanishing of Hom and Ext between
them. Each orbit has a vector of positive q, and the
symmetrized form is positive definite modulo δ. Thus there
can be only finitely many such orbits, independently
of any bound on division rings. In each orbit the
successive layers of a uniserial follow the first-Ext
cycle. The sum of the vectors along each such cycle is
proportional to δ, since pairing the sum with itself
gives zero by the rank-one extension calculation. Hence
w goes to infinity with regular length in each tube.
This proves the stated finiteness assertions.

If Z[t] is an indecomposable in mod A and w(Z)>0 then t=h.
Indeed a nonzero map P[h]→Z[h] is a map from a projective
to the shift by h−t of a module, so h−t=0. Thus only
finitely many indecomposables of the heart have t≠h.

## Completion in the heart

Start with the prescribed list, all projectives and
injectives, the finitely many off-shift indecomposables
and all members Z[h] of the heart with w(Z)=0. Use
indecomposable summands. The following selections concern
only shift h and are restricted to objects in the heart.
Include an initial segment of the positives in their
source killing order through all required ones. For
regulars, in the finitely many tubes already represented,
include every Z[h] with w(Z) at most the maximum already
required there. This list is finite. Let R be the sum
of its underlying H-modules.

There is a constant b bounding dim Hom_H(N,R) on all
negative indecomposables N, by simultaneous sink
reflections as in the hereditary completion. Include
an initial segment of the negatives in the sink killing
order through all required negatives and all N[h] with

    w(N) ≤ b dim Hom_H(P,R).

This is again finite. Let U be the sum selected.

Take an omitted indecomposable target in mod A, necessarily
at shift h. Selected positive objects in shift h have no
maps to this target. Neither do any selected objects at
shifts greater than h. Choose the right add U approximation
from the remaining labels by bases of maps. It is epic
since U is a generator. In its kernel any indecomposable
off shift h is already in add U. For an indecomposable
summand Z[h] of the kernel there are no maps into the
source labels below shift h. Hence Z[h] embeds in a sum
of selected negatives and regulars in shift h, by a map
given by ordinary H-maps on that shift. The monomorphism
is in the heart. We use that applying Hom_H(P,−) to the
ordinary component maps gives a joint injection, by
applying Hom from the projective P[h].

Z cannot be positive by directional vanishing. If it is
regular it maps only to regulars in its own tube. The
kernels of the component H-maps are linearly ordered in
the regular category by uniseriality. One component
therefore already gives an injection on Hom from P,
since its kernel is the intersection of all the kernels.
This forces w(Z) within the selected range in that tube.
If Z is negative with a nonzero map into a selected
negative then the order includes it. Otherwise it maps
only into sums of R and the joint injection is preserved
using at most b components into R, by taking a basis of
component maps. Thus w(Z) lies in the selected negative
range. This proves the kernel belongs to add U. The
second syzygy argument gives (2).
