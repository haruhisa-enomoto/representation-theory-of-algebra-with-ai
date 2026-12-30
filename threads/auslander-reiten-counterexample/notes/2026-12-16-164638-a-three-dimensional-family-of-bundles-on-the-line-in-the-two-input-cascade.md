# A three-dimensional family of bundles on the line in the two-input cascade

Date: 2026-12-16T16:46:38+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

For two inputs the rational interpolation in the [cascade frame problem](2026-12-16-163917-pasting-two-grassmannian-maps-and-the-remaining-frame-in-the-cascade.md#4-the-matrix-equation-for-the-frame) defines a rational map from projective three-space to a smooth quadric threefold. We compute its degrees. The top degree comes from a finite set of jumps of a rank two bundle. Its exact count in dimension n is binom(n,3), in every characteristic.

## 1. The map to the quadric

We work with independent generic data over any algebraically closed field. Use n≥1 distinct nonzero points eⱼ, another n distinct nonzero points fᵢ disjoint from them, nonzero columns βⱼ in a plane and nonzero rows cᵢ on it. Write e,F for the diagonal matrices of eⱼ,fᵢ and β,c for the matrices with the indicated columns and rows. Use projective coordinates [X] given by a 2 by 2 matrix up to scale. Put

    Tᵢⱼ = cᵢ X βⱼ/(eⱼ−fᵢ),      q=det T,        K=det e/det F,
    N=q I + X β adj(T) F⁻¹ c,        φ([X])=[N,q].

These are degree n forms. The identity det N=K q² gives a map to the smooth projective quadric Z with this equation. Indeed T e−F T=c X β, so on q≠0 the determinant lemma applies to

    Φ(v)=I−X β T⁻¹(v−F)⁻¹c,          N/q=Φ(0).

The map φ has graph multidegrees in ℙ³ × ℙ⁴

    1,        n,        n²−n,        2 binom(n,3).                         (1)

Here entry i, numbered from 0, is the degree after imposing 3−i general source hyperplanes and i general target hyperplanes. In particular for n≥3 the degree onto Z is binom(n,3). We will also use the base description in proving a fixed point count.

## 2. The base off the singular matrices

For X invertible let 𝒱_X be the sheaf of rational plane-valued columns on ℙ¹ having at most simple poles at eⱼ with residues in the lines of X βⱼ, regular elsewhere, and satisfying cᵢ s(fᵢ)=0. These elementary changes of the trivial bundle give degree zero and rank two. The family is locally free, since the lines in the definition vary as subbundles. Write its splitting as 𝒪(l)⊕𝒪(−l), l≥0. Then

    H⁰(𝒱_X(−∞))=ker T,                  dim ker T=l.

Indeed a section vanishing at infinity is Σ X βⱼ aⱼ/(v−eⱼ), and the conditions at fᵢ are exactly T a=0. With q invertible the matrix of sections normalized to I at infinity is

    Y(v)=I+X β(v−e)⁻¹ T⁻¹ c = Φ(v)⁻¹.                                    (2)

Evaluation at 0 therefore gives the inverse of N/q.

If T has corank one, N is nonzero of rank one. More generally this conclusion holds for any nonzero columns pⱼ in place of X βⱼ, with P the matrix of these columns. Indeed T e−F T=c P. A nonzero right kernel vector a cannot have P a=0. Otherwise e preserves the kernel line, which would force a to be a coordinate vector. A nonzero left kernel row b cannot have b F⁻¹ c=0 either, since b F⁻¹ T e would vanish and b would likewise be a coordinate row. Thus P adj(T) F⁻¹ c is nonzero. For corank at least two the adjugate vanishes. The base in the invertible open is consequently exactly the locus l≥2.

## 3. Counting the jumps by interpolation

The condition l≥2 is equivalent to existence of a nonzero section vanishing to order two at infinity. Clear its denominator ∏(v−eⱼ) and remove the factor X. The result is a nonzero column p of polynomials of degree ≤n−2 such that

    p(eⱼ) belongs to the line βⱼ,             cᵢ X p(fᵢ)=0.                (3)

The first n equations cut a projective space of dimension n−3 for generic directions, empty for n<3. For n≥2 the n linear forms are independent, as is seen by using the first n−1 evaluations on one component and the last on the other. For n=1 the degree bound suffices. On ℙ^{n−3} × ℙ³ the last n equations have bidegree (1,1).

There are no solutions with X of rank one. Write X=x y with a column and row. At least n−1 of the cᵢ x are nonzero, so y p vanishes identically. The column p would have a constant direction with at least two nonzero values at the eⱼ, contrary to the distinct β-lines.

For generic directions, p has no common zero of its components, including at infinity in homogeneous degree n−2. To see this allow all 2n directions to vary with the points fixed. Before the equations the pairs ([p],[X]) have dimension 2n. If p vanishes at k of the marked points, the space loses 2k dimensions and only k directions are free in (3). An extra common zero away from those points costs at least one further dimension, allowing the zero to move. This excludes all such loci for generic data and gives dimension at most zero for a general fibre. The proper intersection number is the coefficient of H₁^{n−3} H₂³ in (H₁+H₂)ⁿ, namely binom(n,3). Thus those fibres are nonempty for n≥3. In particular at a solution l=2, since otherwise there would be a positive-dimensional choice of [p].

The solutions are simple, including in small characteristic. On the open just described the directions are given by the evaluation map

    ([p],[X]) ↦ ( [p(eⱼ)], [X p(fᵢ)] ).

For its differential absorb X into the target coordinates. The variations of p modulo scalar identify with polynomials of degree ≤2n−4 by δp↦det(p,δp), by coprimality and dimensions. Preserving the first n evaluations makes this polynomial vanish at all eⱼ. The independent variations of the projective matrix add at the fᵢ the three polynomials p₁²,p₁p₂,p₂² with arbitrary coefficients, as is seen by expanding det(p,L p). These three are independent modulo polynomials vanishing at all eⱼ since there are at least three distinct directions there. Thus there are n independent polynomials to evaluate at the remaining n generic points fᵢ. This evaluation is invertible, for instance by choosing points successively where a remaining nonzero polynomial does not vanish. This proves generic nonsingularity of the differential. The incidence on this open with variable directions and points is irreducible by the same parametrization. Its exceptional set therefore misses generic data. This proves the simple count.

## 4. The local map at a jump

Near one of these binom(n,3) points work over the completed local ring of ℙ³. Present 𝒱 as

    0 → 𝒪(−2) → 𝒱 → 𝒪(2) → 0.

Indeed the inclusion at the point lifts since H¹(𝒱(2)) vanishes there, and stays a line subbundle by properness. The quotient is the indicated line by constancy of the determinant, also clear from the elementary changes at fixed points. The extension parameters A,B,C in H¹(𝒪(−4)) form a regular system of parameters at the point. If a tangent vector kills their differentials the extension stays split to first order. The section vanishing twice at infinity then lifts. This gives a tangent vector to (3), impossible by §3. Thus the three differentials are independent.

For clarity compute the map of evaluations in these parameters. Use the Laurent representative

    g=A/v + B/v² + C/v³.

For a quadratic z=z₀+z₁v+z₂v² in the quotient, write the section on the affine line as (x,z). The components at infinity are v²(x−g z) and v⁻² z. Hence x is the polynomial part of g z and the condition to lift is A z₀+B z₁+C z₂=0. The values of the lift at infinity and zero are

    (−B z₀−C z₁,z₂),         (A z₁+B z₂,z₀).

Solving for evaluation at zero in terms of evaluation at infinity gives the matrix

            1        ( −A²      2ABC−B³  )
         ———————  ·  (                   ).
         AC−B²       (  B        −C²     )

It has determinant one. It represents Y(0) in possibly changed frames at the two points, invertible and regular in the base. Inverting a matrix of size two with unit determinant is linear in its entries. It follows that the local ideal of the projective coordinates (N,q) is

    (B,A²,AC,C²).                                                          (4)

Here is a detail about common factors. The displayed evaluation gives those coordinates up to invertible changes of matrix frames, units and a common rational scalar. The displayed numerator and denominator have no common prime, and neither do the original coordinates since their base in this open is isolated. This holds also on completion, where the original base ideal is primary to the closed point. The common scalar is therefore a unit in the regular local ring.

Three general linear combinations of these coordinates have local intersection multiplicity four. Indeed one eliminates B using its nonzero linear coefficient. The remaining two have general initial binary quadratics in A,C with no common projective zero, since the forms generate (4). Their initial forms are a regular sequence and the length is 2·2. This computation includes characteristic two.

## 5. The rank one matrices and the degrees

The lines Lⱼ of matrices with X βⱼ=0 are disjoint. Blow them up. The projective coordinates vanish on each with one common factor along the exceptional divisor. After division the same formulas hold with each X βⱼ replaced by a nonzero representative pⱼ of its direction. This follows because every form is multilinear in the columns. The direction at a missing column is the parameter on the exceptional line over X. All but possibly one of these directions agree at a rank one matrix X=x y, and there they equal x. Even if one cᵢ x vanishes, the n−1 agreeing columns have rank n−1 in T by the Cauchy determinant. By §2 no base remains there. This also proves that the removed multiplicity is exactly one.

Let H be the hyperplane class and Eⱼ the exceptional divisors. The resulting linear system has class D=nH−Σ Eⱼ. Its base consists only of the isolated jumps in §3. Consequently the first three graph degrees are 1,n,n²−n. Indeed H² Eⱼ=0 and H Eⱼ²=−1, and one or two general target hyperplanes with complementary general source sections avoid the isolated points. For the top intersection use Eⱼ³=−2. These signs follow from the exceptional surface ℙ¹×ℙ¹ with normal bundle 𝒪(1,−1), since the normal bundle to a line in three-space is 𝒪(1)². We obtain

    D³ = n³−3n²+2n = 6 binom(n,3).

Three general target hyperplanes cost four at each jump by §4. The remaining degree is 2 binom(n,3) as claimed. In particular for n=1,2 the image has dimension less than three. For n≥3 it fills Z and a general point of Z has binom(n,3) preimages with multiplicity.
