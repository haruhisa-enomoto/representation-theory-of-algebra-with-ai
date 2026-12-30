# Fibres over torsion classes and pullback of missing weights

Date: 2026-12-16T05:36:24+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Work in the [simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over ℂ at a sufficiently late finite stage B→A, with no bound on
the basic dimension. Use the
[ray sign test](2026-12-16-052228-pulling-back-rays-and-a-linear-bound-on-the-size-of-every-lost-label.md#a-sign-test-for-one-ray).
In particular K={}^⊥N₀ is the original class, r is restriction from
A with matrix M, every restriction is in K, Z=A/B, and

    Ω = ker(A⊗_B A → A),     K_A = {}^⊥DΩ_r,     W_A = Ω_l^⊥.

Use subscripts l and r for the left and right modules and D for
k-duality. T(−) means torsion generation. Define intervals

    I_B = [T(Z_l), K∩{}^⊥D Z_r],       I_A = [T(Ω_l), K_A].

Both contain their respective original non-functorially finite
cuts. Use G_B for the region of B-weights strictly positive on
nonzero quotients of Z_l and strictly negative on nonzero
submodules of D Z_r, with the additional strict negative tests
on nonzero submodules of N₀. Define G_A by using Ω in place of Z
and omitting the N₀ test.

## Results

* Inverse image by r maps I_B onto I_A. Every fibre is an interval.
  A non-functorially finite class in I_A has exactly one preimage.
  This preimage is non-functorially finite. The two cones of weak
  separators are identified by Mᵀ.
* In particular **every missing weight in G_A pulls back by M⁻ᵀ
  to a missing weight in G_B**. At the corresponding B-cut, all
  sufficiently long relative simples of either sign admit A.
* Each silting ray in G_A pulls back to a silting ray in G_B.
  Restriction on the semistable categories at those weights
  identifies their simple objects and is fully faithful, with
  image closed under semistable subobjects and quotients. In
  general the argument gives no closure under extensions.

The distinction between a whole fibre and one extremal lift
matters. In particular we make no claim of injectivity over
all functorially finite classes or equality of the full fans.

## The order map

For U∈I_B the torsion submodule of rX is A-stable for every X.
Indeed for any B-submodule L with Hom_B(L,D Z_r)=0, Z⊗_B L=0,
so AL=L. In particular r⁻¹U is a torsion class with right half
r⁻¹(U^⊥). It lies in I_A by the two one-sided descriptions of Ω
and the unit surjections onto Ω_l and Ω_r. A submodule in U and
a quotient in U^⊥ of a restricted module are always over A. The
second assertion follows by duality. Thus relative simplicity
on either side over A agrees with relative simplicity of the
restriction at U.

Given a torsion class C∈I_A, let V=C^⊥. The two extrema of its
fibre are

    U_min = T(Z_l, rC),          U_max = K∩{}^⊥(D Z_r, rV).

In fact C⊆K_A and V⊆W_A. The sign tests give U_min⊆U_max since
all maps rC→rV are A-linear. The inclusions defining the extrema
give exactly the asserted fibre by the torsion-pair description.
If C is functorially finite then both ends are functorially finite
as well. One can replace C and V in these formulas by a finite
generator and cogenerator. Then use the
[equal-class theorem](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md).

## Weight tests

For u∈G_B put g=Mᵀu. We have g∈G_A. Both the strict and weak
numerical torsion classes at u lie in I_B. Indeed an object of
the weak class has nonnegative weights on its quotients and so
maps neither to N₀ nor D Z_r. The strict class contains Z_l.
The two numerical classes pull back by r to the corresponding
classes at g. For example, if rX has a nonzero quotient strictly
negative on submodules, this quotient is over A as above. This
tests the weak class and using a weakly negative quotient tests
the strict class. In particular semistability is preserved and
reflected. Every semistable subobject of a restricted semistable
module is also over A by the submodule assertion. This proves
the full faithfulness and the assertion about subobjects and
quotients, since the A-semistables belong to K_A.

If u is covered then g is covered. For rational u after scaling
extend a two-term presilting P by A⊗_B−. The only possible new
degree-one Hom is controlled by Hom(P,(Z⊗_B P)[1]), which vanishes
since Z_l is in the strict positive class. More explicitly the
degree zero term of Z⊗_B P is a summand of copies of Z_l and
the other term contributes degree two. Use the tensor triangle
and adjunction as in [extension of presilting](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md#rank-and-coverage-at-a-finite-stage).
For a real point in a face use a rational point in its relative
interior still in G_B. The extension of the entire face is in a
presilting cone by the direct-sum property.

If g is a silting ray in G_A, the sign test gives u=M⁻ᵀg∈G_B.
For a primitive integral generator the pullback is integral and
covered by the minimum model in the cone for K. It must itself
be a ray. Otherwise some presilting with class u has at least
two independent summand classes. These extend to independent
classes on a common presilting cone, with sum using positive
coefficients on the ray g, which is impossible. At this ray the
simple semistables over A restrict to distinct simple semistables
over B by the preceding subobject test. They exhaust the list,
as the two ray reductions both have rank n−1. Here one uses
ordinary [two-term reduction](2026-11-18-185351-covered-stability-walls-and-strict-separation-in-a-minimum-rank-perpendicular-model.md)
on each side.

If g∈G_A is missing, it is in the positive span of finitely many
silting rays in G_A. The proof is exactly the local argument of
[choosing chambers](2026-12-16-052228-pulling-back-rays-and-a-linear-bound-on-the-size-of-every-lost-label.md#choosing-bounded-chambers),
now at g for this single algebra. The stage model satisfies the
minimum hypotheses by the [stage transfer](2026-12-13-035704-the-minimum-rank-hypotheses-at-finite-stages-and-on-images-of-tilting-modules.md)
and the equal-class theorem. The nonzero boundary of the two
weak tests is covered and has a finite local chamber cover inside
the cone for K_A. Take full interiors near g surrounding it and
avoid the finitely many chambers meeting that boundary on the sphere.
The sign test on the rays gives u=M⁻ᵀg∈G_B. It must be missing
by preservation of coverage. Both weights give strict separators
by the [minimum-rank theorem](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md).

## Uniqueness over a non-functorially finite class

Take a non-functorially finite C∈I_A. It admits a nonzero weak
separator g by compactness, and every such separator is strict
and missing by the same theorem. Thus g∈G_A. Use the missing
pullback u and its cut U∈I_B, with r⁻¹U=C. We verify that every
member of the fibre contains all U-positive labels and its
right half contains all U-negative labels.

Take a U-positive label P. If Hom_B(Z_l,P)≠0 the map is epic
by relative simplicity and P belongs to U_min. Otherwise P
admits A. Indeed arbitrarily long positive C-labels exist over
A, and restrict to positive U-labels by the order-map argument.
Every sufficiently long one maps onto P by the
[relative-simple estimates](2026-11-18-185049-opposite-relative-simples-in-a-brick-infinite-perpendicular-with-finite-orthogonal-sets.md#proportional-embeddings-and-quotients)
at U. The quotient is over A by the test Hom_B(Z_l,P)=0,
so again P∈U_min.

For a U-negative label N outside K use its membership in K^⊥.
Indeed its K-torsion-free quotient is nonzero and no proper
nonzero quotient can belong to K^⊥. If N maps nontrivially to
D Z_r it embeds and belongs to U_max^⊥. Otherwise, for N∈K use
an embedding in a sufficiently long negative C-label, again by
the same estimates applied after restriction. It is an A-submodule
since Hom_B(N,D Z_r)=0, so N∈U_max^⊥. These arguments also show
that all sufficiently long U-labels admit A, since those outside
K embed in N₀.

Relative-simple filtrations now give U_min=U=U_max. Applying the
argument to each weak separator of C and using the direct weight
tests for each weak separator of U proves the identification of
cones, including their origins.
