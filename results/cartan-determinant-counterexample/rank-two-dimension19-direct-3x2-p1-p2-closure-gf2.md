# Dimension-19 direct-`(3,2)` P1/P2 closure over `GF(2)`

Date: 2026-07-24T04:38:48+09:00
Status: verified-computationally

## Result

For split basic algebras over `GF(2)` with repository Cartan matrix

```text
[[4,3],[7,5]]
```

and direct arrow multiplicities `(3,2)`, both

```text
P1=(3,2)|(2,2)|(2,1)|(1,2)|(2,0),
P2=(3,2)|(2,2)|(3,1)|(1,2)|(1,0)
```

have infinite global dimension.

P1 reduces to `9` homogeneous orbits and `9,984` tail-gauge cosets on their
representatives. Exactly `136` realize dimension `19`.

The remaining aligned branch of P2 reduces to `10` homogeneous orbits and
`6,144` tail-gauge cosets. Exactly `192` realize dimension `19`. The
distinct-line P2 branch was closed in the preceding checkpoint.

Every dimension-19 coset in both profiles has an exact same-simple
quadratic top-socle summand in a second syzygy over the algebra or its
opposite. The other projected tails collapse to dimension `17` or `18`.
Thus there is no residual.

This lowers the binary dimension-19 frontier from `24` to `22` profiles and
leaves only P9 within direct `(3,2)`. No arbitrary-field closure is asserted.

## Reproduction

```text
uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-3x2-p1-p2-aligned-gf2.py \
  --output data/cartan-determinant-counterexample/\
rank-two-dimension19-direct-3x2-p1-p2-aligned-closure-gf2.json
```

The verifier performs the full exact census and six bounded QPA dimension
cross-checks. It uses the Python `qpa` binding, distribution
`qpa-rust 0.1.0`, over `GF(2)`, with right modules and left-to-right path
products.

Full mathematical details are in
[`2026-07-24-043848-dimension19-direct-3x2-p1-p2-gf2-closure.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-24-043848-dimension19-direct-3x2-p1-p2-gf2-closure.md).
