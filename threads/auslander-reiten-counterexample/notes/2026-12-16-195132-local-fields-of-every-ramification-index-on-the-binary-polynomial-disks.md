# Every absolute ramification index occurs on the binary polynomial disks

Date: 2026-12-16T19:51:32+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let f_E be the substitutions in [the binary coordinate](2026-12-16-195021-the-whole-nottingham-group-from-three-disks-in-the-integral-comparison.md). We work over 𝔽₂. The formula for f_m=f_{1+T^m} contains the following arithmetic:

* Every f_E for **nonconstant polynomial E** has infinite order.
* The first f₁=t+t² belongs to equal characteristic under the field-of-norms correspondence. For m≥2 the group generated topologically by f_m comes from a totally ramified ℤ₂-extension of a local field with residue field 𝔽₂ and absolute ramification index

      e = ⌈m/2⌉.

  Its upper breaks are m,m+e,m+2e,… . For odd e the base field is ℚ₂(2^{1/e}). The first three disks generating the Nottingham group have base fields of characteristic two, characteristic zero with e=1, and characteristic zero with e=2, respectively.
* For m≥2 the series f_m is transcendental over 𝔽₂(t) in the comparison coordinate. More generally if f_E for a nonconstant polynomial E is algebraic then it is formally conjugate to t+t², by a polynomial change of uniformizer in one direction.

The ramification data have an intrinsic test on the specified slices of modules of the **same** rank-316 algebra Γ. No algebra of increasing rank is required. In contrast to the [first pole](2026-12-16-094324-the-ramification-breaks-of-the-root-loop-and-a-cubic-local-field.md), all the inputs used here are pure zeros on the multiplicative group.

## 1. Infinite order

Use m=deg E≥1, the series a_i, a_m=1 from (2) of the binary coordinate, and S the substitution f_E on their field K=𝔽₂(t,a₀,…,a_{m−1}). Thus

    S(t)=t a₀,                  S(a_i)=a_i²+t a_{i+1}.                        (1)

Suppose S had finite order. Take a valuation on K at which t has a pole. Such a valuation exists by adjoining a transcendence basis over 𝔽₂(t), using the Gauss extension of the pole valuation, and extending over the remaining finite extension. Let D>0 be the maximum pole order of all iterates of t and of the a_i, taking the negative of valuation as pole order.

No iterate of any a_i can have pole order D. Otherwise the two terms of its update would have to cancel at pole order 2D. This forces the next a_{i+1} at that same iterate to have pole order D as well, impossible at a_m. So take an iterate where t has order D. At that iterate a₀ has pole order ≤0 by the first equation. The update of a₀ has pole order <D and its square is regular, forcing a₁ to have negative pole order. Applying this argument successively makes a_m vanish at the place, a contradiction. Thus S has infinite order. A finite compositional order for f_E would give finite order for S.

## 2. Computing the breaks

For a substitution g write i(g)=ord_t(g−t)−1. Set i_n=i(f_m^{2^n}) where the superscript indicates iteration. The result is

    m=1:                i_n = 2^{2^n}−1,
    m≥2 even:           i_n = m·2ⁿ,
    m≥3 odd:            i_n = (m+1)·2ⁿ−1.                                     (2)

For m=1 the commuting additive operators identity and squaring give the result immediately. For m≥2 we have

    f_m = t+t^{m+1}+t^{m+2}+O(t^{m+3}).

Indeed its depth m is known by the binary coordinate. Put b_i=a_i−e_i so the equations are b_i(f_m)=b_i²+t a_{i+1}. We have b_{m−1}=t+t² modulo t³. Descend inductively. At step j=m−i≥2 the leading terms are tʲ+t^{j+1} from t b_{i+1}, since substitution of f_m changes a series of order j only from order j+m, and squaring gives order 2j. Equating lower orders first gives order j. This proves the formula including i=0.

For h=t+δ let L=ord δ and M=ord δ′. If M<2(L−1), the corresponding pair for h∘h is (L+M,2M). Indeed δ(t+δ)+δ starts with δ′δ and the terms with at least two substituted factors have order ≥3L−2. The derivative is

    (1+δ′)(δ′(t+δ)+δ′)+(δ′)².

The substitution difference has order ≥M+2(L−1) since δ′ has only even powers. These bounds give the recurrence and it preserves the strict inequality. Initially L=m+1 and M=m for even m and m+1 for odd m≥3. This proves (2).

Equivalently i_n+1 is the **maximum nilpotence index** of t in the prescribed slice of Γ-modules with g^{2^n}=1. Necessity follows from the conjugation equation and the definition of order. For sufficiency use multiplication by t and substitution by f_m on 𝔽₂[t]/(t^{i_n+1}). This is an exact statement about finite modules, with the maximum taken without a dimension bound.

## 3. The local fields

Use the [field-of-norms argument at the pole](2026-12-16-094324-the-ramification-breaks-of-the-root-loop-and-a-cubic-local-field.md#4-recovering-the-base-local-field), with the same hypotheses. The needed source is Wintenberger's abelian equivalence and the index formula in [Keating](https://arxiv.org/abs/1804.05222v1), local `references/items/arxiv/1804.05222v1/source/arxiv-source.tex` lines 151–245, 277–291 and 328–337. The closed group G generated by f_m acts on 𝔽₂((t)), fixes its residue field and is isomorphic to ℤ₂, since the finite jet groups are 2-groups and the order is infinite. It corresponds to a totally ramified abelian extension. The lower breaks are i_n since odd iterates preserve the leading displacement. The first upper break is i₀ and the next increments are (i_n−i_{n−1})/2ⁿ. By (2) these increments tend to infinity for m=1 and are constantly ⌈m/2⌉ for m≥2. Hence the limit of log₂[G:Gˣ]/x for the upper filtration is respectively 0 or 1/⌈m/2⌉. The quoted formula identifies this with the reciprocal of the absolute ramification index, with zero in equal characteristic.

For odd e in mixed characteristic, the base field has degree e over ℚ₂. With a uniformizer π the unit 2/πᵉ has an e-th root by Hensel lifting from 1. This gives an e-th root of 2, hence the asserted field by Eisenstein. In particular for m=5,6 we obtain the same base field ℚ₂(∛2) as at the pole and different first upper breaks. For even e we have not identified an isomorphism class from the index alone.

## 4. Algebraicity forces the additive substitution

Suppose f_E is algebraic over 𝔽₂(t) for nonconstant E. Then K in §1 is a one-variable function field, finite over 𝔽₂(t). In fact a₀=f_E/t and the operation a↦(a(f_E)+a²)/t preserves algebraicity, by substitution into an algebraic equation and transitivity. Its constant field is 𝔽₂ by the given embedding in 𝔽₂((t)). Substitution acts as a finite self-map σ of its smooth projective curve. This map is separable. The t-adic point has uniformizer t and is fixed with local degree one by (1), which excludes inseparability. Its degree s is at least two, since an automorphism of a curve over a finite field has finite order. For this last observation the images of any fixed list of generators have bounded pole degree, and there are finitely many such functions by the finiteness of places of bounded degree and Riemann–Roch.

Let D now denote the maximum of the pole divisors of t,a₀,…,a_{m−1},0, taken pointwise, with 0 here the zero divisor. Equations (1) show σ*D≤2D. Taking degrees gives s≤2. Thus s=2 and σ*D=2D. The nonempty finite support of D is fully invariant. Over the algebraic closure every point of this support has exactly one geometric preimage by counting the finite set. It is totally ramified. A separable quadratic map in characteristic two has different exponent at least two at such a point, since in a local coordinate the derivative of a series starting in degree two vanishes to order at least two. The degree formula for differentials gives a total ramification contribution 2−2g for a separable degree-two self-map of a curve of genus g. Consequently g=0 and there is exactly one geometric point in the support of D. It is rational.

Choose a coordinate z over 𝔽₂ with this pole at infinity and the t-adic fixed point at zero. The self-map is a quadratic polynomial fixing zero and unramified there. It is necessarily z↦z+z². The function t=T(z) is a polynomial since it has no other poles. Its linear coefficient is one by the local degree at zero. Substitution therefore satisfies

    f_E(T(z))=T(z+z²),

giving the asserted formal conjugacy. In particular any such algebraic series must have the lower breaks of the first line of (2), because order of displacement is unchanged by a uniformizer. For every m≥2 the initial break of f_m already differs. This proves transcendence in the specified coordinate.
