# The whole Nottingham group from three disks in the integral comparison

Date: 2026-12-16T19:50:21+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The two operations in the original comparison are substitution of u² and multiplication. In characteristic two they agree on polynomials with binary coefficients. Keep just the powers 1,2,4,8,… of u and a constant term, and allow just one constant correction in the cotangent direction. The comparison then remembers **every binary substitution law to arbitrary finite precision**.

Let 𝒩 be the Nottingham group over 𝔽₂, consisting of substitutions f(t)=t+O(t²) under composition, with the t-adic topology. Use the ordinary [common comparison algebra Γ](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md#1-the-functors) of integral rank 316, with its invertible comparison map g at the root. We take its characteristic-two fibre. The following all use this same Γ.

* For a binary polynomial E(T)=1+Σ_{i=1}^m e_i Tⁱ of degree m take the scalar point with transfer

      P(u)/u^{2^m},             P(u) = 1 + Σ_{i=0}^m e_i u^{2^i},    e₀=1.

  The slice described below has precisely the finite-dimensional modules with a nilpotent operator t and invertible g satisfying

      g t g⁻¹ = f_E(t)

  for a substitution f_E∈𝒩. This is an exact full embedding, with t a specified coefficient of the polynomial chart. It need not be extension closed in Γ.
* The rule E↦f_E extends to an **isometry of sets** from 1+T𝔽₂[[T]] to 𝒩 using the metric of first differing coefficient, matching the coefficient of Tʲ with depth j of substitutions. Thus the polynomial inputs give a countable dense set, realizing every finite jet. The isometry assertion is not an assertion about the ordinary multiplication on binary series.
* Three inputs already suffice under composition. Put f_m=f_{1+T^m} for m≥1. Then f₁,f₂,f₃ topologically generate 𝒩. These use just state dimensions 2,4,8 at root rank one. Consequently their actions on a common t generate every augmented 𝔽₂-algebra automorphism of 𝔽₂[t]/(t^l), for every l≥1.

The proof of the generation test below is included. For context on the group in characteristic two see [Hegedűs, The Nottingham group for p=2](https://doi.org/10.1006/jabr.2001.8948). The assertions here concern which elements the comparison realizes.

## 1. The coordinate on the disk

Use the [polynomial chart](2026-12-16-100428-logarithmic-derivatives-give-yoneda-products-and-a-universal-directed-graph-in-the-pinned-leaf.md#1-an-invariant-polynomial-chart) but leave g free. The state is the shift with cyclic input, the transfer is p(u)/uⁿ, and the correction is a polynomial N of degree <n. The comparison in the two cyclic frames is exactly

    g ( p(u²) + u N(u²) ) g⁻¹ = p(u) ( p(u) + N(u) ).                         (1)

Here u is a central variable and n is the state length at root rank one. For a higher-dimensional root use n copies of the root as state. Indeed the chart realizes these numerators on the two doubles with denominator u^{2n}. The normalized doubling frames are obtained from the successive input columns. Thus an intertwiner with specified root value g must have that value on every such column and its remaining equation is precisely on the output. These frame constructions are valid near the scalar point by invertibility on its associated graded. The polynomial P has P(0)=1 and P′=1, so is squarefree with no zero at zero.

Take n=2^m, require

    p(u) = c + Σ_{i=0}^m a_i u^{2^i},        a_m=1,          N(u)=t,

and work with a finite filtration preserved by g and g⁻¹, with c−1, a_i−e_i, t strictly lowering it. The filtration is only an existence condition. The objects and morphisms have no chosen filtration. The coefficients are endomorphisms of the root. For the moment take them to be series in a single commuting variable t. Comparing powers gives

    f(t)=t a₀(t),       a_m=1,
    a_i(f(t)) = a_i(t)² + t a_{i+1}(t)       (0≤i<m),
    c(f(t)) = c(t)² + t c(t),                                                 (2)

with the indicated constant terms. The coefficient of u supplies the first equation. There is a unique solution in 𝔽₂[[t]]. At order j≥1 all terms on the right of each substitution equation are known from orders <j. On the left the new coefficient occurs once, since f starts with t and is itself known through order j. This proves existence and uniqueness including m=0. Write f_E=f.

These equations give all the solutions on the slice even for noncommuting matrices. To verify this, suppose a matrix solution has the indicated series values for a_i,c modulo maps lowering filtration by j, initially j=1. In (1) the coefficient of u gives g t g⁻¹ = a₀ t + c a₀ + a₀ c. This equals f(t) modulo order j+1, since all errors in a commutator have to meet a nonscalar term. Likewise on the right of (1) all the coefficients in the even powers have the expected values modulo order j+1. Indeed varying a square in characteristic two has no linear contribution from its scalar term, varying a mixed coefficient from p² gives a commutator, and a variation multiplying t gains one order. The left side evaluated on the series from (2) has the same values modulo order j+1 by the formula for g t g⁻¹. Subtraction leaves the conjugates of the errors in a_i,c. Since conjugation preserves the order filtration in both directions these errors vanish modulo order j+1. This proves the assertion by induction. All the remaining coefficients agree because the series in t commute.

Conversely for any such t,g the powers of t on the root give the required filtration. Evaluate (2) and use the cyclic frames to reconstruct the module. Every map intertwining t and g respects all the entries by construction. Every Γ-map between these modules is determined by its root by reachability, and respects t and g by (1) and the designated slots. The functor is exact since the vertices are copies of the root in the chosen frames. This proves the description also over any field of characteristic two by using the binary series there.

## 2. A binary coordinate for substitutions

For a series f∈𝒩 use the 𝔽₂-linear operation on 𝔽₂[[t]]

    Δ_f(a) = ( a(f(t)) + a(t)² )/t.

The constant term in the numerator vanishes. Starting with a₀=f/t define successively a_{i+1}=Δ_f(a_i) and read e_i=a_i(0). These are exactly the inverse equations of (2). For an arbitrary binary sequence e_i with e₀=1 the same simultaneous induction on **order in t** as above gives the unique sequence a_i satisfying them. Each coefficient requires only finitely many successors. A terminal tail of zeros gives a zero tail of series and the last a_m=1. Thus this inverse works for the entire set 1+T𝔽₂[[T]].

If f and h first differ in degree j+1, their initial series a₀ differ in order j. For 0≤i<j an order j−i difference of a_i gives an order j−i−1 difference at the next step. In the numerator the substitution of the differing a_i has order j−i, changing the inner argument contributes only from order j+1, and the square of the difference has strictly higher order. Thus the first different constant term is e_j. This proves the isometry. For instance to realize an action on t with t^l=0 it suffices to retain through the bit e_{l−2} when l≥2. The embeddings for different truncation orders may use different scalar points. No uncountable family of distinct finite binary polynomials is being asserted.

## 3. Three small inputs

Define the depth of f≠t as ord_t(f−t)−1. The isometry gives depth m for f_m. For the first input and the low terms of the third we have

    f₁=t+t²,             f₃=t+t⁴+t⁵+t⁶  mod t⁸.                               (3)

Indeed a₀=1+t works in (2) for m=1. For m=3 begin with f₃=t+t⁴+O(t⁵). Successively the i=2 and i=1 equations give

    a₂=t+t² mod t⁵,             a₁=t²+t³+t⁴ mod t⁶.

To check the first, substitution into t+t² gives t+t²+t⁴, exactly the square plus t through degree four. For the second, substitution changes no terms through degree five and the right side is as stated. For a₀−1 of order three, substitution adds t⁶ through degree six. Its square plus t a₁ is t³+t⁴+t⁵+t⁶ modulo t⁷. This proves (3).

Here is an elementary generation test. Put 𝒩_m equal to the subgroup of depth ≥m, including the identity, and Φ the closed subgroup generated by squares in 𝒩. It contains all commutators since the quotient has exponent two. Each 𝒩_m/𝒩_{m+1} has order two. There are elements of Φ of every depth m≥7.

* Odd m≥3 comes from a commutator of depths 1 and m−1. More generally if a+b is odd then the commutator of t+t^{a+1} and t+t^{b+1} has depth a+b, by comparing the coefficients a+1 and b+1 in the two compositions.
* For m divisible by four take the square by composition of t+t^{m/2+1}. The first surviving coefficient after cancellation is m/2+1 at degree m+1.
* For m≡2 modulo four, m≥10, put l=m−4. Compare composition of t+t³ with t+t^{l+1} in the two orders. The terms at degree l+3 coincide, and the first difference is at l+5, from binomial(l+1,2) odd. Indeed the next term in the other order is at 2l+3>l+5. Thus the commutator has depth m.

Cancelling one coefficient at a time and using closedness gives 𝒩₇⊂Φ. Modulo t⁸ the squares are particularly simple. For f=t+a t²+b t³+c t⁴+d t⁵+⋯ over 𝔽₂ one obtains

    f(f(t)) = t + a(1+b)t⁴ + b(1+a)(t⁵+t⁷) + (bc+da)t⁶   mod t⁸.

This follows by expanding the seven possible powers. The three displayed directions all occur in the span and their group operation is addition at this precision. Thus Φ has index eight, and any series of depth at least three belongs to it precisely when the coefficients of t⁵ and t⁷ agree. The first two f_m have independent images already modulo t⁴. The third has trivial image there but is outside Φ by (3).

Consequently the three generate modulo Φ. This implies topological generation since every finite jet group is a 2-group and a proper subgroup of a finite 2-group is contained in a maximal subgroup of index two, hence in one containing all squares. It also shows that fewer than three could not suffice. The automorphisms of the truncated binary polynomial ring are precisely these jet groups, by the possible images of t.

For a simultaneous interpretation, take the common root space 𝔽₂[t]/(t^l) with t acting by multiplication, and use as the three g's substitution on the space by the corresponding series (3) and f₂. They are compatible in l and act by conjugation on the common operator algebra. Thus three comparison loops on the same root space, each in a copy of the original diagram, induce all of its substitution automorphisms. More generally any simultaneous realization with the three prescribed conjugations on a common t of nilpotence index l has this same image. This concerns the action on the subalgebra generated by t. It does not identify the automorphism group of a single Γ-module with 𝒩.
