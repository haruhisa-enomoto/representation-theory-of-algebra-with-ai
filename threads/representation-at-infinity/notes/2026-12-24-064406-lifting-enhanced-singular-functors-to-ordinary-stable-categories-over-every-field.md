# Lifting enhanced singular functors to ordinary stable categories over every field

Date: 2026-12-24T06:44:06+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A and B be finite-dimensional algebras over any field k.
Use their natural dg singularity categories 𝒮_A,𝒮_B of finite
left modules, with H⁰ denoted by T_A,T_B. Write

    C_A = A-mod / [projectives],        q_A:C_A→T_A

for the ordinary stable category and its functor into the
singularity category. Use minimal projective covers and syzygy
Ω_A on C_A, with fixed choices. Write |X|₀ for the dimension
after removing projective direct summands. Use similar notation
on B. We impose **no** separability assumption.

## 1. The result

**Theorem.** Given a k-linear dg quasi-functor F:𝒮_A→𝒮_B,
there is an additive k-linear functor H:C_A→C_B together with

    η:H Ω_A ≅ Ω_B H,             q_B H ≅ [−a] H⁰(F) q_A               (1)

for some a≥0. It preserves left triangles with the convention of
Section 2. There is one constant C such that |HX|₀≤C|X|₀ for all X.
The second isomorphism in (1) works simultaneously on **all
families** in the sense of Section 3. It is compatible with η.

If F is an equivalence and G is inverse, one can take H and
a corresponding L:C_B→C_A, with shifts a,b respectively, such that

    L H ≅ Ω_A^{a+b},                H L ≅ Ω_B^{a+b}                     (2)

as functors commuting with syzygy, including the signs in Section 2.
The two shifts may be increased by composing the lifts with
appropriate powers of syzygy.

Under separability of the residue algebras, the [bimodule
theorem](2026-12-24-062438-enhanced-singular-equivalences-and-equivalences-of-morita-type-with-level.md) supplies actual tensor functors for this
conclusion. Here the lifting is to the stable categories. It
does not assert existence of exact functors on modules or of
bimodules giving (2).

## 2. Stable diagrams and passage to one stage

Use a small skeleton. For a short exact sequence

    0 → X → Y → Z → 0

take the diagram ΩZ→X→Y→Z with first map δ obtained by lifting
a projective cover P_Z→Z to Y and restricting to its kernel.
Call diagrams isomorphic to these left triangles. The requirement
on H is that ΩHZ→HX→HY→HZ with first arrow H(δ)η_Z^{−1} be
a left triangle.

Two facts about the signs will be useful. In T use qΩZ≅qZ[−1]
via the inverse of the shifted connecting isomorphism for
the projective cover sequence. Then δ represents the shifted
connecting morphism of the original sequence by naturality.
Thus the first map of our diagram has the **unnegated** shifted
connecting morphism convention. Syzygy itself preserves these
diagrams with η=−1 on Ω². Indeed take the horseshoe cover
P_X⊕P_Z→Y using the chosen lift. Its kernel consists of pairs
(u,v) with v∈ΩZ and p_X u=−δv. The sequence of kernels has
connecting map −Ωδ. This works also with nonminimal covers
since the complements are projective. It agrees with using
the exact shift [−1], with sign −1 in commuting with suspension.
Use the iterated signs for higher powers.

We need the following observations about I-indexed families
from [the colimit calculation](2026-12-24-063337-families-in-a-singularity-category-and-the-two-finitistic-dimensions.md#2-maps-and-objects).
Call their singularity category T_{A,I}. We have

    Hom_{T_{A,I}}(qX,qY)
        = colim_d ∏_i Hom_{C_A}(Ω^d X_i,Ω^d Y_i).                      (3)

In particular **one** map of families has representatives at
a common stage. Equality of two such maps holds at some common
further stage. An isomorphism of families is an isomorphism
in the product of stable categories after some common number
of syzygies, by lifting its inverse and two equations.
Any finite diagram of maps and equations among families can
be handled at once. Repetition or restriction of indices is
allowed in these statements.

If a family of diagrams ΩZ→X→Y→Z gives a triangle in T_{A,I}
with the indicated connecting convention, it gives actual left
triangles after some common number d of syzygies, using the sign
(−1)^d on the first arrow. To prove this, replace Y→Z by an
epimorphism by adding the projective cover of Z. Its kernel
gives a left triangle with the same last arrow stably. In
T_{A,I} the two diagrams are isomorphic by the triangle axiom
on that arrow. Apply (3) to the isomorphism, its inverse and
the finitely many commutations. The horseshoe calculation
shows that the comparison diagram stays a left triangle.
This proves the assertion for a family of any cardinality.

## 3. A lift on all objects and maps

For every I we have an exact functor

    F_I:T_{A,I} → T_{B,I}

by extension with the category 𝒲_I=∏_I k-mod in
[the scalar extension formula](2026-12-24-064213-extending-scalars-in-singularity-categories-and-discarding-small-errors.md#2-the-size-bound).
These functors commute coherently with reindexing along functions
J→I. For clarity, in the tensor models send a pure object (X,V)
to (F(X),V), using the graph of F tensored with the diagonal
bimodule of 𝒲_I. This is a quasi-functor by evaluating on
representables. Extend on perfect hulls by derived tensor with
that bimodule. For a reindexing the corresponding composites
identify by the graph of F tensored with the graph of reindexing.
These identifications are associative by the tensor and unit
laws. Equivalently use a roof of dg functors with first arrow
a quasi-equivalence, tensor both arrows with 𝒲_I, and take
perfect hulls. The first arrows are still equivalences and
reindexing commutes on the nose before inverting them. The
same formulas give the ordinary functor for one index and
respect compositions and isomorphisms of quasi-functors.

Take I to be the set of all objects X of C_A and use the family
of those X in T_{A,I}. Represent its image by a family (Z_X)[c]
for one c≥0. We can ensure

    |Z_X| ≤ C max(1,|X|)

with one constant, by using n_X=max(1,|X|) in the [bound for
scalar extension](2026-12-24-064213-extending-scalars-in-singularity-categories-and-discarding-small-errors.md#4-consequence-for-the-choice-of-error).
Indeed that subcategory is preserved by F_I, and increasing
c by taking a common syzygy gives a representative with the
bound. Choose the resulting identification

    θ:q(Z_X) ≅ [−c] F_I q(X).

Reindex this one identification whenever families of A-modules
are given. This choice avoids any issue of compatibility between
unrelated presentations of individual objects.

Now take I₁ to be the set of **all stable arrows** f:X→Y.
There is one map of families q(X)→q(Y), with source and target
reindexed from I, given by those arrows. Transport it by [−c]F_{I₁}
and θ to a map of the two families of Z's. By (3) this is given
by stable maps

    v_f : Ω^d Z_X → Ω^d Z_Y

for one d. On I itself the identity equation holds in T_{B,I}.
For composition, reindex to the set of **all composable pairs**
in C_A. The equation for their composite holds in the singularity
category of these families since it held before applying F.
Likewise use all parallel pairs for addition. For multiplication
by scalars use all pairs (λ,f) with λ∈k. On families, componentwise
multiplication by the varying λ is preserved since F_I acts
as the identity on the 𝒲_I factor, including its endomorphisms
of the unit family. Thus there are only finitely many equations
of families. Increase d using (3) for each. They now hold strictly
in the product stable categories. This gives a k-linear functor
H, with HX=Ω^d Z_X and Hf=v_f at this stage. Linearity and
identity preservation give additivity.

Set a=c+d. By construction for every family of modules and
stable maps the identification

    q(HX_i) ≅ [−a] F_I q(X_i)                                           (4)

is natural for all maps of families taken componentwise, using
the corresponding index set in the notation F_I. This follows
by reindexing the object and arrow families. Object sizes have
the required linear bound since covers have one. In that bound
replace X by a projective-free representative because H respects
stable isomorphisms and takes zero to zero.

## 4. The loop comparison and inverse

On the object family, use (4) for X and ΩX. The isomorphisms
qΩ≅[−1]q and the exact structure of [−a]F_I give the desired
isomorphism from qHΩ to qΩH in the singularity category of
families. It commutes with maps on the arrow family by (4).
Choose representatives for this isomorphism and its inverse
after some further common e by (3), increasing e for their
inverse equations and the naturality equation. Replace H
by Ω^e H and a by a+e. Use (−1)^e times the chosen representative
for η and likewise for its inverse. These are the commutation
maps for the new (4), since the additional [−e] has exactly
this sign. The new H still satisfies all the previous assertions.

Use now the set of all short exact sequences as indices.
The diagrams of Section 2 after applying H and η give a
triangle in the singularity category of families, by (4) and
the compatibility just arranged with the connecting conventions.
By the last observation of Section 2, composing H with one more
fixed power of syzygy gives left triangles in the ordinary stable
category, again with the sign for that power. This completes (1).

For an inverse G construct L similarly. By (4) for L and H
and the isomorphisms on the composites G F and F G we have
isomorphisms for families

    q LH ≅ q Ω^{a+b},                  q HL ≅ q Ω^{a+b}.

These are natural on the respective arrow families and respect
the loop comparisons. Apply (3) to both, their inverses, the
naturality equations, and the equations of compatibility with
the loop comparisons on the object families. After a common
additional t this gives natural isomorphisms

    Ω^t LH ≅ Ω^{t+a+b},                 Ω^t HL ≅ Ω^{t+a+b}

on the stable categories, compatible with syzygy. In the last
compatibilities both sides acquire the same extra sign (−1)^t.
Replace L by Ω^t L and b by b+t. Use the iterated η to commute
H with Ω^t in the second isomorphism. The commutation identifies
the loop comparisons by naturality and iteration of η, with
the sign (−1)^t on both. This proves (2). The same observation
allows arbitrary further increases of either shift.

## 5. Forgetting the diagram and keeping the sizes

In the equivalence case this gives a second proof on the **same
side** of the [resolution growth comparison](2026-12-24-061719-what-the-enhanced-left-singularity-category-remembers-about-all-right-resolutions.md). For
a left A-module X take W_X=Ω_B HX, an actual module independent
up to isomorphism of the chosen representative of HX. Then

    |Ω_B^n W_X| ≤ C |Ω_A^n X|,           |Ω_A^{n+a+b+2} X| ≤ C |Ω_B^n W_X|

with a common C. Indeed Ω_B^n W_X≅Ω_B H(Ω_A^n X) since one
syzygy turns stable isomorphism into ordinary isomorphism.
For the second estimate Ω_A L(Ω_B^n W_X)≅Ω_A^{n+a+b+2} X
by (2) and the loop comparison. Apply the linear bounds. The
same reasoning works on right modules, by [duality](2026-12-24-063017-duality-by-taking-tails-of-complexes-of-vector-spaces.md).
