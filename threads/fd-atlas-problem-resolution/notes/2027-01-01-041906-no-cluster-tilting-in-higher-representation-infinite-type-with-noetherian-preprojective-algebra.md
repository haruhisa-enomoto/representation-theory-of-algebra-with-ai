# No cluster tilting in higher representation infinite type with noetherian preprojective algebra

Date: 2027-01-01T04:19:06+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Statement and dependencies

**Theorem.** Let Λ be n-representation infinite with n≥2 over
any field k. If its higher preprojective algebra A is left and
right noetherian, mod Λ admits no n-cluster tilting subcategory.

More generally no additive summand-closed C with

    𝒫 ∨ ℐ ⊆ C ⊆ 𝒫 ∨ ℛ ∨ ℐ

can be functorially finite, assuming rigidity of the regular
objects of C in the linear growth case.

We use the following earlier results, with their conventions.

* The [prime decomposition application](2027-01-01-033857-prime-decomposition-and-the-cluster-tilting-obstruction-for-noetherian-higher-preprojective-algebras.md)
  permits working with prime A, by choosing an indecomposable
  factor of largest growth.
* The [growth note](2027-01-01-034905-growth-of-opposite-twists-excludes-cluster-tilting-in-even-and-small-higher-dimension.md)
  provides the HIO–Minamoto description and the Hilbert
  quasi-polynomials. Write h(m)=dimₖ Aₘ. It is comparable to
  (m+1)ᵈ for an integer d. Graded pieces of finitely generated
  graded modules on either side have eventual quasi-polynomial
  dimensions of degree at most d, with a fixed common period p.
  The case d=1 is settled in that note.
* In the remaining cases the [simple object obstruction](2027-01-01-040456-a-simple-object-obstruction-for-odd-higher-dimension.md)
  reduces the problem to ruling out a simple S in qgr A
  having bounded positive sections and negative sections of
  growth degree d−1, where d≥3. We prove this exclusion for
  d≥2.
* We use the homogeneous nonzerodivisor and degree-zero fraction
  arguments in the [Goldie note](2027-01-01-032554-a-transcendental-parameter-excludes-cluster-tilting-for-semiprime-goldie-higher-preprojective-algebras.md).
  Those parts work over arbitrary k.

The new argument studies the positive orbit of S as a family of
bounded-dimensional representations. Its generic action detects a
simple component of the degree-zero fraction ring. Using the
center of this component for interpolation gives two bounds with
incompatible growth in the number of parameters.

## The section spaces

Suppose such a simple S exists. Let O be the image of A in
qgr A of left modules, and write

    Uⱼ = Hom(O,S(j)),           E=End(S),         j∈ℤ.

Thus E is a finite-dimensional division algebra acting on the
left, commuting with the left A-action on the section module
U=⊕ Uⱼ. Write D for k-duality. By assumption dim Uⱼ is bounded
as j→+∞, hence eventually constant on each residue class
modulo p. Write w(m)=dim U_{−m}. It has growth degree d−1.
All sufficiently positive components are nonzero since U in
high degrees is generated in each step over A₀=Λ by A₁ and
S is nonzero. Distinct twists of S are nonisomorphic, since
otherwise w would be bounded.

For j sufficiently large the sheaf S(j) is the module Uⱼ
in the derived equivalence, with twist Φ=νₙ⁻¹. For all m≥0,

    U_{j+m} = Aₘ ⊗_Λ Uⱼ,           U_{j−m} = Hom_Λ(Aₘ,Uⱼ).       (1)

Indeed Φᵐ is Aₘ⊗ᴸ_Λ− and ΦᵐΛ=Aₘ. The identifications are
by multiplication and its adjoint. In particular the graded
right module

    N(j) = D Uⱼ ⊗_Λ A

has degree m component D U_{j−m}, with transposed action.

For a fixed finite set of distinct integers t, the maps

    Aᵢ → ⊕ₜ Hom_E(Uₜ,U_{t+i})                                  (2)

are onto for i sufficiently large. This is the simultaneous
action observation in the simple object obstruction. Choosing
an E-basis of each Uₜ gives an epimorphism from O to the
corresponding finite sum of the simple twists S(t), since
any failure of surjectivity would give a linear relation
after projection onto a simple quotient. Take high sections.

## Detecting all of A on the positive orbit

Call a two-sided nonzerodivisor regular. Every nonzero graded
left or right ideal in A has growth degree d. Indeed its two-sided
span contains a homogeneous regular element since it meets all
nonzero one-sided ideals on the relevant side, by primeness.
That span is a sum of finitely many translates of the given
ideal by noetherianity. Also the quotient by any nonzero
homogeneous two-sided ideal has growth O(m^(d−1)), using a
power of a homogeneous regular element of degree divisible
by p.

For r≥0 let Iᵣ consist of a∈Aᵣ killing Uⱼ for all j≫0, and
put I=⊕ Iᵣ. This is a two-sided ideal. In fact I kills all U.
To see it, write I using finitely many homogeneous right
generators. Then Iₘ kills each fixed Uₜ for m≫0, since
the generators act after multiplication to high degrees.
Thus for a∈Iᵣ and u∈Uₜ, all high degrees kill au. This
forces au=0 by taking high sections of the corresponding
map of sheaves.

We claim I=0. Take arbitrarily many distinct sufficiently
large t in a common residue class and fix i for which (2)
is onto. Put Jₜ=t+i. For each t choose a nonzero k-linear
functional on U_{Jₜ}. For m≥i apply these functionals after
the simultaneous action of Aₘ from U_{Jₜ−m} to U_{Jₜ}.
This gives a surjection

    Aₘ → ⊕ₜ D U_{Jₜ−m}.

In fact acting first by A_{m−i}, then by Aᵢ, one can isolate
each t in the second step using (2). Composing its arbitrary
E-linear maps with a fixed nonzero k-functional gives all of
D Uₜ, since nonzero vectors can be sent to arbitrary vectors.
Now D Uₜ·A_{m−i}=D U_{Jₜ−m} by (1). If I≠0, the surjection
would factor through (A/I)ₘ of growth O(m^(d−1)). On a
suitable residue class the lower bound has leading coefficient
equal to the number of t times a fixed positive leading
coefficient of w. This is impossible for arbitrarily many t.


## A generic representation on each cut of the orbit

For j sufficiently large fix E-bases of the Uⱼ. Within each
residue class regard the Uⱼ as k-points of the affine variety
of Λ-module structures on the fixed E-space commuting with E.
Tail closures stabilize by noetherianity. Take all the finitely
many irreducible components Z of these stable closures.

For such a Z put K=k(Z) and let Y be the generic module over
Λ_K=Λ⊗ₖK. The given k-points are dense in Z, even after
passing to any tail. In particular E_K=E⊗ₖK is a division
algebra. Otherwise two nonzero elements with zero product
could be specialized, preserving both nonvanishings, at a
k-point. Define

    Y₀=Y,       Yᵣ=Aᵣ⊗_Λ Y,       Y_{−r}=Hom_Λ(Aᵣ,Y)    (r>0).

The Yᵣ form a ℤ-graded left A-module with commuting E_K-action.
For positive indices the action is multiplication. At negative
indices it is precomposition or evaluation followed by
multiplication, using the tensor factorization of each Aₘ.
For example for f∈Y_{−r} and x=bc with b∈Aₛ and c∈Aᵣ the
action gives b⊗f(c) in Yₛ. The formulas also follow directly
from (1) by generic specialization.

Here are details on specialization that will be used throughout.
For any fixed finite interval of indices, the modules are
defined by kernels and cokernels of matrices in the coordinates
of Y. At all sufficiently late orbit points yⱼ in Z they are
U_{j+r} for the relevant indices r, by (1). Their dimensions
are constant there, determined by the residue classes. Hence
these matrix ranks are the generic ranks, and the formulas for
the modules and their actions are vector bundle calculations
on the open sets of these ranks. In particular identities at
the late orbit points hold generically, and a map vanishing
generically vanishes at every such point of the rank open.
Conversely an open condition satisfied at one such point
holds generically in Z. This also shows that the dimensions
of the Yᵣ are periodic in r.

For fixed r∈ℤ write

    ρ_{Z,r}(a): Yᵣ → Y_{r+m}                   (a∈Aₘ).

For m sufficiently large the K-span of these maps is the
whole Hom over E_K. Use (2) at one fixed sufficiently late
point yⱼ with j+r large. In this application only the action
from U_{j+r} to U_{j+r+m} occurs. Formula (1) and the
periodic dimensions hold at that point for all m≥0, so the
surjectivity for m≫0 implies the generic assertion for each
such m.

For each m the joint map a↦(ρ_{Z,0}(a))_Z on Aₘ is injective,
since its kernel is Iₘ by specialization. Thus for at least
one Z the k-dimensions of ρ_{Z,0}(Aₘ) are bounded below by
a positive multiple of mᵈ along an unbounded sequence of m.
Fix this Z, suppressing it from now on. For every fixed r
we have

    dimₖ ρᵣ(Aₘ) is not O(m^(d−1)).                              (3)

For r>0 use Aₘ=A_{m−r} Aᵣ, giving
dimₖ ρ₀(Aₘ)≤h(r) dimₖ ρᵣ(A_{m−r}). For r<0 the maps from
Yᵣ by A_{−r} span Y₀ over K by specialization from high
sections, using (1). Thus ρ₀(x) is determined by the finitely
many composites ρᵣ(xb) for b in a basis of A_{−r}. This
proves (3).

Every homogeneous regular element a of degree l acts by
isomorphisms on this graded module. Indeed if 0≠v∈Yᵣ were
killed by a, use a positive power to assume p divides l.
Then

    dimₖ Aₘv ≤ h(m)−h(m−l) = O(m^(d−1))      (m≥l),

since A_{m−l}a kills v. But for a fixed sufficiently large
t, Aₜv spans Y_{r+t} over K by fullness of the K-span and
the division algebra property of E_K. Evaluating maps
ρ_{r+t}(Aₘ) on a K-basis from Aₜv would contradict (3).
Thus every such action is injective. Periodicity of dimensions
makes it bijective.

## The fraction ring and its center

Let H be the classical quotient ring of A, and let

    H₀ = {b a⁻¹ | a,b homogeneous of the same degree, a regular}.

By the Goldie note H₀ is semisimple artinian and these fractions
can also be written with left denominators. The action just
constructed extends to homogeneous fractions. Indeed the
homogeneous regular elements satisfy the Ore conditions, by
the common denominator argument of that note on the two
sides, applying it to each homogeneous part if needed. Thus
there is a homomorphism

    ρ: H₀ → End_{E_K}(Y).

The K-span of the image is the entire target. Choose a
sufficiently large m for which Aₘ contains a homogeneous
regular element a. The actions of a⁻¹b for b∈Aₘ already
have this spanning property, by the fullness assertion for
ρ₀(Aₘ).

The central idempotents consequently act by zero or one.
Hence ρ factors through a simple artinian component H′
of H₀ and embeds that component. Its center L embeds in
the field P=Z(E_K), the center of the target. We have

    H′⊗_L P ≅ End_{E_K}(Y).                                    (4)

Indeed scalar multiplication gives a surjection by the
K-span property. For injectivity, a nonzero kernel element
written with the fewest possible independent scalar
coefficients could be arranged to have first coefficient
in H′ equal to 1, by taking a finite sum of its left and
right multiples using simplicity. Commutators with all
elements of H′ would then be shorter and hence zero. The
coefficients in H′ would all lie in L, an impossibility.
In particular H′ is finite over L. Also L is a finitely
generated field over k, as a subfield of P, which is finite
over the finitely generated field K. For example take a
transcendence basis for L over k and extend it to one for P.
The degree of L over the field generated by its basis is
bounded by the corresponding finite degree for P, by adjoining
the additional independent variables.


## A family with bounded generic dimensions and finite Goldie rank

Put Y*=Hom_K(Y,K) with its right H′-action by precomposition
in (4). Take in it the right H′-module W generated by the
coordinate functionals in a fixed k-frame of the module
variety. Then W is finite-dimensional over L. Choose a
finitely generated k-subalgebra R⊂L with fraction field L,
and a finite-dimensional k-subspace T⊂W containing those
functionals, spanning W over L and stable under right Λ,
where Λ acts via its map to H′. Such T exists since Λ is
finite-dimensional. Form

    M = (R T) ⊗_Λ A,             F = M / (R-torsion).

The grading is from A. These are finite over A⊗ₖ R, which
is right noetherian by the Hilbert basis theorem for central
indeterminates. Thus the R-torsion of M is killed by one
nonzero element of R. In particular F embeds in

    F_L = W ⊗_Λ A.

The following two bounds on F are important.

**First**, the R-ranks of Fₘ are bounded independently of m.
By (4), W⊗_L P as a right H′⊗_L P-module is a summand of
a finite sum of copies of Y*, since the ring is simple
artinian and Y* is nonzero. Here the right P-action on Y*
is via the center in (4), extending the usual K-scalar
action. Consequently

    (W ⊗_Λ Aₘ) ⊗_L P

is a summand of a fixed finite sum of copies of
Y*⊗_Λ Aₘ. The latter has K-dual Y_{−m}, of bounded dimension.

**Second**, F⊗_A H has finite length over H. For any z∈R
take a lift to H₀ of z∈L⊂H′, written b a⁻¹, with a,b of
degree l and a regular. Then for v∈W,

    (v z) ⊗ a = v ⊗ b       in W ⊗_Λ Aₗ.                        (5)

To see it, extend scalars from L to P and use the same
summand argument. For v∈Y* this is an equality of functionals
on Y_{−l}. It holds by

    ρ_{−l}(b)=ρ(b a⁻¹) ρ_{−l}(a),

using the action of the fraction on the degree-zero space.
This proves (5). For v∈T the relation therefore holds in F
itself. After tensoring with H we can clear z from every
generator, so the images of a k-basis of T generate F⊗_A H
over H. This is enough since H is simple artinian.

## Specializations with independent images

On a nonempty open subset of Z the coordinate expressions for
T in Y*, the matrices for generators of R and the scalar
killing the R-torsion of M are all defined, and the last is
nonzero. Each orbit point yⱼ there gives an evaluation

    R → Z(E),           R T → D Uⱼ.

Indeed the central matrices lie in Z(E_K)=Z(E)⊗ₖ K, and
evaluate in Z(E). The second map is a surjective right
Λ-map by the coordinate functionals. These maps result
from evaluating finitely many rational functions, so all
relations are preserved. The map induced on M kills its
R-torsion because the chosen annihilating scalar evaluates
to an invertible central element. Thus we have surjections

    εⱼ : F → N(j),        εⱼ(T) = D Uⱼ.

Here and below T in F means its image in degree zero.

We can select arbitrarily many of these points so that

    T A → ⊕ⱼ N(j)                                             (6)

is surjective in high degrees. Inductively suppose a finite
list has been selected. The graded right ideal

    J = {a∈A | εⱼ(T a)=0 for all previously selected j}

has quotient of growth O(m^(d−1)), since that quotient embeds
in a finite sum of the N(j). Hence J meets every nonzero
graded right ideal, by the full growth of those ideals. Take
a homogeneous regular element a∈J of degree l. The generic
action from Y_{−l} to Y₀ is invertible. Therefore we can
choose a new sufficiently late orbit point in the open
subset above with

    a: U_{j−l} → Uⱼ

invertible. At this new point εⱼ(T a) is the entire degree
l component D U_{j−l} of N(j), since the map on these
functionals is transposed multiplication. Consequently
T a A hits the whole tail of this new target and is zero
on all previous targets. This proves (6). If necessary
restrict all the j to the same residue class modulo p,
as already ensured by Z. The selected orbit points are
distinct since a repetition would make S periodic.


## Interpolating in the center

Let s be the transcendence degree of L over k. If s=0, then
R=L is finite over k. The first bound on F would force all
its graded dimensions to be bounded over k, contradicting
even one surjection to N(j) since d−1>0. Thus s≥1.

Give R the polynomial degree filtration R_{≤q} in fixed
algebra generators. Filter F by graded right A-modules

    F(q)=R_{≤q} T A,           H(q,m)=dimₖ F(q)ₘ.

We detail the elementary Hilbert polynomial consequence needed
here. For all q,m sufficiently large, with m in a fixed
residue class modulo p, H(q,m) is a polynomial in q and m,
of degree at most s in q and at most d in m. Its coefficient
of qˢ is constant in m on each such residue class.

Indeed gr F is a finite bigraded module over A with finitely
many central indeterminates of bidegree (1,0) adjoined, by
the chosen filtration. The Koszul complex on these variables
has homology finite over this noetherian ring and annihilated
by the variables, hence finite over A with only finitely many
filtration degrees. Writing the Euler identity for Hilbert
series expresses H(q,m), after summing the filtration degrees,
as a finite sum of products of shifted binomial coefficients
in q and Hilbert functions of finite graded right A-modules
in m. This proves polynomiality with independent thresholds
and the degree bound in m. For each fixed m the filtration
is a good filtration over the commutative affine domain R.
Thus the degree in q is at most s and the coefficient of qˢ
is the leading coefficient of dimₖ R_{≤q} times rank_R Fₘ.
One can see the latter fact by placing the torsion-free
finite module Fₘ between two copies of a free R-module of
its rank via clearing denominators, allowing fixed filtration
shifts for that m. Since the ranks are bounded, polynomiality
in m gives the constancy asserted.

Choose q₀ so large that the images of F(q) after tensoring
with H over A have stabilized for q≥q₀, possible by the
second bound on F. Increase q₀ past the polynomiality
threshold. For each q≥0 the function

    H(q₀+q,m) − H(q₀,m)                                       (7)

has degree at most d−1 in m. Indeed the quotient module
is finite over A and becomes zero upon localization. Each
homogeneous generator therefore has essential graded right
annihilator, containing a homogeneous regular element. Use
powers of degrees divisible by p to bound its cyclic module
as in the growth note. By the coefficient of qˢ just
computed, the coefficient of m^(d−1) in (7) is bounded
above by C(q+1)^(s−1), with C independent of q and of the
residue class.

For large q take a list as in (6) of length

    b = floor((dimₖ R_{≤q}−1) / dimₖ Z(E)).

Some nonzero z∈R_{≤q} vanishes at all these points, by
linear algebra. Multiplication by z embeds F(q₀) into
F(q₀+q), since F is R-torsion-free. Its image is killed
by all the selected evaluations. The cokernel, of Hilbert
function (7), therefore maps onto the direct sum in (6)
in all sufficiently high degrees. The threshold here may
depend on the list. In a suitable residue class of m the
coefficient of m^(d−1) in (7) is consequently at least
b times a fixed positive leading coefficient of w, since
N(j)ₘ has dimension w(m−j) and all the j are congruent.

This contradicts the upper bound C(q+1)^(s−1), as b has
order qˢ. The simple sheaf cannot exist, completing the
proof.
