# Generation by kernels and cokernels at a strict cut

Date: 2026-12-13T04:25:41+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Work over an algebraically closed field in the
[minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B⊂F, with strict separator θ of (t,f) and simplex J of limiting
composition vectors. Use ordinary finite modules and ordinary
kernels and cokernels. A positive label is a t-relative simple,
and a negative label is an f-relative simple. Write |X| for
dimension over the field.

## Two bounds in opposite directions

For a collection C start with its additive hull, including direct
summands, and in one round adjoin all kernels and cokernels of maps
between objects already obtained, again taking the additive hull.
Use *all* B-linear maps at every round. We also consider the
stronger rule of allowing arbitrary finite extensions before the
first round and after every round, in addition to sums and summands.
In this case one can take the smallest extension-closed, summand-closed
additive subcategory each time.

* For every length cutoff d the labels of length at least d
  generate mod B by the ordinary rule in finitely many rounds.
  One may use just the positive ones, or just the negative ones.
  A finite selection suffices at each cutoff.
* For every fixed number of rounds, as d tends to infinity the
  minimum nonzero length obtained even from **both** signs tends
  to infinity. All the composition vectors divided by length
  approach J uniformly. More precisely for each fixed stage A⊂F
  every module obtained admits an action of A, and all maps between
  such modules are A-linear, once d is sufficiently large.
  This bound concerns the ordinary rule.

There is a related dichotomy for the original
[cofinal classical intervals](2026-12-12-205617-escape-or-stabilization-of-all-interval-simples-at-a-strict-cut.md).
Write H_i=V_i∩L_i^⊥ for the intersection of the upper torsion
class with the lower torsion-free class. Start now with **all**
objects of H_i.

* If the interval simple dimensions escape, every fixed number
  of rounds gives minimum nonzero length tending to infinity
  with i and normalized vectors approaching J, even with the
  stronger rule. The same then holds for the two tails of labels
  above with the stronger rule.
* Under stabilization, mod B is obtained from H_i in a uniformly
  bounded number of rounds under the ordinary rule. In fact two
  rounds already produce a fixed full set of generators in the
  sense of the first assertion, simultaneously for all i.

These two choices of starting collection need not give the same
generation times.

## Generation without an a priori bound

The wide closure of the tail of both signs is mod B. For a shorter
positive label P take a surjection from a sufficiently long positive
label. Its kernel is in f and filtered by negative labels whose
absolute θ-values are all strictly smaller than θ[P]. Dually a
shorter negative label embeds into a sufficiently long negative
one with cokernel filtered by positives of strictly smaller absolute
θ-value. Use induction on the finitely many absolute values at
length below the cutoff. This puts every label in the wide closure.
The elementary filtrations on both sides of the pair then give
every module.

Suppose we only start with the positive tail. Every sufficiently
long negative U embeds into an arbitrarily long positive T.
The cokernel belongs to t, of weight θ[T]−θ[U]. Since the weights
tend to zero without normalization on growing labels, make this
smaller than the minimum positive weight below the cutoff, when
such a bound is needed. Every positive label in a filtration of
the cokernel therefore belongs to the given tail. Thus the wide
closure contains U too. The dual proof applies starting with the
negative tail. All the required fixed-label maps and weight limits
are in the minimum model theorem cited above.

The union of the ordinary rounds is a full exact abelian subcategory.
In the [abelian generation argument](2026-11-27-152729-exact-abelian-subcategories-and-generating-sets-of-bricks.md#exact-abelian-subcategories-over-an-e-finite-algebra)
its internal simples form a semibrick, and their filtration
closure is its wide closure. Thus here the internal simples are
the ordinary simples. In particular the union is closed under all
ordinary subobjects and quotients of its members, by induction
on ordinary lengths. This part of the argument needs no global
E-finiteness of B. The union contains a faithful module by the
long-label theorem, so contains B by embedding it in a finite
power of that module. A finite construction of B uses only finitely
many labels, and one further round of cokernels gives mod B.

## A fixed number of rounds

Each stage A⊂F has a later stage C such that every B-map between
C-modules is A-linear. Indeed the differences a⊗1−1⊗a for a
basis of A vanish in F⊗_B F by ring epimorphy. They vanish already
in C⊗_B C for some C by finite dimension of A and filtered colimits.
For a B-map u:X→Y apply c⊗c'↦c u(c'x) at each x∈X.
Equivalently one can take C so late that every simple there
receives no map from A/B, and use the defect of linearity.

Iterate this enlargement once for each round and once more for
fullness at the end. The last stage acts on all sufficiently long
labels. Every time we take kernels and cokernels we retain the
preceding action. Splitting idempotents poses no extra problem,
since the maps just computed are already linear over the preceding
stage. To be precise, begin with sums at the last stage and use
one additional enlargement at the start if taking summands.
At each subsequent round the new kernels and cokernels are modules
over the preceding stage, and they and the earlier objects can
be used as sources and targets at the next round, including the
idempotents defining their summands. Alternatively take two
enlargements per round to split summands separately.

Finally take A with arbitrarily large minimum simple dimension.
Every normalized vector of an A-module lies in the convex hull
of those of its simples, and the nested simplexes have intersection
J by Claim 95. This proves the second assertion.

## Starting with shrinking intervals

Write S_i for the algebra of natural operators of H_i. Under
escape every fixed H_i contains the restrictions of **all**
modules over S_j for j sufficiently large. Indeed all its simples
then restrict to long labels in H_i and H_i is extension closed.
Every object of H_i has an S_i-action natural for all B-maps.
Choose a finite chain of indices far enough apart. Starting in
the last H_j one round of kernels and cokernels gives S_j-modules,
hence objects of the preceding H_i, which is already closed under
extensions and summands. Iterate, beginning the chain arbitrarily
late. This proves the length and vector assertions by the limits
along the simple labels. Each fixed H_j contains an entire tail
of both signs, giving the stronger rule for labels under escape.

For the other case let A be the image of the original limit R
in F. By Claim 95 it is a finite stage, and for large i the maps
S_i→A are surjective. The restriction of the regular S_i-module
is a kernel of a map of objects of H_i by the
[projective formula](2026-12-07-052430-the-algebra-of-natural-operators-on-an-interval-of-torsion-classes.md).
Therefore two rounds contain every S_i-module by presentations,
in particular every A-module. Now use the first result on a fixed
tail lifting to A. The decreasing choice of intervals gives
the assertion also for earlier i.

## Canonical implications

Unbounded depth for generators by kernels and cokernels is necessary
for the minimum model. Uniform generation by all objects of shrinking
intervals is exactly the stabilization alternative of Claim 94.
