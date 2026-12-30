# Splitting on all sums by generic matrices and a trace

Date: 2026-12-29T08:14:57+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

This gives the presentation lemma for the [finite-count argument](2026-12-29-080151-one-finite-count-gives-the-hull-preserving-bijection.md).
We use the same simple-object construction as in the
[original proof](2026-12-27-190020-splitting-all-powers-at-a-missing-stability-weight.md).
The new step is §3. A trace makes a commutative subfield of the
division ring a direct summand as a bimodule. This gives the
coefficient lift in every characteristic without determining the
transcendence degree or choosing a separating parameter.

Let W be a sincere finite right module for a finite-dimensional
algebra A over any field k. Use two-term projective complexes f
in degrees −1,0 and the class [f]=[f⁰]−[f⁻¹], acting on modules
by projective Hom dimensions. Work in the homotopy category.
Say f passes W if

    Hom(f⁰,W) → Hom(f⁻¹,W) is injective.

Say f is acyclic on N if the analogous map is invertible.
Write J(x) for modules of x-weight zero with all submodule
weights nonpositive. Assume θ is a rational weight outside the
two-term silting fan, nonpositive on submodules of W, such that

    v[L]=0 for θ-tight L ⊆ W,  v[J(θ)]≥0   imply   v ∈ ℝθ.          (1)

Tight means weight zero. As in the [cone proof](2026-12-29-080151-a-single-induction-on-the-common-stability-cone.md),
a finite list in J(θ) suffices in (1) by compactness of a sphere
in the space cut out by the tight equations modulo ℝθ.

**Theorem.** There are infinitely many pairwise nonisomorphic
indecomposables f passing W, of classes on the ray of θ, such
that every triangle among two-term complexes passing W with
middle a finite sum of them splits. Acyclicity can be imposed
on any additional finite list in J(θ).

## 1. What needs to be represented

First work over an algebraic closure K of k. Scale θ to be a
projective class and denote its extension by γ. The weak submodule
inequality and semistability survive scalar extension. Any proposed
violating submodule is defined over a finite extension and restricts
to a submodule of a power, with weight multiplied by the degree.

Use t and F for strict positivity on nonzero quotients and
nonpositivity on submodules for γ. In the tilted heart
H=F[1] ∗ t the shifted semistables are the Serre kernel of
the nonnegative integral size γ. Thus

    L = H/J(γ)[1]

is length. Its Grothendieck group is the ordinary composition
lattice modulo semistable classes, so there are finitely many
simples sᵢ. Write αᵢ for the simple multiplicity functions on L,
regarded as weights on ordinary modules via alternating cohomology.
They form one Galois orbit. Indeed an invariant weight annihilating
geometric semistables restricts to a multiple of θ by (1), and
restriction on invariant weights is injective. The geometric simple
types over each original ordinary simple form one orbit, including
in the inseparable case, by [the scalar extension argument, §1](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#1-extending-the-weight).
Each orbit sum of the independent αᵢ gives such an invariant weight.
Thus γ is a positive multiple of their sum.

Each sᵢ has representatives Vᵢ in t and Uᵢ[1] with Uᵢ in F.
Indeed γ has both signs. In L take a simple subobject of the
image of a positive ordinary simple, and a simple quotient of the
image of a shifted negative ordinary simple. Subobjects and
quotients lift through a Serre quotient, and t is closed under
heart subobjects and F[1] under heart quotients. Use transitivity.
Each αᵢ is nonnegative on t and nonpositive on F. Thus W_K and
its submodules have nonpositive αᵢ-weight and γ-semistables are
αᵢ-semistable.

Put Δᵢ=End_L(sᵢ). Choose finitely many operators in each Δᵢ.
On two-term complexes c acyclic on a suitable finite list in
J(γ), we have vector spaces with these operators

    Eᵢ(c) = H⁰ RHom(c,Vᵢ).

They are contravariantly exact on triangles of such complexes
and jointly detect isomorphisms. For [c]=mαᵢ their dimensions
are m at i and zero elsewhere. Indeed take fractions identifying
Vᵢ and Uᵢ[1] and representing the operators. Include as tests
the unshifts of all kernels and cokernels of the denominators.
The two amplitudes [0,1] and [−1,0] then force concentration in
degree zero. Fractions acting on Vᵢ can use ordinary maps between
members of t since Vᵢ has no shifted subobject. Any finite list
of identities is respected after adding tests from common
refinements. For detection lift composition series in L of every
ordinary simple placed in H, shifting when necessary. Identify
the factors with the chosen representatives by fractions and
include all resulting tests. An isomorphism on all Eᵢ now gives
one after testing on every shift of every ordinary simple, so
the cone vanishes. This argument also forces the terms of a
minimal c to have disjoint supports by evaluation on simples.
See [the finite diagrams](2026-12-27-190020-splitting-all-powers-at-a-missing-stability-weight.md#1-a-finite-set-of-tests).

Fix i and write α,V,Δ for αᵢ,Vᵢ,Δᵢ. Work with a basic algebra
over K. We seek a nonempty open set of differentials of one
class mα with disjoint projective terms, passing W_K and acyclic
on the finite tests, where the selected operators act simply on
Eᵢ and give infinitely many isomorphism types.

## 2. Generic matrices

Use the projectives a,b with disjoint supports and [b]−[a]=α,
and the differential aᵐ→bᵐ

    f(X)=Σ vⱼ ⊗ Xⱼ

for a basis vⱼ of Hom(a,b) and independent m by m matrices Xⱼ.
Use transposed variables if needed on evaluation. We recall two
facts from [the generic rank argument, §2](2026-12-27-190020-splitting-all-powers-at-a-missing-stability-weight.md#2-matrices-of-generic-size).

* For W_K and any finite list of γ-semistables the required ranks
  hold generically for all large m. For a tested module N and a
  subspace of Hom(b,N) let B be the sum of its images. The span
  of its precompositions is Hom(a,B) by projectivity. This has
  dimension at least dim Hom(b,B) by α[B]≤0. The matrix blowup
  theorem thus gives the rank at some size.
* A block matrix of rational expressions has generic rank divisible
  by m whenever defined. One can make an invertible change of
  generic coordinates to generic elements of a central division
  algebra of degree m and compute rank there before splitting.
  A cyclic skew Laurent series algebra supplies this algebra in
  arbitrary characteristic. Repeating one successful size leaves
  only a bounded rank deficit, so divisibility gives the first
  assertion at all large sizes.

Consequently the scalar rational expressions defined at some size,
identified by eventual generic equality, form a division ring R.
A nonzero evaluation stays generically nonzero in large sizes by
block sums, and divisibility makes it invertible there. Induction
on expressions justifies common domains. Row reduction over R
computes the generic kernels. In particular the kernel on V has
dimension one over R. Evaluating the fractions of §1 on it embeds
Δ in R, taking an opposite if needed. Indeed every finite list
of identities holds at all sufficiently large generic sizes,
including the identity operator. A fixed basis over R gives
these same operators on Eᵢ over a nonempty open set at large m.

If Δ is noncommutative choose two noncommuting operators and a
sufficiently large prime m. In the division algebra just used
they generate the whole algebra over the center. The subalgebra
is division by finite dimension, its dimension divides m² and
a subalgebra of prime dimension is generated by any nonscalar
element and is commutative. Thus after splitting we obtain
the full matrix algebra on an open set, witnessed by a basis
of words. A characteristic polynomial coefficient of the first
operator varies. Otherwise the generic element would satisfy a
polynomial split over K and hence be scalar in the division
algebra. This proves the open-set assertion in this case.

## 3. The trace argument for a commutative Δ

**Lemma.** Every commutative subfield Δ of R containing K lifts
through square-zero extensions of K-algebras. More precisely every
K-algebra map Δ→B/J with J²=0 lifts to B.

First R has a free bimodule resolution of length one. In the kernel
of multiplication R ⊗_K R→R put db=b ⊗ 1 − 1 ⊗ b. The elements

    dxⱼ = xⱼ ⊗ 1 − 1 ⊗ xⱼ

for the letters freely generate under the outer bimodule actions.
Indeed every element of the kernel is a sum of terms a db,
and the product and inverse rules express db using the letters.
To see independence use derivations into R ⊗_K R sending one letter
to 1 ⊗ 1 and the others to zero. They are well defined by evaluating
on upper triangular block matrices with independent diagonal tuples
and an arbitrary rectangular entry H in that letter. A derivative
Σ a ⊗ b gives the upper entry Σ a(X) H b(Y). Such evaluations
separate tensors since large matrix entries on a common domain
span the dual of any prescribed finite-dimensional subspace of R.
Indeed they separate nonzero elements by generic nonvanishing.
Use matrix units for H. Thus every rational identity differentiates.
The map Σ a ⊗ b ↦ −Σ a ∂ⱼ(b) on the kernel is bimodule
linear since Σ ab=0. It takes dxⱼ to 1 ⊗ 1 and the others to
zero, proving independence.

Restrict this resolution to Δ-bimodules. It is still free since
R is free on either side over Δ. Moreover

    1 ∉ [Δ,R],

where the right side is the K-span of commutators. A proposed
finite expression would evaluate in every sufficiently large
generic matrix size. Take a size nonzero in K and use ordinary
trace. Since Δ is commutative, R/[Δ,R] is a Δ-vector space with
the two actions equal. Project onto the line of the unit there.
We obtain a Δ-bimodule retraction R→Δ.

Thus Δ has bimodule projective dimension at most one. In particular
its second Hochschild cohomology with coefficients in any bimodule
vanishes, by the bar resolution. This proves the lemma. Explicitly
a K-linear unital lift has multiplicative error in J, a Hochschild
2-cocycle for the induced actions. Subtract a 1-cochain with that
coboundary. The new lift is multiplicative since J²=0.

## 4. A presentation of class α

For commutative Δ there is now an exact K-linear functor from L
to finite-dimensional Δ-spaces giving multiplicity at i and
acting on sᵢ by the given scalars. Indeed in Ind(Lᵒᵖ) take an
injective envelope I of sᵢᵒᵖ. Its endomorphism ring maps onto Δ
by restriction to the socle. It is complete for the ideals Bₙ
killing the first n socle layers, with Bₙ Bₘ ⊆ Bₙ₊ₘ. Every object
is a union of finite-length subobjects, and a map killing m layers
lowers the filtration by m. Lift the identity of Δ successively
by §3 and use this section on Hom(−ᵒᵖ,I).

Compose with localization and tilted degree-zero cohomology.
On ordinary modules the resulting Φ is left exact, since their
tilted cohomology has degrees 0,1. It satisfies

    dim_Δ Φ(M) = α[tM] = max{α[N] : N ⊆ M} = h(M),

where tM denotes the torsion radical. Use the signs on t,F.
Write A′ for the basic algebra over K. On ordinary modules
Φ(M) is naturally Hom(X,M_Δ) for a finite A′_Δ-module X.
Indeed evaluate on the ordinary injective cogenerator D_K A′
and take the Δ-dual with its induced module action. This gives the formula on
injectives, hence everywhere by injective copresentations.

Take a minimal projective presentation of X over Δ. Its coordinate
at an ordinary simple S with injective envelope I_S is

    dim_Δ Hom(X,S_Δ) − dim_Δ Ext¹(X,S_Δ)
          = h(I_S) − h(I_S/S) ≥ α[S].

The equality follows from the injective envelope sequence and
the inequality by lifting a maximizing submodule. **Append shifted
projectives to subtract the excess coordinates.** We get a minimal
two-term complex of class α with the same degree-zero Hom functor.
It passes W_K and is acyclic on every γ-semistable over K by
the formula for h and Euler characteristic. Its terms are disjoint
by the finite diagrams of §1. Also Eᵢ is one-dimensional over Δ
with its prescribed scalar action, since the fractions on V
use ordinary maps in t.

If Δ=K we obtain such a complex for each i by conjugation. Their
sum has class on the ray of γ. It is defined over a finite
extension of k. Restricting scalars gives a ground complex of
class on the ray of θ acyclic on **all** ground θ-semistables,
by the projective pairing and scalar adjunction. For a finite
extension k′/k the k-dual of k′ is free of rank one over k′,
so restriction has scalar extension as right adjoint even in
the inseparable case. This contradicts
[the one-simple quotient argument in §3](2026-12-29-080151-a-single-induction-on-the-common-stability-cone.md#3-induction-on-the-common-cone).
Indeed (1) makes the ground quotient have one simple and the two
representatives force such a complex to be presilting.

Hence choose an operator in Δ outside K. Its scalar value on the
constructed complex is transcendental over K. The finite rank
conditions of §1 and a basis for the kernel on V are defined on
an open minor chart over K containing this Δ-point. The operator
is a rational function there, necessarily nonconstant by its
value. It takes infinitely many values on K-points. This gives the
open set in §1 with m=1.

## 5. Splitting and descent

Enlarge the finite test diagrams by conjugation, including
identifications between any chosen lifts of the same simple.
One may do this before choosing the final open set since the
constructions allow any additional finite tests. Only finitely many
conjugates of each diagram occur. The geometric projectives and
bases of their map spaces can be chosen over a separable closure
of k, by [the local endomorphism ring argument](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#4-separability-and-splitting).
Its points are dense. Take infinitely many such points with
distinct operator isomorphism types and retain one per Galois
orbit of complexes. They are geometrically indecomposable by
simplicity of the operator module and detection.

Restrict each from a finite separable extension to k and take one
indecomposable summand. Over K it is a nonempty sum of conjugates
by separability. Thus these summands are distinct, pass W and have
class on the ray of θ by invariance and transitivity. Include the
extensions of the finite tests of (1) and any prescribed extra
tests throughout.

In a ground triangle g→f→h with all three passing W and f a sum
from this list, both end classes kill all θ-tight submodules
of W by addition and nonpositivity. For each test N of (1),
acyclicity at f gives H¹ RHom(g,N)=0 and H⁰ RHom(h,N)=0.
Hence [g][N]≥0, so (1) puts both end classes on the line of θ.
After extension, Euler characteristic and the same exact sequence
give acyclicity of both ends on every chosen geometric test.
Consequently the operator modules satisfy

    0 → E(h) → E(f) → E(g) → 0,

where E is the tuple of the Eᵢ and we work over K. The middle
is a direct sum of simple operator modules, one for each geometric
summand. Its submodule projects isomorphically to a coordinate
subsum by choosing independent projections on each multiplicity
space. The corresponding subsum of complexes maps isomorphically
to h by detection. Thus the triangle splits over K and therefore
over k, since the section equation is linear. This proves the
theorem.

The [central reduction and lifting in §5](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#5-passing-through-the-central-radical)
then apply over a local Artinian base.
