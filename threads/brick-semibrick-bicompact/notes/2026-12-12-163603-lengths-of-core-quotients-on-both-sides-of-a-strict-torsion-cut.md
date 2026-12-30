# Lengths of core quotients on both sides of a strict torsion cut

Date: 2026-12-12T16:36:03+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [minimum-rank model](2026-12-07-065515-a-locally-finite-ring-epimorphism-from-a-minimum-rank-torsion-class-model.md)
B, K, (t,f) and B→R of Claim 71 over an algebraically closed field k.
Take any extremal ray θ of the closed cone of weak separators of the
cut. This cone is pointed since the classes of t and f span the
composition group. Every nonzero member is
[strict](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md).
Write b_l and b_r for the negative limiting weights of finitely
generated left and right R-modules, respectively, using θ on the left
and −θ on the right. For example

    b_l(R) = −sup { θ[U] : B⊆U⊂R, U a finite left B-submodule }.

The cut, core and R are fixed throughout. The heart h on finite
objects has objects with H⁻¹ in f, H⁰ in t and no other cohomology.
Write p(X)=θ[H⁰X]−θ[H⁻¹X]. This is additive and strictly positive
on nonzero objects.

**Theorem.** If b_l(R) and b_r(R) are both positive, there is a
nonzero X in h, either a t-relative simple or an f-relative simple
shifted by one, such that the following holds. Let V[1] be the
largest quotient of X in the large heart belonging to R-Mod[1].
Define W[1] the same way on the right for (D X)[1], using
k-duality D and the opposite cut (D f,D t). Then V and W are
finitely presented over R on the indicated sides. For any
prescribed 0<ε<1, one can choose X so that

    b_l(V)+b_r(W) > (2−ε)p(X).

There is a k-derivation R→V⊗ₖW which is not inner. More precisely it
defines an extension

    0 → V → L → D W → 0                                        (1)

of left R-modules with a linear topology, split as a topological
k-space. Here k and V are discrete and D W has the topology of
pointwise convergence. An open linearly compact subspace here is
an open subspace isomorphic topologically to a product of copies
of k. For every open linearly compact
B-submodule U⊆L, writing π:L→D W, one has

    θ[D W/πU] − θ[U∩V] ≥ b_l(V)+b_r(W)−p(X) > (1−ε)p(X).        (2)

In particular (1) has no continuous B-linear splitting. We do
not assert it has no abstract module splitting. In fact the two
alternatives for the weights give the following test over ℂ.
Either the image of R is norm dense in the universal balanced
C*-algebra at θ or (1)–(2) hold. Indeed zero left weight gives
density by [Claim 86](2026-12-12-143244-bounded-operators-at-a-strict-cut.md).
Zero right weight gives the same by passing to the opposite algebra
and reversing the sign of the moment equation.

## The largest quotient and its length

We use the [large heart and its core](2026-12-07-070703-no-finite-modules-in-the-epimorphic-extension-of-the-minimal-model.md).
The finite heart h is the subcategory of finitely presented objects
of the large one. The inclusion of R-Mod shifted by one is exact,
preserves filtered colimits and has Serre image. These facts apply
also on the right by the two Hom tests for the core and their duals.
Explicitly the right test classes are D f and D t, and right
R-modules are exactly the right B-modules M with Hom(D f,M)=0
and Hom(M,D t)=0. One can also see the right statement by
dualizing: the left tests on D M amount to these right tests,
by finite presentations and exact vector-space duality. For the converse action one can use the same interval actions
in the opposite algebra. Alternatively D D M then has a right
R-action. Its pure B-submodule M is preserved by R: the equality
r⊗1=1⊗r in R⊗_B R for each r expresses the value mr via a finite
system of B-linear equations with constants in M. In detail, in
M⊗_B R⊆D D M⊗_B R one has m⊗r=(mr)⊗1 with the latter computed
in D D M. Writing the tensor equality before quotienting by
balancing as a finite sum of balancing differences, and expanding
the second factors in a k-basis, gives the system with mr and the
first factors of the differences as unknowns. Purity gives a
solution in M. Multiplication in D D M shows its first unknown
is mr.

Denote the reflection of X∈h by V(X)[1]. It is given by
V(X)=H⁻¹(R⊗ᴸ_B X), and X→V(X)[1] is epic. The formula and the
finite presentation follow from the cited result. On the right
write W(X)[1] for the reflection of (D X)[1]. This dual followed
by shift identifies h contravariantly and exactly with the finite
heart for (D f,D t).

A finitely generated left R-module M has a finite generating
B-submodule M₀ in the sense that M/M₀ is a directed union of
objects of t. Take the image of Bᵐ from a surjection Rᵐ→M
and use that R/B is such a union. The right version follows from
the [relative bimodule theorem](2026-12-07-055502-the-relative-bimodule-of-an-interval-algebra.md).
The [finite slope filtrations](2026-11-28-135727-finite-slope-filtrations-of-modules-at-an-irrational-cut.md)
give an additive nonnegative function b_l on exact sequences
of finitely generated modules,

    b_l(M)=−sup { θ[F] : M₀⊆F⊆M, F a finite B-submodule }.

A surjection between finitely generated modules does not increase
this value, even if its kernel is not finitely generated. Project
the finite enlargements of M₀ to the quotient and use that every
finite submodule of the kernel has nonpositive weight. We use
the dual version for b_r.

Set q_l(X)=b_l(V(X)) and q_r(X)=b_r(W(X)). These functions are
subadditive on short exact sequences: the reflection is right
exact and the intermediate image is finitely generated, so one
can use additivity and the surjection test.

For clarity, take the finite slope stages F_i⊆V(X). Their shifts
have colimit V(X)[1], with epimorphic transition maps in the heart
since the successive quotients are torsion. Pass to an exhaustive
sequence tending to the limiting weight. The map from X factors
through F_i[1] eventually by finite presentation, and the
factorizations obtained by composition are epic eventually. Indeed
their cokernels form a sequence of epimorphisms with zero colimit,
starting at a finitely presented object. Thus

    X ↠ F_i[1],        p(F_i[1]) → q_l(X).

On the right, take finite stages D T_j⊆W(X). Duality gives

    T_j ↪ X,           p(T_j) → q_r(X),

with T_j in t and T_{j+1}→T_j ordinary surjections. In particular
both functions are bounded above by p.

## Simultaneous approximation by finite flags

For q=q_l or q_r, let q' be the supremum of the sum of q on the
factors of any finite filtration in h. Refinement never decreases
the sum. Intersecting a filtration with a subobject and projecting
to the quotient therefore prove subadditivity of q'. Concatenation
proves the reverse inequality. Thus q' is additive with 0≤q'≤p.

Under K₀(h)=K₀(mod B), nonnegative additive functions on h are
exactly the weak separators. The truncation sequence of each
object gives this directly. Extremality gives q'=c p for 0≤c≤1.
If b_l(R)>0 then c=1 for q_l: take finite generating stages
F_i⊂R as above. Each F_i[1] maps epimorphically onto R[1],
so q_l(F_i[1])≥b_l(R), whereas p(F_i[1]) tends to b_l(R).
The same works on the right when b_r(R)>0.

Now take any nonzero object of h and finite filtrations approaching
both suprema. The two filtrations have a common refinement up to
the order and isomorphism of their factors by the modular law.
Refine further by ordinary cohomology and then by relative simples
on each side. Such finite refinements exist by ordinary length:
in t take a minimal nonzero torsion submodule and in f a minimal
nonzero torsionfree quotient. Subadditivity keeps both sums large.
Some factor X must have q_l(X)+q_r(X)>(2−ε)p(X). This argument
also works inside any prescribed nonzero object of h.

## The extension and all its lattices

Fix such an X and use the compatible maps above. The composite

    T_j → X → F_i[1]

has image of p-value at least p(T_j)+p(F_i[1])−p(X) by ordinary
additivity in h. It is an element of Ext¹_B(T_j,F_i).
Use the indices from which the indicated maps exist, and choose
a k-linear splitting of a representative extension at the first
pair of indices. Its off-diagonal action is a derivation with
values in F_i⊗ₖD T_j. Embed this into V⊗ₖW. The resulting cocycle
gives all the later extensions by pushout and pullback. It gives
(1) as a B-extension on V⊕D W by evaluation of the second tensor
factor.

Every such derivation B→V⊗ₖW extends to R. Indeed V⊗ₖW is an
R-bimodule and restriction on left R-modules is fully faithful
with extension-closed image. Give (V⊗ₖW)⊕R the triangular left
action with the cocycle as the off-diagonal block, acting on R
by right multiplication of its value by the input. All right
multiplications are B-linear, so they remain R-linear for the
unique extending left action. This gives the required derivation
by evaluating at 1. The induced R-action on (1) is continuous
for each r∈R since the diagonal parts are continuous and the
off-diagonal part still has finite tensor support.

Write E_{ij} for the finite middle term above and let
K_j=ker(D W→T_j). In the chosen coordinates the spaces F_i⊕D W
and 0⊕K_j are B-submodules and the quotient by the latter of the
former is E_{ij}. Every open linearly compact B-submodule U lies
between such a pair for i,j sufficiently large. Its projection to
the discrete V is finite-dimensional by linear compactness, and
openness supplies the lower inclusion. Conversely preimages of
arbitrary B-submodules Z⊆E_{ij} give such U. Thus the quantity on
the left of (2) equals

    θ[T_j]−θ[Z].

Its minimum for these indices is θ[T_j]−θ[t E_{ij}], with t E_{ij}
the torsion radical. Indeed this radical maximizes θ on submodules.
In the heart the exact sequence is

    0 → t E_{ij} → T_j → F_i[1] → (E_{ij}/t E_{ij})[1] → 0.

Thus the minimum is the p-value of the image of the composite.
These minima are nonincreasing in both indices. Their infimum
over all indices is bounded below by q_l(X)+q_r(X)−p(X) by the
two limits. This proves (2). A continuous B-linear splitting would
give a graph with both defects zero. Finally an inner derivation
would give such a splitting by a finite tensor. This proves the
claim.
