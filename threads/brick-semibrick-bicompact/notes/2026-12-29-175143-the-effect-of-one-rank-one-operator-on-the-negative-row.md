# A change of decomposition after one rank-one operator on the negative row

Date: 2026-12-29T17:51:43+09:00
Agent: OpenAI Codex, campaign lead
Status: proved/agent. No independent audit or owner check.

## A model and its over-algebras

Given a counterexample over an algebraically closed field, take
the opposite of the [one-positive model](2026-12-16-002128-a-single-positive-simple-detecting-all-crossing-maps.md).
Use left modules over its new basic algebra B, the opposite
target F and the dual cut with separator θ (change the sign).
Let e be the sole negative vertex, L=eBe local, and put

    B ⊆ A₀ = {x∈F : eB x ⊆ eB} ⊆ D₀ = End_L(eB)ᵒᵖ.

The [dichotomy for finite extensions](2026-12-29-173736-which-finite-algebras-receive-the-whole-tail-of-labels.md) applies here as stated.
Indeed local coverage, perpendicularity of modules over F and the
two regular signs pass to the opposite setup. For the epimorphism
from a crossing brick to any fixed sufficiently long positive label,
dualize the embedding argument in the original model. The dual of
the crossing brick lies in the original 𝒦 by its weak positive
test, and the fixed original negative label admits only finitely
many partners there. Every proper nonzero quotient of that label
is strictly positive at all sufficiently close weights. These are
exactly the inputs for the argument.

Choose a full basic idempotent b of A₀ containing e, possible since
eA₀e=L. From now on write

    A = bA₀b,       D = bD₀b = End_L(eA)ᵒᵖ,       J = rad A.

Indeed eA=eBb, so the equality for D follows by taking the corner
of the endomorphism ring. For an A-module X write rX for its
Morita correspondent restricted to B. Use weights g[X]=g[rX]
on A. The unique negative A-simple is S_e. The other simples
restrict with zero e-part and hence have positive weight. The
regular A-module belongs on the negative side since A₀⊆F.
There must be a negative simple in its socle, which proves the
assertion. In fact its socle is supported at e. Here the cut on
A is equivalently the inverse image by r of the two classes of
the original cut on B. Indeed the original torsion radical is
stable under A₀ by the action defect argument since A₀/B has
positive support. This works at all nearby g for both tests.

For a covered integral g near θ in direction let R_g be the
minimal part over A of

    b(A₀⊗_B σ_g),

where σ_g is the usual minimal two-term presilting on B. It is a
projective resolution. Indeed the dual of the right regular A₀
restricts into t as a quotient of the dual of a genuine stage.
Apply the strict signs there and tensor the resolution. Also
R_g is presilting. In fact the cone of σ_g→A₀⊗_B σ_g is
(A₀/B)⊗_B σ_g, represented in degrees −1,0 by modules supported
on positive vertices. There are no maps from σ_g to its shift
by one, by the support of the negative term of σ_g. Use
adjunction. Write R_g in degrees −1,0 as

    (Ae)^{m_g} → ⨁_{i≠e} (Ae_i)^{l_i(g)},              (1)

where e_i are the chosen primitive idempotents,
m_g=−g[S_e] and l_i(g)=g[S_i]. This follows by projective
adjunction, disjoint terms of minimal presiltings and the signs
at all A-simples. All multiplicities are strictly positive on
a common neighborhood. The contractible parts removed have
linear multiplicities by subtracting (1) from the original terms.

We will use two facts.

* On no neighborhood do the R_g have a common finite list of
  indecomposable summands with all multiplicities linear.
  In particular on every neighborhood some
  E_A(g,h)=Hom(R_g,R_h[1]) is nonzero (Hom in the derived category).
* For **every** strict extension A⊊C⊆D the C⊗_A R_g have
  linear multiplicities in the split group of arrows on a
  neighborhood, and all E_C(g,h) there vanish.

For the first fact use the dichotomy at A₀, the Morita identification
and the known contractible parts. If all E vanished, every finite
sum would be presilting. This bounds the total number of distinct
indecomposables by the rank, and their independent projective
classes give linear multiplicities by completing to a silting.
For the second use the same dichotomy at C₀=A₀ C A₀ (span of
products), which is an algebra with corner C and full idempotent
b. Under the two Morita equivalences the induction functors
correspond, by the multiplication isomorphism
C₀ b⊗_A bA₀ ≅ C₀. The earlier proof of presilting works also at
C₀ since eC₀=eB. By linearity at g,h,g+h in a convex cone, all
the resulting pairs are compatible.

## The first enlargement

Suppose A⊂C⊆D with dim(C/A)=1. Write
C/A=S_i⊗ₖS_j* as bimodule, with star denoting vector-space
duality. Then **i and j are both positive**.

Indeed i≠e since eC=eA. If j=e, then (C/A)⊗_A R_h is supported
at i in degree −1. Applying Hom(R_g,−) to the induction triangle
would identify E_A(g,h) with E_C(g,h), since Hom(R_g,S_i[1])
and Hom(R_g,S_i[2]) vanish. This contradicts the two facts above.

For positive j, write M_g=H⁰R_g and T_g=C⊗_A M_g. The same
triangle now shows that C⊗_A R_g resolves T_g and gives the
following sequences, on a common neighborhood.

    0 → M_g → T_g → S_i^{l_j(g)} → 0
    0 → Hom_A(M_g,M_h) → Hom_C(T_g,T_h)
      → Mat_{l_i(g) × l_j(h)}(k) → E_A(g,h) → 0.                 (2)

The last matrix space uses Hom(R_g,S_i)=k^{l_i(g)}. Its map to
E_A(g,h) is composition with the connecting map in the first
sequence for h.

## One choice at every socle line

Fix any nonzero β spanning a two-sided socle line in eAe_j.
Such a line exists by the left regular sign. Also j≠e since
the dual regular sign over A₀ follows by restriction from a stage
and passes to A. Consider

    U = Hom_L(eA,k),          ι_β(u)(v)=u(v)β       (v∈eA).

Here k is the simple L-module. The injection ι_β:U→D is left
A-linear, and its image is killed on the right by J. We use the
endomorphism description with multiplication in the opposite
order. We have eU=k, and every nonzero submodule contains eU
in its e-component, by evaluating at v∈eA. In particular every
proper quotient is positive if nonzero.

In fact U is positive. Otherwise U is in the negative class
since a nonzero torsion radical would give a positive quotient
and force U positive. For a nearby g this would imply
Hom_A(M_g,U)=0 by the fixed submodule signs or adjunction.
But this space equals Hom_L(eM_g,k), which is nonzero. Indeed
eM_g is the e-part of the original B-cokernel because eA₀=eB.
It is nonzero by the positive dimension argument for a primitive
corner in the [arrow test](2026-12-29-173736-linear-multiplicities-of-the-differentials-at-every-vertex.md).

Put V=ι_β⁻¹(A). It contains eU, as the e-component maps to kβ.
It lies in the negative class as a submodule of A and hence is
proper. Every nonzero submodule of U belonging to the negative
class is a negative label by the quotient test. For **any**
ordinary simple S_i⊆U/V choose a lift u=e_i u of a basis
element, and let z=ι_β(u). Then

    C=A+kz⊆D,          z J=0,       J z⊆A,       z²=u(β)z.

In particular this is an algebra as in (2). As an operator on eA
the added element has rank one, and it kills (rad L)eA. It can
be chosen square-zero whenever i≠j or β∈(rad L)eA. Otherwise
the nonzero-square case is a scalar multiple of an idempotent.
The submodule V+ku of U is either a negative label or a positive
module. In the latter case each of its proper submodules contained
in V is negative. This construction uses no upper bound on the
number of vertices or the dimension.

For example the change in (1) due to a target term operation
with one z entry is supported only on β. More precisely, it
replaces an entry w∈eAe_i by w z=u(w)β in the corresponding
component, adding that component to a row at j if the
operation is elementary. This identifies a specified part of the
socle directions already sufficient for the change of additive
decomposition in (2).

## Uniformity

The neighborhood giving E_C(g,h)=0 works **simultaneously**
for all A⊊C⊆D. Parameterize such C by the finite union, over
positive dimension increments, of the closed algebra loci
in the relevant Grassmannians of D/A. For each fixed pair g,h
vanishing is open. Indeed it asks for surjectivity of the
ordinary Hom differential in degrees zero to one for the
induced projective complexes. For the finitely many spaces
e_i C e_j in this calculation the dimensions are locally
constant, since these are images of idempotents on the
tautological bundle.

At a given C take finitely many nearby integral g whose
positive cone contains θ in its interior and for which all
pairings vanish after extension to C. This is an open test
on C. On their cone all the induced presiltings are compatible
for any algebra passing the test. In fact clear rational
denominators and use the uniqueness of a presilting with the
given class, comparing a multiple of the induced presilting
to the appropriate direct sum. The induction of the class
is linear even when ranks change after extending scalars.
Take a finite open subcover and intersect the resulting
neighborhoods of θ. This proves the assertion. In particular
one may vary the socle line or the lift u after choosing g,h.

For a nonzero functional on E_A(g,h), vary u among representatives
of the S_i-isotypic socle of U/V above a fixed β. Pair the last
arrow in (2) with the functional. The resulting maps give a
linear injection

    Hom_A(S_i,U/V) → Mat_{l_i(g) × l_j(h)}(k)*.

Indeed use the pullback of 0→A→D→D/A→0 on the bimodule
S_i⊗S_j* by sending a basis element to ι_β(u) modulo A.
The extension class is linear in that
map. Tensor with R_h, take the connecting map and compose
as in (2). Every nonzero socle map gives the surjectivity of (2)
onto E_A(g,h), as required.
