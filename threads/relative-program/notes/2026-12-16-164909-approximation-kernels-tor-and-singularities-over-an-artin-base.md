# Approximation kernels, Tor and singularities over an Artin base

Date: 2026-12-16T16:49:09+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. Statements

Let C be an idempotent complete, Hom-finite, finite-type **strict
τ-category** over a commutative Artinian ring R. For instance take
the modules over a representation-finite Artin algebra. Use right
modules and write h_y = C(−,y). Select any set P of indecomposables,
also denoting its sum by P. Put

    Λ = End_C(P),         E = C/[P],          U = ind C ∖ P,
    Q = D_sg(Λ),          q : E → Q,           qy = C(P,y) in Q.

Here [P] means factorization through add P. The algebras of the
additive generators can equally well be used in all functor
categories and Tor formulas. Delete P from the valued mesh of C,
keeping all remaining pairs including those with empty middles.
Use multiplicity coordinates and coefficients

    K(z) = 1 − zM + z²τ,     H(z)_{xy} = Σ_j z^j ℓ_R gr^j E(x,y) / c_x,
    T(z) = K(z) H(z) − 1,    c_x = ℓ_R(End(x)/rad),                   (1)

as in [the two recurrences](2026-12-16-163238-finite-singularities-from-the-two-radical-layer-recurrences.md#1-a-graph-attached-to-the-complementary-mesh).

**Theorem.**

* There are filtered minimal resolutions of all the E-representables
  over C whose associated gradings are the minimal graded resolutions
  over gr C. Their two terms before h_y are the minimal P-approximation
  source and its kernel. All the weights and multiplicities follow
  from the valued τ-quiver.
* The bimodule V = Tor₂^C(E,E) is projective on each side. On
  projectives, tensoring with V is the functor ω of taking the
  kernel of a right P-approximation modulo P. Its matrix, including
  weights in the filtered resolutions, is T(z). The opposite
  tensor functor uses left approximation cokernels. Restriction
  from E to C preserves all Ext groups iff T(z) = 0.
* The singularity category Q is the stabilization of (E,ω).
  All the graph, Hom-finiteness and reconstruction assertions of
  [the graph theorem](2026-12-16-163238-finite-singularities-from-the-two-radical-layer-recurrences.md) and
  [the Dynkin section theorem](2026-12-16-164057-recovering-the-dynkin-cover-of-a-singularity-category-from-the-mesh-polynomial.md) apply, with lengths over R.
  In particular the graph of T(1) detects finite global dimension
  by acyclicity, and Hom-finiteness by bounded powers. In the
  Hom-finite case its cyclic labels give the indecomposables,
  the filtered Hom spaces of Q have associated grading the
  singularity category of the corresponding corner of gr C, and
  the backwards basis algorithm in coker K(z) gives the valued AR
  quiver. The degree of the ambient graded Cartan determinant of
  Λ gives the rank of the hereditary cover of this graded category.

No coefficient field, separability or standardness of C is required.
One distinction is useful for closures. Right rejectivity of add P
says the **whole** kernel in the first assertion is zero, while
Tor₂ sees just its surviving summands. In particular right or left
rejectivity implies T = 0.

For the approximation graph and finite-global-dimension transfer over
fields see Qiyue Tang, [hexagon:2610.00392v2](https://hexagonmath.org/2610.00392v2),
lines 134–192 and 320–347.
Compare the [second-syzygy argument](../../corner-global-dimension/notes/2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md)
(Codex, proved/agent). For the unfiltered reconstruction see
[ENO-018, §§1–3](../../enomoto-questions/notes/2026-09-14-075808-eno018-minimal-approximation-reconstruction.md)
and its [τ-category version, §§2–3](../../enomoto-questions/notes/2026-09-14-091124-finite-tau-approximations-and-extriangulated-mesh-closure.md)
(Codex, proved/agent). We need also the filtration of the maps on
the kernels.

## 2. Stabilization and Tor

The algebra of C has global dimension at most two. Indeed the
representable sequences for the simples are projective resolutions
by strictness, with a shorter one at the projective boundary.
Thus kernels exist in C. The kernel between two representables
is projective, being a second syzygy. The dual argument gives
cokernels.

For y outside P choose a minimal right approximation b_y : p_y → y
and put k_y = ker b_y. For y in P take the identity. Then

    0 → h_{k_y} → h_{p_y} → h_y → E(−,y) → 0                         (2)

is exact, and minimal for y outside P by the projective cover
property. Applying extension of scalars to E identifies the
Tor₂ column with E(−,k_y). There is no Tor₁ or higher Tor above
two. A lift of a map f : y → y′ to the approximations induces
the map on kernels by the comparison of (2). In E the result
is independent of the lift, since the difference factors through
p_y. This also proves functoriality modulo [P]. Thus ωy = k_y
in E gives the asserted tensor functor. The dual computation gives
the other side. The counit after derived extension of a restricted
E-projective is invertible precisely when the corresponding
column vanishes. If all vanish this holds for all E-modules by
resolving them over E, since each term is acyclic for extension
of scalars and the latter has homological dimension at most two.
Adjunction now gives the Ext assertion. Conversely test Ext into
an injective cogenerator of E, which detects any nonzero Tor₂
column by the same adjunction.

This part and the following stabilization need only kernels
(for the right-hand construction), with the same finite additive
assumptions. Write F = C(P,−). For every p in add P,

    C(p,y) ≅ Hom_Λ(Fp,Fy).

Consequently F takes b_y to a projective cover. On passing to
stable modules F sends ω to Ω. Every Λ-module has second syzygy
of the form Fy by lifting a projective presentation to a map of
objects of add P and taking its kernel. The stabilization theorem
for modules gives all objects of Q as shifts of the qy. See
[X.-W. Chen](https://arxiv.org/abs/2511.15387v1),
lines 97–171, 320–349 and 464–478.

For the maps we obtain

    Q(qx,qy) ≅ colim_n E(ω^n x,ω^n y).                               (3)

Indeed compare with the direct limit on stable Λ-module maps
from Ω^n Fx to Ω^n Fy. Every map Fx → Fy has a lift between
the projective covers, thus a map g : p_x → p_y. Let i_x : k_x → p_x
denote the inclusion. Although b_y g i_x may only vanish after
applying F, we have

    b_y g i_x b_{k_x} = 0

in C, since the source is in add P. Thus g i_x b_{k_x} factors
through i_y, and we can lift the factor to h : p_{k_x} → p_{k_y}.
Now h i_{k_x} factors through i_{k_y}, by the equation
i_y b_{k_y} h = g i_x b_{k_x} and monicity of i_y. This gives
a map between the second kernels representing the second syzygy
of the given map. This proves surjectivity on limits.

If f : x → y has Ff factoring through some Fp with p in add P,
the map f b_x factors in C through p, by the displayed Yoneda
identification. Choose the lift p_x → p_y via p using this
factorization of Ff. Its restriction to k_x becomes zero under F
since the first leg on modules factors through Fb_x. Hence the
induced map k_x → k_y also has F-image zero, by monicity of Fi_y.
Any map killed by F becomes zero after precomposition by the
approximation of its source and therefore has zero ω-image.
This proves ω²f = 0 in E and injectivity on limits. The comparison
respects composition and shifts.

## 3. Minimality under passage to the grading

Use the radical filtrations, writing a bar for the associated
grading. The graded category C̄ is again strict and is the
ordinary mesh of its species by
[Iyama, *τ-Categories I*, §§5.2 and 9.2](https://doi.org/10.1007/s10468-005-0968-5),
lines 1010–1025 and 1742–1800.
It is linear over the product of residue fields of R since the
radical of R acts by radical maps. We work componentwise.
The quotient E has the restricted τ-quiver by
[Iyama, *τ-Categories II*, §§1.3–1.4](https://doi.org/10.1007/s10468-005-0969-4)
(text),
or by the correction through P in
[the boundary proof, §3](2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md#3-why-4-holds)
and its dual. Use zero translation at an empty middle for the
ordinary τ-category. Radical powers map onto radical powers.
The resulting surjection

    C̄/[P] → Ē

is an isomorphism by the equal layer counts from Iyama I, §7.2,
applied to the two quotient categories before taking the grading.
Equivalently the mesh presentation projects to the mesh presentation.
Thus the ideal of maps through P also has precisely its expected
associated grading.

In C̄ take the graded minimal projective resolution (2) for
Ē(−,y), y in U. It has this shape since the first kernel is
generated on P, and the second is projective by strictness.
A graded module which is projective ungraded is graded projective
by taking degree zero of a splitting. Write p_y(z), k_y(z) for
the multiplicity vectors including the weights of the generators.
Lift the approximation elements to maps in C of the indicated
radical degrees. With the shifted radical filtrations on the
representables the map onto [P](−,y) is a strict surjection.
Indeed this holds on the grading and the filtrations are finite.
The kernel with the induced filtration thus has associated
grading the graded kernel. Lifting the latter's projective
generators gives a filtered isomorphism from the correspondingly
shifted representables, by the same finite-filtration argument.

We verify that nothing cancels, even among the summands in P.
For a vertex a of C, the injective resolution of the simple S_a
dual to the left mesh gives

    ℓ_R Ext²_C(E(−,y),S_a) = ℓ_R (soc E(−,y))(σa),                   (4)

with zero for a missing σa, the end of the mesh starting at a.
Indeed the last differential after dualizing and evaluating
computes the dual of the kernel of precomposition by the sink
into σa. At an injective a the resolution is shorter. This
uses strictness and is the argument in [ENO-018, §1](../../enomoto-questions/notes/2026-09-14-075808-eno018-minimal-approximation-reconstruction.md).

Recall explicitly why the length on the right agrees for E and
Ē. For v = σa surviving, let V_v be the source of its sink in E,
and take

    D_v = coker(E(v,−) → E(V_v,−)).

Then the length at v in (4) is the length of E(v,y) minus that
of E(V_v,y) plus that of D_v(y). For D_v the multiplicity vectors
of the successive layers are

    u₀ = [V_v],       u₁ = (θ⁻ u₀ − e_v)₊,
    u_j = (θ⁻ u_{j−1} − τ⁻ u_{j−2})₊    for j ≥ 2,

using the outgoing middle and ordinary outgoing translation
operators in E. This is the reverse ladder of
[ENO-018, §2, (6)](../../enomoto-questions/notes/2026-09-14-075808-eno018-minimal-approximation-reconstruction.md),
valid for Artinian τ-categories. In particular the length of
D_v(y) is c_y times the sum of the y-coordinates. This proves
equality in (4) with the graded model. Since the multiplicity
of a in the minimal kernel is (4) divided by c_a, the lifted
resolution is minimal. A cancellation at its middle would
also cancel a summand at its left, as y lies outside P.

This gives the individual weights too. In the graded calculation
the component at weight j of the socle in (4) has length

    ℓ_R Ē(v,y)_j − ℓ_R Ē(V_v,y)_{j+1} + c_y (u_{j+1})_y.

Indeed the sink has degree one, and D_v in the homogeneous
calculation is generated in degree zero, so its grading is its
radical grading. Divide this length by c_a and place it at
weight j+2 of k_y(z), using the degree-two term in the left mesh
resolution dualized in (4). Use zero if v is absent or removed.

With K_all the full mesh polynomial of C and ι the inclusion
of the U coordinates, taking classes in the graded (2) gives

    e_y − p_y(z) + k_y(z) = K_all(z) ι H(z) e_y.                     (5)

Here K_all(z) is inverse to the whole layer matrix by the
homogeneous resolutions of the simples. Thus (5) also computes
p_y(z). Projection onto U gives exactly the column T(z)e_y
of the surviving kernel. Keeping the empty pairs in K is
essential in (5). The calculation uses just the valued τ-quiver,
since the ratios c_x/c_y needed on each connected component
are fixed by the two valuations along its arrows.
## 4. The filtration of syzygies and the section

Take f : y → y′ of radical depth at least t. In the filtered
resolutions (2) choose the lift of f to the approximations of
filtered degree at least t, by strictness onto the ideals.
Restriction to the kernels has that same lower bound by their
induced filtrations. After passing to E, a component from
a generator of weight w to one of weight w′ lies in

    rad^{t+w−w′} E,

using the whole space at nonpositive exponents. Its term of
degree exactly t+w−w′ is the corresponding component of ω̄ on
the degree t term of f, by comparison of graded resolutions.
Here ω̄ is the kernel functor calculated on the graded model,
and negative graded pieces are zero. All choices agree in the
quotient. In particular the identifications of V by (2) equip
it with a bimodule filtration having associated grading
Tor₂^{C̄}(Ē,Ē), and the component assertion iterates with path
weights.

Now apply [the graph argument, §§3–5](2026-12-16-163238-finite-singularities-from-the-two-radical-layer-recurrences.md#3-stabilization)
using (3). For clarity, each nonzero live summand yields a
nonzero orthogonal idempotent after stabilization, so branching
at a cycle precludes finite length of endomorphisms. With no
such branching after discarding dead labels, sufficiently long
paths have only cyclic or dead endpoints, and their numbers
are uniformly bounded for each length. The direct limits then
have finite length. For a large common multiple h of the cycle
lengths killing the dead summands, on cyclic labels take the
component from x to y of ω^h. This is an endomorphism Φ of
E(x,y). Its eventual kernel is precisely the kernel of the
surjection onto Q(qx,qy), by (3) and the repeated decomposition
ω^h x = x ⊕ dead. In particular the cyclic labels are distinct
indecomposables with the same residue division rings and exhaust
the indecomposables. These arguments work over R by finite length.

If the mean weights differ, Φ is nilpotent in the direction of
strictly decreasing means. Nonzero maps can only preserve or
increase the mean. As in
[the finite Serre argument](2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md#4-from-an-actual-category-to-a-presentation),
using Artin duality for R, every arrow of Q lies on a directed
closed walk by mesh rotation. So different means force zero in
both directions. For equal means Φ preserves the filtration.
The associated graded of its eventual kernel is the eventual
kernel on the grading. Indeed the finite-length Fitting
decomposition into the kernel and image of a sufficiently high
power respects every filtration term. Apply Fitting also on
that term and use uniqueness of the decomposition. The
invertible part is therefore invertible on its associated
grading. This proves the comparison on Hom spaces and products,
using the component calculation above.

Finally C̄ componentwise is presented by the homogeneous dg mesh
with zero negative cohomology. The vanishing follows from
K_all H_all = 1 by [the truncated shift](2026-12-16-163238-finite-singularities-from-the-two-radical-layer-recurrences.md#2-the-second-recurrence-is-a-functor).
The [deletion theorem](2026-12-16-162630-vertex-deletion-and-the-singularities-of-the-complementary-corner.md) therefore applies to its
corner, with the indicated quotient map on labels and arrows.
It applies in the internally graded setting too. Use all
weight translates of the representables and simples throughout
its §§2–3. Their resolutions are homogeneous. Each given
cohomological degree in the approximations still has only
finitely many nonzero weights, since cells and covers at each
stage are finite, and the truncations are cohomological.
Consequently the graded singularity category of C̄(P,P) is
the graded quotient in [the section theorem](2026-12-16-164057-recovering-the-dynkin-cover-of-a-singularity-category-from-the-mesh-polynomial.md).
The graded model C̄(P,P) uses the ambient filtration on Λ,
which need not be its own radical filtration.

In the Hom-finite case [§5 there](2026-12-16-164057-recovering-the-dynkin-cover-of-a-singularity-category-from-the-mesh-polynomial.md#5-why-higher-terms-cannot-change-the-ar-quiver)
applies to Q over R. Its argument uses just lengths normalized
by c_x, the common inverse suspension on labels, the filtered
comparison on Hom spaces, and the AR sequences of the finite
triangulated categories. Thus the same greedy basis gives the
valued AR quiver. The equality of graded Cartan determinants is
the complementary minor identity of §6 there. This finishes the
proof.

## Canonical implications

The defect of the radical-layer recurrence under vertex deletion
is the degree-two Tor bimodule. Its tensor powers govern singular
maps. The filtered comparison and the recovery of the finite
singularity quiver apply to the original Artin setting of the
equidistribution problem.
