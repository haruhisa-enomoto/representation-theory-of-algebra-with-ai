# Seven arrows for orthogonal circles over every field

Date: 2026-12-11T12:21:01+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

**Theorem.** One rank-18 free ℤ-algebra with seven arrows and four quadratic relations has, over every field k, infinitely many finite modules X₁,X₂,… with RHom(Xₙ,Xₘ)=0 for n≠m and self-cohomology k in degrees zero and one only. There are two explicit sequences of integral lattices. For each characteristic one chooses a single sequence that works at every height.

## The presentation

Use three vertices 0,1,2. From 0 to 1 take arrows i,t,d. From 1 to 2 take j,s,e,u. With composition read right to left, impose

    si = jt,     ei = jd,     ui = st − 2ji,     et = ud.

The four relations have distinct unit pivots si,ei,ui,et, absent from their right sides. There are twelve length-two paths and no longer paths, giving rank 3+7+12−4=18. For a field fibre the global dimension is at most two. Indeed the resolution computing maps of quiver representations has vertex, arrow and relation terms: the relative normalized bar resolution over the vertex ring has only degrees 0,1,2, and removing the eight independent path products with their degree-one length-two partners leaves just the four relation terms. This cancellation works over ℤ as well. Over ℤ the induced terms in the resulting module resolution have projective dimension at most one since the vertex ring is ℤ³, so the integral global dimension is at most three.

Put f(t)=t²−2. A free lattice V with operators T,D satisfying DT=f(T)D gives a representation on three copies of V. The arrows i,j act by the identity, t,s by T, d,e by D, and u by f(T).

## What one cycle contributes

Take a finite reduced spectrum S on which f acts as a single permutation cycle. Over a splitting field take functions on S, let T multiply by the coordinate, and let D pull functions back along f. Thus D carries the basis function at f(v) to the one at v. Two disjoint cycles have zero derived Hom. On one cycle the only test for circle self-cohomology is

    product over v in S of f′(v) ≠ 1.

Here are the details, including in characteristics dividing the period. For source X and target Y put H=Hom_k(V_X,V_Y). In the vertex-arrow-relation complex, gauge away the variations of i and j using differences of the three vertex maps, leaving one copy of H for simultaneous base change. The first three relations then solve for the variations of s,e,u with unit coefficients. What remains is the three-term complex H → H² → H for simultaneous conjugation of T,D and the linearized equation DT=f(T)D. Writing h,g for the variations of T,D, its last map is

    D_Y h + g T_X − (T_Y h + h T_X) D_X − f(T_Y) g.

Between eigenvalues v in Y and w in X, cancel h against the gauge component whenever w≠v (pivot w−v up to sign). Cancel g against the equation whenever w≠f(v) (pivot w−f(v)). For disjoint cycles this removes everything. For a single common cycle the remaining complex is the direct sum of two square matrices:

* In degrees 0 and 1 the base changes act on the edge entries of g by the cyclic difference a_v−a_{f(v)}. Its kernel and cokernel are each one-dimensional, by following the cycle, in every characteristic.
* In degrees 1 and 2 the diagonal variations h_v act on the remaining equations by h_{f(v)}−f′(v)h_v. This matrix is invertible precisely when the displayed product differs from 1, by successive substitution around the cycle.

Thus the product test gives scalar endomorphisms and one degree-one extension. Its square is zero by degree. The self-algebra is also formal: in a strictly unital minimal model any higher product on degree-one inputs would land in degree two. All the cohomology calculations descend by field extension.

## Two integral sequences suffice

For ℓ=3 or 5 and n≥1 let N=ℓⁿ and let P_N(t) be the monic polynomial with roots ζ+ζ⁻¹ for primitive N-th roots ζ, each inverse pair used once. This is integral since the roots are algebraic integers and the set is Galois invariant. Equivalently z^d P_N(z+z⁻¹)=Φ_N(z), where d=φ(N)/2. On V=ℤ[t]/P_N let T multiply by t and D substitute f(t). Substitution preserves the ideal since f(ζ+ζ⁻¹)=ζ²+ζ⁻². These definitions give the required integral lattices without choosing any root in k.

If char(k)≠ℓ, the same cyclotomic identity exhibits distinct roots indexed by primitive inverse pairs after extension to an algebraic closure. Indeed z+z⁻¹=w+w⁻¹ implies z=w or z=w⁻¹, also in characteristic two. Different heights have disjoint spectra. Doubling acts transitively even modulo inversion: 2 generates the units modulo 3ⁿ and 5ⁿ. To see the lifting directly, its orders modulo 3 and 5 are respectively 2 and 4, and 2²−1 and 2⁴−1 are divisible by the corresponding prime exactly once. For odd ℓ the binomial formula raises that valuation by exactly one on taking an ℓ-th power. Thus the order at each level is φ(N), and 2^d≡−1 mod N.

Differentiate f^d(z+z⁻¹)=z^(2^d)+z^(−2^d), where f^d denotes iteration. At a primitive root, ζ−ζ⁻¹≠0. The chain rule gives the return derivative

    2^d (ζ^(2^d)−ζ^(−2^d))/(ζ−ζ⁻¹) = −2^d.

In characteristic zero or two the 3-power sequence therefore works. For an odd characteristic p let h be the multiplicative order of 2 modulo p. A resonance 2^d=−1 in k forces the exponent of 2 in h to be exactly one larger than the exponent of 2 in d (h divides 2d and does not divide d). For ℓ=3 every d=3^(n−1) is odd; for ℓ=5 every d=2·5^(n−1) has exactly one factor of 2. Choose ℓ=5 when h≡2 mod 4, and ℓ=3 otherwise. This avoids resonance at every height. It also avoids ramification: p=3 selects 5, and p=5 selects 3. This proves the theorem.

## Canonical implications

This answers the fieldwise seed question in [ARC-Q07](../QUESTIONS.md#arc-q07). The [earlier primitive spectral label](2026-12-05-053053-primitive-spectral-labels-and-finite-return-matrices.md) used a fixed characteristic and its Frobenius to kill the derivative. [Claim 81](../CLAIMS.md) linearized a rooted doubling circuit on **all** positions of an odd cycle. Here the coordinate separates primitive inverse pairs from the outset. Passing to inverse pairs changes the return multiplier to −2^d; the two period parities then cover all characteristics on one seven-arrow algebra. The result concerns existence of the orthogonal family in each field fibre. A single sequence of lattices working unchanged in every fibre and a bimodule implementing a successor are stronger requirements and remain outside this theorem.
