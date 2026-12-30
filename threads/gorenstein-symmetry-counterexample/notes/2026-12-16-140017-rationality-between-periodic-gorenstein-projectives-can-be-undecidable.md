# Rationality of first extensions between periodic Gorenstein-projectives can be undecidable

Date: 2026-12-16T14:00:17+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

In the [linear family of extension dimensions](2026-12-16-135410-a-linear-family-in-which-algebraic-parameters-give-transcendental-growth-constants.md)
one can take **both** arguments indecomposable Gorenstein-projective
of the same least syzygy period, if one samples every other translate.
The possible sets of parameters include tests of finiteness of
computably enumerable sets.

**Theorem.** Over ℚ and separately over each finite field k, there
are a fixed connected split basic ordinary finite-dimensional algebra
R with finite left and infinite right regular injective dimensions,
an integer p>0, a fixed module G and a computable sequence of
ordinary modules Z_e indexed by nonnegative integers with the
following properties.

* The objects G, τⁿG (n≥0) and Z_e are indecomposable
  Gorenstein-projectives of least syzygy period p. Here τ denotes
  Auslander–Reiten translation **in the Gorenstein-projectives**,
  defined at all the indicated points. Both G and Z_e have no
  predecessor. The τⁿG are pairwise nonisomorphic.
* Write a_m(e)=dimₖ Ext¹_R(τ^{2m}G,Z_e). For a real quadratic unit
  λ>1 the sequence λ^{−2m} a_m(e) has a strictly positive limit.
  The following conditions on e are equivalent.
  1. The e-th computably enumerable set W_e is finite.
  2. The series Σ_{m≥0} a_m(e) zᵐ is rational.
  3. The limit is algebraic.
* If W_e is infinite the series has the unit circle as a natural
  boundary after meromorphic continuation to the open disk. In
  the other case the limit belongs to ℚ(λ). Over ℚ the modules
  Z_e can be taken of one fixed dimension.

Consequently on this computable list the rationality and algebraicity
problems are Σ⁰₂-complete. This gives undecidability even on ordinary
module matrices with a promise of the indicated periods and
indecomposability. This is a statement of existence for a fixed R
over each k. There is no need for a uniform algorithm producing
the ordinary realization from the field.

## 1. Moving the cone into the periodic category

Use the [automaton realization](2026-12-16-134942-reading-a-finite-automaton-by-ordinary-first-extensions.md) with
linear maps y(ξ):v→w between consecutive vertices of the directed
algebra A, and the [sphere product](2026-12-16-124643-the-periodic-category-of-the-sphere-has-one-sided-serre-duality.md).
We first work over any field. Use a bound b₀≥1 on the degrees of
RHom_L(X,Y) for X,Y in A-mod, as in the [residue calculation](2026-12-16-124905-periodic-syzygies-with-exponentially-growing-auslander-reiten-translates.md#5-changing-the-residue-of-d).
Choose an integer r>b₀+3, put p=2r and take d sufficiently large
with d≡r+1 mod p. Write J for the functor to the periodic
subcategory of the singularity category 𝒮 of R. For X,Y in A-mod,

    Hom_𝒮(JX,JY[n]) = ⊕_{l∈ℤ} Hom_T(X,Y[n+lp]).

The right side uses only T-degrees in [0,b₀] and [d−b₀,d], by
the [two-summand formula](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md). In particular
J gives the original Hom and Ext¹ in degrees zero and one, and
the group in degree −1 vanishes.

Set P_i=J(Ae_i). Take the cone Z of the map P_w→P_v induced
contravariantly by y(ξ), with ξ≠0. For X in A-mod we get

    Hom_𝒮(Z,JX) ≃ ker(y(ξ):X_v→X_w).                                (1)

This holds also for matrices of states, taking sums of P_i.
For one state, Hom(P_v,Z)=k times the cone inclusion a, using
directedness and the Ext¹ calculation. The restriction End(Z)→
Hom(P_v,Z) is injective since Hom(P_w[1],Z)=0. Indeed
Hom(P_w[1],P_v)=0 and the map out of End(P_w[1]) given by the
shifted arrow is injective. Thus End(Z)=k. Two nonproportional
states give cones with no maps between them. A map would carry a
to a scalar multiple of the other inclusion, and a nonzero scalar
requires the first arrow to be a multiple of the second, by the
exact sequence of that cone. For a zero scalar apply the same
vanishing of Hom(P_w[1],−).

The cone corresponds on Laurent extension to the two-term complex
of A-modules with this arrow, tensored with k[t,t⁻¹], |t|=−p.
Its cohomology in one period is supported in {−1,0} and is
nonzero in degree zero, at v. Hence its least period is p,
since no nontrivial cyclic shift preserves this support for p>2.
It is Gorenstein-projective in the stable sense by periodic
duality. Its degree zero cohomology is zero at the outside source
vertex since both projectives start later. Thus this nonzero
module is outside the image of the embedding F, whose multiplicity
matrix is positive. In a right Serre image every cohomology group
would belong to im F. By periodic duality Z has no left Serre dual
even among Gorenstein-projectives, hence no Auslander–Reiten
triangle starts at Z.

Let G correspond to J S_t[−r], where S_t is the simple at the
outside sink. Write X_n=Fⁿ S_t. The right Serre functor followed by
shift [−1] sends JX to J(FX)[r]. Consequently

    τ^{2m}G ≃ J X_{2m}[−r],          τ^{2m+1}G ≃ J X_{2m+1}.

The [almost split and period arguments](2026-12-16-124905-periodic-syzygies-with-exponentially-growing-auslander-reiten-translates.md)
apply without change, using these shifts. Different powers have
different total dimensions of cohomology in a period. By Serre
duality and (1), for projective-free ordinary representatives,

    dim Ext¹_R(τ^{2m}G,Z) = dim ker(y(ξ):(X_{2m+1})_v→(X_{2m+1})_w).   (2)

This is exactly the even subsequence of the old extension dimensions.

### Ordinary matrices and descent

To obtain ordinary representatives, fix projective-free
Gorenstein-projectives representing P_w,P_v, a fixed injection
of the first into a projective with Gorenstein-projective
cokernel and ordinary lifts of the basis arrows. Use the cokernel
of the lifted arrow together with the injection as in the
[ordinary cone formula](2026-12-16-134942-reading-a-finite-automaton-by-ordinary-first-extensions.md#4-ordinary-ext¹).
It is an extension of the fixed Gorenstein-projective cokernel by
the representative of P_v. These matrices are affine linear on a
fixed space and the same construction works with any number of
copies. Split off all projectives. For a given vertex projective
this requires testing for a unit among composites of maps to and
from the module. Bases of both Hom spaces suffice since nonunits
in the local endomorphism ring form a subspace. This and forming
the complement are effective over ℚ and finite fields. The
projective-free representatives have the ordinary least periods
above by minimal syzygies and stable full faithfulness.

Suppose the parameter x belongs to a finite separable field
extension k'/k, the column ξ(x) has entries affine linear in x,
and distinct conjugates give nonproportional states. Use the
matrices of multiplication by the entries on k' in (1), transposing
the array for the contravariant projective map. After adjoining
a splitting field this is the sum of the cones for the conjugates.
Equivalently, in the periodic category one may decompose the
matrix of the two-term complex after extending scalars. Mapping
complexes commute with that extension by perfection over the
Laurent algebra and field flatness. Thus End(Z) splits into copies
of the splitting field with Galois acting transitively on the
factors. It has no nontrivial idempotent over k. The assertions
on period, missing predecessor and (2) still apply, with the
dimension in (2) multiplied by [k':k] when calculated for one
conjugate over k'. This proves the required indecomposability
without choosing any ordinary module representatives over k'.

## 2. Choosing which lengths contribute

Fix an effective enumeration of programs printing sets W_e of
nonnegative integers. Over ℚ use the selectors

    P_e(x)=x−e.

In characteristic ℓ take q_e the e-th prime different from ℓ,
and use

    P_e(x)=1+x+⋯+x^{q_e−1}.

For k finite use as x_e a root of an irreducible factor of P_e
over k, computed by finite search. Its order is q_e by the choice
of primes, so no other selector vanishes there. Over ℚ take x_e=e.
Use the extra unobserved entries 1,x in the state column to ensure
nonproportionality for distinct parameters.

Dovetail the programs. For each new distinct pair (e,n) with
n printed by e, print the polynomial P_e once with an end marker.
One can avoid repeated pairs by keeping a finite list at each step
and using a queue to finish each pending record. The stream may
take arbitrarily long between outputs. Only the times of end
markers matter.

Use the length set H={2^{2^j}:j≥1}. In the
[finite configuration construction](2026-12-16-135410-a-linear-family-in-which-algebraic-parameters-give-transcendental-growth-constants.md#1-a-matrix-on-words-that-evaluates-polynomial-conditions)
modify the list for h∈H. Simulate h steps of the one stream from
its start, retaining just records with end marker in (h',h],
where h' is the preceding member of H, or zero at the first
member. Keep the whole prefix while doing this, so a record
straddling h' is read correctly. This only adds a length counter
and comparisons to the bounded computation there. The total
printed length is at most h. The list consists of singleton
systems, so the output is simply the product of the retained
polynomials, or 1 for an empty list. At other lengths use 1.
Allow the same fixed initial cutoff as in that construction.

The resulting finite linear representation has nullities

    2^h + ε_h(e)              at x=x_e,

where ε_h(e) is one exactly when a new pair for e finishes in
the indicated interval, at an allowed length. Thus the set of
nonzero digits is finite precisely for finite W_e. In fact a
finite time interval can contain only finitely many end markers,
and all sufficiently late markers are covered. The automaton and
the embedding are fixed once for all e.

## 3. Reading rationality and the limit

Use U₀,V₀,c,C,λ of [the generating function calculation](2026-12-16-135410-a-linear-family-in-which-algebraic-parameters-give-transcendental-growth-constants.md#2-the-generating-functions),
with λ larger than the alphabet size plus two. For a rational
power series B(z) let B_ev(z) denote the series with coefficients
[z^{2m}]B in degree m. It is rational, by taking the even part
and replacing z² by z. Every h∈H is even. Thus by (2), with
s_e=[k(x_e):k],

    Σ a_m(e) zᵐ = s_e ( (U₀)_ev(z) + (V₀)_ev(z) Σ_h ε_h(e) z^{h/2} ),
    lim λ^{−2m} a_m(e) = s_e ( c + C Σ_h ε_h(e) λ^{−h} ).

Here (V₀)_ev(0)=1 and c,C>0. For infinite support the norm and
Fourier arguments of the same calculation give transcendence and
the natural boundary. Halving the exponents preserves the increasing
gaps. For finite support both conclusions in the rational case
follow by finite sums.

Over ℚ the single-state ordinary matrices after splitting projectives
have constant dimension on a nonempty Zariski open subset of the
line, by the [generic splitting argument](2026-12-16-135410-a-linear-family-in-which-algebraic-parameters-give-transcendental-growth-constants.md#3-rank-parameters-and-indecomposables).
It uses only stable End and first extensions, which here commute
with field extension. To use only this subset, recode the stream
with distinct positive integer selectors beyond the finite set
of exceptions. More precisely, one can leave the stream and the
algebra unchanged. Pad each program computably to an index larger
than a fixed bound for all the exceptional nonnegative integers,
with unchanged output set. Use that selector for e. In this
description the enumeration is an ordinary program encoding
allowing redundant instructions. The bound, like the fixed
representatives of the finitely many vertex maps, is one finite
constant in an existence theorem.

Finally finiteness of W_e is an existential bound on a stage
followed by a universal assertion that all later outputs already
occurred. Conversely for any computable predicate B(x,i,j),
at stage n print the least i≤n satisfying B(x,i,j) for all j≤n,
or n+1 if none. The range is finite exactly when some i satisfies
all tests. The index of this program is computable from x.
This proves Σ⁰₂-completeness under many-one reductions. In
particular the halting problem reduces to finiteness by printing
successive integers until a given program stops. The latter
problem therefore admits no decision algorithm.
