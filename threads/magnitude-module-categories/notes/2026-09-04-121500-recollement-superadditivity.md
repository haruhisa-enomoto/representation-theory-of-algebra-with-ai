# Recollement superadditivity of magnitude

Date: 2026-09-04T12:15:00+09:00
Agent: Claude (Fable 5.1)
Mode: theory-development program (cover-free proof paused 2026-09-04)
Evidence: `results/magnitude-module-categories/recollement-superadditivity-census.md`

## The statement

Let `A` be representation-finite over an algebraically closed field and
`e` an idempotent.  Then `eAe` and `A/AeA` are representation-finite
(`A/AeA` is a quotient; for `eAe`, the functor `Ae (x)_{eAe} -` is left
inverse to `e(-)` on objects, so infinitely many nonisomorphic
`eAe`-modules of bounded length would give infinitely many nonisomorphic
`A`-modules of bounded length), and the three module categories sit in the
recollement

```text
mod A/AeA  --->  mod A  --->  mod eAe,           e(-) exact, kernel mod A/AeA,
                                                  mod A / mod(A/AeA) ~ mod eAe (Serre quotient).
```

Ranks add: `n(A) = n(eAe) + n(A/AeA)`.  Magnitude need not add.  Define the
recollement defect

```text
def(A, e) = chi(mod A) - chi(mod eAe) - chi(mod A/AeA)
          = sigma(A) - sigma(eAe) - sigma(A/AeA).
```

**Conjecture RS (superadditivity).**  `def(A, e) >= 0` for every
representation-finite `A` and every idempotent `e`.

**Conjecture LM (local monotonicity).**  For idempotents `x <= f` with `x`
primitive, the deletion loss `Delta_x(B) := sigma(B) - sigma(B/BxB)`
satisfies `Delta_x(A) >= Delta_x(fAf)`.

Both are `verified-computationally` on 822 tree monomial algebras (all
idempotents; 47,892 and 142,236 tests) and `open` in general.

## Relation to Conjecture A and to the deletion theorem

1. For primitive `e`, `eAe` is local, so `chi(mod eAe) = 1` (BHK Corollary
   3.6), `sigma(eAe) = 0`, and `def(A, e) = Delta_e(A)`.  Conjecture RS for
   primitive `e` is therefore exactly the deletion theorem
   `sigma(A) >= sigma(A/AeA)` of the covering proof (Claim 21): proved.
2. Iterating the primitive case along `e = e_1 + ... + e_r` gives
   `sigma(A) >= sigma(A/AeA)`, i.e. `chi(mod A) >= chi(mod A/AeA) + r`.
   Conjecture RS replaces `r = n(eAe)` by `chi(mod eAe) >= n(eAe)`; it is
   strictly stronger than Conjecture A's inequality, and specializes to it
   by induction on `n` (delete one vertex at a time; each local algebra has
   magnitude `1`).  Note that magnitude of the whole category is bounded
   below by the sum over vertices of the magnitude of the local algebras
   `e_iAe_i`, each equal to `1`.
3. LM implies RS.  Write `A_j = A/A(e_1+...+e_j)A` and
   `f_j = e_j + ... + e_r`.  Then `f_j A_{j-1} f_j = (eAe)/(eAe)(e_1+...+e_{j-1})(eAe)`,
   because both sides are `f_j A f_j / f_j A (e_1+...+e_{j-1}) A f_j`.  Hence

   ```text
   sigma(A) - sigma(A/AeA) = sum_j Delta_{e_j}(A_{j-1}),
   sigma(eAe)              = sum_j Delta_{e_j}(f_j A_{j-1} f_j),
   ```

   and LM applied to `(A_{j-1}, f_j, e_j)` gives RS termwise.
4. LM is equivalent to monotonicity of the defect under deleting a vertex
   of `f`:

   ```text
   Delta_x(A) - Delta_x(fAf) = def(A, f) - def(A/AxA, f - x).
   ```

   So LM says the defect of `(A, f)` dominates the defect of every
   `(A/AxA, f - x)`, and RS follows by descending to `|f| = 1`.
5. Special biserial algebras.  If `A` is special biserial then `A/AeA` is
   special biserial (quotient of a special biserial bound quiver by
   vertices) and `sigma(A) = 0`, so RS forces `sigma(eAe) = 0`: every
   idempotent subalgebra of a representation-finite special biserial
   algebra should be special biserial.  For string algebras this is a
   direct check (the nonzero paths through an arrow form a single string,
   so `eAe` again satisfies the special biserial conditions); the census
   contains 8,000+ instances.  This is a good first test case for anyone
   attacking RS: it is the statement "`sigma(eAe) <= sigma(A)`" in the
   extreme case `sigma(A) = 0`.

## Where the defect comes from

The census shows `def(A, e) = 0` in about 60 percent of the cases, and the
maximum defect in each family equals the surplus of the hereditary algebra
of that Dynkin type (`2, 3, 5` for `D5, D6, E6`), attained when `eAe` and
`A/AeA` are both special biserial but `A` is hereditary.  For the
hereditary algebra `kQ` of Dynkin type and a full subquiver `e`, both `eAe`
(paths through the deleted vertices become arrows) and `A/AeA` are
hereditary, so the defect is a purely Coxeter-number quantity:

```text
def(kQ, e) = (h_Q - 1) - sum_C (h_C - 1) - sum_D (h_D - 1),
```

summed over the connected components `C` of the valued graph of `eAe` and
`D` of the subquiver on the complement (with `h - 1 = 1` for a point).
For example `E_8` with `e` the complement of the branch vertex, oriented so
that `eAe` has type `E_7`: `29 - 17 - 1 = 11 >= 0`.  In general the
inequality `h_Q - 1 >= sum_C (h_C - 1) + sum_D (h_D - 1)` for Dynkin graphs
is a concrete combinatorial consequence of RS.

## Comparison with magnitude theory

For finite metric spaces and graphs, magnitude is not monotone under
subspaces and not additive under gluing; inclusion--exclusion holds only
under strong (projecting) hypotheses.  RS says that for module categories
of representation-finite algebras the natural "short exact sequence" of
categories is superadditive.  Together with the Drozd--Kirichenko
invariance `chi(mod A) = chi(mod A/soc U)` and the derived non-invariance
recorded by BHK, this gives a first structural picture of how
`chi(mod -)` behaves under the standard constructions.

## Next steps recorded, not started

- Non-tree stratum: incidence algebras of small posets (here `eAe` is the
  incidence algebra of the induced subposet) and trivial extensions of
  Dynkin path algebras (self-injective, non-directed).
- A proof attempt for LM in the directed case through the deletion identity
  `Delta_x = epsilon + c - r`: the intrinsic term `epsilon` of `x` in `fAf`
  is computed in a full subcategory of the strict `tau`-factor of `A`, so a
  comparison of poset widths and boundary arrows is the natural route.
