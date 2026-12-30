# Where maximal quotient conditions can occur on a common stability cone

Date: 2026-12-29T02:24:09+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [minimal face reduction](2026-12-29-013440-reduction-to-the-common-stability-cone-of-a-semibrick.md).
Suppose d is the least dimension of a nonzero face with noncompact
perpendicular but no solution for the missing weight test. Work in
the resulting example with a sincere semibrick sum S over a
finite-dimensional algebra A, common cone D of dimension d and
noncompact V given by

    D = {x : each Sᵢ is x-semistable},               V = {}^⊥S.

Here the Sᵢ are the distinct bricks. The weight convention is
nonpositive on submodules and zero on the object. Write J(x)
for the semistables, t_x for strict positivity on nonzero quotients
and T_x for the corresponding weak class. In particular t_x ⊆ V for
x in D. All torsion pairs below are in finite modules.

## 1. Maximizing the weak conditions

There exists a nonzero real x in D for which

    M(x) = V ∩ T_x

is maximal under inclusion among such classes. One can require
M(x) to contain any given M(y) with y nonzero in D. In fact
normalize in a compact section of the pointed polyhedral cone D.
Along a chain of classes the conditions of containing each of
them are closed, given by the quotient inequalities. Compactness
gives an upper bound and Zorn's lemma applies.

For any nonzero weight in D this class is strictly smaller than V.
Indeed by the cone criterion take a nonzero X in V whose class is
a sum of classes of submodules of S, after taking a multiple.
If M(x)=V, all the terms of this equality are x-semistable by
the signs. Split submodule classes into submodules of individual
Sᵢ by intersection and projection. Add their complementary quotients
to X, omitting quotients by zero and by the whole summand. These
are in V by the semibrick condition and are x-semistable. This gives
a nonzero member of V ∩ J(x) with class in the span of the Sᵢ,
contradicting [the common-weight obstruction, §3](2026-12-29-020045-equal-classes-at-one-semistable-weight.md#3-the-minimal-face-version-and-tilted-deletion).

For brevity, let U range over the functorially finite torsion
classes inside V for which all the Sᵢ[1] are simple in the heart

    H = U^⊥[1] ∗ U.

A maximal M(x) cannot be contained in such a U. Indeed U is strictly
smaller than V by noncompactness. There is a shifted simple C[1] of
H outside the Sᵢ[1]. Take a simple quotient of the shift of a
nonzero member of V ∩ U^⊥, which exists by torsion decomposition.
There are no maps to ordinary modules or to Sᵢ[1]. Then C belongs
to V by simplicity and every proper quotient of C belongs to U.
For the latter, any nonzero quotient in U^⊥ gives a heart quotient
of C[1], hence must be an isomorphism. Apply this to the torsion-free
quotient of the proposed proper quotient.

Give Sᵢ[1] and C[1] size zero and each other simple of H size one.
This gives a nonzero weight v by the ordinary Grothendieck group
identification since d≥3. It belongs to D because it kills the Sᵢ
and is nonpositive on U^⊥. It is nonnegative on U. Therefore M(v)
contains U and also C, proving the assertion.

## 2. All proper faces have finite upper and lower bounds

Let G be a nonzero proper face of D. Write B for the sum of the
stable factors of S at a relative-interior point of G and let
J=Filt B. Write g=dim G. Both Filt Fac B and Filt Sub B are
functorially finite by the minimal face reduction. Thus J is a
finite module category of rank n−g where n is the ambient rank.
Indeed the shifts of the Bⱼ are simple in the finite tilt at

    V_G = {}^⊥B

by the face result, and their classes span the annihilator of G.
They generate a Serre subcategory in that tilt, giving the asserted
description of J by unshifting.

The semibrick S is left and right finite inside J. In fact give
the Bⱼ[1] size zero and all other simples in the tilt at V_G
size one. The resulting ordinary weight p belongs to G, has
J(p)=J and lies in the relative interior of G. For this, it is
positive on nonzero V_G and nonpositive on V_G^⊥, with equality
there exactly on J. It makes S semistable since S is filtered by
the Bⱼ. The submodules from the original chain defining B stay tight,
and every new tight submodule of S would be in J, hence was
already tight throughout G. This proves the assertions on p.
It is covered by the
[prescribed-weight criterion](../../brick-semibrick-bicompact/CLAIMS.md#23-stability-at-the-prescribed-rational-weight)
since J has finitely many simple types. Now use §2 of the minimal
face reduction.

In particular the following is a functorially finite torsion class
inside V, making all Sᵢ[1] simple,

    U_G = V_G ∗ ({}^⊥_J S).

Here ∗ lists the subobject first. This follows by
[the tilt at a covered weight](2026-12-29-003955-three-surviving-vertices-by-tilting-and-deleting-a-simple.md#4-obtaining-a-shifted-simple).
For clarity the argument works for the displayed p with t_p=V_G
even if its fan cone has dimension greater than one. The internal
perpendicular is functorially finite. Its extension by t_p is the
intersection of T_p with the left perpendicular of its internal
torsion-free class. Both it and its ordinary right perpendicular
have finite generators for the respective closures by the two
weight torsion pairs and their internal counterparts. Apply
bicompactness. A nonzero quotient of Sᵢ[1] in this tilt is Y[1]
with Y in U_G^⊥ and ordinary cokernel of Sᵢ→Y in U_G. The p signs
give Y in J. Therefore some map Y→S is nonzero. It cannot kill
the image of Sᵢ, and the resulting composite splits the original
map, proving simplicity.

For **every** x in the relative interior of G we have M(x) ⊆ U_G. Indeed the V_G-free
quotient of X in M(x) belongs to Filt Sub B. Its weight is at
least zero since it is a quotient, and at most zero since the
Bⱼ are x-stable. Thus each nonzero piece of the filtration, refined
to submodules of individual Bⱼ, is a whole Bⱼ. The quotient is in
J and still in V, proving the inclusion. By §1 a maximal M(x)
must therefore have x in the relative interior of D.

We also have a lower bound. Put

    T = Filt Fac B,     U₀ = T ∩ {}^⊥B,
    L_G = U₀ ∗ U₁,       U₁ = (Filt Fac_J S) ∩ {}^⊥_J S,

where the last construction takes place inside J. Then L_G too
is a functorially finite torsion class inside V making all Sᵢ[1]
simple. In fact for U₀ and U₁ separately use
[left finite deletion, §1](2026-12-29-010334-deleting-a-left-finite-part-of-the-test-semibrick.md#1-the-smaller-tilt).
We have T ∩ U₀^⊥ = J. Thus the U₀-free quotient of any member
of T lies in J, giving

    L_G = T ∩ {}^⊥(U₁^⊥_J),           L_G^⊥ = U₁^⊥_J ∗ T^⊥

by the torsion decompositions. This proves torsion closure and
functorial finiteness by bicompactness as before. The inclusion in
V follows since U₀ has no maps to B and U₁ has no maps to S.
For simplicity a heart quotient Y[1] of Sᵢ[1] now has Y in T
by the ordinary cokernel and image, hence in J since Y is in
L_G^⊥. It gives an internal quotient at U₁ because the cokernel
belongs to L_G ∩ J=U₁ and Y to U₁^⊥_J. Thus it is zero or the
whole shifted simple.

For each y in G, the modules Bⱼ are y-semistable. Therefore
L_G ⊆ T ⊆ T_y, so L_G ⊆ M(y). In particular the relative
interior has the bounds

    L_G ⊆ M(y) ⊆ U_G,            y in relint G.

## 3. Strict positivity excludes a maximal class

Let x give a maximal M(x). For **every** functorially finite U
inside V making all Sᵢ[1] simple, the inclusion U ⊆ t_x is
impossible. Here x need not be rational.

Suppose otherwise. Use the size w on H giving zero to all Sᵢ[1]
and one to every other simple. It kills S, is positive on nonzero
U, and is nonpositive on U^⊥ with equality there precisely on
Filt S. The positivity on U follows since there are no maps from
a shifted simple to an ordinary module. In particular w belongs
to D. Since U has a finite generator under quotients and extensions,
there is a sufficiently small real ε>0 for which

    y = x − εw

is strictly positive on nonzero U. It suffices to test the finitely
many nonzero quotient classes of a generator. As x belongs to the
relative interior of D we may take y there too.

For any nonzero X in M(x) take the U-radical. The remaining quotient
R is in M(x) ∩ U^⊥. If nonzero it has w[R]<0 since V has no
nonzero member in Filt S. Thus y is strictly positive on this
remaining quotient when nonzero, and also on the radical when
nonzero. Hence M(x) ⊆ t_y by quotient closure. Maximality gives

    M(x) = t_y = M(y).

There is no nonzero object in V ∩ J(y). Since all Sᵢ are y-stable,
every simple of J(y) outside their list would belong to V. Thus
J(y)=Filt S.

We justify using a rational weight in this last argument. For
any nonzero R as above there is a uniform bound

    length_A R ≤ C (−w[R]).

Indeed R[1] has no quotient among the Sᵢ[1]. In the finite module
heart it is therefore a quotient of a sum of the projectives at
the other vertices. The number of copies needed is at most −w[R]
by taking a projective cover and counting simple multiplicities.
Ordinary length is bounded by a constant times heart length on
shifted objects, by the finitely many simple classes and the
Grothendieck group identification. For the U part the same
positive margin for y after length normalization follows from the
finitely many quotient classes. Thus y is uniformly positive on
nonzero M(x) after normalization. Any sufficiently close rational
weight in the span of D is still in its relative interior with this
positivity. Replacing y by such a weight gives the same conclusion.

Now y is covered by finiteness of the simple types in J(y).
The class t_y is functorially finite and the Sᵢ[1] are simple
in its tilt by the completion at a covered weight. This contradicts
§1.

## Canonical implications

For a minimal failure a maximal class of weak quotient conditions
must be realized in the relative interior and avoid strict
positivity on each of the finitely many lower bounds L_G. These
are finite tests using a torsion generator for each proper nonzero
face. In particular, covering the relative interior of D by the
regions of strict positivity on these generators and all their
nonzero quotients rules out such a failure. The same conclusions
hold on the opposite side.
