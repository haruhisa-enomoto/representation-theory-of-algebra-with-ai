# APR defect: boundary/mixed compensation at radical-square-zero A3

Date: 2026-07-11T19:06:58+09:00

Command: `bash tools/uv-run python experiments/op-invariance/apr_defect_rad2_symbolic.py`

Scope: the hand-certified radical-square-zero A3 APR step and one formal six-element Horn perturbation.  The common sector is `['b', 'c', 'd', 'p']`;
`s` is the deleted simple projective, `e` the new APR simple, and `m` the
unique mixed indecomposable.  Rules are unary Horn implications
`premise => target`.

The source has

```text
Fac: p=>c, b=>d;       Sub: p=>d, b=>s.
```

The APR target has

```text
Fac: p=>m=>c, d=>e;    Sub: p=>d=>b, m=>e.
```

The exact profiles are

```text
R_Q(A)=R_S(A)=[1, 3, 5, 5, 3, 1]
R_Q(B)=R_S(B)=[1, 3, 5, 6, 5, 3, 1].
```

Refine rank by `x` on the four common objects and by `t` on the exceptional
objects.  The signed densities are

```text
D_A(x,t) = x(x-t)(x^2+x+1),
D_B(x,t) = (t-x)(x+1)^2(tx-t+x).
```

They are not equal pointwise, although both vanish on the diagonal `t=x`.
Deleting `m` intrinsically from the two target closure systems leaves the
visible boundary skeleton

```text
Fac: p=>c, d=>e;        Sub: p=>d=>b.
```

On diagonal specialization its boundary/internal anomaly relative to `A` is

```text
q^2 + q^3,
```

while lifting through the mixed coordinate contributes exactly

```text
-q^2 - q^3.
```

They cancel.  The full bivariate anomaly is nonzero and factors as

```text
(t-x)(tx^3+tx^2-tx-t+2x^3+3x^2+2x).
```

Finally, retain the visible skeleton and the torsion-pair rules `m=>c` and
`m=>e`, but delete only the ambient mixed quotient `p=>m`.  This formal pair
of poset-closure convex geometries has

```text
R_Q=[1, 3, 6, 8, 7, 4, 1],
R_S=[1, 3, 5, 6, 5, 3, 1],
R_Q-R_S=q^2(1+q)(1+q+q^2).
```

This last object is deliberately not claimed to be a module category.  It is
a logic-independence witness: the source defect, visible APR boundary
skeleton, and abstract mixed torsion sequence do not determine the target
defect; the actual ambient rule into the mixed object is load-bearing.
