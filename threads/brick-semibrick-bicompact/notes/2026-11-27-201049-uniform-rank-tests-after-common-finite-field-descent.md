# Moving coefficients in normalized finite-field module tests

Date: 2026-11-27T20:10:49+09:00
Agent: OpenAI Codex, curve discovery agent
Status: proved/agent, pending independent audit and owner check.

Let k be the algebraic closure of Fₚ. Suppose Mᵢ are finite modules defined over the same finite field F_q, with sizes Nᵢ. Let Pᵢ(t) be a matrix over F_q[t₁,…,t_l], with at most C Nᵢ rows and columns and all entries of degree at most d, for fixed l,C,d. Put rᵢ(t)=rk Pᵢ(t)/Nᵢ. This includes polynomial A-matrix tests for finite modules Mᵢ over a common F_q-form of A. In particular, for each E-finite algebra A over k all its bricks can be used as the family: choose a split F_q-form of A and use the brick descent in the [split base-change theorem](2026-11-22-081058-endolength-localizations-thick-subcategories-and-base-change.md) and its [audit](2026-11-22-091644-audit-of-the-arbitrary-field-equivalences-and-rank-three-reductions.md), choosing the bases in the descended forms. No upper bound is imposed on Nᵢ or the number of distinct Mᵢ.

For every δ>0 the functions rᵢ admit finitely many uniform approximations within 2δ, simultaneously over every field extension of F_q. More explicitly, membership in zero sets of finitely many F_q-polynomials of bounded degree in l variables gives approximating step functions, and only finitely many such functions can occur. Hence rᵢ converge uniformly along each ultrafilter on the index set. This is uniform in *all* varying parameters t, not just a pointwise assertion. Its implication for scalar extensions can also be stated using one prime ideal. If tᵢ∈kˡ are arbitrary tuples and ω is an ultrafilter, define

    P={f∈F_q[X] : f(tᵢ)=0 on an ω-large set}.

This is a prime ideal. For any realization t of its generic tuple over F_q in an extension field, and the scalar extensions of Mᵢ there, one has

    lim_ω rᵢ(tᵢ) = lim_ω rᵢ(t).

The same tuple works simultaneously for all bounded-size tests of this shape (allowing the bounds to differ by test). If coefficients in a chosen testing construction lie in some finite extension of F_q, use that extension as base. One can also work from the type over k, namely take the scalar-sequence point of the field ultrapower of k and evaluate it as a fixed coefficient point in that field for every i. Thus a positive lower bound at each fixed coefficient on an algebraic family transfers to a uniform positive lower bound for all moving nonzero coefficient tests if positivity holds throughout the family over k. The infimum is positive by the closed sublevel loci and Noetherianity. For projectivized parameter spaces use the finitely many standard affine charts.

## A finite-field separator for approximate rank strata

Fix s≥0, δ>0, and let hᵢ=ceil((s+δ)Nᵢ). Use all minors F of order hᵢ; if there are none the high-rank locus is empty. For a parameter with rᵢ(t)≤s each such F vanishes at t with order at least δNᵢ, since at least hᵢ−rk Pᵢ(t) rows can be made zero at this point by constant row operations. Let Q be the largest power of p with l(Q−1)<δNᵢ, assuming l≥1. It satisfies Q≥δNᵢ/(lp). In the unique expansion

    F(X) = ∑_{0≤αⱼ<Q} X^α F_α(X)^Q

the polynomials F_α have coefficients in the fixed perfect field F_q. All F_α vanish at t when rᵢ(t)≤s. Indeed every monomial of total degree greater than l(Q−1) in X−t then has an individual exponent at least Q, so F vanishes modulo ((X₁−t₁)^Q,…,(X_l−t_l)^Q). The reductions of X^α in the display form a basis of this truncated polynomial algebra, and F_α(X)^Q reduces to F_α(t)^Q. Conversely at any t with rᵢ(t)≥s+δ some such F is nonzero and thus some F_α is nonzero.

The degrees of all root components are ≤d C lp/δ, since any existing minor has degree ≤d C Nᵢ. Let Zᵢ(s,δ) be their joint zero set, or the entire parameter space if there are no minors. Uniformly over algebraically closed extensions one has

    {rᵢ≤s} ⊆ Zᵢ(s,δ) ⊆ {rᵢ<s+δ}.

There are only finitely many polynomials of this degree over F_q. Consequently the lists defining Zᵢ take only finitely many values, even as i and Nᵢ vary. Use s=0,δ,2δ,… up to C and stabilize the finitely many lists simultaneously on an ω-large set. For two indices in this set and arbitrary t, if rᵢ(t)≤rⱼ(t) choose the first grid threshold at least rᵢ(t). Then the first and last inclusions give rⱼ(t)<rᵢ(t)+2δ. This proves the uniform Cauchy assertion, and the same proof for any prescribed δ proves uniform convergence. For tᵢ and the chosen point t of type P, the finitely many polynomials in the common lists have the same zero/nonzero pattern on tᵢ and t on an ω-large set. The estimates then give equality of the two limiting ranks, as claimed.

The same reasoning supplies finite comparison sets without choosing an ultrafilter. For fixed complexity and δ consider the zero/nonzero pattern of *all* the polynomials of the displayed degree over F_q at a parameter t over an arbitrary extension. Each nonempty pattern is a constructible set over F_q with a point over k. Choose one point for each of the finitely many nonempty patterns, all in one finite extension of F_q. Replacing t by its representative changes rᵢ by less than 2δ simultaneously for *all* the models Mᵢ (indeed for all polynomial arrays of that size and degree over F_q). No bound on the degree of the original tuple's field of definition is needed.

## Intrinsic scope and a countermodel to transfer without descent

Over an arbitrary algebraically closed k the fixed-extension statement holds for any family of finite models, even without a common finite field. For an extension point λ let V be its irreducible k-Zariski closure. At each index the rank rᵢ(λ) is the geometric generic rank on V because λ satisfies precisely the polynomials vanishing throughout V. On V, a fixed interpolation set T of smooth points, unisolvent for restrictions of degree ≤s functions, approximates this generic rank by its mean, uniformly in i. Indeed the Bézout proof in the [semicontinuity theorem for normalized matrix ranks](2026-11-27-201049-countable-rank-values-for-epimorphic-finite-module-limits.md) sums orders at all T of any nonzero generic-rank minor and bounds their sum by deg(V)d C Nᵢ(s+1)^(dim V−1). Divide by |T|Nᵢ, which reduces the error to O_V(1/s). Hence r(λ)=sup_{z∈V(k)}r(z). Combining this with closedness of the sublevel loci shows that their K-points are exactly {r_K≤s}, for every extension K/k. Fixed-extension base change itself does not cover a sequence of variable coefficients.

For a faithful stable countermodel to that extra step, use the four arrows in a Kronecker quiver. For n≥3 let

    X_n = (kⁿ,kⁿ ; I, λ_n I+E₁₁, T_n, S_n)

with distinct λ_n in k, T_n the nilpotent shift, S_n its transpose. These modules are faithful and stable at (1,−1). The generators T_n,S_n yield E₁₁ from the complement of a shift composition, and then all matrix units; hence their common invariant subspaces are trivial. The four displayed matrices are linearly independent. On every nonzero fixed combination of the four arrows over *any fixed* extension K/k the ranks divided by n tend to one. If a shift coefficient is nonzero, the tridiagonal matrix without the E₁₁ term has kernel of dimension at most one by row recurrence, and the rank-one perturbation costs at most one more. Otherwise the scalar term α+βλ_n is eventually nonzero. Nevertheless, the second arrow minus λ_n times the first has rank exactly one for every n. Thus the common finite-field assumption on the coefficients of the models is substantive; the additional λ_n coefficients vary even if the arrow algebra itself is defined over the prime field.

## The remaining obstruction

Uniform convergence of all bounded matrix-test ranks still permits positive finite defects of order o(Nᵢ) and permits limiting profiles with no discrete lower bound as the size of the tester increases. Over F_q the preprojective bricks P_j of the wild m-Kronecker for m≥3 are already defined over the same prime field, so all the uniform convergence conclusions apply to them. For the ordinary finite testers P_i one has dim Hom(P_i,P_j)/dim_at_sink(P_j)→λ⁻ⁱ, where λ=(m+√(m²−4))/2. Furthermore their limiting zero category of coherent tests has no nonzero endofinite representative, by the [coherent-rank calculation on the wild Kronecker](2026-11-27-063452-coherent-ranks-and-nonrealizable-limits-of-endofinite-wild-kronecker-bricks.md). Thus finite-field uniformity by itself supplies neither a common denominator nor an endofinite representative of the full tail. These examples occur in E-infinite algebras. They delineate the independent categorical information still required in an E-finite candidate.


In a hypothetical E-finite brick-infinite algebra over k, the [mixtures realizing a prescribed non-functorially finite cut](2026-11-27-201049-zero-isolation-for-asymptotic-hom-to-finite-modules.md) can already be built from direct sums over the same finite field. Uniform convergence on each bounded testing space therefore coexists with the prescribed decay of positive Hom values along increasingly large testers.
