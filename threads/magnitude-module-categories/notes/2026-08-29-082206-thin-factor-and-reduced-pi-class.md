# Thin one-socle factors and the reduced projective--injective class

Date: 2026-08-29T08:22:06+09:00

Agent: Codex (GPT-5.6)

## Scope

Keep the one-socle setup of Claims 22--24.  Thus `A` is a basic
representation-finite bound path algebra over an algebraically closed field,
`0 != w in rad A` spans a one-dimensional two-sided ideal, `B=A/(w)`, and

```text
Q=(A-mod)/[B-mod],                F(X)=Xw,
d_X=dim_k F(X),                   z=d-1_D.
```

Write `P=P_i` and `I=I_j` for the objects representing and corepresenting
`F`, let `K_D` be the mesh matrix of `Q`, and put

```text
q=1_D^T K_D 1_D.
```

This note closes the generalized-excess part of Claim 23 when `d` is thin
and gives an intrinsic module-theoretic meaning to the vector `z` in the
general case.  It uses no covering or finite-hammock theory.

## 1. The faithful functor is projective--injective

Regard covariant finite-dimensional functors on `Q` as modules over a basic
algebra of `Q`.  Representability and corepresentability give

```text
F = Q(P,-) ~= D Q(-,I).
```

Consequently `F` is both projective and injective.  Faithfulness gives
`End_Q(P)=k=End_Q(I)`, so `F` is indecomposable, with simple top `S_P` and
simple socle `S_I`.

For every indecomposable `X`, evaluation at `X` is exact on the functor
category.  A simple covariant functor `S_Y` evaluates to zero at `X` unless
`X=Y`, and `S_X(X)=k`.  Hence the Jordan--Holder multiplicity of `S_X` in
`F` is

```text
[F:S_X]=dim_k F(X)=d_X.                                  (1)
```

If `T_D=direct_sum_(X in D) S_X`, then in the Grothendieck group

```text
[F]-[T_D]=sum_(X in D)(d_X-1)[S_X].                      (2)
```

Thus `z=d-1_D` is the reduced composition-multiplicity vector of one
canonical sincere projective--injective module; it is not an arbitrary
positive vector.  Since `F` is projective--injective, has one-dimensional
endomorphism ring, and has simple top and socle,

```text
<F-T_D,F-T_D>_Q=q-1=z^T K_D z.                           (3)
```

Equation `(3)` recovers Claim 23's quadratic identity homologically.  It
does not assert that `T_D` is a submodule or quotient of `F`.  Producing a
coherent copy of one occurrence of every simple is exactly the global issue
which the rank-one frames of Claim 24 do not settle line by line.

## 2. Thin factors have zero generalized excess

Assume now that `d_X=1` for every `X in D`.  Claim 24 says that the whole
category `Q` is the incidence category of a finite bounded poset, with least
element `P` and greatest element `I`.  Its Hom matrix is the zeta matrix and
`K_D` is the Mobius matrix.  For every `X`, Mobius inversion gives

```text
sum_(Y: X<=Y) mu(X,Y)=[X=I].                            (4)
```

Summing `(4)` over `X` yields

```text
q=sum_(X<=Y)mu(X,Y)=1.                                  (5)
```

Here `z=0`, and every relative projective and relative injective has
`d=1`.  Therefore Claim 23 specializes to

```text
e^+(Q,d)=e^-(Q,d)=0,
q-a=q-b=0.                                              (6)
```

In particular, for a thin one-socle factor the entire quotient drop is the
correction-side Hall difference:

```text
Delta_w=sigma_w-a=sigma_w-b.                            (7)
```

Thus the generalized hammock-excess problem is completely absent in the
thin case.  Boundary dominance remains necessary; `(5)` alone does not prove
`Delta_w>=0`.

## 3. Why global positivity of an augmented form cannot prove the thick case

Let `c` be the indicator vector of the relative projectives and consider

```text
Qtilde(t,x)=t^2-t c^T x+x^T K_D x.                      (8)
```

Claims 23 and `(3)` give

```text
Qtilde(1,z)=e^+(Q,d)+1.                                 (9)
```

It is therefore tempting to prove the generalized excess by showing that
`Qtilde` is weakly positive on the nonnegative orthant.  That strengthening
is false in the smallest mixed control.  Take

```text
A=kQ/rad^2,
Q:  x:1->1,  d:2->1,  e:3->1,
w=x.
```

For its one-socle factor, the stored exact AR data have five objects, five
internal arrows, one internal mesh, and four relative projectives.  Hence

```text
q=5-5+1=1,                    c^T 1_D=4,
Qtilde(1,1_D)=1-4+1=-2.                               (10)
```

The factor is thin, so its target vector is `z=0` and `(9)` still has value
one.  Formula `(10)` refutes only the global weak-positivity shortcut: any
quadratic-form proof must use the special reduced class `[F]-[T_D]`, not
positivity at arbitrary nonnegative vectors.  The exact factor data are in
`.research-scratch/magnitude-module-categories/claude-layer-hammock/factor_tau_diagnostic.json`
under `loop_rad2_D4`, `w=x`.

## 4. Remaining target

For thin factors, prove the single Hall-dominance sign in `(7)`.  For thick
factors, a proof must additionally compare the relative-projective excess
with the self-Euler characteristic in `(3)`:

```text
sum_(R in Proj Q)(d_R-1) <= <F-T_D,F-T_D>_Q.
```

The rank-one frames supply one representative of every line in `F(X)`, but
their `B`-ended two-extension classes must be retained to make those local
lines coherent across radical layers.  Neither a superlevel decomposition
nor a generic positivity theorem for `(8)` retains that information.

## Canonical implications

- Record the sincere projective--injective interpretation `(1)`--`(3)` of
  the reduced vector `d-1_D`.
- Close both generalized-excess signs in the thin case by `(5)`--`(6)`;
  leave the correction-side boundary dominance open.
- Exclude weak positivity of the augmented form `(8)` as a general proof
  mechanism, while retaining its evaluation `(9)` at the distinguished
  reduced class.
