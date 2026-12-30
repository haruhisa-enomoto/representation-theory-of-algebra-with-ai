# Lemma 2 over an algebraically closed field by a pencil of extensions

Date: 2026-12-29T09:57:10+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let k be algebraically closed of any characteristic, A a basic
finite-dimensional k-algebra and W a sincere finite right module.
Assume the left Hom-perpendicular {}^⊥W is not functorially finite.
Consider the following finite **left** modules.

    X = {N | W ⊗ d is injective for a minimal presentation
              P₁ ─d→ P₀ → N → 0}.

**Theorem.** There is a fixed bound b such that for each q there
are q pairwise nonisomorphic indecomposables Nᵢ in X of dimension
at most b for which every quotient in X of any finite sum of the
Nᵢ splits. Repetitions in the sum are unrestricted.

This is the module step for [one finite count](2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md).
We use the tilt to find a weight and a pencil of ordinary short
exact sequences. After that, the tools are the snake lemma, a
dimension count, a determinant and a trace.

**Shortest route to §3.** Use [one tensor test](2026-12-29-100121-one-tensor-test-by-equality-of-composition-vectors.md) for the weight and the unique simple of L below.
Keep the pencil and two-out-of-three in §1 and the snake lemma in
§2. Take a single semistable Y with the same composition vector as
a submodule of a power of W, containing the requisite modules as
summands. Bijectivity on Y passes to the allowed quotients just by
dimensions. This skips (1) and the last paragraph of §2.

## 1. A pencil and generation by short exact sequences

Use the [two endpoint weights](2026-12-29-094803-two-endpoint-weights-on-a-common-stability-cone.md)
to obtain a primitive integral θ. Put t={strictly positive weight
on nonzero quotients}, F={nonpositive on submodules} and J={weight
zero in F}. Then W∈F, the HRS tilt H=F[1] ∗ t fails to have
finite length and

    v[B]=0 on weight-zero B⊆W,       v[J]≥0       imply v∈ℝθ.       (1)

Here and below a condition on a category means on all its objects.
The quotient L=H/J[1] has one simple s, represented by V in t and
by U[1] in F[1], with θ[V]=1 and θ[U]=−1. Its endomorphism ring
is infinite-dimensional by the [length criterion](2026-12-29-090404-the-length-criterion-and-perturbation-from-one-cogenerator.md).
Indeed ordinary simple modules of both signs exist, since a one-sign
weight has a length tilt. Each simple multiplicity in L vanishes on
J and hence is proportional to θ by (1). For the representatives
lift a simple subobject of the image of a positive ordinary simple,
and a simple quotient of the image of a shifted negative one.

**There is a pencil of extensions of V by U all of whose nonzero
members have semistable middle term**, after changing representatives.
Here is the relevant case of the [pencil criterion](2026-12-29-095710-infinite-length-and-pencils-of-semistable-extensions.md).
Take two linearly independent maps V→U[1] in L. By the formula for
morphisms in a Serre quotient, realize both in H on a common subobject
of V and a common quotient of U[1], unchanged in L. Relabel these
V,U[1]. They still lie in t,F[1] since these classes are closed under
subobjects and quotients respectively in H. Each nonzero combination
is invertible in L, hence monic in H since V has no nonzero subobject
in J[1]. Its cokernel belongs to J[1]. Ordinary cohomology gives

    0 → U → Y → V → 0,             Y∈J.

The two extension classes are independent and the correspondence is
linear. Write Y₀,Y₁ for the middle terms of the two chosen classes.

**Starting from U and J, two-out-of-three for ordinary short exact
sequences gives every right module.** It gives V by the first extension.
More generally take any V′ in t and U′ in F with θ[V′]=1 and
θ[U′]=−1. An isomorphism V′→U′[1] in L has a representative
V″→U″[1] as above, giving an ordinary extension with middle in J.
Both changes V″→V′ and U′→U″ are ordinary surjections with
kernel in J by cohomology. Thus knowing V′ gives U′ and conversely.
This obtains all members of t and F of absolute weight one.

For X in t of larger weight, lift a simple subobject in L to a
subobject V′→X in H. The ordinary kernel is in F and the cokernel
in t, both of smaller absolute weight since θ[V′]=1. Use the
two short exact sequences at the image and apply induction.
For X in F lift a simple quotient of X[1]. The ordinary map
X→U′ again has kernel in F and cokernel in t since its shift
is epic in H, and θ[U′]=−1. Weight zero is immediate.
The ordinary torsion sequence concludes the proof. In particular
only finitely many members of J are needed to obtain the regular
module A.

## 2. One tensor test detects isomorphisms

For a projective presentation d write K(Y),C(Y) for the kernel
and cokernel of Y ⊗ d, so C(Y)=Y ⊗ N. Require bijectivity on Y₀,Y₁,
on the finite list giving A and on a finite list in J enforcing (1).
The last exists by compactness of the unit sphere modulo ℝθ in
the space cut out by the equalities in (1).

For presentations meeting these requirements the two connecting
maps in the snake lemma give isomorphisms

    ∂₀,∂₁ : K(V) → C(U)=E(N),        z=∂₁ ∂₀⁻¹.

This gives a natural operator on E since maps of modules lift to
presentations and act on C(U) by ordinary tensor. For a fixed λ in
k, requiring bijectivity also on the middle term for the second
extension minus λ times the first makes z−λ invertible. Indeed
connecting maps add under Baer sum by naturality for direct sums,
pullbacks and pushouts.

**E detects isomorphisms.** For a map of presentations, being an
isomorphism on both K(Y) and C(Y) satisfies two-out-of-three in Y
by the six-term snake sequence. An isomorphism on E suffices for U
since K(U)=0 by the inclusion U⊆Y₀. It therefore suffices for A,
hence for the map of cokernels. This argument also works for
arbitrary projective terms and after extension of scalars.

Write x_N=[P₁]−[P₀] as a weight by tensor dimensions for a minimal
presentation. If x_N=mθ and the tests pass then dim E(N)=m
by K(U)=0 and θ[U]=−1. For a surjection N→M in X from such an
input, every tested Y satisfies
Y ⊗ M=0, so x_M[Y]≥0. Each weight-zero B⊆W has B ⊗ N=0 by
injectivity and dimensions, so B ⊗ M=0 and x_M[B]=0 by injectivity
for M. Thus (1) makes x_M proportional to θ and all tests pass
by dimensions. In particular E(N)→E(M) is onto and respects z.

## 3. The operator on a general presentation

Choose disjoint projectives P₁,P₀ of difference θ. Take a general
map d:P₁ᵐ→P₀ᵐ. For each fixed Y∈F and all large m the map Y ⊗ d
is injective. In fact **4m ≥ (dim Y)² suffices.**

First filter Y by stable modules and a module all of whose nonzero
submodules have strictly negative weight. Use the largest submodule
in J and its composition series in J. Injectivity passes to extensions,
so consider just one piece, again called Y. Write P* for projective
duality. A nonzero vector in the kernel means

    0 ≠ h : (P₁*)ᵐ → Y,            h d* = 0.

Stratify by the composition vector of R=im h. For fixed R, the
projective choices of h have dimension at most
m dim Hom(P₁*,R)−1. For fixed h the equation imposes exactly
m dim Hom(P₀*,R) independent conditions by projectivity. The
excess dimension over the parameter space is therefore at most

    dim {possible R} + m θ[R] − 1.

For R=Y this is negative. Otherwise θ[R]≤−1 and the ordinary
Grassmannian bounds the first term by (dim Y)²/4. This proves
the claim since only finitely many strata occur.

Apply this to W and all the tests. For the latter injectivity
means bijectivity. The resulting presentation is minimal because
the terms are disjoint and a redundant relation would contradict
injectivity on sincere W.

For **every sufficiently large prime m different from the
characteristic**, z has irreducible characteristic polynomial over
the rational function field of d. Indeed z is rational by linear
algebra. It is generically nonscalar for all large sizes. If it acts
by λ at one successful point, append a successful block with z−λ
invertible at any sufficiently large size. Otherwise one can already
use a nonscalar block.

Write d in a basis of Hom(P₁,P₀) with independent m by m matrix
coefficients. Under simultaneous conjugation by GLₘ every equivariant rational
subspace of E has dimension divisible by m. To see this use the
kernel realization K(V) inside the fixed space V ⊗ P₁ᵐ. Take a
vector of Plücker coordinates of the subspace, clearing denominators
and cancelling common factors. Each change of basis preserves
coprimality, so the polynomial vector transforms up to a constant
for each group element. These constants give an algebraic character
by comparing any fixed nonzero coefficient. Scalars have exponent equal up to sign to the dimension
of the subspace. This is divisible by m, since a character has
equal exponents on all diagonal entries by permutations.

Each monic irreducible factor of the characteristic polynomial
is invariant. Apply a generic basis change, using that irreducibility
persists under pure transcendence, then specialize at the identity
to identify the factor. Its kernel on E is nonzero and equivariant,
hence all of E. Thus the minimal polynomial is irreducible of
degree dividing m, and nonscalarity forces degree m as asserted.

## 4. Unrestricted powers by a trace

Fix this m. Take q independent inputs Nᵢ and write N for their
sum. Over the joint function field F₀ the E(Nᵢ) are simple F₀[z]-
modules with distinct characteristic polynomials. These depend on
disjoint variables and cannot be constant since k is algebraically
closed. On an open set of k-points the q spectra are pairwise
disjoint. Shrink to have rational bases for the Nᵢ and E(Nᵢ).

Suppose that the points y admitting a nonsplit surjection

    π_y : N_y^{n_y} → M_y,             M_y in X,

are dense. Choose one such map per bad point. We may suppose its
kernel contains no nonzero summand of the source. Remove a maximal
one, then put it back mapping identically onto a new summand of
the target. Thus ker E(π_y) is nonzero by detection, but

    f : Nᵢ,y → N_y^{n_y},       π_y f=0
      implies tr E(prᵢ,ⱼ f)=0 for every copy j of Nᵢ,y.              (2)

Indeed the component prᵢ,ⱼ f is nilpotent by Fitting's lemma.
Otherwise an invertible summand would give a nonzero split
monomorphism into the kernel.

Pass from families of vector spaces to F₀-vector spaces by

    ⟨B⟩ = colim_O  ∏_{bad y in O} B_y

over shrinking nonempty opens. Rational functions act where
defined. This operation is exact and retains any everywhere
nonzero family of vectors by density. A rational family of fixed
finite dimension can be taken outside the brackets as a tensor
factor over F₀ by choosing a rational basis.

Apply it to the surjections and chosen lifts to projective
presentations. The terms remain projective, being sums of the
fixed indecomposable projectives with varying multiplicity spaces.
All fixed tensor tests, their kernels, cokernels and connecting
maps commute with the operation. We get

    π : N_{F₀} ⊗ D → ⟨M⟩,       D=⟨k^{n_y}⟩,

with ker E(π) nonzero. Here N_{F₀} denotes the generic sum.
Equation (2) persists as the vanishing of the vector of traces in D.
Indeed maps out of Nᵢ are given by finitely many linear equations
in the images of a fixed basis, with rational coefficients. Taking
the kernel of Hom(Nᵢ,π) and applying the trace on the Nᵢ component
therefore commutes with the operation. Intrinsically this trace
map applies tr E to the first factor of End(Nᵢ) ⊗ D.

Choose a basis of D. The map E(π) is onto from a direct sum of
simple F₀[z]-modules. Select a maximal independent family of
nonzero simple images. The corresponding subsum maps isomorphically
after E, hence isomorphically before E by §2, using the restriction
of the presentation lift. Some copy of Nᵢ was omitted because the
kernel after E is nonzero. Subtract from its inclusion the unique
map into the selected subsum with the same composite with π. This
gives a map into the kernel with identity in the omitted coordinate.
Its trace there is m≠0, contradicting (2).

Thus a nonempty open works for all powers. At one k-point retain
one indecomposable summand per input. Each has nonzero E by
detection, so they are distinct by the disjoint spectra. Adding
split complements gives the assertion for all mixed sums with
b=m dim P₀, independent of q.

## 5. Returning to the category

For a finite deflation-closed T use A=T/[Q(0)] and the deflation
test W from the [finite-count theorem](2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md).
When the defect class fails functorial finiteness the hypotheses
above hold. By the [ordinary quotient correspondence](2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md#every-subset),
each list gives indecomposable first terms. Here Q(0) and S(0)
are the objects forced by deflations from zero and inflations into
zero, respectively. Every subset of the first term types together
with S(0) is inflation-closed. Within one list the
modules giving the same first term are comparable by the diagonal
argument, hence have distinct dimensions. Therefore they repeat
at most b times. Writing r for the number of types in S(0), we get
at least q/b−r distinct types outside S(0). For each fixed finite
n>r, taking subsets of size n−r gives unboundedly many different
families. No compatibility between different lists is needed.
