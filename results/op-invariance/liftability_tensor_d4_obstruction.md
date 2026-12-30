# Hereditary D4 pointwise-liftability obstruction

Date: 2026-07-16T14:51:38+09:00

## Scope and conventions

The fixed smaller algebra is the inward hereditary `A3` algebra

```text
B=k(0 -> 1 <- 2)
```

in the right-module convention.  Indecomposables are ordered
`(P0,P1,P2,I0,I1,I2)`, and `H[X,Y]=dim Hom_B(X,Y)`.  The one-point extension
`A=B[P1]` is the inward hereditary `D4` algebra.  This is one targeted real
control, not an indecomposable-count sweep.

## Command

Run from the repository root:

```text
uv run python experiments/op-invariance/liftability_tensor_d4_obstruction.py \
  --output data/op-invariance/liftability_tensor_d4_obstruction.json
```

## Verified certificate

The script verifies `HK=KH=I`, the AR mesh

```text
0 -> P1 -> P0 direct-sum P2 -> I1 -> 0,
```

and the Q liftability profile

```text
dim rad_B(X,I1) = (1,1,1,0,0,0).
```

Its pointwise dual has the minimal covariant-coordinate resolution

```text
0 -> Hom_B(I0 direct-sum I2,-)
  -> Hom_B(I1,-)
  -> Hom_B(P1,-)
  -> D rad_B(-,I1) -> 0.
```

The Euler profile of this resolution is again `(1,1,1,0,0,0)`.  The script
also verifies the two Hom facts used in the exact naturality obstruction:
`P1` is the only indecomposable mapping nontrivially to `P1`, while
`Hom_B(P1,I1)=k`.  Consequently a functor nonzero at `P1` and zero at `I1`
cannot embed into any representable `Hom_B(M,-)`.  In particular
`D rad_B(-,I1)` cannot be an S liftability image functor.

Finally, the certificate records the one-point-extension realization

```text
P_a=(k,P1,id),
Y=(k,P0 direct-sum P2,alpha),
0 -> P_a -> Y -> i(I1) -> 0,
```

whose restriction is the displayed `A3` AR sequence.  Thus the obstruction
occurs at the full-hammock interface of the representation-directed
hereditary `D4` algebra.

Machine-readable output:
`data/op-invariance/liftability_tensor_d4_obstruction.json`.
