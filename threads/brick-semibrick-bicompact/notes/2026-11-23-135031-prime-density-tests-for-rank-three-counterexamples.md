# Prime density of finite tests for a rank-three counterexample

Date: 2026-11-23T13:50:31+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check pending.

Fix the dimension d of a basic algebra with three simple modules. For a prime p and t ≥ 1, perform the following finite test. Enumerate labelled algebra tables over the fields of size pʲ for 1 ≤ j ≤ ⌊log₂ p⌋. Accept if one table, after passage to the algebraic closure, covers all integral weights of one-norm at most t and has a silting ray of one-norm greater than t. Both queries are finite polynomial tests. In particular the second uses only the finite window up to t+2dt³. Denote the outcome by B(d,p,t). [Explicit tests in the multiplication constants](2026-11-23-133851-explicit-equations-for-large-silting-rays.md).

**Theorem.** If a counterexample of dimension d exists in characteristic zero, the following hold.

1. For every sufficiently large prime p the test accepts at t = max(1,⌊(log₂ p)^(1/6)⌋).
2. For any fixed rational 0 < a < 1/5 the test accepts at t = ⌊pᵃ⌋ for a density-one set of primes. In [X,2X] there are O(X^(5a)) exceptional primes, with the implicit constant allowed to depend on the counterexample and a.

For both statements the witnessing tables may be required to be geometrically brick-infinite. Their field degrees are bounded by a constant independent of p and t. Conversely, if there is no characteristic-zero counterexample of dimension d, then for *any* schedule t(p) tending to infinity, only finitely many primes accept, even if there is no bound on the field degrees. Thus acceptance for infinitely many primes in either of the two explicit tests characterizes characteristic-zero existence in dimension d.

## Spreading a table and bounding its certificates

Take the integral domain B generated over the integers by the finitely many structure constants of a counterexample on a labelled chart. Its fraction field has characteristic zero. For each s the generic table belongs to the closed large-ray locus Zₛ. The integral equations for Zₛ therefore vanish in B, and every geometric specialization is brick-infinite. This uses no effective bound on stabilization of the Zₛ.

Over the rationals choose a finite Noether normalization with parameters u. After clearing finitely many denominators and inverting a nonzero polynomial H in ℤ[u], the resulting B is free of fixed positive rank e over ℤ[u,1/H]. Indeed the generators satisfy fixed monic integral equations after inverting an integer, and one clears denominators again to obtain a module basis from a fraction-field basis. Integer factors can be put in H. Multiplication by each table entry is now represented by a fixed e-by-e matrix whose entries are integer polynomials divided by H, after increasing the common denominator if necessary. The empty parameter tuple is allowed. [Noether normalization](https://stacks.math.columbia.edu/tag/00OY).

For each nonzero g of size at most t choose one coefficient F_g in the independent differential variables of a full-row tangent minor which is nonzero in B. If the tangent target is zero take F_g = 1. Otherwise the minor order N is at most dt². As an integral polynomial in the multiplication constants, F_g has degree at most N and logarithmic coefficient one-norm O_d(N log(2t)). To see the height bound, use the polynomial coefficient one-norm in *all* the variables before extracting a coefficient. Each matrix entry is a sum of at most polynomially many signed terms in d and t from one multiplication of labelled basis elements with a generic differential. The determinant expansion has at most N! terms. Extracting a coefficient cannot increase the one-norm.

Represent multiplication by F_g in the free basis, multiply this matrix by Hᴺ, and take its determinant. This is a nonzero polynomial in ℤ[u], since F_g is nonzero in the fraction field of the domain B. Its degree is O_B(1+N) and its logarithmic coefficient one-norm is O_B((1+N) log(2t)). Indeed evaluation replaces each monomial by a product of at most N fixed polynomial matrices and powers of H; their coefficient one-norms grow at most exponentially in N. The last determinant has fixed order e. For F_g = 1 one may simply use the polynomial 1.

Multiply all these polynomials together with H. The resulting nonzero polynomial Gₜ satisfies

    deg Gₜ ≤ C(t+1)⁵,       log ‖Gₜ‖₁ ≤ C(t+1)⁵ log(2t),

for a constant C depending on the original table and the normalization. There are O(t³) weights. Choose any nonzero integer coefficient cₜ of Gₜ. When p does not divide cₜ and p > deg Gₜ, some parameter tuple over the prime field has Gₜ nonzero, by the elementary grid bound for a nonzero polynomial. The finite free fibre there has a residue field of degree at most e. The multiplication determinants ensure all selected F_g are units in the fibre, so every required weight is covered. Brick-infinitude holds throughout the fibre as above. For sufficiently large p the enumeration includes all degrees through e.

## Slow tests at all primes and faster tests at almost all primes

At the logarithmic schedule, both the degree of Gₜ and the absolute value of cₜ are strictly less than p for every sufficiently large p. At the power schedule, use a common T = ⌊(2X)ᵃ⌋ for all primes in [X,2X]. The degree of G_T is o(X). The logarithm of |c_T| is O(X^(5a) log X), so only O(X^(5a)) primes of that interval divide c_T. Every remaining prime supplies a brick-infinite table covering through T, which passes its own smaller test. The usual prime number theorem gives density one.

For the converse, if infinitely many primes pass at unbounded levels tending to infinity, fix any s. Infinitely many distinct characteristics admit a geometric point of the constructible set of tables covering through s and belonging to Zₛ. Its image in Spec ℤ contains the generic point, since a constructible subset omitting that point contains only finitely many primes. Thus every finite level is realized in characteristic zero. Compactness now supplies one characteristic-zero counterexample. This step allows the tables to vary with the prime. [Fixed-dimension compactness criterion](2026-11-23-121006-polynomial-brick-length-gaps-and-finite-counterexample-tests.md).

## Fixed positive characteristic

If a counterexample exists in characteristic p, normalize the domain of its table over the prime field in the same way. For each t choose nonzero F_g in that domain. Degree alone gives a nonzero Gₜ of degree O((t+1)⁵) over the prime field. For every sufficiently large k take q = pᵏ and t = ⌊qᵃ⌋ with 0 < a < 1/5. The grid bound supplies a point over the field of size q and a residue extension of degree at most e. Thus a geometrically brick-infinite passing table occurs over a field of size qʲ with 1 ≤ j ≤ e. The ordinary search may use 1 ≤ j ≤ k. If there is no counterexample of that dimension in characteristic p, all sufficiently large k fail by the same fixed-characteristic compactness criterion.

The prime tests give a prescribed sequence of finite searches and an asymptotic dichotomy. Neither proof supplies a finite accepting prefix that implies a counterexample.
