# One finite count gives the hull-preserving bijection

Date: 2026-12-29T08:01:51+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The [stronger finite-count theorem](2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md)
derives AR–Serre duality inside the relevant hulls and drops
that ambient hypothesis.

Let C be essentially small and idempotent-complete, extriangulated
and Hom-finite over a commutative Artinian ring with bilinear
extensions, enough projectives and injectives, and AR–Serre
duality. Count full replete additive subcategories by the number
of indecomposable isoclasses they contain. Write aₙ for the number
of size n closed under targets of deflations, bₙ for the analogous
number closed under sources of inflations. Let Q,S denote the
respective closures and H the closure both ways, called the hull.
Include the closure conditions from and into zero. Write

    r = |ind Q(0)| = |ind S(0)|,

where equality follows from [partial suspension](2026-12-27-165731-closed-singletons-and-simple-objects.md).

**Theorem.** For any finite n, if either aₙ or bₙ is finite, then
both are finite and aₙ=bₙ. If in addition n>r, every hull arising
from a finite closed family on either side, of **any** size, is
functorially finite. Consequently the bijection works separately
in every hull at every finite size.

For the hull conclusion at n>r it suffices that only finitely
many hulls admit closed generators of size n on **both** sides.
When r=0, in particular in an exact category, it suffices that
only finitely many size-n families be closed both ways. These
weaker assumptions give the bijection without asserting finiteness
of all the totals.

## The short proof

For n<r both counts vanish. For n=r the two closures of zero
give the only choices. Suppose n>r.

Use two facts.

1. In a functorially finite hull the families generating that hull
   match at each finite size. The [shorter recursion proof](2026-12-29-080151-the-torsion-class-after-deleting-a-full-hull-input.md)
   deletes the injectives, recurses in the next hull, translates
   back and restores the projectives.
2. If a finite Q-closed family has a hull which is not functorially
   finite, there are infinitely many distinct indecomposables Xᵢ
   outside S(0) in that hull for which **every** subset together
   with S(0) is S-closed. The dual holds. The ingredients for
   this assertion are given below.

Suppose bₙ is finite. Fact 2 excludes every such Q-side exception,
by taking n−r of the Xᵢ at a time. So Fact 1 injects the Q-side
at size n into the S-side at size n. Hence aₙ is finite. Now
Fact 2 in the opposite category excludes every S-side exception.
Apply Fact 1 in each hull. The argument starting with aₙ finite
is symmetric.

**In the exact case there is a direct shortcut.** In Fact 2 every
inflation into a sum of the Xᵢ splits. Its source is a sum of the
chosen types. A column from Xᵢ must have a unit component into
its own type. Otherwise iterating that column on the Xᵢ components
would kill them by radical nilpotence and give an inflation from
Xᵢ into the other types alone. This contradicts Fact 2 for the subset
omitting i. Split off one identity and repeat. Thus every deflation
from the sum also splits. The same n-element subsets work on both
sides at once. This argument works whenever r=0.

For general r, [matching the subsets](2026-12-29-080151-matching-families-for-which-every-subset-is-closed.md)
gives, after discarding at most r of the Xᵢ, a Q-closed and an
S-closed family of size n with the same hull for each subset
of size n−r. Distinct subsets give distinct hulls. This proves
the other refinement.

## Why the two facts hold

**Recursion.** Restrict to the hull. It inherits enough projectives
and injectives and AR–Serre duality. For a Q-closed input T generating
this category, write I,P for its injectives and projectives.
The family T contains I. The useful observation is that the
relative quotient by all of T is exactly a torsion class of modules
containing the injectives of the module category. In that model,
the next hull after deleting only I is cut out by vanishing at
the vertices corresponding to τI. Both approximations follow by
taking the largest quotient and the largest submodule in that class.
Counting independent functions length Hom(p,−) gives |P|=|I|.
See [the quotient and the recursion](2026-12-29-080151-the-torsion-class-after-deleting-a-full-hull-input.md). These steps
work in arbitrary representation type.

**The obstruction.** It suffices to work over a local base.
Indeed a decomposition of the base ring as a finite product gives
a product decomposition of the category by splitting central
idempotents. Mixed Hom and extension groups vanish by bilinearity.
Closures and approximations are componentwise, so a failure of
functorial finiteness occurs in one factor. Keep only the objects
forced by zero in the others.

For a finite Q-closed T put Z=Q(0), choose p projective deflating
onto a generator of T and use the finite category of projectives

    A=T/[Z],                 W=D Hom_C(p,−)|T,

where D denotes Artin duality. Identify A with the projectives
of a basic Artin algebra. W is sincere, and a map f in T is a
deflation precisely when its image evaluates injectively on W.
This follows by lifting from p and cancellation. By the
[direct approximation argument](2026-12-29-081457-both-approximations-to-a-hull-from-one-module-category.md)
a failure of functorial finiteness of H(T) forces the left
Hom-perpendicular of W to fail functorial finiteness, even
after passing to the residue algebra and the central socle of W.
The proof uses just one module approximation to lift maps in
each direction. A pushout handles maps killed by an inflation.

There is one substantive input from the theory of presentations.

**Alternative over an algebraically closed field.** There is a
proof of Fact 2 entirely in terms of module quotients and tilts.
For an inflation X→a into T use the image of C(a,−)→C(X,−) on T.
Composing inflations takes [ordinary quotients](2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md).
For modules vanishing on Z the permitted quotients are detected
by the same test W on their minimal projective presentations.
The [choice of a weight](2026-12-29-092400-one-filtration-at-a-face-of-the-weight-cone.md)
uses one ordinary filtration at each face. The [cogenerator in the Asai argument](2026-12-29-090404-the-length-criterion-and-perturbation-from-one-cogenerator.md)
both controls perturbations and gives an infinite-dimensional
simple endomorphism ring in a Serre quotient. Tensoring gives
compatible filtrations on the projective tops. [Lifting projections](2026-12-29-091509-splitting-all-quotients-of-generic-powers-by-lifting-projections.md)
then splits all permitted quotients on every power at once.
This proof uses neither silting theory nor a splitting theorem for
triangles. The all-base argument continues below.

> For such a sincere W, there is an infinite list of pairwise
> nonisomorphic indecomposable two-term projective complexes
> fᵢ evaluating injectively on W. Every triangle among complexes
> passing that test whose middle is a finite sum of the fᵢ splits.

Over the residue field, the [single induction on the cone of weights](2026-12-29-080151-a-single-induction-on-the-common-stability-cone.md)
gives a rational weight outside the two-term silting fan with
the sign property used by the [splitting lemma](2026-12-29-081457-splitting-on-all-sums-by-generic-matrices-and-a-trace.md).
The only case requiring a coefficient field lift now follows
from matrix trace and a bimodule resolution. Then
[lift through the central radical](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#5-passing-through-the-central-radical).
Only existence of infinitely many compatible complexes is used.
Splitting on arbitrary sums matters because the closure operations
test sums of arbitrarily many copies.

Here is the [passage back to C](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md#1-lifting-a-family-from-the-homotopy-category).
Lift each minimal differential to T and append minimal target
components from Z so every map from its source into Z factors
through it. Complete the resulting deflation to

    Xᵢ → aᵢ → bᵢ ⊕ zᵢ.

For an inflation into a sum of the Xᵢ, composition factors the
corresponding deflation as h g in T. The triangle of the three
reduced complexes g, h g, h splits. Thus g reduces to a subsum
up to identities. All maps into Z from its source still factor
through g. Uniqueness of minimal approximations therefore gives
the same subsum of first terms, up to objects of S(0). For a single
Xᵢ applying this to a summand on which the inflation to aᵢ is
nonzero proves indecomposability. For repeated first terms X, apply
it to the diagonal X→X⊕X. The images of Hom(aᵢ,t) in Hom(X,t),
for a generator t of T, are pairwise comparable and equality would
identify the minimal presentations. Finite length permits only
finitely many repetitions. Discard the types in S(0) and retain
one of each remaining type. This proves Fact 2.

The argument uses no bound on the total number of indecomposables,
no comparison of infinite cardinalities and no finite generator
of the ambient category. The splitting lemma remains the substantial
algebraic step.
