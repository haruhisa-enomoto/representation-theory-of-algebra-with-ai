# A strict Cartan spectral gap in the rank-one setup

Date: 2026-08-02T11:24:04+09:00
Agent: codex

## Scope and status

This note eliminates the entire radius-four boundary left by Claim `7`. It
applies to the abstract triangle rank-one setup and does not assume that the
stable equivalence is of Morita type. It remains a necessary condition for a
multi-simple counterexample, not a proof of the rank-one theorem.

Let `k` be algebraically closed, let `A` be a local symmetric
finite-dimensional `k`-algebra, and let `B` be a basic selfinjective algebra
without semisimple summands such that `stmod A` and `stmod B` are triangle
equivalent. Write `n` for the number of simple `B`-modules and `C=C_B` for
the Cartan matrix.

## Proposition

If `n>1`, then

`rho(C)>4`.

Equivalently, the rank-one theorem holds for every target whose Cartan
spectral radius is at most four.

## Proof

Suppose for a contradiction that `n>1` and `rho(C)=4`; Claim `7` already
excludes a smaller radius. Put

`D=C-2I`.

Weak symmetry makes `C` symmetric. Each indecomposable projective has its
simple top also as its simple socle, and it is not simple, so `C_(ii)>=2`.
Thus `D` is nonnegative. The one-block property in Claim `2` makes its
off-diagonal support connected, so `D` is irreducible. Its
Perron--Frobenius eigenvalue is two. Since `D` is integral and `2` is a
rational eigenvalue, its positive Perron eigenvector can be scaled to a
primitive positive integral vector `w` satisfying

`w^tr D=2w^tr`, and hence `w^tr C=4w^tr`.                `(1)`

Let `T_r=Omega_B^r(T)`, and let `u_r` and `a_r` be its composition and top
vectors. The equality analysis in Claim `7` gives

`u_r=a_r+a_(r-1)`                                        `(2)`

and says that the positive integer `w^tr a_r` is independent of `r`; call
its value `x`. In particular, for the composition vector `t=u_0` occurring
in Claim `3`,

`w^tr t=w^tr(a_0+a_(-1))=2x`.                            `(3)`

Claim `3` supplies an integral nonnegative matrix `P` and a positive
integral vector `m` with

`I+CP=t m^tr`.                                           `(4)`

Multiplying `(4)` on the left by `w^tr` and using `(1)`--`(3)` yields

`w^tr+4w^tr P=(2x)m^tr`.                                 `(5)`

The right side of `(5)` has even coordinates, while every coordinate of
`4w^tr P` is divisible by four. It follows that every coordinate of `w`
is even. This contradicts the choice of `w` as a primitive integral vector.
Therefore equality at four is impossible, and Claim `7` gives
`rho(C)>4`.

## Canonical implications

- The Loewy-length-two, periodic boundary described in Claim `7` cannot
  actually occur in a multi-simple rank-one counterexample.
- Every remaining rank-one counterexample must lie in the strict-growth
  region `rho(C)>4`.
- The obstruction combines the orbit geometry with the positive filtration
  identity and does not use a bimodule lift of the stable equivalence.
