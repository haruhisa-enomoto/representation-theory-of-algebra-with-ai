# Missing faces govern self-orthogonality and finite sets of return times

Date: 2026-12-16T10:49:41+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

In the integral ARC comparison, the two readings turn a topology into a grid of objects without positive self-maps. The [classification of motions](2026-12-16-104808-the-returned-motions-of-a-grid-are-exactly-translations-and-simplicial-permutations.md) then gives an ordinary module for every point of the grid. The obstruction to ARC for these modules has a simple description. A positive iterate must agree with the original tuple outside some face. For instance one fixed algebra over every field admits an infinite family of indecomposables with positive regular Ext zero in which **even distances give ARC and odd distances give a single band of positive self-extensions** arbitrarily far out in the resolution.

## 1. Exact criterion

Let K contain every vertex of [d], choose a face D to reuse in the second reading, and fix

    f(x)=σx+a,          σ∈Aut(K),        σD=D,        a∈ℕᵈ.

Let U be the union of the permutation cycles on which a has positive sum. Call these the moving cycles. For x,y write S(x,y) for the set of different coordinates. Put

    L(x,y) = A(x,y)⊗(k⊕k[1]),

with A given by [the four cases of the link formula](2026-12-16-104808-the-returned-motions-of-a-grid-are-exactly-translations-and-simplicial-permutations.md#1-the-finite-diagram-and-its-maps). Thus L(x,y) is nonzero exactly when S(x,y) is a face, including ∅. The diagonal is nonpositive with degree zero k.

For each sufficiently large t there is **one finite free ordinary algebra over ℤ** and a family of free representations on it. On every field fiber remove projective summands to obtain pairwise nonisomorphic indecomposables Mₓ of infinite projective dimension, with

    Ext^{>0}(Mₓ,Λ)=0,                  Ωᵗ Mₓ ≅ M_{f x},

and stable endomorphisms k. For every integer n the singular maps in degree n are

    ⊕_{r≥0} L^{n−rt}(fʳx,y)  ⊕  ⊕_{r<0} L^{n−rt}(x,f^(−r)y).             (1)

These give ordinary Ext in all positive degrees, and stable Hom in degree zero. The projective counts and dimensions of syzygies satisfy

    βₙ(Mₓ) ≍ dim Ωⁿ Mₓ ≍ (1+n)^(2|U|−|D∩U|).                            (2)

Here the constants may depend on x. The set of positive return times is

    Rₓ = { r>0 : S(fʳx,x)∈K }.

The module violates ARC **exactly when Rₓ is empty**. In particular for a pure translation either every Mₓ is an ARC witness or none is. The first case is exactly supp(a)∉K.

Indeed use [the syzygy and growth theorem](2026-12-16-104150-ordinary-syzygies-translate-the-marks-and-betti-numbers-read-the-size-of-the-iterates.md) on the returned grid. All constructions preceding the deletion of projectives work over ℤ by the finite free lifting there and in the motion theorem. The shift t can exceed twice the absolute cohomological bound in (3) of that theorem on motions, including the extra factor. Then the bands in (1) are disjoint. In degree zero the mixed maps are exactly the previous lines for changes in one position and their products vanish. Thus the stable identities are distinct, proving the nonisomorphism assertion. At positive degree only r≥0 contributes, and at self-pairs r=0 contributes nothing. Every nonzero positive band contributes positive degrees. This proves the test. Total dimension before taking the line is a fixed positive multiple of the sum of

    ∏ᵢ(1+xᵢ),                 ∏ᵢ(1+xᵢ) ∏_{i∉D}(1+xᵢ),

with fixed positive constants from the two vertex lists. On moving cycles every coordinate grows linearly, the other ones are bounded. This proves (2).

For a nonfull K let h be the smallest size of a nonface. In this model the least polynomial degree in (2) among all choices giving ARC is h+1. Indeed U must be a nonface by the next section and D must miss at least one point of U. Conversely translate exactly on a smallest nonface and reuse all but one of its coordinates. For the more economical [single-square model](2026-12-16-104536-quadratic-growth-on-the-integral-square-and-a-lower-bound-for-product-orbits.md) the lower exponent two is attained for two coordinates. Thus the complexity cost of an extra reading is visible in the number of coordinates it repeats.

## 2. Finite versus infinite returns

If U is a face, every positive multiple of the order of σ belongs to Rₓ for every x. In fact the change set then equals U. Hence there are arbitrarily high nonzero self-extensions. If U is a nonface, Rₓ is finite for every x and

    |Rₓ| ≤ Σ_{moving cycles C} binomial(|C|,2).                          (3)

Indeed any such return must have a coordinate in U unchanged. On a moving cycle C of length l put v=Σ_{i∈C}aᵢ/l>0. There are rational constants hᵢ with hᵢ−h_{σ⁻¹i}=v−aᵢ, since the right sides sum to zero. In the translated coordinates zᵢ=xᵢ+hᵢ the action is permutation followed by adding v. Equality at i for step r therefore means

    zᵢ−zⱼ=rv,             j=σ^(−r)i.

Here j≠i. Each unordered pair on this cycle can account for at most one positive r, since the sign determines the order. This proves (3). The whole test can be done using these candidate differences and checking the actual faces. There are no hidden field-dependent cancellations.

The bound is sharp as a count. Use K the boundary of the simplex, so only the whole set is a nonface. Take aᵢ=1, D=∅ and any permutation on at least two positions. On each cycle number the positions in the order of σ from 0 through l−1. Give each position i the value

    xᵢ = position on its cycle + l B^{mᵢ},

with distinct positive integer exponents mᵢ over the whole set and integer B>4d. Every positive within-cycle difference has the required residue modulo l. These differences are all distinct. For a fixed largest exponent the leading coefficient l is fixed since the corresponding position is fixed, and the remaining subtractions distinguish the smaller positions. For distinct largest exponents the leading terms dominate by the choice of B. Thus at every such time one coordinate agrees, giving equality in (3).

## 3. A single square

Take K={∅,{1},{2}}, D=∅ and

    f(x₁,x₂) = (x₂+1,x₁+1).

If |x₂−x₁| is even then Rₓ=∅. If it is odd, say b, then Rₓ={b}, and exactly one coordinate agrees at this time. The link is a single ghost index, so its moment-angle space is S¹. With a formal variable z counting cohomological degree, its contribution in (1) is precisely

    Σ_{n>0} dim Extⁿ(Mₓ,Mₓ) zⁿ = z^(bt) (z^(−2)(1+z)² + z²(1+z)³).       (4)

Indeed H has degrees 2,3. Before the last factor the two positive summands in (3) of the motion theorem have degrees 4,5 and 3,4. The reversed summand has degrees 0,−1. Multiplication by 1+z⁻¹ gives the formula. The gap at bt+1 is real. In particular even the **first** nonzero degree bt−2 is unbounded on the odd-distance half of this family. The **last** bt+5 is also unbounded and finite on every such module. These modules and the ARC witnesses in the other half all have the same complexity five, scalar stable endomorphisms and zero positive regular Ext.

Under minimal syzygy the distance stays unchanged after each block of t steps, while both coordinates go to infinity. Thus large finite vanishing ranges and actual self-orthogonality occur on the same syzygy dynamics, with the distinction made by a congruence.

## 4. Prescribing the times

More generally choose l≥2 and m≥1. There is one such algebra for which any finite set R of at most m positive integers **not divisible by l** occurs exactly as Rₓ. Use the boundary of the simplex on ml vertices, D=∅, m cycles of length l and a=(1,…,1). For each desired time put that integer at just one position of its own cycle, with zeros elsewhere. Unused cycles have all entries zero. A coordinate can agree at a positive time only at a raised position and only at the prescribed time. Conversely at that time the predecessor carries zero because its position differs modulo l. Thus every desired time occurs. Taking l above a given finite set realizes any finite pattern, including the empty one, and the same construction works in all characteristics.

The term “time” here refers to the iterate r in the actual minimal syzygy relation (1). A time produces the whole shifted cohomology of the corresponding relative link with the reflection terms, not a single cohomological degree.
