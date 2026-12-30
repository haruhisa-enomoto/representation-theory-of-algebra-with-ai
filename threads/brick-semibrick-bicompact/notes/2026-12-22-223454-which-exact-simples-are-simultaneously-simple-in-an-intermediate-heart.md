# Which exact simples are simultaneously simple in an intermediate heart?

Date: 2026-12-22T22:34:54+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite dimensional and E-finite over any field, with n
ordinary simple types. Let L⊆R be **arbitrary** torsion classes,
F=R^⊥ and C=h_L∩h_R=F[1]∗L as in the
[common heart calculation](2026-12-22-222148-compact-images-in-intersections-of-hearts-and-local-approximations.md). The exact structure
is inherited from any of the intermediate hearts h_t.

Use Serre in an exact category to mean a replete full additive
subcategory S such that in each conflation the middle term is in S
iff both ends are. This need not imply that S itself is abelian.
For an abelian exact subcategory here we require the inherited
exact structure to be the abelian one.

## Lifting theorem

For every Serre subcategory S of C there exist L⊆t⊆R and a Serre
subcategory H of h_t with

    S = C ∩ H.                                                   (1)

If S is abelian in the indicated sense then one can take **H=S**.
More precisely for any choice in (1) we can move t to either
extreme of the intersection of [L,R] with the wide interval of H.
The height of the Serre poset of C is at most n.

For the height bound, by [cancellation](2026-12-22-223014-cancellation-and-common-filtrations-in-arbitrary-tilts.md)
the monoid of C is the submonoid M of K₀(A) consisting of its
classes. Serre subcategories are exactly faces of M, i.e.
submonoids containing both summands of any of their elements.
Indeed membership survives all the defining moves of the monoid.
Every such face B equals M intersected with the rational span
of B. Clear denominators and rearrange an equality to give
mx+b=b′ with b,b′∈B and m>0. Strict inclusions therefore
increase the rank.

### The finite case

First let both endpoints be functorially finite. C has finite
exact length and finitely many simple types by the common heart
calculation. Thus M is finitely generated. Any face B is given
by a real linear form θ on K₀(A) nonnegative on M, with
equality exactly on B. For clarity, project the generators
outside B modulo the real span of B. Zero cannot be in their
convex hull. A relation could be taken rational and cleared
of denominators to put an excluded summand in B. Strict
separation gives θ. Allow zero if B=M.

Write a for the class requiring strictly positive θ on every
nonzero ordinary quotient, b for the nonnegative version.
These are torsion classes. We have L⊆b and a⊆R, the latter
because every member of F has nonpositive weight. Thus there
is a t in both [L,R] and [a,b], for instance t=L∨a.
Then θ is nonnegative on h_t. Indeed θ is nonnegative on t,
and objects of t^⊥ have nonpositive weight. For the latter
fact any object of positive weight has a shortest subobject
of positive weight, necessarily in a. Take the zero subcategory
of this nonnegative additive function for H. This proves (1).
The form can even be taken integral.

### Arbitrary endpoints

Take functorially finite L_i increasing to L and R_i decreasing
to R by [cofinality](2026-12-22-031814-cofinal-completion-of-finite-simples-in-both-tilted-degrees.md).
The corresponding C_i increase to C, using eventual membership
also on torsion-free classes. In detail, membership of a fixed
finite object X in t^⊥ means that no submodule of X is a
nonzero brick of t. There are only finitely many such brick
types to test by bounded-size finiteness. Membership in t has
the dual test.

Apply the finite case to S∩C_i. By the [Serre correspondence](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md)
we have points t_i∈[L_i,R_i] and wide intervals [a_i,b_i]
through them, with H_i given by both ordinary cohomologies
lying in W_i=b_i∩a_i^⊥. Pass to a common pointwise limit
along a subsequence. Indeed there are countably many bricks
by bounded-size finiteness, so the two tests give a subsequence
converging on all objects and their torsion-free tests.
A pointwise limit is a torsion class by closure under quotients
and extensions. W=b∩a^⊥ for the limits is wide, since failure
is witnessed on finitely many objects. Now L⊆t⊆R and a⊆t⊆b.
For any fixed X∈C its two ordinary cohomologies are eventually
tested correctly for W. This proves (1) by the correspondence.

### The abelian case

Use W of the correspondence for H in (1). Write

    L′=W∩L,       F′=W∩F,        V=L′∗F′ ⊆ W

where the last star is ordinary. Objects of S are exactly the
extensions of members of L′ by members of F′[1] in the derived
category. If S is abelian with the inherited exact structure,
it is wide in h_t, since its inclusion is exact.

For any X∈W the two terms tX,fX of its ordinary torsion
decomposition are in W. We have X∈V iff tX and (fX)[1] are in S.
We verify that V is Serre in W.

* If X is a subobject in W of a member of L′, the quotient
  is in L′. The tilted kernel and cokernel of the surjection
  are tX and (fX)[1], hence in S. Dually every W-quotient of
  a member of F′ belongs to V.
* If X is an extension in W of an L′ object by an F′ object,
  tX and (fX)[1] are the kernel and cokernel of the corresponding
  morphism from L′ to F′[1]. Thus X∈V. This permits interchanging
  the two middle factors in a four-step filtration and proves
  extension closure of V, since L′ and F′ are themselves
  extension closed.
* All subobjects and quotients of the two kinds of generators
  in W now belong to V. The assertion follows by their filtrations.

Write [a,b] for the wide interval of H. Now move t to a∨L.
The correspondence still gives a Serre subcategory H of the
new h_t based on W, with unchanged intersection S with C.
Here t∩W=L′. Indeed for Y∈W the quotient by its L-radical
is in W (the radical is in b and a^⊥), and it lies in
a^⊥∩L^⊥=t^⊥. This proves the equality. Thus every zeroth
cohomology of a member of H belongs to V.

In a short exact sequence in the new h_t with middle in S,
the ends are in H. All six ordinary cohomology terms are
in W. Both zeroth cohomologies of the ends lie in V. The
negative cohomologies lie there too by the long exact
sequence and the Serre property of V in W. This puts both
ends in S, since on V the torsion decomposition has its terms
in L′ and F′. Extension closure is automatic. Dualize for
the other extreme b∩R. One must take care in this step:
a Serre subcategory of W need not stay Serre after tilting
at an arbitrary torsion pair restricting to it.

## Simultaneous simple objects

Let Σ be a set of objects in C. It consists of simple objects
of some h_t for L⊆t⊆R iff

1. Σ is a semibrick, using derived degree-zero maps, and
2. Filt Σ is Serre in C.

Here Filt uses finite filtrations by the given objects. In
particular condition 2 asks about **all** objects filtered
by Σ, not just their direct sums or individual terms.
Necessity holds because the closure by finite filtrations
of a set of simple objects is Serre even in a nonlength
abelian category. For sufficiency Filt Σ is wide in h_L by
the semibrick argument, which only needs the filtrations
of the objects involved to be finite. Explicitly a nonzero
map from a member of Σ into a filtered object is monic
with filtered quotient, by induction on the target filtration.
Taking a first factor in the source, either it maps to zero or
one divides by it on both sides. Induction gives filtered
kernel, image and cokernel. The same argument identifies the
simple types. Thus the abelian case of the lifting theorem
applies.

If the endpoints are functorially finite, the realizing point
can also be taken functorially finite by cofinality preserving
the simples, since L is finitely generated. In this case there
is an equivalent finite test. A semibrick of C-simples can
be realized iff its classes are exactly the simple classes
on a face of the cone generated by all C-simple classes.
Indeed every nonzero exact object admits a finite filtration
by C-simples. Use (1) and the finite face description, or
take a nonnegative separating form on the fixed cone and
the two extremes just proved.

In particular a single C-simple is realizable iff its ray
is extreme in that cone. There is no ambiguity from classes
on the same ray. Opposite signs cannot be positively collinear.
For two of the same sign on the same ray, take suitable
multiples and apply (H) in both directions. The resulting
nonzero maps in both directions between the two modules force
an isomorphism by the monobrick or epibrick property.

## One-sided consequence for negative labels

Take L=0, so C=F[1]. A negative label U of R survives as a
shifted simple at some t⊆R iff Filt U is Serre in F. If this
fails, choose a shortest U-filtration of an X admitting a
short exact sequence in F

    0 → K → X → Y → 0

with at least one end outside Filt U. Write X′ for the
penultimate step. Both K∩X′ and X′/(K∩X′) are in F, so
by minimality both are filtered by U. The image of K in
X/X′=U is a nonzero proper submodule. Indeed if it is zero,
Y is an extension of U by X′/(K∩X′), and if it is all
of U then K is an extension of U by K∩X′. Both cases would
give both ends filtered.

Hence the Serre closure of U in F contains a **proper
nonzero submodule of U**. It contains a negative label
embedded there, by taking a first step in an exact F-filtration
of that submodule by negative labels. Iteration decreases
ordinary length. Thus every negative label contains a negative
sublabel from its own Serre closure which is simple after
shifting in some intermediate tilt. The atoms of the Serre
poset of F are precisely the filtration categories of these
realizable labels. Indeed every nonzero Serre subcategory
contains a negative label, and any nonzero Serre subcategory
of such a filtration category must contain its simple.

This gives a descent inside a monobrick for arbitrary R.
The realizing point may depend on the starting label.
No common bound on the lengths of the realizable labels
has been proved.

### Testing a prescribed semibrick of negatives directly

For Σ a semibrick of negative labels of R, all three conditions
below characterize simultaneous realization after shift at a
point t⊆R. This part works even without (H) and in any abelian
length category.

* Filt Σ is Serre in F.
* The only negative labels of R in tors Σ are the members of Σ.
* a=(tors Σ)∩{}^⊥Σ is contained in R.

The last condition gives the least realizing t, namely a.
For a proof, any simultaneous realization gives the first
condition, by taking the intersection of the Serre subcategory of
the heart with F[1]. Under the first condition every Y∈F∩tors Σ
belongs to Filt Σ. Filter Y by quotients of finite sums from Σ.
All steps are in F by subobject closure. If the preceding step
is filtered by Σ, pull the extension at the next step back along
the chosen surjection from a sum. This gives an object filtered
by Σ surjecting onto the next step, with kernel in F. The Serre
condition proves induction. A negative in this intersection
must therefore belong to Σ by exact simplicity. This is the
second condition.

If a were not contained in R, an object of a would have a nonzero
quotient in F, hence a further negative quotient in a, impossible
by the second condition. Conversely if a⊆R then Σ⊆a^⊥, and
all proper quotients of each S∈Σ are in a by orthogonality and
the division ring property. Every nonsplit extension of an
a-object by S has middle term in a. It belongs to tors Σ and a
nonzero map to a member of Σ would split the extension. These are
precisely the [two simple tests](2026-12-22-031814-cofinal-completion-of-finite-simples-in-both-tilted-degrees.md).
For any realizing t, members of Σ are negative at t. Repeating
the necessity with t in place of R gives a⊆t.

In particular over a split E-finite algebra each **rigid**
negative U is individually realizable. In the first condition,
a quotient of a sum of U's in F is a sum of U's, with split
kernel. Indeed choose a negative quotient of it. This quotient
is U by the [two-brick criterion](2026-12-22-175558-overlapping-copies-in-a-monobrick-and-arithmetic-progressions.md).
Split off one copy of U from the original sum and proceed on
the kernel, which is still generated by U. Rigidity gives
Filt U=add U, as required.
