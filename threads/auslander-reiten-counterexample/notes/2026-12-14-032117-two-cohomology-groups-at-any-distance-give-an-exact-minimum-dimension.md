# Two cohomology groups at any distance: classification and exact minimum dimension

Date: 2026-12-14T03:21:17+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. No computation.

This extends [the commutator formula](2026-12-14-023441-a-commutator-determines-the-minimum-dimension-for-truncated-polynomial-stable-endomorphisms.md), claim 133, to a negative group in arbitrary degree. It also gives an elementary realization of the relevant Hochschild classification using only a triangular list of generators and their differentials. All algebras are unital over a field k.

## Statement

Let R=k[x]/xⁿ, n≥2. Write λ and ρ for left and right multiplication by x on an R-bimodule V. Set

    T_n = ∑_{i=0}^{n−1} λ^{n−1−i} ρ^i.

Suppose a dg algebra E has H⁰E identified with R, H^{−r}E identified with V, r≥1, and no other cohomology. Up to zigzags of quasi-isomorphisms respecting the identifications it is classified by one class κ∈HH^{r+2}(R,V), with every class possible. The class vanishes exactly for the formal type.

Suppose further that V is finite-dimensional. Consider ordinary ARC witnesses having E as their singular dg endomorphisms. Let s be the least possible module dimension. The least dimension of the ordinary endomorphism algebra is also s and they can be attained simultaneously with ordinary endomorphisms k[z]/z^s.

* If r=2u−1, then κ lies in ker T_n/(ρ−λ)V. View it in V/(ρ−λ)V. Let m be the smallest nonnegative integer with x^m κ=0. Then s=n+⌈m/u⌉.
* If r=2u, take c representing κ in ker(ρ−λ)/T_n V. Then s=n+j for the smallest j≥0 such that

      λ^{(u+1)j}c ∈ λ^j T_n V .                                          (1)

In particular s≤n+⌈n/⌊(r+2)/2⌋⌉. For both parities the same lower bounds are imposed by the first nonzero negative cohomology group if there are still further negative groups. Over a scalar extension the minimum for two cohomology groups is unchanged, since these are linear membership tests. Compare [the four-degree example](2026-12-14-031931-a-field-dependent-minimum-and-the-necessity-of-cubing-relations.md), where this fails.

## 1. A list of generators

Use [the free resolution in two series](2026-12-14-031931-a-field-dependent-minimum-and-the-necessity-of-cubing-relations.md) of R. Put F=k[z] and write P_n for the free associative dg algebra with G_0=z, G_i in degree −i for i≥1. Write

    Z=∑_{j≥0} G_{2j} t^j,         Y=∑_{j≥1} G_{2j−1} t^j .
    dZ=Y Z−Z Y,                   dY=Y²+t Z^n.

Here |t|=2 and we always take coefficients separately. We have dG_1=zⁿ. For i≥2 the part of dG_i containing exactly one negative generator is

    D_{i+1} G_{i−1} ,        D_l = b−a if l odd,  T_n(a,b) if l even,

where a,b multiply by z on the left and on the right. All other terms contain at least two negative generators. This follows at once by taking the terms with exactly one nonconstant index in the series. The periodic free bimodule resolution of R has precisely the differentials D_l reduced to R⊗R. Indeed (b−a)T_n=0 there, and setting b=a proves that multiplication by b−a has cokernel dimension n. Its kernel has basis a^i T_n, 0≤i<n. This proves exactness at both kinds of terms.

## 2. The first obstruction

The following construction requires only H⁰=R and the gap H^{−1}=⋯=H^{1−r}=0. Send z to any cycle lifting x. Choose images of G_1,…,G_r in order, respecting d. For G_1 use that xⁿ=0. For G_i (2≤i≤r) the prescribed differential is a cycle of degree 1−i in the gap. Write c∈V for the class of the resulting cycle dG_{r+1}.

From d²G_{r+2}=0 one gets D_{r+3} c=0. Indeed the only terms in dG_{r+2} containing G_{r+1} are linear in that generator. On all the remaining terms the images already respect d. Changing the chosen image of G_r by a cycle of class v changes c by D_{r+2}v for the same reason. Therefore the resulting coset is in HH^{r+2}(R,V). For r=1 it is the negative of the commutator in claim 133, with the same annihilator.

To see independence of the earlier choices, take two lists through G_r. Interpolate through G_{r−1} in E⊗C*(interval) with both endpoints prescribed. At z the two cycles agree in cohomology, so a primitive of their difference supplies the edge term. At G_i for 1≤i<r, first interpolate the values as graded elements. The differential error is a cycle in the kernel of the two endpoint maps. Its group in degree 1−i is H^{−i}E, zero in the gap, since this kernel is E[−1]. Correct by a primitive. At G_r fix only the first endpoint: this time the kernel of evaluation is acyclic. The resulting other endpoint differs from the second list only by a cycle at G_r. Applying the two homotopic evaluations to dG_{r+1} gives the same class in V before making this last adjustment. This proves independence. It also proves invariance under zigzags, since the construction is natural for strict dg maps.

A zero class allows a correction at G_r followed by a choice on G_{r+1}. When there are no lower cohomology groups the whole list can then be continued. The resulting dg map out of P_n lifts the identity of R.

## 3. Existence and uniqueness for a given class

Assume cohomology only at 0 and −r. By keeping cycles at zero and truncating below −r we can suppose E itself has this range. In degree −r cycles now identify with V.

Given c∈V with D_{r+3}c=0, let p:P_n^{−r−1}→V read off G_{r+1}: send f G_{r+1} g to f(x)c g(x) for f,g∈F and send words with more than one negative generator to zero. Then p d=0 on degree −r−2. For G_{r+2} this is the equation on c. In a product the only way to obtain just G_{r+1} is to differentiate a second factor G_1, and zⁿ then acts by zero. Thus p factors through dP_n^{−r−1} by exactness of P_n in negative degrees.

Make a dg algebra K_c with the same terms as P_n in degrees above −r and

    K_c^{−r}=(P_n^{−r} ⊕ V) / { (d u, −p(u)) : u∈P_n^{−r−1} } ,

with lower terms zero. Use the old products, let F act on V through R, and set products below the cut equal to zero. This is well defined since p is F-bilinear. The only extra Leibniz check concerns a product of total degree −r−1 from two negative terms, whose differential is identified with its p-value, zero by definition. Products involving V itself at this boundary also satisfy Leibniz since dG_1 acts by zero. The cohomology is R,V in the specified degrees, by exactness of P_n and p d=0. The first obstruction is represented by c.

For any given truncated E as above, choose the images through G_r and use their value of dG_{r+1} as c. They induce a dg map K_c→E, sending V to the cycles in degree −r. In fact the relations in the last term hold by definition on G_{r+1}, and on products of shorter generators by Leibniz in the truncated target. This map induces the prescribed identifications on cohomology. By changing the image of G_r we can realize any representative of the same coset in this comparison. Thus the class gives the asserted classification. A formal algebra allows all G_i with i>0 to map to zero. This proves the formality criterion as well.

## 4. Restriction to a longer relation

Put s=n+j and consider k[z]/z^s→R, z↦x. Use P_s in place of P_n. The previous obstruction for this source lies in HH^{r+2}(k[z]/z^s,V), with V acted on via R. A zero class is necessary and, when E has just the two cohomology groups, sufficient for s to be admissible in [the size criterion](2026-12-14-031931-a-field-dependent-minimum-and-the-necessity-of-cubing-relations.md).

For clarity we compute the induced class without assuming a particular formula for a map of free dg resolutions. Choose P_s→P_n fixing z, sending the first G_1 to z^j G_1 and extending successively by acyclicity in negative degrees. Write p_i∈R⊗R for its coefficient of G_i on the linear part in negative letters of the image of G_i, with outside coefficients read in R. Thus p_1=a^j. Taking linear parts of the chain equation gives

    D_{i+1}^{(n)} p_i = p_{i−1} D_{i+1}^{(s)}       (i≥2).

Terms from a product of negative letters can only enter through dG_1=zⁿ and disappear in the reduced coefficients. With 1 in degrees 0 and 1 these coefficients give the comparison of periodic bimodule resolutions in degree i+1. (Read them as maps from the s-resolution into the restricted n-resolution.) Any two such comparison maps lifting the same quotient are chain homotopic by projectivity of the source and exactness of the target. In calculating cohomology we can therefore replace p_i by

    a^{j floor((i+1)/2)},

which satisfies the same equations since T_s(a,b)=a^j T_n(a,b) in R⊗R.

Compose this lift with the chosen images through G_r in E. In dG_{r+1} only the linear term of the lifted generator contributes to the class, because the remaining terms use generators already mapped respecting d. Thus the new obstruction is represented by λ^{j floor((r+2)/2)} c modulo D_{r+2}^{(s)} V. For odd r the modulus is the same commutator space as before. For even r it is λ^j T_n V. The size criterion now gives exactly the two formulas above.

For example with V=R regular and r=2u in even cohomological distance, choose c=1. Here T_n=n x^{n−1}, so for j≥1 the right side of (1) is zero. The minimum is n+⌈n/(u+1)⌉ in every characteristic. In the odd case take c=x for V=R. This belongs to ker T_n and has m=n−1, giving n+⌈(n−1)/u⌉. Taking c=0 in either example gives the same graded cohomology and minimum n.
