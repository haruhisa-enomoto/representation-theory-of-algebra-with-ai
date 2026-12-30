# Limiting composition vectors at a three-simple torsion pair

Date: 2026-11-18T18:47:31+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A have three simple classes over an algebraically closed field.
Suppose every integral weight is in its two-term silting fan. Fix a
non-functorially finite torsion pair (t,f) of finite left modules. Its
unique weakly separating unit weight θ is strictly positive on nonzero
t-modules and strictly negative on nonzero f-modules. Write z(M)=[M]/ℓ(M)
for the vector of ordinary composition multiplicities divided by their
sum. For c=t or f let P(c) be the closure of {z(M) : 0≠M∈c} in the
unit simplex. It is convex by taking direct sums of arbitrary numbers
of copies.

The two closed convex sets have the same face on θ=0. It is a nonempty
closed segment J, possibly a point. When J is a point, the normalized
vectors of *all* relative simples on either side converge to it as
their lengths tend to infinity. When J has distinct endpoints, the
alternating chains of largest orthogonal relative simples converge to
opposite endpoints. Each of their length sequences grows faster than
every fixed exponential in the chain index.

## Intersections with the separating line

Use the [alternating chains](2026-11-18-184140-embeddings-and-surjections-across-a-three-simple-nonfinite-torsion-pair.md)
Bᵢ↪Bᵢ₊₁ in f and Dᵢ₊₁↠Dᵢ in t. Every proper quotient of Bᵢ is in t and
every proper submodule of Dᵢ is in f. The only zero Hom spaces from
Bᵢ to members of the D-chain occur at Dᵢ and Dᵢ₋₁. Write xᵢ=z(Bᵢ),
yᵢ=z(Dᵢ), pᵢ=−θ(xᵢ), qᵢ=θ(yᵢ). Both scalar sequences strictly decrease
to zero. Indeed θ[Bᵢ₊₁]−θ[Bᵢ]>0 and θ[Dᵢ₊₁]−θ[Dᵢ]<0 by the strict signs
on the successive quotients and kernels. The lengths increase to infinity.

The affine line Λ is defined by sum(x)=1 and θ(x)=0. Let aᵢ be its
intersection with the segment from xᵢ to yᵢ, and cᵢ its intersection
with the segment from xᵢ₊₁ to yᵢ. Explicitly,

    aᵢ = (qᵢ xᵢ + pᵢ yᵢ)/(pᵢ+qᵢ),
    cᵢ = (qᵢ xᵢ₊₁ + pᵢ₊₁ yᵢ)/(pᵢ₊₁+qᵢ).

Let αᵢ stabilize {Bᵢ,Dᵢ} and γᵢ stabilize {Bᵢ₊₁,Dᵢ}, as in the
[wall construction](2026-11-18-184318-cofinal-relative-simples-and-an-arc-of-stability-walls-at-a-missing-ray.md).
We have αᵢ(aᵢ)=γᵢ(cᵢ)=0, αᵢ≥0 on P(t) and γᵢ≤0 on P(f). The last two
signs follow from t⊆T̄_αᵢ and f⊆F̄_γᵢ. Three strict signs give the order
of the intersections.

- αᵢ(xᵢ₊₁)>0. There is no nonzero map Bᵢ₊₁→Bᵢ, since it would be monic,
  and Hom(Bᵢ₊₁,Dᵢ)=0. Thus Bᵢ₊₁ belongs to T_αᵢ={}^⊥{Bᵢ,Dᵢ}.
- γᵢ(yᵢ₊₁)<0. Hom(Bᵢ₊₁,Dᵢ₊₁)=0 and a nonzero Dᵢ→Dᵢ₊₁ would be epic.
  Thus Dᵢ₊₁ belongs to F_γᵢ={Bᵢ₊₁,Dᵢ}^⊥.
- γᵢ(xᵢ)<0 and αᵢ₊₁(yᵢ)>0 by strict stability on a proper submodule of
  Bᵢ₊₁ and a proper quotient of Dᵢ₊₁.

The strict numerical classes here are those of a [maximal
semibrick](../../brick-conjectures/notes/2026-09-29-052403-stability-certificates-for-maximal-semibricks.md#criterion-and-finite-certificates).
Orient Λ so that a₁<c₁. If aᵢ<cᵢ then αᵢ increases on Λ since
αᵢ(cᵢ)>0, and γᵢ increases since γᵢ(aᵢ)<0. Now
αᵢ(aᵢ₊₁)>0 and γᵢ(aᵢ₊₁)<0. Also αᵢ₊₁(cᵢ)>0 and
αᵢ₊₁(cᵢ₊₁)>0. Thus αᵢ₊₁ increases, since aᵢ₊₁<cᵢ. Finally
γᵢ(cᵢ₊₁)<0 by the sign on xᵢ₊₂∈P(f) and the strict sign on yᵢ₊₁.
Induction gives

    aᵢ < aᵢ₊₁ < cᵢ₊₁ < cᵢ.

Write a=lim aᵢ and c=lim cᵢ. Because θ weakly separates the two
closed convex sets, P(t)∩P(f) lies in Λ. On Λ the inequalities
αᵢ≥0 and γᵢ≤0 cut out exactly [aᵢ,cᵢ]. Consequently the intersection
is contained in [a,c]. Every accumulation point of the xᵢ and yᵢ
belongs to the intersection. Indeed Bᵢ/B₁∈t has the same normalized
accumulation points as Bᵢ∈f, since the two classes differ by the
fixed vector [B₁]. The kernels of Dᵢ↠D₁ give the dual argument.
The chord formulas and convexity put both a and c in the intersection.
This proves P(t)∩P(f)=[a,c].

## The whole face on each side

For any sequence of t-relative simples of lengths tending to infinity,
all its normalized accumulation points belong to P(t)∩P(f). Pass to
a subsequence with strictly increasing lengths and a prescribed limit.
By infinite Ramsey there is a further subsequence which either has
zero Hom between every distinct pair or admits an epimorphism from
each later member to each earlier one. Indeed every nonzero map between
these relative simples is epic. The first possibility would give an
infinite semibrick, whereas all semibricks under integral coverage have
independent ordinary classes. The [cofinality theorem](2026-11-18-184318-cofinal-relative-simples-and-an-arc-of-stability-walls-at-a-missing-ray.md)
makes the chain generate t. In particular some member maps nontrivially
to D₁, since otherwise its whole generated torsion class would lie in
{}^⊥D₁. All later members therefore surject onto D₁. Their kernels
are in f and removing this fixed quotient preserves the normalized
limit. The dual argument gives the assertion for arbitrary f-relative
simples as well.

Let z(Mⱼ) with Mⱼ∈t converge to a point where θ vanishes. Filter Mⱼ by
t-relative simples. For any fixed length bound, there are only finitely
many isomorphism classes of such factors below the bound by brick-discreteness.
The fraction of the total length contributed by these factors tends to
zero since their normalized θ-values have a strictly positive minimum
when the set is nonempty. All sufficiently long factors have normalized
vector within any prescribed distance of [a,c], by compactness and the
previous paragraph. Convexity, followed by shrinking the prescribed
distance, gives the assertion for the limit of z(Mⱼ). The argument for f
uses −θ. Thus both zero faces equal [a,c], and if a=c every unbounded
sequence of relative simples with lengths tending to infinity has
normalized vector tending to that point.

## Growth when the endpoints differ

Suppose a<c. If the coefficient qᵢ/(pᵢ+qᵢ) of xᵢ in aᵢ stays bounded
away from zero along a subsequence, pass to convergent subsequences
of the vectors and coefficients. The limiting constituent vectors
belong to [a,c]. A convex combination equal to its endpoint a forces
the limit of xᵢ to be a. However its coefficient in cᵢ₋₁ is
qᵢ₋₁/(pᵢ+qᵢ₋₁), at least as large because qᵢ₋₁≥qᵢ. The same argument
at the opposite endpoint forces the limit of the same xᵢ to be c.
Hence the first coefficient tends to zero and yᵢ→a. The coefficient of
yᵢ in cᵢ must now tend to zero, giving xᵢ→c. Equivalently,

    pᵢ/qᵢ → ∞,              qᵢ/pᵢ₊₁ → ∞.

It follows that pᵢ₊₁/pᵢ→0 and qᵢ₊₁/qᵢ→0. In particular both sequences
decay faster than any geometric progression. The integral determinant
of [Bᵢ],[Dᵢ],[Bᵢ₊₁] has absolute value at least one. Indeed the first
two classes are independent, αᵢ vanishes on both and αᵢ[Bᵢ₊₁]>0.
On the normalized columns its absolute value is at most
C(pᵢ+qᵢ+pᵢ₊₁), with C independent of i. To see this, use a fixed
orthonormal basis with θ in the last coordinate and expand the
determinant along the last row. The other entries are uniformly
bounded on the ordinary simplex. Hence for all large i,

    ℓ(Bᵢ) ℓ(Dᵢ) ℓ(Bᵢ₊₁) ≥ const / pᵢ.

Both ℓ(Bᵢ₊₂) and ℓ(Dᵢ₊₂) dominate each of the three lengths on the
left by the coordinatewise growth inequalities for the alternating
chains. Therefore log ℓ(Bᵢ)/i and log ℓ(Dᵢ)/i both tend to infinity.
The conclusion concerns chains obtained by taking the largest
orthogonal neighbors at every step, with no thinning of their indices.
