# Crossing the submodule cone with the Euler form

Date: 2026-12-28T22:44:04+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## The theorem

Let A be a finite-dimensional algebra over any field k and W a sincere
finite right module. Let V = {}^⊥W be its left Hom-perpendicular.
Suppose V is noncompact as a torsion class. If A is hereditary or has
radical square zero, there is a rational weight θ outside the two-term
silting fan satisfying

* θ is nonpositive on all submodules of W.
* If v vanishes on all θ-tight submodules of W and is nonnegative
  on all θ-semistable modules, then v is proportional to θ.

Here tight means weight zero, and semistable means weight zero with
all submodules of nonpositive weight. These are the hypotheses
of the [splitting theorem](../CLAIMS.md#118-a-missing-stability-weight-forces-splitting-on-all-powers)
in arbitrary rank.

The algebra here is the algebra of a **finite closed family** in
the application, after taking the indicated quotients. Heredity of
an algebra presenting the ambient category would be a different
hypothesis.

## 1. The hereditary case

Let C be the cone of classes of submodules of W in real composition
coordinates and K its negative polar. Both are rational polyhedral.
Sincerity gives full dimension for C, by a composition series of W.
Write Φ for the isomorphism from the module class space to the weight
space given by

    Φ([Y])([L]) = dim Hom(Y,L) − dim Ext¹(Y,L).

In fact a finite projective resolution identifies the projective
and ordinary lattices, and the evaluation pairing of projectives
with simples has positive diagonal entries, allowing division rings.

We argue in least rank among hereditary failures. Each extreme ray p
of K is covered, since otherwise its tight tests alone suffice. For
each such p the category J(p) of semistables is a module category of
rank one less. It is hereditary. Indeed for any two successive short
exact sequences in J(p), the first extension lifts across the middle
inclusion of the second by hereditary vanishing in mod A. Its lifted
middle is still semistable by extension closure, so the Yoneda product
vanishes internally. The largest p-tight submodule W_p is sincere
there. By [lifting the test from J(p)](2026-12-28-222303-lifting-a-missing-weight-from-a-semistable-category.md),
its left perpendicular there is compact.

Put F = FiltSub W and let F_num consist of modules all of whose
submodule classes lie in C. The [cone criterion](2026-12-27-195936-marked-quotients-and-a-reduction-of-the-submodule-cone.md#6-retaining-only-the-submodule-cone)
gives a nonzero X in V ∩ F_num. The last paragraph of
[the lifting proof](2026-12-28-222303-lifting-a-missing-weight-from-a-semistable-category.md)
then shows that **every** such X has class in the interior of C,
using exactly the compactness of the reduced perpendiculars above.

We show that the possible rational directions of nonzero classes
in V ∩ F_num are precisely

    C ∩ Φ⁻¹(K),   excluding zero.                                   (2)

Necessity follows from the definition, since any map from X to a
submodule of W vanishes. For sufficiency let d be a nonzero rational
point of (2). After positive integral scaling it is the class of a
sum Y of submodules of W. Thus Y belongs to F_num by intersecting
submodules with a filtration. Take a projective resolution

    0 → a → b → Y → 0.

The space of maps a^m → b^m has, for a suitable m over an algebraic
closure, a nonempty open on which evaluation at W is injective.
Indeed the inequalities Φ(d)[L] ≤ 0 for L ⊆ W are precisely the
no-shrunk-subspace inequalities of the
[matrix argument, §2](2026-12-27-190020-splitting-all-powers-at-a-missing-stability-weight.md#2-matrices-of-generic-size).
For a subspace U of Hom(b,W) take L the sum of its images. Composing
U with Hom(a,b) spans Hom(a,L) by projectivity, of dimension at least
dim Hom(b,L) and hence at least dim U. This computation is over k
before applying the matrix blowup theorem.

There is a second nonempty open in the same affine space on which
the map is monic and its cokernel receives no maps from any of
the finitely many M_p = H⁰(P_p), with P_p a presilting complex on
each extreme ray p. Indeed for covered p,

    Hom(M_p,Z) = 0    iff    p is nonpositive on all submodules of Z.

For the forward implication use Euler evaluation on submodules.
Conversely a nonzero image of M_p is a quotient on which H¹ from
P_p vanishes by presilting and right exactness. It has positive
weight. This argument gives the equivalence over k. To see openness
on the monomorphism locus, on minor charts the cokernels have fixed
vector space dimensions and action matrices regular in the entries.
Use the kernel test on the linear equations for module maps. The
original resolution repeated m times gives a point, also after scalar
extension by base change of Hom.

Intersect the two opens and take a point over some finite extension.
Restrict its monomorphism and cokernel to k. Both Hom vanishings
persist by adjunction (for the W test use the evaluated matrix, or
the duality of a finite field extension as a k-vector space with its
regular action). Its cokernel therefore lies in V ∩ F_num and has
class a positive multiple of d. This proves (2).

Finally Φ([X]) belongs to K for the interior witness X. The class
of the negative of a nonzero projective belongs to Φ⁻¹(K) but lies
outside C. Take a segment from [X] to such a class avoiding zero.
This is possible in rank ≥ 2 by independence of the indecomposable
projective classes. Rank one has only compact torsion classes.
The first exit from C is a rational nonzero boundary point still
in Φ⁻¹(K). By (2) it gives a boundary witness, a contradiction.

## 2. Radical square zero

Pass to a basic algebra, with radical J. Take a nonzero X in
V ∩ F_num as above. Partition the vertices as F₀, the types in
the socle of W, and T₀, the rest. Use e_F and e_T for the two sums
of primitive idempotents. Since J²=0, WJ is supported on F₀.
The top of X is supported on T₀ since X has no map to W. Hence
X is generated by Xe_T, and Xe_F lies in XJ.

Kill all radical blocks except e_T J e_F, obtaining a quotient B.
Its simple types are unchanged. Its projective radicals are sums
of simples at F₀, which are projective, so B is hereditary. Both X
and

    W' = We_T ⊕ soc W

are B-modules. The latter is a submodule of W since WJ ⊆ soc W.
It has the same submodule cone. In fact for L ⊆ W, the intersection
L ∩ W' has quotient in L supported on F₀, and every simple there
already embeds in W'. In particular W' is sincere.

We still have Hom(X,W')=0 and X belongs to the numerical class for
W'. The cone criterion makes the B-perpendicular noncompact. Apply
§1. Tight rows impose the same vanishing conditions in both settings
since they generate the same exposed face of the common cone. All
B-semistables stay semistable over A. Missingness persists since
infinitely many stable types persist, by
[the specified-weight theorem](../../brick-semibrick-bicompact/notes/2026-12-22-113255-families-at-the-specified-rational-weight-over-any-field.md).
This proves the assertion. The same transfer works with any
hereditary quotient retaining the simple types and a test submodule
with the same cone and noncompact perpendicular there.

## Canonical implications

Under the hypotheses of [claim 114](../CLAIMS.md#114-equidistribution-with-full-hull-under-ar-duality),
work first over a local Artinian base with residue field k, and
write κ = max(ℵ₀,|k|). If a finite deflation-closed T has a hull
represented only on that side, form the endomorphism algebra of
a basic generator of T/[Q(0)] and reduce modulo the maximal ideal
of the base. If this algebra is hereditary or radical square zero,
there are κ inflation labels outside S(0) every subset of which
is inflation-closed together with S(0). Indeed the perpendicular
is noncompact by claim 117 and
[central reduction, §5](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#5-passing-through-the-central-radical).
Apply the theorem, then the splitting and
[lifting argument](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md#1-lifting-a-family-from-the-homotopy-category).
The dual statement holds as well.

Consequently in a category with at most κ indecomposable types,
any discrepancy at a finite size would require a one-sided input
on the larger side outside these cases. Indeed the common
functorially finite part matches. The remaining larger side must
itself have at most κ inputs, and the smaller side would have at
least κ upon the existence of even one such input on the larger side.
This applies in particular in the exact case with a projective
generator or an injective cogenerator. Different local factors may
be treated separately and the counts convolved.
