# Approximations of modules of length three and the continuum hypothesis

Date: 2027-01-01T10:10:13+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. A question about the three-arrow Kronecker algebra

Over ℂ consider the quiver with two vertices and three parallel arrows
from the first to the second. Use only finite-dimensional modules. Write
add for closure under finite sums, summands and isomorphisms. A left
C-approximation of X is a map X→C₀ with C₀ in C through which every map
from X to a member of C factors.

**Can one partition the indecomposables of length two into three classes
so that each class has a member B with the following property?**

* Every indecomposable of length three having B as a quotient has a
  left approximation by the additive closure of the class.

The answer is **yes exactly under CH**. The same partition works for
the dual question concerning submodules and right approximations.
One may even require the three chosen members to be the representations
with arrow lists (1,0,0), (0,1,0), (0,0,1), respectively. The partition
is on isomorphism classes. All indecomposables of length two in this
example are bricks, mutually Hom-orthogonal.

Here is another statement for which the approximations are required
on **every finite module**. For i=1,2,3 write Pᵢ for the modules on
which every nonzero linear combination of the two arrows other than i
is injective. Can the length-two indecomposables be covered by three
classes Sᵢ such that each

    add(Pᵢ ∪ Sᵢ)

is covariantly finite in the entire module category? Again the answer
is CH. One may simultaneously require contravariant finiteness of the
three dual enlargements, using surjectivity. These are two different
enlargements of the same Sᵢ.

For the local commutative algebra ℂ[x,y,z]/(x,y,z)², the first question
with the simple added to each approximating category has the same
answer. In fact the simple may be omitted for the indicated length-three
quotient test, when the center belongs to the class.

## 2. General statement

Let A be a split finite-dimensional algebra over an infinite field k,
S,T simple with endomorphism rings k, possibly S=T. Suppose

    dimₖ Ext¹_A(S,T) ≥ 3.

Let D be the class of indecomposables with top S and radical T.
Use as tests L the modules with top S and radical T² (two copies).
They are indecomposable. For B in D put

    L(B) = { L of this form admitting an epimorphism onto B },
    Z(B) = { Y | every map L→Y, L in L(B), kills rad L }.

Fix a finite d≥3. The following are equivalent.

1. |k| ≤ ℵ_{d−2}.
2. D partitions into d classes Cᵢ with Bᵢ in Cᵢ such that every L in
   L(Bᵢ) admits a left add(Cᵢ)-approximation.
3. The same with all simples allowed in the approximating subcategories.
4. D is covered by d classes Cᵢ with centers Bᵢ in D such that
   add(Z(Bᵢ) ∪ Cᵢ) is covariantly finite in mod A.

For the positive assertions one can prescribe **any** d distinct
centers, provided they do not all occur as quotients of one test L.
One partition suffices simultaneously for all assertions and their
k-duals (dualize the data and use right approximations). Equivalently
on the original side use the dual tests, with socle T and quotient
S² by the socle, and embeddings of Bᵢ. The lower bound on |k| for
failure holds even for covers, repeated centers and arbitrary choices
of the centers. Covers with all centers quotients of one L are always
impossible.

For example if |k|=ℵₙ with n finite, the least possible number of
classes is max(3,n+2). The least number is ℵ₀ for |k|≥ℵ_ω.
The small cardinal cases d=1,2 fail since any two points are on a
line. With Ext dimension two the unique line already rules out every
finite cover. With dimension one the one object suffices.

## 3. From left approximations to lines

Write V=Ext¹_A(S,T). Under the usual classification of extensions the
objects of D are the points of the projective space of V. Indeed a
nonzero class has radical exactly T and is unique up to the two scalar
changes of basis. A test L corresponds to a pair of independent vectors
of V modulo GL₂ and hence to a projective line ℓ. To see the independence
condition, present L as an extension by T². A nonzero linear combination
having split pushout is precisely a nonzero map T²→T extending to L.
This is excluded exactly when the kernel T² equals the radical.
The quotients in D are the points on ℓ, by pushout. A map L→N for
N in D is either onto or lands in rad N and kills rad L, since the
top of N is simple. A map between different members of D always
kills the radical.

These statements apply to the first question in §1. An indecomposable
of length three there mapping onto B must have dimension vector (1,2).
For (2,1) a surjection has a one-dimensional kernel at the source
killed by all the arrows, which splits off. For (1,2) the arrows span
the sink. In the local example an indecomposable of length three has
radical of length one or two. In the first case the kernel of an
epimorphism to B would be a simple outside the radical, splitting off.
The other case is exactly the desired test.

Fix a class C and a center B. A necessary condition in each formulation
is

    C meets each line through B in finitely many points.             (1)

In fact a left approximation of L must have every member of C on
its line as a summand. Otherwise a surjection onto a missing member
would factor through maps killing rad L. This reasoning works for
Z(B), which contains all simples, and add(C) as well, by allowing a
finite sum of the indicated generators as target.

Conversely (1) suffices for approximating L. Use bases of the Hom
spaces to the finitely many members on the line. Every other map lands
in the radical and factors through S. If S≠T it is zero, and if S=T
it factors through the fixed quotient L→B, since this induces an
isomorphism on tops. This proves sufficiency for add(C) when B is
in C, and it is immediate when all simples are allowed.

**The passage to the whole module category.** Start with any X. If
X is outside Z(B), choose f:L→X nonzero on rad L, with L in L(B).
Pass to the proper quotient X/f(rad L). All maps to Z(B) factor through
it. So do all maps to members of C off this one line. Save maps to
the finitely many exceptions on the line, using bases of their Hom
spaces. Iterate. Length decreases strictly, so one reaches an object
of Z(B) after finitely many steps. The final quotient together with
the saved maps precomposed with the successive quotients gives a left
approximation of X. This proves exactly the criterion for (4).

For the coordinate points of the three-arrow quiver one must account
for the source simple.
Indeed the tests are generated by one vector subject to one nonzero
relation among the other two arrows. A generator killed by all three
arrows also gives a map killing the radical, so there is one
extra summand to consider.

More precisely Z(Bᵢ)=add(Pᵢ ∪ {S}) where S is the simple at the source.
The common kernel of the arrows splits off as copies of S. On the
complement the claimed injectivity criterion is exact. For the version
in §1 without S, every map from the final quotient to a length-two
indecomposable or a member of Pᵢ kills this split simple. Thus one
can project it away while retaining the earlier saved maps. Necessity of (1) is unchanged, and the same observation applies
dually.

## 4. Cardinality calculation

We give the proof for arbitrary infinite fields. The combinatorial
antecedents are the finite-section theorem of Kuratowski and the
clouds of [Komjáth](https://doi.org/10.1016/S0168-0072(01)00042-2)
and [Schmerl](https://doi.org/10.4064/fm177-3-2) in the real plane.
The proofs below are self-contained, including the higher-dimensional
projective and arbitrary-field steps.

**Upper bound.** Suppose a set X has d partitions such that blocks from
different partitions meet in at most one element. If |X|≤ℵ_{d−2} there
is a coloring with d colors such that every block of partition i
contains only finitely many points of color i.

For d=2 enumerate the blocks from both partitions together by distinct
natural numbers, retaining the partition label. Color each point by
the later block. Each block has finitely many predecessors. For d>2
well-order the blocks and exhaust them by a continuous increasing
chain of families of size at most ℵ_{d−3}, beginning with the empty
family. Keep each family closed under adjoining all blocks of a point
when two blocks of different partitions through it have been included.
Such closure takes at most countably many rounds and preserves the
size bound. A chain of length at most ℵ_{d−2} suffices by adding one
block at each successor and closing.

At the first stage containing all d blocks of a point, at most one was
old. Retain d−1 new blocks for each such point and group these points
by the omitted partition. The points per group have cardinality at
most ℵ_{d−3}, since two of the retained blocks determine the point.
Apply induction in each group with the retained partitions. Each block
can receive its own color only at its stage of entry and in finitely
many groups there. This proves the assertion.

In the projective space remove all the lines joining pairs of centers.
Off these lines the pencils through the centers give just such
partitions. Assign each removed line to a center outside it, counting
each point only once. Such a line contributes at most one point per
line through that center. Finally move each center to its own color.
This proves (1) for the partition.

**Lower bound.** If |X|≥ℵ_{d−1}, X^d cannot be covered by d sets
whose ith set meets every line varying coordinate i in finitely many
points. For d=1 this says an infinite set is not finite. Otherwise
take Y⊆X of size ℵ_{d−2}. Choose a last coordinate outside all the
finite last sections over Y^{d−1}. The remaining d−1 sets cover the
resulting copy of Y^{d−1}, contradicting induction.

Now if |k|≥ℵ_{d−1}, choose representatives vᵢ of the centers. We can
assume at least two are distinct projective points since one common
line would violate (1). Over the countable or finite subfield generated
by their coordinates take an algebraically independent family

    t_{i,x}   (1≤i≤d, x in X),       |X|=ℵ_{d−1}.

This exists since an uncountable field has a transcendence basis of its
own cardinality over a countable subfield. The map

    (x₁,…,x_d) ↦ [ ∑ᵢ t_{i,xᵢ} vᵢ ]

is injective. For two different tuples choose a changed coordinate i
and j with vᵢ∧vⱼ≠0. In the wedge of the two sums the monomial using
the first tuple's i-variable and the second tuple's j-variable has
nonzero coefficient vᵢ∧vⱼ, with no cancellation since the first
i-variable is absent from the second tuple. Each coordinate line maps
into a line through its center. Pulling back (1) contradicts the last
paragraph. This proves the theorem.

**A countable partition always suffices.** In a standard affine chart
k^m, m≥2, choose a countably infinite subfield F (an infinite field
contains one). Fix an ordered vector space basis of k over F. Record
for each vector in k^m its finite ordered list of nonzero coefficient
vectors in F^m, omitting the basis indices. For each of the countably
many possible lists choose a distinct direction in F^m up to scalar,
avoiding the finitely many directions on the list. Give this class
the corresponding point at infinity as center. Projection along the
direction leaves the support unchanged, so recovers the missing basis
indices and hence is injective on this class. The hyperplane at
infinity can be assigned to one affine center. Move each center to
its own class. This proves (1) and completes the count.

The answer can therefore change under forcing for the *same finite
quiver*. The field and category are formed in the ambient universe.
Even asking only about modules of lengths two and three allows
quantification over whole classes of them. The arithmetic invariance
of the usual finite-table homological conjectures does not cover that
quantifier.
