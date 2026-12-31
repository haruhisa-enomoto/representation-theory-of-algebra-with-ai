# How one simple object supplies the closed families in a one-sided hull

Date: 2026-12-31T12:13:13+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The statement and the source of the parameter

Let C be idempotent complete, essentially small, Hom-finite and
extriangulated over an algebraically closed field k, with k-bilinear
extensions and enough projectives. Let T be a finite additive
summand-closed family closed under deflation targets. Denote the
closures under deflation targets and inflation sources by Q and S.

Suppose the biclosed hull B=S(T) lacks enough projectives. For
every q there exist q distinct indecomposable types Xᵢ in B
outside S(0) such that

    add(S(0), Xᵢ for i ∈ I) is inflation-closed for every subset I.   (1)

This is the part of the [finite-count theorem](2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md)
that excludes a component with a deflation-closed vertex and
no inflation-closed vertex. We give a proof for the finite-count
conclusion. It suffices to construct arbitrarily long finite
lists. In an exact category S(0)=0.

The proof has two sides. On the defect side a quotient of a
tilted heart has **one simple object s with infinitely many
linearly independent endomorphisms**. On the other side we
evaluate presentations on s. The evaluation only needs to see
a finite portion of the quotient category. We retain one
nonscalar automorphism and obtain many different spectra.
At the generic point this evaluation is a simple module over
a polynomial ring in one variable. Its simplicity is what
makes all repetitions harmless.

The [two-arrow example](2026-12-29-131620-the-two-obstructions-for-parallel-arrows.md)
shows what to expect. Write a,b for the two arrows and use
the exact structure preserving ker b. The ordinary injectives
give T. In their hull b is onto. Where b is invertible, an object
is simply a vector space with the operator b⁻¹a. For each scalar
λ the one-dimensional object with this operator equal to λ gives
a choice for (1). On a sum of such objects every invariant
subspace splits. This works because ker b and coker b are exact,
so subobjects in the given exact structure still have b invertible.
In §6 we calculate the corresponding division ring.

## 2. Where the simple comes from

Put A=T/[Q(0)], using a basic algebra of this finite category
of projectives. Choose a projective p deflating onto a generator
of T. Then W=D Hom(p,−)|T, with D vector space duality, is a
sincere right A-module. Injectivity of W on a map in T is exactly
the deflation test, by projective lifting and cancellation.
By the [defect criterion](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md#1-defects-and-projectives)
and [removal of Q(0)](2026-12-29-081457-both-approximations-to-a-hull-from-one-module-category.md#two-elementary-changes-of-algebra),
the left Hom-perpendicular of W fails functorial finiteness.

Here are the precise facts we need about weights on right modules.
For a weight x on composition vectors, let tₓ require strict
positivity on nonzero quotients and Fₓ nonpositivity on all
submodules. The x-semistables J(x) are the weight-zero objects
in Fₓ. Write Hₓ for the tilted heart Fₓ[1] ∗ tₓ, with the
subobject first.
There are a primitive integral weight θ and a submodule R of W with

* W in F_θ, R in J=J(θ), H=H_θ of infinite length,
* [R] interior to the cone of semistable classes in the hyperplane θ=0.

To recall the selection, take the [face supplied by submodules of W](2026-12-29-090404-choosing-the-weight-using-finite-length-tilts.md#reduction-to-simultaneous-stability).
Its defining sincere semibrick R embeds in W since its distinct
stable summands sit in the largest weight-zero submodule at a relative
interior point. Its common cone is contained in {x | W ∈ Fₓ}.
The upper endpoint of [§2 of the boundary lemma](2026-12-31-121313-a-hom-perpendicular-in-the-tilted-heart-controls-the-boundary.md)
would give

    {}^⊥W ⊆ {}^⊥R = tᵤ ⊆ {}^⊥W

with tᵤ functorially finite. Thus there is a pencil as in that
lemma. Take an extreme ray keeping R and every middle term
semistable and the quotient of the pencil of positive weight.
The cone is pointed by sincerity and polyhedral since the middle
terms have a fixed class. The pencil precludes finite length
by the [pencil criterion](2026-12-29-095710-infinite-length-and-pencils-of-semistable-extensions.md).
Any functional nonnegative on J and zero on R kills the middle
terms by proportionality. It then kills their weight-zero
submodules and those of R, by nonnegativity on both the
submodule and its quotient. These active equations define the line of θ.
This proves interiority by separation.

In the Serre quotient

    L = H / J[1]

θ is a strictly positive integral size, so L is length. Its
Grothendieck group is the ordinary lattice modulo the semistable
classes. Thus L has exactly one simple s, and θ is its multiplicity
by primitivity. Both signs occur since R is sincere.

Here is a short reason why End(s) is infinite-dimensional. If
finite, write I for an injective cogenerator and D₀=t_θ I.
For X in t_θ,

    Hom(X,I) = Hom(X,D₀) ↪ Hom_L(X,D₀).

Indeed D₀ has no nonzero subobject in J[1]. By composition
series the last dimension would be bounded by a constant times
θ[X]. Hence θ minus a sufficiently small rational multiple of
ordinary length would be a strictly positive size on H, after
clearing denominators. This contradicts infinite length.

In particular End(s) contains a copy of k(t). Any nonscalar
element is transcendental since each polynomial over k splits
and the endomorphism ring is a division ring. A finite-dimensional
vector space cannot carry this entire action. The next step
retains just the variable and finitely many invertibilities.

## 3. One generator suffices to test an isomorphism

Represent s by V in t_θ and also by U[1] with U in F_θ.
One can lift a simple subobject of the image of a positive
ordinary simple and a simple quotient of the image of a
shifted negative ordinary simple. Use closure of t_θ under
heart subobjects and of F_θ[1] under heart quotients.

Take two independent isomorphisms between the representatives
in L. Represent both on a common subobject of V and a common
quotient of U[1], unchanged in L. Relabel the representatives.
Every nonzero combination is still an isomorphism in L, hence
monic in H with cokernel in J[1], since V has no nonzero
J[1]-subobject. This gives two extensions

    0 → U → Yᵢ → V → 0       (i=0,1)

and every nonzero combination has middle in J. We have
θ[U]=−1 and θ[V]=1.

**A finite list of objects of J together with U generates the
right regular module A under shifts, cones and summands.**
Indeed take the thick subcategory of the bounded derived category
generated by U and all of J. Its intersection with H is closed
under extensions. It contains every representative of s by the
fraction description of a Serre quotient. More explicitly an
isomorphism in L is represented by a map after changing source
and target by objects of J[1], and both its kernel and cokernel
belong to J[1]. This transfers membership by triangles at the
ordinary heart image. Lifting composition series in L now puts
the whole heart in the thick subcategory. Boundedness gives A.
Only finitely many objects of J entered the construction of A.

Include Y₀,Y₁ on this finite list. Interiority gives a single
Y in J containing the list as summands with [Y]=b[R] for some
positive integer b. Indeed subtract a small positive rational
multiple of the sum of their classes from [R] and clear
denominators in a finite rational expression in the cone.

Consider left modules N with a projective presentation d such
that Y ⊗ d is invertible. On these modules put E(N)=U ⊗ N.
The two extensions give natural connecting isomorphisms

    ∂ᵢ : ker(V ⊗ d) → E(N),        z=∂₁∂₀⁻¹.

This is the snake lemma. Maps of modules lift to presentations
and induce the prescribed map on U ⊗ N, so z is independent of
choices. For each λ in k one further test, on the middle term of
the extension with connecting map ∂₁−λ∂₀, makes z−λ invertible.

**E detects isomorphisms**, even for infinite multiplicities
and after extending scalars. Indeed lift a map to a map of
presentations and tensor its cone with right modules. The
acyclicity test is thick in the right argument, since the
terms are projective. It holds on Y. It holds on U if the
map on E is invertible, since U ⊗ d is injective by U ⊆ Y₀.
It therefore holds on A, proving the assertion on cokernels.
The same finite construction of A works after scalar extension.

The dimension equality [Y]=b[R] explains why this test concerns
actual subobjects in C. Call a finite N admissible if its minimal
differential d is injective after tensoring with W. For such N,

    Y ⊗ d invertible    ⇔    Y ⊗ N=0.

Indeed Rᵇ ⊗ d is injective with the same source and target
dimensions as Y ⊗ d. The condition on the right passes to
every quotient, so every admissible quotient of a passing
module passes.

## 4. Realizing the parameter

We recall the [two matrix calculations](2026-12-29-095710-lemma-two-by-a-pencil-of-extensions-and-a-trace.md#3-the-operator-on-a-general-presentation)
so the geometric input is explicit. Take disjoint left
projectives P₁,P₀ with

    θ[L]=dim(L ⊗ P₁)−dim(L ⊗ P₀),

and a general d:P₁ᵐ→P₀ᵐ. For each fixed L in F_θ, L ⊗ d
is injective for all sufficiently large m. Filter L by stable
objects and a remainder with all nonzero submodules of strictly
negative weight. For one such piece L a kernel vector is a
nonzero map h:(P₁*)ᵐ→L killing d*, where * denotes projective
duality. With image B fixed, projectivized choices of h have
dimension at most m dim(B ⊗ P₁)−1. By projectivity, h d*=0
imposes m dim(B ⊗ P₀) independent conditions on d. Thus the
excess dimension for one image vector is at most

    dimension of the family of possible B + m θ[B] − 1.

This is negative for B=L, and for proper B once m is large.
There are only finitely many image vectors. Apply this to W
and Y, and separately with any one additional test of §3.
The presentations are minimal by disjointness and sincerity.
For the cokernel N, the dimension of E(N) is m by θ[U]=−1.

For a sufficiently large prime m different from the characteristic,
**E(N) is simple over K[z] at the generic point**, K the rational
function field of d. In fact z is generically nonscalar for all
large m. Take one passing block. If z acts by a scalar λ on
that block, append a general block avoiding λ using the extra
test. Otherwise any further passing block works.

To see simplicity, conjugate the m copies simultaneously.
Any equivariant rational subspace of E(N) has dimension divisible
by m. Use its realization in V ⊗ P₁ᵐ via ∂₀. Write its determinant
line using polynomial coordinates with no common factor. Each
basis change takes the generator to a constant multiple of it,
since coprimality is preserved. These constants give a character.
On the scalar matrices the exponent is up to sign the dimension
of the subspace, and is a multiple of m by permuting the diagonal
entries. Each monic irreducible factor of the characteristic
polynomial is invariant, since a generic basis change preserves
irreducibility by pure transcendence and specialization at the
identity identifies the factor. Its kernel on E is nonzero, hence
the whole space. Thus the minimal polynomial is irreducible and
its degree divides m. Nonscalarity gives degree m, and the choice
of characteristic gives separability.

## 5. From one simple to arbitrarily many choices

Take q independent such presentations. Over the joint function
field the q evaluated modules remain simple, with pairwise
distinct irreducible polynomials. These polynomials use independent
variables and cannot be constant over the algebraically closed
field. Thus on an open set their combined spectrum is simple.

At the generic point every surjection from a sum of the q
modules onto a passing module splits, with arbitrary multiplicities.
Indeed after E a maximal independent collection of nonzero simple
images gives an isomorphism from a coordinate subsum. By §3 this
already holds before E. Apply [the universal relation lemma](2026-12-31-121313-one-universal-quotient-suffices-for-every-multiplicity.md)
to return to k. One open set works for all repetitions of this
q-tuple. Thus every admissible quotient of a finite sum splits.
We only require this at one k-point for each q.

Choose one indecomposable summand per presentation. They are
distinct because E detects zero and the spectra are disjoint.
Their dimensions are bounded by m dim P₀ independently of q.
For such a module N take the first term X of its minimal
presentation over T,

    X → a → b,       N = im(Hom(a,−)|T → Hom(X,−)|T).

By the [inflation and quotient correspondence](2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md)
the module of an inflation into a sum of these X is an
admissible quotient of the corresponding sum of N. Its first
term is recovered up to summands from S(0). Thus every subset
of the first terms together with S(0) is inflation-closed.

For clarity X is indecomposable since precomposition with at
least one summand inclusion gives a nonzero quotient of N,
hence N itself. If two indices give the same X, precomposition
with the diagonal gives the sum of the two submodules of
Hom(X,−)|T. This must be one of them, since otherwise X would
contain two copies of itself. Repetitions therefore give a
strict chain of lengths bounded by m dim P₀. Since S(0) has
only finitely many types by partial suspension, taking the
initial q sufficiently large proves (1).

## 6. The two arrows and the rational function field

In the example the right modules on T are the representations
of the same quiver. Take θ(v,h)=v−h. The module (k,k,1,0)
is stable, so the semistables span the hyperplane. The simple
s of L is represented by S₁=(k,0). Here we can see directly that

    End_L(s) ≅ k(t).

For any semistable representation the pencil a−tb is invertible
over k(t). Otherwise take a nonzero polynomial kernel vector with
nonzero constant term. On the span of its coefficients, the
images of a and b agree by the coefficient equations. Their
dimension is smaller than that of the span since a kills the
constant term. This violates semistability.

An endomorphism of s has a representative

    S₁ ←ᶠ B ─g→ S₁

with B in t_θ, f onto and ker f semistable. Indeed S₁ has no
nonzero subobject in J[1] and a subobject in the heart with
quotient in J[1] has just the asserted form by cohomology.
Any nonzero g also has semistable kernel. Its kernel has weight
zero and every proper submodule of B has weight at most zero
since θ[B]=1 and B lies in t_θ.

The kernel of a−tb on B is therefore a line over k(t), mapped
isomorphically by f to k(t). Read g/f on this line. Refining
the source by a denominator preserves the line isomorphically
by the same invertibility on semistables. Thus common refinements
give addition of the ratios and composition of fractions gives
multiplication. This is an embedding since a nonzero g gives
a nonzero ratio. For B=(k²,k) with arrows the two projections,
we can use the second and first projections at vertex one for
f and g respectively. Indeed B is in t_θ since the arrows have
no common kernel and any nonzero quotient retaining vertex
two is B itself. The ratio is t. This proves surjectivity.

Thus the variable in the proof is already present before any
choice of matrices. In general only the inclusion k(t) ⊆ End(s)
is used.

## Canonical implications

For n>|ind S(0)| a single such B yields infinitely many
inflation-closed families of size n. With enough injectives
as well, the argument reverses. If either count at n is finite,
the [hereditary graph](2026-12-30-163936-reaching-the-other-end-by-making-injectives-projective.md)
first gives an injection from the opposite side at n, making
both counts finite. It then pairs the closed ends in every
finite size. The contribution of this argument is the
exclusion of the one-sided case. Its use of general presentations
and characteristic polynomials is independent of the graph
description of the matching.
