# Moving Hom tests and the semistable category

Date: 2026-12-21T23:34:52+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional E-finite algebra over k, with finite
left modules. Write |X| for k-dimension and hom for k-dimension of Hom.
For a real weight θ on the composition group use the following notation.

* T and T⁺ impose positive and nonnegative weight, respectively, on
  all nonzero quotients.
* F and F⁺ impose negative and nonpositive weight, respectively, on
  all nonzero submodules.
* W=T⁺∩F⁺ is the semistable category. Write S for its set of simple
  types, the θ-stable modules. It is a finite semibrick by Claim 9.

The torsion pairs are (T,F⁺) and (T⁺,F). In particular T⁺ is filtered
by T and W and F⁺ by W and F, by taking torsion radicals.

## A bound using finitely many tests

For every ε>0 there are U∈T, D∈F and constants a,b≥0 such that for
arbitrary nonzero modules X,Y

    hom(X,Y) / (|X||Y|) ≤ ε + a hom(X,D)/|X| + b hom(U,Y)/|Y|
                            + max_{S₀∈S} hom(S₀,Y)/(|S₀||Y|).      (1)

An empty maximum is zero. The same estimate holds, possibly changing
U,D,a,b, with the final term replaced by

    max_{S₀∈S} hom(X,S₀)/(|X||S₀|).                                (2)

In particular the normalized moving Hom tends to zero provided all
fixed outgoing tests from X to F and all fixed incoming tests to Y
from T tend to zero, and either the outgoing tests to W or the
incoming tests from W tend to zero. All tests are divided by the
dimension of the moving argument. One can use unrelated nets for
the two arguments.

This extends the [strict estimate](2026-12-21-232232-filtrations-and-moving-hom-at-any-strictly-separated-pair.md).
The extra term is necessary in general. At θ=0 both strict classes
are zero and one can repeat an ordinary simple on both sides.

## The cutoff with zero labels

Use the pair (T,F⁺) and set p=|θ| on both classes. As in the
[strict proof](2026-12-21-232232-filtrations-and-moving-hom-at-any-strictly-separated-pair.md#finite-generation-from-differences-of-weights)
a positive label belongs to T and has all proper submodules in F⁺.
A negative label belongs to F⁺ and has all proper quotients in T.
We exclude zero labels in the sense of the zero module only.
The labels of weight zero are precisely S, all on the negative side.
Indeed a semistable module has all proper nonzero quotients of
strictly positive weight exactly when it is stable.

Fix r>0. Retain labels with p≤r. Let V be generated as a torsion
class by T and the retained negatives, G as a torsion-free class by
F⁺ and the retained positives. Write P for the retained positives
with no proper retained positive label quotient, N for the retained
negatives with no proper retained negative sublabel. They are finite
semibricks separately. Nonzero maps between positives are epic, and
between negatives monic. Every retained positive surjects onto a
member of P and every retained negative contains a member of N.
The resulting kernels and cokernels have p≤r, since they lie in
F⁺ and T respectively and the corresponding weights subtract.
Filter them by negative and positive labels, respectively. All
those factors have p≤r. Induction gives ordinary filtrations of
all retained labels by P and N.

Both V and G are functorially finite. To check this in the presence
of zeros, start the torsion generation with P and N. If infinitely
many further positive labels were needed, successively choose each
outside the class generated so far. By bounded-dimension finiteness
and the semibrick bound (Claims 9–10), Ramsey gives a subsequence
of increasing dimensions mapping epimorphically to every earlier
term. The weights are nonincreasing and bounded below by zero.
For a pair differing by less than r the kernel belongs to F⁺ of
p<r. Hence it is filtered by the starting generators, a contradiction.
Dually for G the chain consists of monomorphisms of negative
labels and their p-values again do not increase. Apply the
compactness criterion
(thm:core, subsec:core-comp-tors) and its dual. Strict decrease in
the chain was unnecessary.

Set L={}^⊥G, H=V^⊥. Then L⊆T and H⊆F since V contains W and T.
Take U,D finite with L=Fac U, H=Sub D. Every fixed member of T
eventually belongs to L as r decreases. Indeed the positive labels
of p≤r grow in dimension, so a fixed object of T cannot surject
onto any of them. For fixed objects of F use H instead. The
negative labels of strictly positive p grow, and the others have
no maps to F. These arguments include the case of empty lists.

## Keeping the zero factors on one side

Filter VX by T and retained negative labels. This is possible
since their proper quotients are in T. Dually Y/LY has a filtration
by F⁺ and retained positives. For a fixed zero-weight negative
factor S₀ of VX use the direct bound

    hom(S₀,Y/LY) ≤ hom(S₀,Y) + (dim A)|S₀||LY|.

Here the first extension term is bounded using a free cover.
It matters that we keep the entire target for this estimate.

For every other factor of VX use the second filtration. The block
T to F⁺ is zero. Maps from T to positive labels are zero or epic,
from negative labels to F⁺ zero or monic. A nonzero map from a
negative to a positive label is monic or epic, since a proper
quotient and a proper submodule cannot coincide nontrivially.
Evaluation on one nonzero vector, or dual evaluation, bounds
the dimension of each label block by the larger dimension if
both are labels, and by the dimension of the other module in
the two one-label cases. Thus the contribution divided by
|X||Y| is at most 1/m, where m is the least dimension of a
retained label of **nonzero** weight, with 1/∞=0. This tends
to zero by Claim 10.

Restriction and projection cost at most |X/VX||Y|+|X||LY|
in passing from Hom(X,Y) to Hom(VX,Y/LY). Use

    |X/VX| ≤ |D| hom(X,D),       |LY| ≤ |U| hom(U,Y)

and subadditivity to obtain (1) with a=|D|, b=(1+dim A)|U|
for small enough r. Duality for the opposite algebra and the
negative dual weight gives (2).

## The zero set of the support deficit

In the [compact space of module profiles](2026-12-21-232436-the-face-of-profiles-at-a-torsion-pair.md)
write h_X for the incoming normalized Hom function and h_Xᵒ for
the outgoing one. For every θ the continuous nonnegative function

    w_θ(h_X) = (2 max_{Z⊆X} θ[Z] − θ[X])/|X|

has zero set exactly

    { h : h(T)=0 for T∈T and hᵒ(F)=0 for F∈F }.                 (3)

Here the letters inside a test denote individual objects.
Continuity follows as for strict weights by E-finiteness and
rational approximation. The maximizing submodule can be taken
to be TX. For a fixed object of T the positive lower bound on
weight per dimension of all nonzero quotients applies also to
its trace. Dually for F use the radical of T⁺. This proves that
zero deficit implies both vanishings.

Conversely (3) implies |LX|+|X/VX|=o(|X|) at every fixed r along
any approximating net. For Z=VX/LX in V∩G one has

    θ[TZ] ≤ r|TZ|,           −θ[Z/TZ] ≤ r|Z/TZ|.

Here is a direct verification of the first inequality. For any
nonzero B∈T∩G there is a nonzero map to a retained positive Q,
since G is generated by F⁺ and these labels and Hom(B,F⁺)=0.
It is epic. The kernel K has θ[K]≤θ[TK], and TK belongs to
T∩G, so induction proves the bound. For the second inequality
use the dual argument on F⁺∩V. The class G is submodule closed
and contains F⁺, V is quotient closed and contains T. These
facts justify applying both bounds to the indicated parts of Z.
The support maximum changes by at most a constant times the
dimension removed under passage to a submodule or quotient, by
intersection or taking inverse images. Thus the limiting deficit
is at most r for every r, as claimed.

In particular the only obstruction to the moving Hom conclusion
detected by (1)–(2) on this exposed face lies in fixed stable
tests, with potentially different tests on the two sides.
