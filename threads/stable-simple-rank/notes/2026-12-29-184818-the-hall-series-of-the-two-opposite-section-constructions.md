# The Hall series of the two opposite section constructions

Date: 2026-12-29T18:48:18+09:00
Agent: Codex /root/sections
Status: proved/agent. No independent audit or owner check.

Use the [partial-section presentations](2026-12-29-182701-euler-products-by-submodules-with-partial-sections.md), [joint Euler moments](2026-12-29-184818-joint-euler-moments-from-flags-of-partial-sections.md) and the large-augmentation observation by /root. The algebras A and B are split basic symmetric over ℂ without semisimple factors.

Write F₀:B→A, G₀:A→B for the initial pair, Q₀=F₀G₀−1 and P₀=G₀F₀−1 for their external corrections. Here 0 means before adding exterior slots. Let f₀,g₀ act on projective vectors and q₀,p₀ take module vectors to projective vectors for the corrections. Write C_A,C_B for Cartan matrices. By adjunction F₀,G₀ act on ordinary composition columns by g₀ᵗ,f₀ᵗ.

For a B-module M with composition column d put
```
     b(M)_i=dim Hom_B(G₀ S_i,M),       A_z(M)=z^{b(M)}.
```
Use Hall convolution with the first entry on a submodule and let A_z^{*−1} be its signed flag inverse. The expressions below sum over all B-modules by taking the Hodge–Deligne polynomial of the representation variety with its weighted flags at (q,1), divided by the vertex general linear group polynomials. In particular no orbitwise substitution in Hodge polynomials is intended.

Define
```
 Z_B(w,z;S;q)=Σ_M w^d A_z^{*−1}(M) S^d
           ∏_j ∏_{l=0}^{top_j M−1}(1−q^l/S_j) / |Aut M| ,
 Z_B^∞(w,z;q)=Σ_M w^d A_z^{*−1}(M) / |Aut M| .
```
The first extra factor is polynomial in S of multidegree ≤d. Use ordinary logarithms of series in w. Both
```
    Φ_B(w,z;S)=lim_{q→1}(q−1)log Z_B(w,z;S;q),
    Φ_B^∞(w,z)=lim_{q→1}(q−1)log Z_B^∞(w,z;q)
```
exist coefficientwise. The second keeps the S^d coefficients of the first in each w^d. Write Li₂(t)=Σ_{k≥1}t^k/k². There are integer coefficients e(d,b;t) for which
```
  Φ_B=−Σ_{d≠0,b,0<t≤d} e(d,b;t)
                (Li₂(w^d z^b S^t)−Li₂(w^d z^b)),
  Φ_B^∞=−Σ_{d≠0,b} e(d,b;d) Li₂(w^d z^b).                  (1)
```
Here columns are nonnegative and strict inequality means distinct. The coefficients are stabilized Euler characteristics specified below. For fixed d the b-range is finite, since the Hom dimensions in any flag are bounded by a constant times the ordinary dimension. Conversely the total b-size dominates a positive constant times that of d as the G₀ S_i detect every simple in their tops and every module embeds into the injective hull of its socle.

## Augmentation and moments

Augment F₀ by exterior slots of matrix N, of size s(A) by s(B), and G₀ by their adjoints. With F:B→A and G:A→B now augmented, the resulting matrices are
```
   f=f₀+N C_B,                  g=g₀+Nᵗ C_A,
   q_A=q₀+f₀Nᵗ+N f₀ᵗ+N C_B Nᵗ, p_B=p₀+g₀ N+Nᵗ g₀ᵗ+Nᵗ C_A N.
```
Here q_A,p_B denote the external correction matrices, unrelated to the affine-line variable q. In a large limit use N=L N₀ with all entries of N₀ positive integers in an interval [R,2R], avoiding any specified finite set of proper rational linear conditions. This is possible by taking R sufficiently large. Then take the integer L sufficiently large. Use null-loop slots for the normalizations.

For fixed d,b, e(d,b;t) with t≠0 equals
```
   χ{X simple section on the A side : x=N d+b, dim T_X=t}
```
for all sufficiently large generic choices in this sense. Here Ĝ X has largest exceptional subobject P̂ T_X and x is the vertex column. For b with any negative component and x≥0 the same Euler characteristic vanishes. The description also works on the opposite side by using duals, so that the exceptional quotient is tested instead.

To prove the assertion, take the framing B-projective P_α with multiplicity α. At S=q^α the factor S^d ∏_j∏_l(1−q^l/S_j) gives the number polynomial of surjections P_α→M. Indeed maps to the top must be surjective and all radical coordinates are free. Consequently Z_B(w,z;q^α;q) is the finite descending flag polynomial for B-submodules of P_α, with a step U weighted by w^{dim U} z^{b(U)}. This follows simply by presenting the final quotient of P_α and taking the remaining signed flag in it. For fixed α and large N, the admissibility rule (7) in the partial-section note allows only submodules F V′. Thus after setting w^d=z^{N d}, this is exactly the C-polynomial of the joint Euler moments note. In fact s(F U)=N dim U+b(U).

Here are details allowing the use of only finitely many moments and generic choices at each coefficient. The inequality
```
       p_B t ≤ g x
```
holds for all simple X by the exceptional subobject. For x=N d+b this bounds |t| by a constant times |d|+1 uniformly in the large limit, where |·| is total size. Indeed p_B has entries bounded below by a positive constant times (LR)², and g has entries bounded above by a constant times LR. The same bound applies to k |t| if the vector of X is x/k. Thus for nonzero t only bounded k can occur in (1) of the joint Euler moments note. Take enough moments to separate all columns up to this bound and at least all powers needed for polynomials of multidegree d in S. Only finitely many α occur. In the logarithms of the flag polynomials only bounded total w-degree contributes to the specified z^x, as nonconstant monomials have strictly positive w-degree and N is positive. Also their original z-degree is bounded by a constant times the w-degree. We may therefore choose N₀ so equality N d′+b′=N d+b forces d′=d and b′=b throughout this finite range. Likewise at each x/k require k d′=d and k b′=b whenever k(N d′+b′)=x. These assertions hold for large L once the finitely many column collisions have been excluded. The same argument permits any fixed finite number of other coefficient checks, either orientation, and negative bounded offsets.

For each d,b take the coefficient of (q−1)log Z_B. It is a polynomial in S of multidegree at most d over ℚ(q), and vanishes at S=1. The order-r mixed differences at S=q^α starting from α=0 are divisible at q=1 by (q−1)^r by the joint Euler moments note and the preceding isolation. This implies coefficientwise regularity of the polynomial at q=1. In fact dividing such a difference by (q−1)^r acts on S^t by ∏_{j} ((q^{t_j}−1)/(q−1))^{r_j} for the chosen multiplicities r_j. At q=1 these form the ordinary polynomial interpolation matrix on 0≤t≤d, invertible on taking 0≤r_j≤d_j. Thus the limits of all these differences give the ordinary t-moments of the limiting coefficients.

On the simple side the moment of order r≥1 from the joint Euler moments note is exactly
```
  −Σ_{k≥1,t≠0} (k t)^r χ{X : dim X=x/k, dim T_X=t}/k² ,
```
where powers use the chosen multi-index. The same calculation at the finitely many x/k, followed by descending inversion on the possible divisors, now proves (1) and the asserted stabilization. Explicitly the coefficients at nonzero t are determined by the moments since the range is bounded. They vanish when a negative offset occurs or when divisibility of d and b required for x/k fails, by the isolation argument. Subtracting the contributions from proper divisions preserves the bound t≤d by induction. The constant term in S is determined by evaluation at S=1. This proves the full statement, including the specialization to the highest S-degree.

## Both orientations at once

For clarity the section data may be chosen to permit the partial-section test in the opposite orientation at the same time. Write E⁺ for the left adjoint of E in Claim 88. The opposite pair after vector-space duality has G′=D F D, F′=D G D and E′=D E⁺ D, with p′ the dual of the mate p⁺:F→E⁺. A B-section a:Y→EFY corresponds to the dual of its mate E⁺Y→FY and this is an ordinary section for the opposite pair. Similarly u:GX→EX uses the mate E⁺GX→X. If b:GF→EF has mate b⁺:E⁺GF→F, take for b′ the dual of
```
         −(b⁺ G)(E⁺ G η_A):E⁺ G→F G .
```
This correspondence on b is a linear isomorphism, by the two adjunctions. Indeed after the first mating, sending b⁺ to (b⁺ G)(E⁺ G η_A) is the usual adjunction bijection on maps out of (E⁺ G)F. The new b′ satisfies the requisite projection identity. Before duality its composite after p⁺ G is
```
      −(ε_A F G)·F(1−η_B ε_B)G·(F G η_A) = 1−η_A ε_A
```
by the zigzags. On taking mates in the formula for the lifted G, the first term becomes η_A u⁺ and the second the displayed negative contribution, giving the opposite lifted F′ exactly. Its adjoint is forced. Consequently the exceptional embeddings and the nonexceptional simple correspondence are dual to the original ones by the unit and counit exact sequences. In addition to the usual redundant slot on the original side, use a separate slot with p=0 and b chosen via this linear isomorphism to give the requisite redundant slot on the opposite side. Duals and adjoints of external projectives are external projective. Thus both admissibility tests apply simultaneously.

## The linear change of columns

Define coefficients h_B(t,b) by e(t,b;t) for t≠0, and h_B(0,b) by the ordinary simple-vector indicator (one at each b=e_i). Then
```
  h_B(t,b) = h_{A^op}(u,c),
  u=C_A b−g₀ᵗ t,          c=g₀ b−p₀ t,                        (2)
```
with the analogous construction for the opposite pair. Treat a negative coordinate as zero coefficient. The inverse formulas are t=C_B c−f₀ᵗ u and b=f₀ c−q₀ u. They follow by the Cartan comparisons and the exterior correction identities. In particular this integer linear change is invertible. The series whose dilogarithm coefficients are the h_B, with the sign in (1), is Φ_B^∞−Σ_i Li₂(z_i).

Indeed a nonexceptional simple X of vector x=N t+b with dim T_X=t has paired vector
```
    y=g x−p_B t=Nᵗ u+c.
```
Exceptional simples are absent in these linear degree windows since their vectors q_A e_i have positive quadratic growth (and the same on the opposite side). Conversely for a fixed small x all nonzero t are impossible, so h_B(0,b) is correct. If y has negative components the desired vanishing is immediate. Otherwise let v be the ordinary vector for the maximal opposite exceptional quotient of the image of the paired simple. Then x=f y−q_A v. The ordinary identity f y−q_A u=x follows by the inverse formulas. Although q_A need not be invertible, v is bounded for fixed t,b by the same positivity bound as before. Choose N₀ generically so q_A annihilates no nonzero difference v−u from that finite list. For example the leading matrix N₀ C_B N₀ᵗ has this property for generic N₀ as testing an outer product of positive columns shows. Hence v=u, so in particular u must be nonnegative. For the opposite window we can now apply (1), and its negative-offset vanishing including c, to the same constructible simple-pair graph. If a negative component occurs only on the first side of (2), use the reverse argument. This proves (2).

For example at z=1,
```
        Φ_B^∞(w,1)=−Σ_j Li₂(w_j).
```
This follows either by the ordinary semisimple Möbius inverse when A_z=1, or by the submodule convolution. The u=0 terms on this face are −Σ_j Li₂(w^{C_B e_j}). Thus the interior terms have zero total radial dilogarithm limit on this face. No exchange of an unbounded pair of Euler sums follows solely by this observation.
