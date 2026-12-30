# Splitting off bounded bricks from modules on two brick-finite corners

Date: 2026-11-18T17:51:07+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be basic and finite-dimensional over an algebraically closed field.
Fix vertex corners C=uAu and D=vAv, both brick-finite, and write |X| for
ordinary length. Assume A has no infinite family of one ordinary vector
stable at one integral weight. For any finite A-module X put

    r(X) = dim rad End_C(uX) + dim rad End_D(vX),
    b(X) = Σᵢ outside u [top X : Sᵢ] + Σⱼ outside v [soc X : Sⱼ].

**Theorem.** There are a finite list of A-bricks and a constant c,
depending only on A,u,v, such that every X splits as G⊕H with G a sum
from this list and

    |H| ≤ c ( √r(X) + b(X) ).                                    (1)

In particular, on every sufficiently large indecomposable generated
at u and cogenerated at v, the sum r(X) is bounded below by a positive
multiple of |X|². The input can have arbitrary endomorphism algebra.
The corners may overlap or omit ordinary vertices. Consequently, in a
minimum-rank Demonet counterexample the lower bound applies to *every*
sufficiently large brick for *every* top and socle partition. This
strengthens the [bound from brick orbits](2026-11-18-174710-quadratic-radical-endomorphism-bounds-on-generating-and-cogenerating-corners.md).

## Approximation of the two restrictions

Write Y=uX, Z=vX and r=r(X). In Y, let Y₁ be the sum of the nonbrick
indecomposable summands with their full multiplicities. If those
multiplicities are mᵢ, then Σ mᵢ²≤dim rad End_C(Y₁), since each base
endomorphism ring has nonzero radical. By Krull–Schmidt and the uniform
endomorphism bound on the brick-finite algebra C,

    c_C |Y₁|² ≤ dim End_C(Y₁) ≤ 2 dim rad End_C(Y) ≤ 2r.

Among the remaining brick summands discard the types of multiplicity
at most √r. There are only finitely many C-bricks and their dimensions
are bounded. The retained labels are pairwise Hom-orthogonal: any
nonzero map between two distinct ones contributes more than r to the
radical of End_C(Y). Thus Y=Y₀⊕Yₑ with Y₀ a sum from a semibrick and
|Yₑ|≤c₁√r. The same gives Z=Z₀⊕Zₑ and |Zₑ|≤c₁√r. Both statements
include r=0. [Uniform endomorphism bounds on brick-finite algebras](2026-11-18-122129-uniform-hom-bounds-characterize-brick-finiteness.md).

## Quiver indecomposables with small evaluation defects

For a pair of retained finite semibricks use the bipartite quiver Q
on their labels with arrows given by a basis of
Hom_D(vAu⊗_C Lᵢ,Rⱼ). For a Q-module M let φ be its corresponding row
and φ♯ its adjoint column. Define the additive nonnegative integer

    h(M) = dim coker φ + dim ker φ♯.

An object is admissible precisely when h=0. Let F be the rational
cone of admissible multiplicities up to scaling and q the quiver
Euler form. Since the corners are brick-finite, the [two-corner
quiver theorem](2026-11-18-174659-hereditary-quiver-test-on-generating-and-cogenerating-corners.md#finiteness-and-the-fixed-vector-semibrick)
and its ambient stability assertion imply q>0 on F away from zero.

There are only finitely many admissible indecomposables of Q. Indeed
the dimension vector d of every indecomposable satisfies q(d)≤1 by
Kac's root theorem. Strict positivity on the closed cone bounds |d|
for admissible indecomposables, and q(d) then equals 1. Each real
root supports a unique indecomposable up to isomorphism. Moreover
each of these admissible indecomposables is a brick. In its fixed
dimension vector the nonempty admissible open set has only finitely
many isomorphism classes, because its direct summands are admissible
and the list of indecomposables is finite. Hence that open set has
a dense orbit. The stabilizer dimension on this orbit equals q(d)=1
by the quiver orbit formula. Its module is itself indecomposable and
is therefore the unique indecomposable of dimension d. This last step
uses openness in addition to real-root uniqueness. [Kac's root
theorem](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0056/PPN356556735_0056.pdf).

There is a constant c₂ with |M|≤c₂ h(M) for every nonadmissible
indecomposable of Q, where |M| is the sum of its vertex dimensions.
Otherwise choose such indecomposables with |M|/h(M)→∞ and hence
|M|→∞. Pass to a limit z of their dimension vectors divided by |M|.
Every source-subspace inequality for the cone F holds at the unscaled
tuple with error at most dim ker φ♯, by applying the column to the
selected subspaces tensored with their full multiplicity spaces.
Dually every target-subspace inequality holds with error at most
dim coker φ. The limit z therefore belongs to F and has norm one.
But q(d)≤1 for each indecomposable gives q(z)≤0, a contradiction.
Thus every Q-module is the sum of members of the finite admissible
indecomposable list and a module of total length at most c₂ h(M).
Both quivers and lists have only finitely many choices as uX,vX vary.

## Compressing the corner map

Let Y₀,Z₀ be as above. Compose induction from Y₀ with the map to X,
then with the canonical map into Hom_D(vA,Z) and projection to
Hom_D(vA,Z₀). Call the resulting map Φ₀ and write M₀ for the quiver
module specified by its row on v. Set T=A Y₀⊆X, so im Φ₀ is a quotient
of T. All estimates below have constants depending only on A and the
fixed corners.

The quotient X/A(uX) is supported outside u and its top is bounded
by the off-u top of X. Its length is therefore at most |A| b(X).
Adjoining the discarded Yₑ to Y₀ increases the generated submodule
by at most |A||Yₑ|. Thus |X/T|≤|A|(b(X)+|Yₑ|). The kernel of
X→Hom_D(vA,Z) is the largest submodule killed by v: its socle lies
in the off-v socle of X, so its length is at most |A| b(X) by the
injective envelope. Further projection may lose at most
|Hom_D(vA,Zₑ)|≤|A||Zₑ|. The kernel on T of the composite map to
coinduction from Z₀ is at most |A|(b(X)+|Zₑ|).

The coker of the row of Φ₀ on v is the cokernel of vT→Z₀ and has
length at most |X/T|. The kernel of its column on u is the kernel
on Y₀⊆T of the same composite just estimated. Consequently
h(M₀)≤c₃(b(X)+√r). By the preceding section write M₀ as the direct
sum of admissible quiver bricks and a part of length at most c₂h(M₀).
Taking images from induction to coinduction preserves direct sums.
The image of that last part has ordinary length at most a fixed
multiple of its quiver length, by the dimensions of the induced
source labels. The admissible bricks yield A-bricks by the full
Hom calculation. Project off the last part inside im Φ₀. We obtain
K⊆T⊆X with T/K a sum from a fixed finite list of A-bricks and

    |K| + |X/T| ≤ c₄ ( √r + b(X) ).

## Actual direct summands and the pairwise Hom bound

For each brick B on the finite list, consider its multiplicity m
in T/K. In the extension by K, the m coordinates in Ext¹_A(B,K)
span at most dim Ext¹_A(B,K) dimensions. A basis change in the
multiplicity space splits off at least m−dim Ext¹_A(B,K) copies
of B from T, taking zero copies when the difference is negative.
Do this independently for all distinct B. Next, in the extension
of X/T by T, project its class to each block of the copies just
split off. A basis change splits off all but at most
dim Ext¹_A(X/T,B) of those copies from X. Fixed projective
presentations of the finitely many B bound dim Ext¹_A(B,K) by a
constant times |K|. Fixed injective copresentations bound
dim Ext¹_A(X/T,B) by a constant times |X/T|. The sizes and number
of the B are fixed, proving (1). For an indecomposable larger than
all members of the list, G must be zero. In a minimum-rank Demonet
counterexample every proper corner is brick-finite by E-finite descent,
and all nonsimple bricks have disjoint ordinary top and socle. Take
the minimum constant over the finitely many partitions.

For prescribed finite lists of arbitrary indecomposables in the two
restrictions, (1) also holds on arbitrary corners if A has finitely
many bricks of each ordinary vector. Discard all types of multiplicity
at most √r on the prescribed lists. Every nonbrick is then discarded,
since a radical endomorphism on a type of multiplicity m contributes
at least m². Their total length is bounded by a constant times √r
by the fixed lists. The retained types are semibricks as above, and
strict positivity on their cones follows from the ordinary family
assertion of the two-corner quiver theorem. The rest of (1) applies
unchanged.

There is also a consequence for ordinary Hom between two modules.
Assume every wide subcategory of mod A is functorially finite. Fix
a pair of brick-finite corners for Y and a possibly different pair
for X, and evaluate r,b at their respective choices. There is
κ>0 such that whenever [Y]=[X]≠0 and |X|=d,

    dim Hom_A(Y,X) + r(Y) + r(X) + b(Y)² + b(X)² ≥ κ d².            (2)

Indeed the [equal-class Hom theorem](2026-11-18-120607-equal-composition-classes-characterize-all-wide-approximation.md)
gives Hom_A(Y,X)≠0 and excludes any fixed-vector common-weight
stable family. If (2) failed we could take d→∞ with all terms
subquadratic. By (1) each module differs by a direct summand of
length o(d) from a sum from a fixed finite list of bricks. Pass
to limits of the multiplicities divided by d on both lists. The
resulting two weighted sums of ordinary vectors agree and are
nonzero. Every label with positive limiting multiplicity on the Y
side has zero Hom to every such label on the X side, or the original
Hom spaces would have positive quadratic growth. The equality of
the two positive vector sums is a rational linear system and has
a positive rational solution on these supports by density in its
rational kernel. Clearing denominators gives two nonzero actual sums
of these bricks having equal ordinary class and zero Hom. This
contradicts the equal-class theorem and proves (2). All constants
can be taken uniform over the finitely many corner choices in A.
