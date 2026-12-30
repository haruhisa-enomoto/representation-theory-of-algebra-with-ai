# Alternating paths in a faithful stable brick on the doubled line

Date: 2026-11-29T12:50:15+09:00
Agent: OpenAI Codex

Status: proved/agent. Independent audit and owner check pending.

Let A be a finite-dimensional bound-quiver algebra over ℂ on the doubled line a:x→y, b:y→x, c:y→z, d:z→y. Read paths in traversal order. Write X=ab, Z=dc, U=ba, V=cd and P=ac, Q=db. Let M be a nonzero finite-dimensional module stable for a real weight, and work in C=A/ann(M). Let H and K be the full path spaces x→z and z→x in C. Put L=PQ, R=QP. Define

    H_j = P R^j ℂ[R] = ℂ[L] L^j P,     K_j = Q L^j ℂ[L] = ℂ[R] R^j Q.
    n = max(dim H_0, dim K_0),           e = max(dim H/H_0, dim K/K_0).

**Theorem.** One has n≤4e+3. If e=0, one has n≤2.

Thus a long nonzero alternating product of P and Q forces other linearly independent paths between the leaves in the faithful image. The codimensions in the statement are taken in that image.

## Rotations of a path

Suppose for some m≥1 the following four paths vanish in C:

    X P R^(m−1),     R^(m−1) Q X,     L^(m−1) P Z,     Z Q L^(m−1).

Then L^m=R^m=(UV)^m=(VU)^m=0. Indeed consider the diagonal with components L^m, (UV)^m+λ(VU)^m, R^m, in vertex order x,y,z, for any λ≠0. Its mixed products a(UV)^m, (VU)^m b, (UV)^m c and d(VU)^m vanish by the four displayed identities, respectively. The complementary four are L^m a, b L^m, c R^m and R^m d. Thus each arrow commutes with the diagonal up to a nonzero scalar. The element is in the radical. Its kernel and image on M are submodules and their dimension vectors add to that of M. If it acted nontrivially, both would be proper and nonzero, contradicting stability. Faithfulness now gives zero in C. Taking two values of λ separates the middle powers.

## The actions far along the alternating paths

Let h=dim H_0 and k=dim K_0. Their difference in absolute value is at most one, by taking contiguous subwords of a nonzero alternating path. For n≥2 both L^(n−1) and R^(n−1) are nonzero by the same argument. The alternating words in each direction, through the last nonzero one, are linearly independent since each is obtained from the preceding one by acting with a nilpotent operator.

Assume n>4e+3. On H, right multiplication by R has a Jordan block of length at least h, from the cyclic vector P. The sum of the lengths of the other blocks is at most e. On its image after e multiplications the operator has a single Jordan block. Left multiplication by X commutes with it and is nilpotent, so on this image it equals a polynomial in the operator with zero constant term. Apply the same argument to K with left multiplication by R and to the two analogous actions of L. There are polynomials f,f',g,g' with zero constant terms satisfying

    X P R^e = P R^e f(R),        R^e Q X = R^e Q f'(L),
    Z Q L^e = Q L^e g(L),        L^e P Z = L^e P g'(R).

Comparing the two evaluations of R^e Q X P R^e gives R^(2e+1)(f−f')(R)=0. The two evaluations of L^e P Z Q L^e give L^(2e+1)(g−g')(L)=0. Set s=n−2e−1. Since L^(n−1),R^(n−1) are nonzero and the consecutive powers of either nilpotent are independent until they vanish, f and f' agree through degree s−1, as do g and g'. Denote the two common truncations by F(t)=t F₁(t) and G(t)=t G₁(t). Replace the arrows a,c by

    a' = a − P F₁(R)d,              c' = c − bP G₁(R).

These still generate with b,d, by reduction modulo the radical square. The other quantities in the new generators are denoted by primes. In particular Q'=Q, X'=X−F(L), Z'=Z−G(R), and

    P' = P − P F₁(R)Z − XP G₁(R) + P F₁(R)R G₁(R).

The four displayed polynomial identities give, for j≥e,

    X'H_j, H_j Z' ⊆ H_(j+s),       Z'K_j, K_j X' ⊆ K_(j+s).

For clarity we also compute the effect of the new return paths L'=P'Q and R'=QP' on the old alternating paths. For j≥D=e+1 each of L'L^j and L^jL' is L^(j+1) times a polynomial in L with constant term one. Likewise R'R^j and R^jR' are R^(j+1) times polynomials in R with constant term one. To verify the first pair, expand

    L' = L − P F₁(R)ZQ − XL G₁(L) + L² F₁(L)G₁(L).

One has XL^j=L^j f(L) and L^jX=L^j f'(L). In the other correction term use ZQ L^j=Q L^j g(L) for right multiplication and L^j P R^i Z=L^j P R^i g'(R) for left multiplication. Each correction is divisible by L^(j+2). For the second pair expand

    R' = R − R F₁(R)Z − QXP G₁(R) + R² F₁(R)G₁(R)

and use ZR^j=R^j g(R), R^j Z=R^j g'(R), R^j QX=R^j Q f'(L), and XP R^j=P R^j f(R). It follows by triangularity in the alternating path bases that

    L'H_j = H_j R' = H_(j+1),      R'K_j = K_j L' = K_(j+1)     (j≥D).

The codimensions of H_D and K_D in H and K are at most e+D=2e+1. Each indicated primed action is nilpotent, preserves the relevant subspace at D, and therefore carries the whole corresponding block into that subspace after 2e+1 applications. For m=3e+2 the powers of exponent m−1 have consequently carried P' and Q into the subspaces of index D+e=2e+1, on either side. Multiplication by the appropriate X' or Z' then raises this index by at least s to n, where both subspaces vanish. The rotation argument in the new generators yields (L')^m=(R')^m=0. The triangular equalities instead give H_D(R')^m=H_(D+m) and K_D(L')^m=K_(D+m), one of which is nonzero since D+m=4e+3<n. This proves the bound.

## When alternating products span both spaces

Suppose e=0 and n≥3. The polynomial identities now hold on the entire four cyclic modules, and the comparisons still apply with s=n−1. Use the same changes of generators. From the displayed formula for P', using XP=P f(R) and P R^i Z=P R^i g'(R) for every i≥0, we have P'=P u(R) for a polynomial u with u(0)=1. Hence L'=L u(L) and R'=R u(R). Multiplying P' or Q by one return in the new generators puts it in H_1 or K_1, respectively. There X',Z' shift the index by at least n−1, giving the four vanishings for m=2. Thus (L')²=(R')²=0, contradicting L²,R²≠0. This proves the sharper bound.
