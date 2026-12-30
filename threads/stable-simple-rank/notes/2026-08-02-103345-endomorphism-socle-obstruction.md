# The endomorphism-socle obstruction in rank one

Date: 2026-08-02T10:33:45+09:00
Agent: codex

## Scope and status

This note extracts a multiplication-theoretic obstruction from the sincere
stable brick in the local rank-one problem.  It applies to an abstract
triangle stable equivalence and does not require a Morita-type lift.  It gives
a conditional rank-one theorem when one ordinary endomorphism algebra on the
syzygy orbit is Frobenius, but it does not prove that this condition always
holds.

Let `k` be algebraically closed, let `B` be a basic selfinjective
finite-dimensional `k`-algebra without semisimple summands, and let
`L_1,...,L_n` be its simple modules.  Suppose that `T` is an indecomposable
nonprojective module such that

`End_st(T)=k`

and every `L_i` occurs in both `top(T)` and `soc(T)`.  These hypotheses hold
for the singleton image in the rank-one setup of Claims 2--4.

Put `E=End_B(T)` and let `PHom_B(T,T)` be the ideal of endomorphisms which
factor through projective modules.

## Proposition

1. `E` is local and

   `rad(E)=PHom_B(T,T)`.                                      `(1)`

2. The two-sided socle

   `Soc_bi(E)={x in E : rad(E)x=0=x rad(E)}`

   has dimension at least `n`.  In particular, both the left and right
   socles of the regular `E`-module have dimension at least `n`.

3. If `E` is a Frobenius algebra, then `n=1`.

In the symmetric-source rank-one setup, the same assertions hold for
`E_r=End_B(T_r)` for every `T_r=Omega_B^r(T)`.  Consequently, it is enough
to prove that one algebra `E_r` is Frobenius in order to settle the rank-one
case.  Any multi-simple counterexample requires every `E_r` to be a
non-Frobenius local algebra with two-sided socle dimension at least `n`.

In the Morita-type setup of Claim 5, `dim_k rad(E_r)=q_r`.  Hence `q_r>=n`;
if `q_r=n>1`, then

`rad(E_r)=Soc_bi(E_r)` and `rad(E_r)^2=0`,                   `(2)`

so `E_r` is visibly non-Frobenius.

## Proof

The endomorphism algebra of an indecomposable finite-length module is local.
Let `I=PHom_B(T,T)`.  Passage to the stable category gives

`E/I ~= End_st(T) ~= k`.

The identity of the nonprojective module `T` does not factor through a
projective, so `I` is proper.  Thus `I` is a maximal ideal of the local algebra
`E`, and it must equal its unique maximal ideal `rad(E)`.  This proves `(1)`.

For every `i`, consider the nonzero vector spaces

`U_i=Hom_B(L_i,T)` and `V_i=Hom_B(T,L_i)`.

Postcomposition makes `U_i` a left `E`-module, and precomposition makes
`V_i` a right `E`-module.  Each is a nonzero finite-dimensional module over
the local Artin algebra `E`, so choose nonzero elements

`u_i in soc(_E U_i)` and `v_i in soc(V_i_E)`.

Every nonzero map from a simple module is injective and every nonzero map to a
simple module is surjective.  Therefore

`f_i=u_i v_i in E`

is nonzero.  For every `h in rad(E)`, the socle choices give

`h f_i=(h u_i)v_i=0` and `f_i h=u_i(v_i h)=0`.

Thus `f_i` belongs to `Soc_bi(E)`.  The maps `f_i` are linearly independent:
their images lie in pairwise nonisomorphic simple isotypic components of
`soc(T)`.  Hence `dim_k Soc_bi(E)>=n`, proving assertion 2.

A finite-dimensional local Frobenius algebra over `k` has one-dimensional
left and right socle: its regular socle is the simple module corresponding to
its unique simple top.  Assertion 2 therefore forces `n<=1`, and `n` is
positive.  This proves assertion 3.

Claim 4 says that every `T_r` is again a sincere stable brick, so the argument
applies verbatim to all `r`.  In the Morita-type case, Claim 5 gives
`dim E_r=1+q_r`; equation `(1)` and `E_r/rad(E_r)=k` imply
`dim rad(E_r)=q_r`.  If `q_r=n`, the `n` independent elements constructed
above exhaust the radical and lie in its two-sided annihilator.  This proves
`(2)`.

## Why ambidextrous adjunction does not finish the argument

The normalized tensor functors in Claim 5 are biadjoint, so their composite
is a Frobenius monad.  This does not by itself imply that
`End_B(F(S))` is a Frobenius algebra: endomorphism algebras of modules induced
through Frobenius or ambidextrous functors need not inherit a nondegenerate
regular trace without an additional hypothesis.  Treating this implication
as automatic would therefore be a gap.

The exact remaining multiplication question is narrower: determine whether
the stable-equivalence Morita context supplies enough extra nondegeneracy to
make some `E_r` Frobenius, or else use its forced large two-sided socle to
contradict the Auslander--Reiten mesh structure.

## Canonical implications

- The missing target simple count is visible in the ordinary multiplication:
  it is bounded by the two-sided socle dimension of every endomorphism algebra
  on the sincere syzygy orbit.
- A Frobenius endomorphism algebra at any point of that orbit proves locality
  of the target.
- In a smallest-defect Morita-type counterexample (`q_r=n>1`), the entire
  radical of `End_B(T_r)` would have square zero and socle dimension `n`.
