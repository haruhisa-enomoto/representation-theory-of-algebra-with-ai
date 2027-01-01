# Moving points on a Fermat hypersurface and bounds in arbitrary rank

Date: 2027-01-01T03:29:03+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let B be the incidence algebra of a product of r≥2 chains on
mᵢ−1≥1 vertices, over an arbitrary field. If ∑ᵢ 1/mᵢ≤1, then

    dim Dᵇ(mod B) ≥ r−2.

In fact we construct an (r−2)-parameter family of bounded
projective complexes with nonzero product of the coordinate
extensions. Its geometric origin is a moving point on the
projective hypersurface with Fermat equation. We use cyclic
matrices in place of extracting roots, including in inseparable
characteristic.

For a common exponent m or, more generally, when the mᵢ are
totally ordered by divisibility, one obtains

    dim Dᵇ(mod B) ≥ d := ⌊∑ᵢ(1−2/mᵢ)⌋.                            (1)

For the commutative truncated polynomial algebra A with these
exponents, or any [character twist](2027-01-01-031506-products-of-chains-give-extra-oppermann-parameters-on-complete-intersections.md#twists), one has

    dim(stable mod A), Odim A ≥ r−1+d,
    rep.dim A ≥ c.gldim A ≥ r+1+d.

Thus the common exponent m gives the lower bound
2r+1−⌈2r/m⌉ for the latter two dimensions. In particular these
bounds apply in defining characteristic to all finite abelian
p-group algebras of rank r, with mᵢ their elementary divisors.

## The family upstairs

Use the [power descent](2027-01-01-032516-a-reciprocal-sum-suffices-for-the-top-grid-dimension.md#descent-along-powers)
from a common multiple q of the mᵢ, with wᵢ=q/mᵢ. In the
upstairs variables x₁,…,xₕ,y write h=r−1 and set xᵣ=y.
Give each variable its own degree eᵢ with q eᵢ=γ. The case
r=2 of the first assertion requires just a nonzero projective.
Suppose r≥3. Choose parameters s₁,…,s_{h−1} and put

    sₕ=−1−∑_{i<h} sᵢ.

Work on the open where all sᵢ are nonzero. On q basis vectors
v₀,…,v_{q−1} let Cᵢ send each to the next, and the last to sᵢv₀,
with deg vⱼ=j(eᵢ−eᵣ) on the ith factor. As usual each Cᵢ acts
as identity on the other factors. Set

    zᵢ=xᵢ I−y Cᵢ,        Zᵢ=∑_{j=0}^{q−1} xᵢ^{q−1−j} yʲ Cᵢʲ.

Form the tensor factorization with odd-to-even zᵢ and even-to-odd
Zᵢ. The odd basis on the ith factor is shifted by eᵢ relative to
the even basis. Thus it is finely graded and has potential

    ∑_{i≤h}(xᵢ^q−sᵢ y^q)=∑_{i≤r}xᵢ^q.

All coefficients tᵢ can vary independently near 1, by replacing
Zᵢ by tᵢZᵢ and putting sₕ=(−tᵣ−∑_{i<h} tᵢ sᵢ)/tₕ. This
supplies multiplication nullhomotopies for all the powers.

## A coefficient of the parameter product

Use the exterior basis indexed by subsets of {1,…,h}, recording
the odd factors. The differential δ contracts with the zᵢ and
wedges with the Zᵢ. Let f be the product of the h−1 independent
derivatives, keeping the coefficients of the potential fixed.
Put M=∏_{i≤r} xᵢ^{wᵢ−1}. We show that M f is not a boundary.

For any parity endomorphism use its block from the full subset
to the singleton {h}. This block is a matrix on the tensor of
the q-dimensional spaces. Write it as ∑_α A_α(y)x^α where α
indexes only the first h variables. Test it by

    ∑_α y^{|α|} tr(N A_α(y) C₁^{α₁}⋯Cₕ^{αₕ})     modulo y^{q−1}.

Here N commutes with Cᵢ for i<h, but **need not commute with
Cₕ**. This last freedom will remove any factor of q from the
answer.

The test vanishes on boundaries. On the source side the
differential out of the full subset supplies right factors zᵢ,
killed by the substitution on the right. On the target side
into {h} we get left factors zᵢ for i<h, killed by cyclicity
using the commutations with N, or a left factor Zₕ. The latter
has total polynomial degree q−1 and vanishes after substitution.

To reach {h} from the full subset in h−1 derivative steps, one
must perform precisely the contractions at the first h−1 indices.
Thus the tested block on f is

    ± y^{h−1} C₁′⋯C_{h−1}′,

where Cᵢ′ is the single matrix unit sending the last vector to
the first. Take N to be the tensor of the Cᵢ^{q−wᵢ} for i<h
and a matrix Nₕ satisfying tr(Nₕ Cₕ^{wₕ−1})=1. Such a matrix
exists since Cₕ is invertible, by taking a rank-one coordinate
projection times Cₕ^{1−wₕ}. In each of the other factors the
trace is tr(Cᵢ^{q−1} Cᵢ′)=1 by cyclicity. Therefore the result
on M f is

    ± y^{h−1 + ∑(wᵢ−1)} = ± y^{∑ wᵢ−2}.

This is nonzero since ∑ wᵢ≤q. The [descent test](2027-01-01-032516-a-reciprocal-sum-suffices-for-the-top-grid-dimension.md#descent-along-powers)
and [reverse transfer](2027-01-01-032233-recovering-parameter-families-on-a-grid-from-graded-factorizations.md) now give the claimed
r−2 parameters on the original grid.

## Combining families

Families on disjoint sets of chain factors can be tensored.
On the bounded projective complexes the derivative product for
the combined family is the signed tensor of the products for
each part. Indeed the derivative acts in only one tensor factor,
with the total-complex sign. The Hom complexes tensor, so the
field Künneth formula gives nonvanishing. If needed take a common
finite separable extension for all constructions. The ordinary
ghost and descent arguments in the reverse transfer and the
[forward transfer](2027-01-01-031506-products-of-chains-give-extra-oppermann-parameters-on-complete-intersections.md) with its
[uniform stable ghost proof](2027-01-01-031651-stable-dimension-of-two-variable-quantum-complete-intersections.md#a-uniform-ghost-argument)
apply. For comparison see [Elagin](https://arxiv.org/abs/2004.04694v1),
`arxiv-source.tex` lines 1387–1423, for lower bounds on tensor
powers using smaller exceptional collections.

Order the mᵢ by divisibility, smallest first. Accumulate weights
1/mᵢ until they sum to one, then start a new part. No weight can
overflow a part, because the remaining space is an integral
multiple of the next weight. A full part with s factors gives s−2
parameters by the moving-point construction. In the final nonempty
part of weight u≤1, use this same construction when u>1/2 and the
[half-sum theorem](2027-01-01-032516-a-reciprocal-sum-suffices-for-the-top-grid-dimension.md) when u≤1/2, taking zero
parameters for a singleton. Thus in all cases a part contributes
s−⌈2u⌉. Since all but possibly the last part have weight one,
the total is r−⌈2∑ᵢ1/mᵢ⌉, as required.

The same reasoning works for any partition into parts of weight
at most one, with lower bound ∑(s−⌈2u⌉) from their individual
sizes and weights. We do not assert that (1) is sharp in general.
