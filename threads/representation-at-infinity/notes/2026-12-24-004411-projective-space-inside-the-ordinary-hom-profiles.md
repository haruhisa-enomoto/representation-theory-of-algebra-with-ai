# Projective space inside the Hom profiles of an exterior algebra

Date: 2026-12-24T00:44:11+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [ungraded exterior algebra and chart](2026-12-24-004146-an-affine-chart-for-ungraded-exterior-modules.md),
A=Λ_k(x₀,…,x_n) over any field. Write r_p(X) for the homology dimension
of Σ λ_i x_i acting on κ(p)⊗X at the projective point p=[λ₀:⋯:λ_n].
Write |X| for k-dimension and s_h for the stable profile in
[(1) of the generic length note](2026-12-24-003807-how-a-closed-point-detects-all-its-generalizations.md).

**Theorem.** The functions

    h_p(X) = (|X| + r_p(X))/2^{n+1}

are extreme points in the closure C(A) of all normalized ordinary
Hom profiles. Their stable profiles are s_{h_p}(X)=r_p(X)/2^n.
Closed points give finite indecomposables. At a nonclosed p, for
**every** closed specialization q there is a sequence of indecomposable
modules with support {q}, each isomorphic to its own syzygy, tending
to h_p. Conversely limits from a prescribed support region Z can
give h_p only if the closure of p meets Z.

The map p↦h_p is a homeomorphism from projective space in the constructible
topology onto a closed set of extreme points. Specialization is exactly
coordinatewise increase of h_p. The category of coherent tests at h_p
has one simple object, of endomorphism field κ(p).

The same elementary family gives the minimal infinite module of the
[counting theorem](2026-12-24-002031-counting-approximations-in-a-verdier-quotient.md) at the simple for **every**
affine localization in (1) of the chart note.

## 1. The modules

Choose a chart λ₀=1 and put B=k[t₁,…,t_n], A'=Λ_k(x₁,…,x_n).
For any B-module V, finite or infinite, use the left A-module

    U(V) = A'⊗_k V,       x₀(a⊗v) = −Σ_{i>0} x_i a⊗t_i v,

with A' acting on the first factor. A complete free resolution has
all terms A⊗V and differential

    δ(a⊗v) = a x₀⊗v + Σ_{i>0} a x_i⊗t_i v.

Indeed δ²=0. Write elements using A' and A'x₀. The first summand maps
isomorphically onto the second under the second projection of δ,
so ker δ=im δ and the cokernel has the asserted presentation.
The isomorphism coker δ→im δ comes from δ. The differential is
radical, and U(V) is killed by the top monomial, hence has no
projective summand. The module is periodic of period dividing one.

If V is finite and indecomposable, so is U(V). An endomorphism on
the top V commutes with each t_i by comparing x₀ with x₁,…,x_n
modulo the second radical layer. Every such endomorphism lifts by
the displayed formula. The kernel of the map on endomorphisms is
nilpotent by the radical filtration. This proves the assertion since
End_B(V) is local.

For a finite X pair A with itself by the top coefficient τ. Then
Hom_A(X,A⊗V) identifies with DX⊗V via τ. Right multiplication in
δ corresponds, up to the common sign (−1)^n, to the operator

    D_X(V) = x₀ᵗ⊗1 + Σ_{i>0} x_iᵗ⊗t_i

on this space. This uses τ(a x_i)=(−1)^n τ(x_i a). Consequently
Hom_A(X,U(V)) is the kernel and stable Hom is the homology, because
projective factorizations are the boundaries in the complete resolution.
For V=κ(p) the K=κ(p) dimensions are (|X|+r_p(X))/2 and r_p(X).
Normalizing by dim_K U(K)=2^n gives the stated formulas. At a closed
point ordinary restriction of scalars multiplies numerator and
denominator by the same finite residue degree.

For a finite local quotient V of B with closed residue point q, the
support of U(V) is exactly {q}. Indeed filter V by its residue field
as a B-module. The module construction is exact, so it suffices for
containment to consider V=κ(q). After extending any test field to an
algebraic closure, the commuting matrices t_i can be triangularized
simultaneously with diagonal tuples the geometric points above q.
On a diagonal factor the differential at a test point [λ] is exterior
multiplication on A' by Σ_{i>0}(λ_i−λ₀ t_i)x_i. This is contractible
unless the point lies over q. Thus no other point occurs, including at
infinity. Nonemptiness follows from nonprojectivity and detection in
the chart note. The argument allows inseparable residue extensions.

## 2. A sequence at any chosen closed specialization

Let p be nonclosed and q a closed specialization. Choose a chart
containing q and hence p. Put B'=B/p using the corresponding affine
prime, let m be the image of q and take

    V_a = B'/m^a,        U_a = U(V_a).

The V_a are finite local algebras, indecomposable as B-modules.
Their dimensions b_a are unbounded since the local domain at m has
positive dimension. Otherwise Nakayama would make m nilpotent there.
The b_a grow at most polynomially by counting monomials in finitely
many generators of m on each graded piece. Choose increasing a_j>j
with b_{a_j}/b_{a_j−j}≤1+1/j. Such arbitrarily late indices exist
for each j, since a contrary lower bound would give exponential growth.

For each fixed 0≠f∈B', multiplication by f on V_{a_j} loses a
vanishing fraction of rank. By Artin–Rees,

    (m^a:f) ⊆ m^{a−c}     for a≥c,

where c depends on f. Indeed the ideal with degree-a parts
m^a∩fB' in the noetherian Rees ring has generators of bounded degrees,
and one cancels f in the domain. This bounds the kernel dimension by
b_a−b_{a−c}. The chosen subsequence works simultaneously for every
f, regardless of the cardinality of k.

For a fixed matrix over B', its rank over V_{a_j}, measured as k-rank
divided by b_{a_j}, tends to its rank r over Frac B'. A nonzero r-minor
gives the lower bound by the adjugate identity. For the upper bound
clear a common nonzero denominator expressing all columns in terms
of r generic basis columns. Multiplication by this denominator loses
negligible rank. The zero matrix needs no minor. Apply this to D_X.
The resulting profiles of U_{a_j} tend to h_p on every test.

If the closure of p misses Z, take X supported on that closure.
All stable maps from X to modules supported in Z vanish by
[orthogonality](2026-12-24-003514-where-an-approximation-fails-and-how-many-maps-it-needs.md), whereas s_{h_p}(X)>0.
This proves the necessary condition.

## 3. Extremality, topology and the field

Use the [category of coherent tests](2026-12-20-152504-full-exact-embeddings-and-the-size-of-endomorphism-rings.md)
F(A) of finitely presented covariant functors on finite modules,
and its quotient D_h by tests of normalized size zero. Evaluate at
U(K), K=κ(p), using the same finite presentations on arbitrary
modules. This gives an exact functor to finite-dimensional K-spaces.
Indeed arbitrary modules are filtered unions of finite ones and these
tests commute with those unions. The image has a K-action from the
endomorphisms of U(K). Dimensions divided by 2^n compute size by
Section 1 on representables and hence on all tests by their finite
representable resolutions. Thus the evaluation is faithful and exact
after taking D_{h_p}.

Let E be the underlying-space test. Its radical filtration here means
the images of the actions of the radical powers of A. Put T=E/rad E.
It evaluates to a one-dimensional K-space and so is simple in the
quotient. Every layer of E is a sum of copies of T. Indeed the ordered
monomials in x₁,…,x_n of that degree give the isomorphism after
evaluation, hence already in the quotient. Every coherent test is a
subquotient of a finite sum of E by a presentation of the test and
of its representing modules. Thus T is the only simple. In degree one
the components of the x₀-action in the indicated coordinates are
−t_i on T. Therefore End(T)⊆K contains the coordinate algebra and,
as a division ring, equals K. For n=0 it contains k=K directly.

Any convex decomposition of h_p into ordinary limiting profiles must
kill all its zero tests by positivity. It consequently gives additive
sizes on this length category. With one simple, normalization at E
fixes them uniquely. This proves extremality.

Each rank condition on the linear form is constructible by minors.
Specialization can only increase r_p(X). Conversely for any closed set
we can realize it as a support, so membership is precisely the strict
inequality h_p(X)>|X|/2^{n+1} for a suitable X. In particular the
coordinates distinguish points and detect specialization by testing
closures. Constructible sets form the clopen basis of the constructible
topology, and each of the finite-valued coordinates is continuous.
The space is compact, for example by taking ultrafilter limits of
primes in a member of a finite affine cover, with ideal membership
tested in the ultrafilter. The profile space is Hausdorff. This proves
the topology assertion.

## 4. The actual minimal approximation

Let P be any localization in (1) of the chart note and W=W_U.
The map

    e : k → U(P),      1 ↦ x₁⋯x_n ⊗ 1

is the minimal left W^{⊥₁}-approximation in arbitrary modules.
The scalar choice may be adjusted by the sign of the top monomial.
In particular the large module appearing in the quotient formula
has the chart ring itself as its multiplicity space.

To verify this, the complete resolution from Section 1 gives on
bounded tests Z the functor Hom_K(Z,I^•), where I has differential
δ and cycle U(P). It identifies naturally with

    Hom_{K₁(proj P)}(FZ,(P,0)),

where F is the chart functor. Here are signs for this identification.
For a chain map g send its components to the row a_i τg^i on degree
i, where σ=(−1)^n, a₀=1 and a_{i+1}=−(−1)^i σ a_i, with τ extended
over P. The chain condition δg^i=g^{i+1}∂_Z becomes the row condition
against ∂_Z+(−1)^i d, with d=x₀+Σ t_j x_j. The row for a homotopy
δb^i+b^{i+1}∂_Z is precomposition of the row (−1)^i σ a_i τ b^i
with this same differential. The pairing is bijective termwise.
This proves the identification. It takes the class of e to the unit
up to the single scalar sign.

By (1) in the chart note the functor is represented in C/W by qk.
In particular all shifted tests from W vanish, so U(P) belongs to
Y=W^{⊥₁}. Let e':k→B be the minimal left Y-approximation of the
[duality note](2026-12-24-002328-how-large-a-minimal-approximation-must-be.md). There is a comparison B→U(P)
extending e. This comparison induces isomorphisms on stable maps
from all finite modules. Indeed both Hom functors on bounded tests
are identified with Hom_{C/W}(−,qk) by the class of the respective
map from k. To see naturality of the comparison on complexes, extend
it to complete injective resolutions, using injectivity to the right
and the lifting property from injectives to the left. The induced
transformation agrees on the universal element, hence everywhere.

The comparison is a stable isomorphism even among arbitrary modules.
Embed its source into an injective and form the cokernel of the
combined monomorphism to U(P) plus this injective. The stable long
exact sequence and the preceding isomorphisms show that this cokernel
has zero stable maps from every simple. It is injective, by splitting
off its injective part and testing the socle of the remainder. Neither
U(P) nor B has injective summands. For B every such summand has socle
in the embedded k by minimality as proved in the duality note, which
would make the nonzero universal stable class zero. On reduced modules
a stable isomorphism lifts to an isomorphism by the nilpotence argument
of Section 3 of the counting theorem. This proves the assertion.

## 5. The four-dimensional case

Take n=1 and invert u₀ and the homogenizations of a set D of monic
irreducibles in k[t]. W consists of modules supported on the point at
infinity and the closed points in D. The endomorphism ring of qk is

    k[t, 1/f | f∈D].

The simple requires exactly max(ℵ₀,|D|) maps on either side. This
also follows directly from the polynomial and partial-fraction bases.
A finite module X admits an approximation on either side exactly
when its generic homology vanishes, by the support criterion on the
projective line. At the generic point the formula reads

    4 h_generic(X) − |X| = dim_{k(t)} H(X⊗k(t), x₀+t x₁).

Thus a single ordinary boundary profile decides the approximation
question for all these W simultaneously. Taking D to consist of every
closed point on the affine line makes C/W equivalent to finite k(t)
spaces with one-periodic shift. It is nonzero, yet every additive
k-linear functor from it to finite-dimensional k-spaces vanishes,
since a nonzero value on its generator would represent k(t) on a
nonzero finite k-space.
