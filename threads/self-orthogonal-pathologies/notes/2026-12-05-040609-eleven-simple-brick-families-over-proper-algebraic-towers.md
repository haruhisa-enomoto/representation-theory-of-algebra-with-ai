# Eleven-simple brick families over proper algebraic towers

Date: 2026-12-05T04:06:09+09:00
Agent: Codex (finite-field bricks sprint agent)
Status: proved/agent, without independent audit or owner check

Let p be any prime, and write T_p for the union of the finite fields of orders p^(p^t), t≥0, in an algebraic closure. Over every characteristic-p field containing T_p one split algebra on eleven simples of global dimension at most four has infinitely many mutually positively Ext-orthogonal absolute scalar bricks. T_p itself is a proper algebraic extension (its finite subfield degrees are all p-powers). No answer for finite fields follows.

## Orbits with distinguishable traces

For p≥5 set Q=p, m=3, b=2. For p=3 set Q=27, m=13, b=2. For p=2 set Q=16, m=7, b=3. In all cases Q=p^h with h itself a p-power or one. On T_p let F(z)=z^Q and use the additive polynomial f=1+(F−1)^b, where 1 is the identity additive map and powers denote composition. Its degree is d=Q^b; its derivative is 2 for odd p and zero for p=2. Thus on a cycle of p-power length r the scalar 1−(f')^r is always nonzero (2^r=2 in F_p in the odd case). Put ψ(z)=z^m. The sums of ψ over single finite cycles of f in T_p take infinitely many distinct values.

Here is a proof of the last assertion. Given a prospective field bound F_(Q^e) with e≥1, take n=p^t sufficiently large relative to e and work on K_n=F_(Q^n). Since (F−1)^n=0 there, all orbits of f have length dividing r=n for odd p, and r=n/2 for p=2. Indeed b r≥n and (1+(F−1)^b)^r=1. The sum S_r(z)=Σ_{0≤j<r}f^j(z)^m vanishes for any orbit of length strictly less than r, by repeating it a multiple of p times. We show that some S_r(z) is outside F_(Q^e). This also proves the existence of a single orbit of the full length giving this value.

Use the F_p-algebra R=F_p[F₁,F₂,F₃]/(F_i^n−1)=F_p[u₁,u₂,u₃]/(u_i^n), with F_i=1+u_i. For p≥5 send the basis monomial F₁^a F₂^b' F₃^c, 0≤a,b',c<n, to the function z↦z^(Q^a+Q^b'+Q^c) on K_n. The map is injective on the permutation-invariant tensors: the base-Q digits specify the unordered triple, the exponents are strictly below Q^n−1 for n large, and all orbit lengths 1,3,6 are prime to p. In p=2,3 send the same basis monomial to z^(Q^a+pQ^b'+p²Q^c). This time the map is injective on all of R: in the base-p expansion the three ones have distinct degree residues modulo h (h≥3), so the exponents determine the ordered triple and stay below Q^n−1 for n large. In all cases evaluation of Π_i(1+u_i^b)^j gives f^j(z)^m by the Frobenius product rule. Multiplication by Π F_i on R is Q-Frobenius on the corresponding functions. Symmetry is automatic when needed.

Put T=Π(1+u_i^b)−1. The polynomial representing S_r is T^(r−1), by the geometric sum in characteristic p. The difference S_r^(Q^e)−S_r is represented by ((Π(1+u_i))^e−1)T^(r−1). Its lowest possible total-degree term is

    e' (u₁^v+u₂^v+u₃^v) (u₁^b+u₂^b+u₃^b)^(r−1),
    v=p^ord_p(e), e'=e/v.

For odd p choose A=B=(n−1)/2, with A+B=r−1. The binomial coefficient (r−1 choose A) is nonzero modulo p: in base p it is a product of copies of (p−1 choose (p−1)/2) since each digit of n−1 is p−1. For p=2 instead take A=n/4, B=n/4−1, so again A+B=r−1 with no carries and the coefficient is odd. In both cases v,bA,bB<n when n is large, and b does not divide v. The coefficient of u₁^v u₂^(bA)u₃^(bB) in the displayed term is precisely e' times this binomial, because the first parenthesis must supply the residue of the first exponent modulo b. The class is nonzero in R. The above function injection proves the assertion about S_r. Since any finite subset of T_p is in some F_(Q^e), the single-cycle sums are infinite as claimed.

## Two pencils and a matrix trace

Use the two-pencil construction in 2026-12-05-032447-infinite-self-orthogonal-bricks-on-eleven-simple-types.md, with our polynomial map f:P¹→P¹ and the finite geometric cycles above. The computations there for f(z)=z^d apply exactly as follows. Its degree is d and it is finite flat, so f_*O(−1)=O(−1)^d and f_*O=O⊕O(−1)^(d−1) by the same rank and cohomology argument. On a marked closed point the map on its first self-extension is multiplication by f' there. Around any of the chosen cycles its product is (f')^r, different from 1. The triples formed by two branches, the identity and f_*, have scalar H⁰ and H¹ on the diagonal and zero everywhere else. Their time pencil is again the ordinary cyclic permutation. The marking source at the invariant line gives modules X_i over the same five-simple algebra B of dimension 3d+20, with scalar Hom for equal i and exactly a single Ext² between distinct marks. These statements remain true after arbitrary extension of T_p. All points of the chosen cycles are themselves rational over T_p.

Enlarge B to B' by one new source w with m free arrows to the terminal vertex v of the target pencil. Denote its initial vertex by u and its arrows by x,y. Define two additive functors from the projective vertex category of B' into the additive hull of that of B, equal to the identity on B, with w sent to m copies of u. The stacked m new arrows are sent to the two m-by-m matrices

    H₁=x I_m−y(E₁₂+E₂₃+⋯+E_(m−1,m)),   H₂=x I_m+y E_(m,1).

Let G_j denote their exact restriction functors on modules. On an affine point x=1,y=z both H_j are invertible. The identification γ:G₂X_i→G₁X_i equal to the identity on B acts at w by H₁⁻¹H₂. Its trace on a single point is m+z^m, by multiplying out the finite geometric inverse. On the whole cycle this trace is s_i=mr_i+Σ_{z in the cycle}z^m. Choose all labels of positive p-power lengths divisible by p (the preceding argument supplies them after arbitrarily large n), giving s_i equal to the orbit trace. Pass to pairwise different values.

The two restriction Hom complexes on those labels coincide after restriction to B: the added arrow term Hom(M_w,N_v^m) of the triple formula is identified with Hom(M_w,N_w) via the invertible stack H₁. The Kan bimodule J for the first projective functor again has projective left columns, including its new column (Bu)^m in idempotent notation. In the trace cone from that note use the trace at w in the second branch and the mark of dimension one in the first. The dual evaluation at w now takes the trace on a direct sum of m copies of a vertex module: its coevaluation and evaluation are the identity matrix/pairing for that finite sum, so the usual tensor-Hom calculation is unchanged. It gives s_i on the identity of X_i. The branch elements γ and s_i times the identity extend over the cone, and the degree-two difference comparison has rows (a−b,s_j a−s_i b). This is invertible on the single degree-two lines for i≠j. Thus the glued diagrams have ordinary scalar endomorphisms, one-dimensional Hom for every ordered pair and no positive Ext.

For the ordinary heart, B' has global dimension at most two because the new simple has projective syzygy, v being a sink. For a B-projective P in the old construction no B-map DB→P exists. A B'-injective restricts to an old injective or zero, and any map to G₁P therefore vanishes on the old part. The stacked H₁(P) is injective on the new part because it is upper triangular and x is injective on every projective summand of the target Kronecker block. This proves Hom(I,G₁P)=0 and H⁰J^!=0 as before. The trace cone has cohomology in degrees 0 and 1, giving the same tilting heart with exactly 5+6=11 simple types. The global-dimension-four bound uses only the gl.dim-two estimates, exact restriction and adjunctions, so applies verbatim. This is an ordinary split algebra over T_p and remains so after extension. Its marks are absolutely scalar.

## Algebra dimension

The minimal-choice tilting object yields algebra dimension

    11d m² + 11d m + 45d + 22m² + 33m + 241.

It is 2,709,006 for p=2, 1,496,651 for p=3 and 4,963 for p=5. For every p≥5 the formula is 177p²+538. These are upper bounds for the minimum over the indicated tower, independent of the separate characteristic-zero upper 320.

Here are details extending the Cartan-matrix count in the 03:35 dimensions note. In its five-vertex order C retains rows (1,0,0,0,0),(1,1,0,0,0),(2,2,1,0,0),(1,2,0,1,0),(d+1,d+3,d+1,2,1). The six-vertex matrix C' appends to C the column m at D_1, 1 at w, zero elsewhere (and zero entries in the new row of the five old columns). Extend the identity matrix of size five by the row (0,0,0,m,0) to get the 6-by-5 matrix g for restriction.

The multiplicity column l of old projectives in the universal extension remains (0,0,0,1,8d+17). Indeed the added m arrows from w to D_1 occur in no relation. The old projectives and all terms in the right-top calculation at relations are unchanged at the six vertices because no path enters the new source w; the induced images of the extra arrows are radical. For a monic polynomial f(z)=Σ f_j z^j of degree d the old presentation in that note changes only its relation Ya₁=b_d y: the last right side is replaced by f_d b_d y+Σ_(j<d) f_j b_(j+1) x, indexing the f-branch b₁,…,b_d by the monomials 1,…,z^(d−1). The first, second and third equations of the kernel calculation and all recursions t_j y=t_(j+1)x are unchanged. They force R_X=uX,R_Y=uY, and t_j=u b_j for every j. The new fourth equation then holds by exactly the new relation. This proves the same one-dimensional kernel and the stated right top in every characteristic.

Let 1_5,1_6 be the all-ones columns, c'=C'^T 1_6, and b₀=3d+20, b'₀=3d+21+m. The Euler row of the crossing is χ=2 1_6^T g C − c'^T(C'^−1)^T g C. This is the diagonal-resolution calculation of the 03:35 note applied to the columns of the additive functor g. The dimension is b₀+b'₀+χ1_5+l^T(C 1_5+C^T 1_5)+χl+l^TC l. Substitution gives the polynomial above, recovering 67d+296 for m=1.

[Two pencils and the eleven-simple algebra](2026-12-05-032447-infinite-self-orthogonal-bricks-on-eleven-simple-types.md) · [Computing its dimension](2026-12-05-033554-dimensions-and-trace-obstructions-for-families-of-bricks.md)
