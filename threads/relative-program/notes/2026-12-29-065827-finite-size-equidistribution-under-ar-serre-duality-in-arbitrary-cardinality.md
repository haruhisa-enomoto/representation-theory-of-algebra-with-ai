# Finite-size equidistribution under AR–Serre duality in arbitrary cardinality

Date: 2026-12-29T06:58:27+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## The theorem

Let C be an essentially small idempotent-complete extriangulated
category, linear and Hom-finite over a commutative Artinian ring,
with bilinear extensions. Suppose C has enough projectives and
injectives and AR–Serre duality. Thus for the projectives P and
injectives I there is an equivalence

    τ : C/[P] → C/[I],             D 𝔼(Y,X) ≅ (C/[I])(X,τY)

with the indicated natural duality, where D is Artin duality.

**For every finite n ≥ 0 the number of deflation-closed subcategories
of size n equals the number of inflation-closed subcategories of
size n.** These are cardinalities, with no bound imposed on them
or on the number of indecomposables of C. Neither boundary need
have a finite generator. In particular the result holds for exact
categories under the same hypotheses.

Use full replete additive subcategories. Size counts the present
indecomposable isomorphism classes. Include the closure requirements
from and into zero. Write Q,S for closure under targets of deflations
and under sources of inflations, respectively, and H for the hull
closed both ways. Each closure includes summands. The target is
the comparison of the two totals. We use |T| for the number of
indecomposable types in T and add for closure under finite sums,
summands and isomorphisms.

Without the hypotheses on the boundaries and duality, merely
dropping finite type from the finite theorem is false. The
[Kronecker preprojectives](2026-12-27-154317-kronecker-preprojective-finite-size-failure.md)
have counts 0 and 1 at every finite size n ≥ 2. Even under the
hypotheses here a [relative Kronecker example](2026-12-27-161450-unequal-hull-contributions-with-ar-duality.md)
prevents requiring the two families to have the same hull.

## 1. Why the remaining comparison is between large cardinals

First work over a local base with residue field k. Put

    κ = max(ℵ₀, |k|),     Z = Q(0),      Z′ = S(0).

The two forced families have the same size r by
[partial suspension](2026-12-27-165731-closed-singletons-and-simple-objects.md).
For infinite r both counts are zero at all finite sizes. Take r
finite and write aₙ,bₙ for the Q and S counts. The
[truncated comparison](2026-12-29-045954-finite-size-equidistribution-up-to-the-cardinal-bound-of-the-residue-field.md)
gives

    min(aₙ,κ) = min(bₙ,κ).                                         (1)

Recall the two ingredients. The full-hull bijection
matches the contributions of functorially finite hulls at each
size. For a finite Q-closed input with a hull which is not
functorially finite, the [finite algebra test](2026-12-27-175655-removing-the-objects-forced-by-zero-from-the-obstruction.md)
gives a noncompact left Hom-perpendicular. The
[missing-weight theorem](2026-12-29-045954-a-missing-weight-on-every-face-with-noncompact-perpendicular.md)
and [splitting and descent](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md)
give κ compatible opposite labels after
[minimal lifting](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md).
They work at every finite size greater than r. This proves (1)
with the dual argument. Its use here is solely to conclude that
aₙ>bₙ implies bₙ≥κ.

We prove that when bₙ≥κ, **all** Q-closed families of size n
are supported on a set of at most bₙ indecomposables. This
requires detecting a specified new object from the opposite
families, since the compatible labels from (1) might be shared
by many inputs.

## 2. Detecting the last object added

Let T₀ and T=add(T₀,a) be finite Q-closed families differing
by one indecomposable a. If r<m≤|H(T)| with m finite, there is
an S-closed family U of size m in H(T) and a conflation

    X → a^s ⊕ b → c,           X in U,    s>0,    b,c in T₀.          (2)

Here is the proof. Choose a projective p₀ deflating onto a generator
of T and use the category of projectives A=T/[Z] and the sincere
module W=D C(p₀,−)|T. Take the residue algebra and the central
socle W₀=W[𝔪] for the maximal ideal 𝔪 of the base. For a map in
T, deflation is equivalent to injective evaluation on W after
passing to A, equivalently on W₀ after residue reduction by
[the deflation criterion](2026-12-27-175655-removing-the-objects-forced-by-zero-from-the-obstruction.md)
and [central reduction](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#5-passing-through-the-central-radical).

The socle of W₀ contains the simple at a. Otherwise a row of
generators of the radical into a would pass the test, giving a
radical deflation onto a from T. Repeated substitution on the
a-summands, then cancellation of zero components, gives a deflation
from T₀ by nilpotence of rad End(a), a contradiction. In particular
a cannot occur in the target of a radical differential passing
the test.

Use projective weights, pairing a projective with a module by
the dimension over k of the Hom space. A differential has class
target minus source. The cone of weights nonpositive on submodules
of W₀ is rational polyhedral since only finitely many composition
vectors occur. It is pointed since the vectors along a composition
series span by sincerity. Choose an extreme ray whose a coefficient
is strictly negative, by decomposing the negative coordinate vector
at a into extreme rays. Call the ray covered if it lies in the
two-term silting fan, and missing otherwise. In the covered case
[extremality gives a single indecomposable representative](2026-12-27-195936-marked-quotients-and-a-reduction-of-the-submodule-cone.md#3-splitting-on-an-extremal-ray).

In both cases we pass from a radical differential of projectives
to a conflation in C. Lift the differential to T without Z summands,
append a minimal set of target summands from Z so that all maps
from its source into Z factor through it, then take a first term.
This is the [minimal lift](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md#1-lifting-a-family-from-the-homotopy-category).

* On a missing ray, [splitting and descent](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md)
  give infinitely many mutually splitting indecomposable
  complexes. The sign test holds by extremality since the tight
  rows span a hyperplane. The complexes have classes on the
  chosen ray. Central lifting preserves their terms. By the
  [diagonal argument](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md)
  we can choose m−r of their first terms, pairwise distinct
  indecomposables outside Z′, giving an S-closed family with Z′.
  Any of the chosen first terms gives (2), since a occurs in
  negative degree and is absent in degree zero. All supplementary
  target summands lie in Z.
* On a covered ray use its indecomposable presilting representative
  and a central lift. The [covered-ray enlargement theorem](2026-12-29-065827-keeping-a-covered-extreme-ray-after-returning-to-the-original-category.md)
  gives the required size m retaining its first term. The same
  argument on the two degrees gives (2).

For orientation, the covered-ray proof first takes
[a chain after restriction](2026-12-29-065827-a-chain-after-restriction-at-a-covered-extreme-ray-over-a-local-base.md).
Its successive lifts have hulls reaching the required size. The
[Grothendieck group bound](2026-12-29-063227-bounding-the-grothendieck-group-when-finitely-many-first-terms-occur.md)
prevents an infinite splitting list downstairs from collapsing to
finitely many first terms throughout the chain. The first step
crossing m gives a [deletion condition](2026-12-29-065827-keeping-a-covered-extreme-ray-after-returning-to-the-original-category.md) on components of
inflations. [A maximal extension over the previous finite hull](2026-12-29-065827-enlarging-a-finite-hull-by-deleting-components-of-inflations.md)
then reduces the problem to [filling sizes with prescribed projective shifts](2026-12-29-063227-all-finite-sizes-with-prescribed-projective-shifts.md).
This is why the statement is valid also for nonmonic inflations.

## 3. Bounding the support

Suppose aₙ>bₙ and put μ=bₙ≥κ. These sizes have n>r since
the counts agree trivially up to r. Choose a set M of at most
μ indecomposable types containing Z, Z′ and every member of every
S-closed family of size n, and closed under taking indecomposable
summands of extension middles with ends in add M. To obtain such
a set, iterate this operation countably many times. Each extension
group has cardinal at most κ by AR duality and Hom-finiteness.
There are at most μ finite sums at each stage, and each class
of extensions has a middle determined up to isomorphism. This
works for singular μ as well.

Take any Q-closed family T of size n and write it as a chain from
Z adjoining one indecomposable at a time, by
[deletion](2026-12-29-063227-filling-sizes-and-returning-through-a-finite-subcategory.md#1-filling-an-interval).
If T is not contained in add M, consider the first step T₀ to
T₁=add(T₀,a) with a outside M.

If |H(T₁)|≥n apply (2) at m=n. Both ends belong to add M, so
a belongs to M, a contradiction.

Otherwise go forward to the first step T' to add(T',c) whose
hull has size at least n. This step exists since T itself has
size n. The preceding hull B=H(T') is finite of size less
than n, contains a, and does not contain c. By the
[direct case of the enlargement theorem, §5](2026-12-29-065827-enlarging-a-finite-hull-by-deleting-components-of-inflations.md)
there is an S-closed family of size n retaining **all of B**.
Again a belongs to M, a contradiction.

Thus every T is supported on M and there are at most μ such
families. This disproves the assumed strict inequality. Duality
applied to the opposite category excludes bₙ>aₙ.

## 4. General base and conclusion

Split the finitely many local factors by the central idempotents
of the base ring. Idempotent completeness gives the object
decomposition, and Hom and extensions between distinct factors
vanish by bilinearity. The AR hypotheses pass to each factor
as in [the local decomposition](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#6-consequences-for-counting).
A closed family is exactly a tuple of closed families with sizes
adding. Taking the finite convolution of the local equalities
gives aₙ=bₙ for each finite n.

This resolves the [finite-size campaign](../CAMPAIGN.md), including
the case of a projective generator and an injective cogenerator.
The proof is at the constructing-agent evidence level.
