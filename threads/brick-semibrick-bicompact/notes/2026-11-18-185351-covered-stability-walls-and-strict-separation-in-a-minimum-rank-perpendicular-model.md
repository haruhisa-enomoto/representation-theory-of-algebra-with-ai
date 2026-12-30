# Covered stability walls and strict separation in a minimum-rank perpendicular model

Date: 2026-11-18T18:53:51+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let K={}^⊥N be a functorially finite torsion class of a finite-dimensional
algebra B over an algebraically closed field, with N finite. Assume the
following properties.

- The class K contains infinitely many bricks. Each brick in K has only
  finitely many bricks orthogonal to it in both directions within K.
- If X∈K and an arbitrary Y∈mod B have the same nonzero ordinary class,
  then Hom_B(X,Y)≠0.
- For finite X∈K and arbitrary finite Y, both T(X) and K∩{}^⊥Y are
  functorially finite in mod B.

Every brick-infinite E-finite algebra over the field supplies such
a model by the [common perpendicular construction](2026-11-18-185049-opposite-relative-simples-in-a-brick-infinite-perpendicular-with-finite-orthogonal-sets.md).
The construction also provides non-functorially finite classes in [0,K],
orthogonal relative simples of arbitrarily large lengths at each such
class, and two-sided proportional copies. Its proofs of those conclusions
use only the three displayed properties and functorial finiteness of K.

Write C_N for the closed rational cone of weights nonpositive on all
submodules of N. Every nonzero module in K has its entire semistability
wall in C_N covered by finitely many two-term silting cones of B, meaning
the intersection of its wall with C_N. If models with the displayed
properties exist, choose one with the fewest ordinary B-simples. In this
model the covered locus is relatively open and locally admits a finite
cover by chambers' closures in C_N away from zero. At any non-functorially
finite t⊂K, every nonzero weakly separating weight θ strictly separates
the two sides inside K. Its values on all relative simples in K tend to
zero as their lengths tend to infinity, without normalizing by length.
Between any distinct comparable non-functorially finite classes in [0,K]
there is a functorially finite class.

## Finite wall covers in the cone determined by N

Every integral point in C_N is covered. A missing integral weight there
would yield an infinite common-vector stable semibrick in K by the
[presentation-space theorem for C_N](2026-11-18-183353-arbitrary-targets-and-integral-weights-in-the-smaller-perpendicular-algebra.md#a-cone-with-integral-coverage).

Across this whole cone only finitely many isomorphism classes of
stable bricks outside K can occur. Such a stable brick Y maps
nontrivially to N. At its weight, every proper nonzero quotient of
Y has positive weight and every submodule of N has nonpositive weight.
Thus Y embeds in N. On the relative interior of each face of C_N,
the submodule vectors of N on which the weight is zero are fixed.
Every embedded stable submodule of N stays stable throughout that
face's relative interior, since its proper submodules are also
submodules of N. At a single weight ξ these submodules belong to
the largest ξ-semistable submodule of N. Indeed each lies in the
nonnegative torsion radical of N, itself semistable since N is in
the nonpositive torsion-free class. The intrinsic simple subobjects
of this finite-length semistable module have only finitely many
isomorphism types. The cone has finitely many faces.

Fix a brick E∈K. Where E is stable in C_N, all other stable bricks
inside K are orthogonal to E and belong to one finite list. Together
with the exterior list just proved this gives finitely many candidates.
Partition the stability cone of E inside C_N by the hyperplanes for
their whole classes and for all their proper submodule vectors. This
is a finite partition into relatively open convex rational polyhedral
cells, on each of which the stable objects and hence their filtration
category are constant.

Along any segment of a cell, the two numerical torsion pairs are
constant. For each finite module, take the filtration by its strict
torsion radical, its nonnegative torsion radical and the whole module.
The middle subquotient belongs to the fixed semistable category. The
strict signs for the quotient vectors of the first term and the
submodule vectors of the last quotient persist on a neighborhood of
each parameter. Uniqueness of the torsion radicals now makes this
filtration locally constant along the segment, hence constant. Each
cell contains a rational point and therefore lies in a single
presilting cone by TF equivalence. [Asai, theorem on TF equivalence
of the positive cone of a two-term presilting object](https://arxiv.org/abs/1905.02180v2).

For any brick E∈K the strict stability cone meets C_N. To see this
impose weight zero on E and strict negativity on the classes of
proper nonzero submodules of E and all nonzero submodules of N.
Failure of separation modulo [E] would give a nonzero sum of these
submodule classes equal to a positive multiple of [E], after clearing
denominators and comparing lengths. The corresponding sum receives
zero Hom from E, contrary to the equal-class property. The closure
of the strict cone inside C_N contains the whole semistability wall
there, by interpolating with this strict weight. Taking the finite
union of the closed chamber cones found above thus covers the wall.

For a general nonzero M∈K at a point of its semistability wall, choose
a simple quotient in the semistable category. It is an ordinary quotient
of M and lies in K. Across the whole wall there are only finitely many
possible isomorphism types of such quotients. On the relative interior
of a face of the wall, which submodules of M have weight zero is fixed.
A quotient M/U by one of these submodules is stable exactly when no
strictly intermediate submodule of M has weight zero. This test is
constant on the face, and at one weight the possible simple quotients
are factors of the finite semistable module M. Finitely many brick
walls therefore give the required finite cover.

## Passing to a smaller algebra at a covered weight

For ξ∈C_N set U=T_ξ, V=T̄_ξ and W=W_ξ. The strict positive-quotient
condition implies U⊆K. Suppose ξ≠0 is covered. The interval [U,V]
identifies with the torsion lattice of W via intersection with W.
Both endpoints are functorially finite, W has a finite algebra model
with fewer simple classes, and the correspondence preserves and
reflects functorial finiteness. [Jasso, reduction of torsion classes](https://arxiv.org/abs/1302.2709v4),
[Asai, two-term reduction of numerical torsion pairs](https://arxiv.org/abs/1905.02180v2).

The torsion class K₁=K∩W in W corresponds to K∩V. It is the left
perpendicular inside W to the largest ξ-semistable submodule N₁
of N, since every image of a W-module in N lies in N₁. Write
V={}^⊥N_V with N_V finite. Then K∩V=K∩{}^⊥N_V is functorially
finite, and so is K₁ inside W. For finite X∈K₁ its generated W-torsion
class corresponds to U∨T_B(X), which is generated by X and a finite
generator of U, all in K. For finite Y∈W, K₁∩{}^⊥_W Y corresponds
to K∩{}^⊥_B(N_V⊕Y), since Y receives zero Hom from U. Both are
therefore functorially finite. Full exact embedding of W preserves
Hom, and equal intrinsic ordinary classes give equal B-classes, so
the equal-class property holds with an arbitrary W-target. Finiteness
of each brick's orthogonal set inside K₁ is inherited from K.
Consequently whenever K₁ is brick-infinite it gives a model of
the same kind with fewer simple classes.

Choose a model of minimum rank. At every covered nonzero ξ∈C_N,
K₁ must be brick-finite. Thus [U,K∩V] is finite and every member is
functorially finite. Indeed each torsion subclass of K₁ is generated
by its bricks, by induction on length using a proper nonzero
endomorphism image and cokernel of a nonbrick. In a neighborhood of
ξ one has U⊆T_ζ⊆V: require strict positive weights on all nonzero
quotients of a finite generator of U and strict negative weights
on all nonzero submodules of a finite cogenerator of V^⊥. For ζ
also in C_N, T_ζ⊆K, so T_ζ belongs to the finite interval just
described. Whenever T_ζ is functorially finite, ζ belongs to the
closed chamber of T_ζ. Indeed adding a small positive multiple of
an interior chamber weight makes all signs strict on T_ζ and its
right perpendicular; the resulting weights lie in that chamber.
This proves relative openness and the finite local cover.

## Arbitrary nonfinite cuts and unnormalized weight limits

For t⊂K non-functorially finite and f=t^⊥ there is a nonzero weak
separator θ, meaning θ≥0 on t and θ≤0 on f. For each finite selection
in t its generated torsion subclass is functorially finite, so a
chamber weight separates that list from f. Compactness of the unit
sphere gives the weak separator. Any such θ belongs to C_N and
satisfies T_θ⊆t⊆T̄_θ. If θ is nonzero and covered, t belongs to the
finite interval of the previous paragraph, a contradiction. Thus θ
is missing. By wall coverage W_θ∩K=0. For each M∈t the quotient
by its strict torsion radical is in W_θ∩K, so t=T_θ. A nonzero
M∈f∩K with θ[M]=0 would also be semistable. This proves strict
separation on K. Conversely every missing direction in C_N has
T_θ⊂K non-functorially finite, by the chamber-closure observation.

Fix this θ. All sufficiently long f-relative E′ in K contain any
fixed f-relative E∈K. The proper quotient E′/E belongs to t, so
0<−θ[E′]≤−θ[E]. Similarly any sufficiently long t-relative D′
surjects onto any fixed t-relative D, giving 0<θ[D′]≤θ[D].
The two absolute weight functions therefore converge to their
respective infima as the lengths tend to infinity.

Choose a chain of proper embeddings Eᵢ→Eᵢ₊₁ as in the paired
construction. The strictly positive weights of the quotients add
to at most −θ[E₁]. Filtering the quotients by t-relative simples
shows that the infimum on that side is zero. Next take the paired
surjections Dᵢ₊₁→Dᵢ. Their weights tend to zero and stay strictly
positive. There are infinitely many strictly negative kernel weights,
and their absolute values tend to zero. Filter those kernels by
f-relative simples. Every f-relative simple outside K embeds in N
since its nonzero map to N∈f must be monic. The strictly negative
weights on such factors, if any, have absolute value bounded below
by a positive constant, by the bound ℓ(N) on their lengths. Thus
on late kernels of strictly negative weight some factor in K has
arbitrarily small strictly negative weight. This proves the other
infimum is zero. The argument permits semistable factors outside K.

Finally let t⊊s be non-functorially finite classes in [0,K] with
nonzero separators θ,η respectively. The segment between them avoids
zero since both are strictly positive on nonzero objects of t.
For every interpolated ψ one has t⊆T_ψ⊆s by strict positivity on t
and weak negativity on s^⊥. Suppose all these classes were nonfinite.
Then W_ψ∩K=0 throughout. Every simple factor of every ψ-semistable
module embeds in N, so it has nonpositive weight throughout C_N.
For a fixed module M, decompose it at T_ψ. The strict signs on the
torsion submodule persist locally. Submodules of the torsion-free
quotient with strictly negative weight keep that sign locally.
Those with zero weight are ψ-semistable and thus have nonpositive
weight throughout C_N by their simple filtrations. The same torsion
decomposition therefore persists along a neighborhood on the segment.
Connectedness makes it constant for each M, contradicting the distinct
endpoints. Some T_ψ is functorially finite and lies strictly between
them.

In particular for each fixed pair of positive integers a,b, the
differences a[Dᵢ]−b[Eᵢ] for opposite relative simples in K with both
lengths tending to infinity eventually leave every bounded set.
A recurring vector would have a fixed strictly positive θ-value
and simultaneously values tending to zero. Different normalized
composition limits and unbounded unnormalized differences remain
possible.
