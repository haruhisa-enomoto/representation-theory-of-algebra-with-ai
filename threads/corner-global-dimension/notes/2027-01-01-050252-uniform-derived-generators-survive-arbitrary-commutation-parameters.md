# Uniform derived generators survive arbitrary commutation parameters

Date: 2027-01-01T05:02:52+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let Q be a quantum complete intersection with r≥1 generators,

    xᵢ^{mᵢ}=0,     xᵢxⱼ=qᵢⱼxⱼxᵢ    (i<j),

over any field k, mᵢ≥2 and qᵢⱼ∈kˣ arbitrary. Put
d=2r−1−⌈2∑1/mᵢ⌉ as in the [commutative proof](2027-01-01-045942-the-exact-bounded-derived-dimension-for-every-abelian-defect-group.md).

**Theorem.** The following estimates have no torsion
hypothesis on the commutation parameters.

    dim Dᵇ(mod Q) ≤ d+1,
    dim(stable mod Q), ext.dim(mod Q), Odim Q ≤ d.

Suppose ∑1/mᵢ≤1 or the exponents are totally ordered by
divisibility. Then all four bounds are equalities if the
commutations are those of a [character twist](2027-01-01-031506-products-of-chains-give-extra-oppermann-parameters-on-complete-intersections.md#twists)
times arbitrary roots of unity, one root per pair. This
includes all root-of-unity commutations and in particular
all parameters over algebraic extensions of finite fields.
In two variables the four equalities hold without restrictions.

The argument is that **failure with a specified generator**
can be witnessed by finitely many equations and rank conditions,
even though the definition allows unbounded shifts, sizes and
complex lengths. We can specialize a witness to a finite field.
There the twist can be removed using a finite grading whose
order is invertible. The key is to keep the same generator,
including on the finite fields. This does not give a general
semicontinuity assertion about the dimension.

## 1. A finite test for failure of generation

Let R be any finite-dimensional algebra and G a finite
module. If Dᵇ(mod R)≠⟨G⟩ₙ, there exists a bounded complex
X with cohomology in [0,c] for some c≥0, and n composable
morphisms starting on X with nonzero composite, each killing

    Hom(G[j],−)       for −c−(n−1) ≤ j ≤ n−1.                         (1)

Conversely the existence of such a witness implies failure
of generation.

Indeed take X outside the indicated closure and shift to
the given range. For the finite interval in (1) map to X
from the shifts of G there, using a basis for each Hom.
The cone map out of X kills all these groups. Repeat n
times. A zero composite would express X as a summand in
n layers by taking the fibre. Conversely, in the case of
generation use the two cuts of [the derived generation
argument](2027-01-01-045739-passing-from-bounded-derived-generation-to-high-syzygies-saves-one-layer.md#bounding-the-shifts-in-a-factorization),
with a=0, P=X and π the identity. They put X in n
layers using just the shifts in (1). Explicitly, in the
tower operation first discard shifts j<−c−(n−i) in layer i
by lifting into the retained subtower, then discard
j>i−1 by projecting to the retained quotient. The maps
to and from X factor in these directions by orthogonality.
A product as above must kill every map from an object
in those n layers, by induction on triangles, which
contradicts nonvanishing.

Suppose now a finite-dimensional algebra and a module on
it are specified by bases with structure constants in a
finitely generated subring of k. A failure witness over k
specializes, upon enlarging and localizing the subring, to
a failure witness over a finite field.

To see this, represent the arrows by chain maps after
replacing their sources using roofs, starting at the
right. Include all the resulting matrices. Require the
cohomology range of the source by retaining differential
ranks. To test (1) take one bounded above finite free
resolution of G and use the Hom complexes into the
chosen representatives. Only finitely many terms are
needed to test the finitely many induced maps on cohomology.
Use likewise a bounded above resolution of X and the map
to X followed by the composite to test its nonvanishing.
These finite parts of resolutions can, for instance, be
taken from the ordinary bar resolutions over the field
applied to the terms with total differential. The
resolutions then specialize automatically. All remaining
conditions are finite matrix rank tests, including ranks
of maps induced on cohomology by taking images of cycles
modulo boundaries. Keep nonzero minors invertible and
reduce at a maximal ideal of the resulting nonzero
finitely generated ℤ-algebra. Its residue field is finite.
This proof applies also if k has positive characteristic.

## 2. Twisting a specified generator

We use left modules. Over a finite field, take a positive
common multiple N of the parameter orders, prime to the
characteristic. Grade the algebra by H=(ℤ/N)ʳ, one degree
per generator. The H-graded module categories of the
commutative algebra A and Q are exactly equivalent. On
a homogeneous vector v of degree h change

    xᵢ v   to   χᵢ(h)xᵢ v,

with χᵢ(eⱼ)=qᵢⱼ for i<j and 1 otherwise. This has the
given commutations and twisting back is inverse. The same
construction relates any two sets of parameters with
root-of-unity ratios over any field, choosing N for the
ratios.

For a finite grading write F for forgetting and H₀ for
putting a copy of an ungraded module in each degree with
the action along the corresponding displacements. These
are exact and preserve projectives. The composite H₀F
contains the identity on graded modules, as a sum of
grading shifts.

In the other order FH₀ contains the identity by the
diagonal inclusion of a vector in all copies followed
by normalized summation. Both splittings are natural.
Consequently passing through graded modules this way
preserves the numerical derived, stable, extension and
Oppermann dimensions by the [transfer rules](2027-01-01-044131-stable-and-oppermann-dimensions-for-abelian-defect-and-hecke-blocks.md).
For the derived category apply the functors and splittings
term by term.

The generator from the commutative proof is T=⊕DₖN_s.
Each N_s is a monomial interval, with its full ℤʳ grading
before passing to H. For arbitrary parameters use the
same character formula on the duals with their natural
ℤʳ grading, using exponents in ℤ even when the parameters
have infinite order. Denote the resulting Q-module by T_Q.
It is given by fixed matrices with entries Laurent monomials
or zero, over the integers with the parameters adjoined.
All endpoints of the intervals can be fixed independently
of the field and the parameters.

Over the finite field the functor from ungraded A-modules
through H₀, the equivalence and F sends T into add T_Q.
Indeed H₀(T) is a sum of grading shifts of the chosen
graded T. Twisting a different shift merely rescales
individual xᵢ by constants. This gives an isomorphic
ungraded module by rescaling the original multidegree
components, using the ℤʳ grading. Since the functor has
dense image up to summands on bounded derived categories,
T_Q generates in d+2 layers over every finite field.
By §1 this holds over every field whatsoever. The theorem
for right modules also follows by duality. Alternatively
the opposite algebra has the same presentation with
inverse parameters.

## 3. The other dimensions

The algebra Q is Frobenius by pairing complementary
monomials. Thus the extension and stable upper bounds
follow from [the one-layer saving](2027-01-01-045739-passing-from-bounded-derived-generation-to-high-syzygies-saves-one-layer.md).
Here is a useful direct inequality for every
finite-dimensional algebra R.

    Odim R ≤ ext.dim(mod R).

Indeed suppose all modules are in h extension layers from
U up to summands. For a putative Oppermann lattice of
dimension l≥h, shrink the polynomial base so that Ext from
U in degrees 0 through l commutes with specialization to
finite-length parameters and is exact on them. This uses
a finite initial stretch of a projective resolution of U
and generic freeness for all terms, cycles, boundaries and
cohomology needed there. In the bounded derived category
each of the l successive connecting maps of specialized
short exact sequences from the parameter space, shifted
by its position 0,…,l−1, now kills Hom from U. Thus
the composite vanishes by the same elementary induction
on the h layers, since its source is a module. This
contradicts the [rectangular test](../../auslander-questions/notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md)
at closed points in the open.

For the equalities, first remove any root-of-unity factors
by §2. For character twists the lower bounds on stable
and Oppermann dimensions come from [moving points](2027-01-01-032903-moving-points-on-a-fermat-hypersurface-and-bounds-in-arbitrary-rank.md)
and [large grids](2027-01-01-032341-maximum-rouquier-dimension-for-large-grids-and-quantum-complete-intersections.md) for r≥2. Use the same
one-layer saving to force the lower bound on bounded
derived dimension. In two variables all commutations are
character twists and ∑1/mᵢ≤1. In one variable all assertions
follow directly from the commutative result.
