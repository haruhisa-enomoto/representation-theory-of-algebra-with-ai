# Uniform one-sided perturbation at a rational weight

Date: 2026-12-29T04:49:57+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Over an Artin algebra use the class space of finite modules.
For a weight x write T_x and t_x for the classes of nonnegativity
and strict positivity on nonzero quotients, respectively. Write
F_x for nonpositivity on all submodules and J(x)=F_x ∩ T_x
for the semistable category. Fix a norm on the weight space.

**Theorem.** For any rational x there is a constant C such that
for every real v nonnegative on J(x) one has

    v[Y] ≥ −C ‖v‖ x[Y]      for every Y in T_x.                       (1)

In particular, in a neighborhood of x one has

    T_x ⊆ T_y   iff   y is nonnegative on J(x).

Under the same condition t_x ⊆ t_y in this neighborhood.
There is a dual statement for the two submodule tests. The
neighborhood is independent of the direction. No finiteness
condition on the stable types is needed.

## 1. A finite list in the tilted heart

Scale x to be integral. Use the HRS heart

    H = F_x[1] ∗ t_x

where the shifted term is the subobject. Its nonnegative integral
size is x evaluated on alternating ordinary cohomology. The zero
objects for this size are precisely J(x)[1], a Serre subcategory.
Indeed the degree-zero term has strictly positive weight if nonzero,
and weight zero on the shifted part amounts to semistability.
These are the weight and tilt conventions of the
[length quotient argument](2026-12-27-190020-splitting-all-powers-at-a-missing-stability-weight.md#1-a-finite-set-of-tests).

Every object of H has a largest subobject of size zero. For an
ordinary member of t_x this is zero by the degrees. For F[1] with
F in F_x it is L[1] for the largest tight submodule L of F.
Indeed L is semistable and F/L belongs to F_x with every nonzero
submodule strictly negative. Thus the sequence after shifting is
exact in H and no map from J(x)[1] to the last term is nonzero.
This proves the assertion for an arbitrary object by its two parts.

Let I be an ordinary finite injective cogenerator and let A be its
t_x-radical. There is a finite filtration of A in H with factors
B₁,…,Bₘ of positive size such that **every nonzero H-subobject**
of Bᵢ has the same size as Bᵢ. Indeed A has no nonzero subobject
of size zero. Choose a nonzero subobject of least positive size.
In the quotient take the largest size-zero subobject and enlarge
the chosen subobject by its inverse image. This does not change
its size. Every nonzero subobject of the enlargement has positive
size by the ambient assumption and at least the chosen minimum.
The remaining quotient again has no nonzero size-zero subobject.
Iteration terminates by integer size. An empty list suffices if A=0.

## 2. The estimate

Every X in t_x embeds into a finite sum of copies of A in H.
Indeed an ordinary embedding into a sum of copies of I factors
through the radical. The resulting injection has cokernel in t_x
by quotient closure, so is monic in H too.

Intersect with the filtration on this sum obtained by concatenating
copies of the fixed filtration. A nonzero factor Z in the induced
filtration on X is a subobject of some Bᵢ with quotient in J(x)[1].
Thus for some ordinary semistable N,

    [Z]=[Bᵢ]+[N],             x[Z]=x[Bᵢ]≥1.

Consequently v[Z]≥v[Bᵢ] under the sign hypothesis. The finite list
gives (1) on t_x by summing, with C any common bound on the
dual norms of [Bᵢ]. The t_x-free quotient of any Y in T_x belongs
to J(x), so the estimate holds on T_x as well. Undo the integral
scaling, adjusting C.

Apply (1) with v=y−x and C ‖v‖<1. The signs are preserved on T_x
and strictly on t_x, also on the quotients by quotient closure.
The converse follows from J(x) ⊆ T_x. Ordinary duality and sign
reversal give the dual assertion.

## Canonical implications

In the [common cone setting](2026-12-29-013440-reduction-to-the-common-stability-cone-of-a-semibrick.md)
let x be rational in the relative interior of D. If v kills the
test semibrick and is nonnegative on J(x), then x+εv stays in D
and preserves M(x) by inclusion for all sufficiently small positive
ε. Thus if the ray of x is isolated among the rays giving a maximal
class M(x), the test of claim 118 holds there. This uses inclusion
followed by maximality, without a claim of local constancy on all
of D.
