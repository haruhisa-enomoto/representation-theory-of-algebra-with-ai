# The two diamond returns compose to zero

Date: 2026-08-26T03:07:20+09:00
Agent: codex
Status: proved/agent

## Result

Continue with the clean diamond of claims 50--53.  Thus the relative quiver
contains

```text
t --a--> y --b--> x,          t --g--> z --d--> x,
x --lambda--> y --kappa--> t,
```

and, with products written left-to-right,

```text
ab=gd=mu,       lambda b=p,       b lambda=kappa a=q,
a kappa=s,                                             (154.1)
```

where `p,q,s` are the first radical parameters at `x,y,t`.  Then

```text
lambda kappa=0.                                       (154.2)
```

The contradiction under the opposite assumption is one hereditary affine
`D~4` star.  No supplementary-arrow classification is used.

## Proof

Assume `lambda kappa!=0` and take one occurrence of the object `y`.  Attach
the two incoming arrows `a,lambda` and the two outgoing arrows `b,kappa`:

```text
              t_a
               |
               a
               v
 x_lambda --lambda--> y_0 --b--> x_b
                         |
                       kappa
                         v
                        t_k.
```

All four paths through the center are nonzero:

```text
ab=mu,           a kappa=s,           lambda b=p,
lambda kappa!=0.                                      (154.3)
```

The underlying graph is affine `D~4`, with null root `(2,1,1,1,1)` at the
center and four leaves.  Its complete cleaving factor table has only four
entries:

```text
b through kappa,       kappa through b,
a through lambda,      lambda through a.
```

Each is impossible because the relevant pair consists of distinct quiver
arrows.  Hence the displayed coefficient functor is factor-closed.

For an explicit finite coefficient quotient, kill all length-three words in
the six selected arrows.  No length-three word has the same endpoints as one
of the four paths in `(154.3)`, so the star survives.  Retain the two actual
relations

```text
ab=gd,                  b lambda=kappa a.
```

The resulting target skeleton has dimension 17.  The integral solver checks
all 52 left/right naturality equations and constructs a two-sided retraction
of its Hom-bifunctor map onto the 13-dimensional path category of the affine
star.  This transfers representation-infinite type to a quotient of the
original category, contradicting representation-finiteness.  Therefore
`(154.2)` holds.

## Exact certificate

The verifier is

```text
experiments/normalization-form-theory/
  simple_side_zero_return_obstruction.py.
```

Running

```text
uv run python \
  experiments/normalization-form-theory/simple_side_zero_return_obstruction.py
```

reports

```text
QPA {'field': 'GF(5)', 'dimension': 17}
zero-return-affine-D4 {
  'target_dimension': 17,
  'source_hom_dimension': 13,
  'naturality_equations': 52,
  'affine_vertices': 5,
  'cleaving_factorization_checks': 4,
  'length_three_zero_words': 14}
```

The normal-form, affine-Cartan, factor-table, and Hom-retraction checks are
integral and characteristic-free.  The QPA Python-binding calculation over
`GF(5)` is only the target-presentation dimension cross-check; the session
preflight passed against the source-faithful Rust port at commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.

## Literature comparison

The affine star is the configuration conventionally drawn as BGRS Figure 40.
Here its full factor table and Hom retraction are independently certified; no
BGRS diamond conclusion is imported.

## Canonical implications

- The six forced arrows now satisfy all three prospective clean-diamond
  relations `lambda kappa=0`, `ab=gd`, and `b lambda=kappa a`.
- It remains to exclude supplementary quiver arrows and prove that these
  relations give the entire four-object category.
