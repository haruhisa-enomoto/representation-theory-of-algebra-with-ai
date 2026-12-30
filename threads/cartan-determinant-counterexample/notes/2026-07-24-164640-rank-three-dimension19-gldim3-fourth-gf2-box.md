# Fourth rank-three dimension-19 binary profile box

Date: 2026-07-24T16:46:40+09:00
Agent: codex, with independent language and overlap audit by
`rank2_g4_theory`
Status: verified-computationally

## Result

The next measured seven-arrow profile after Claim 97 is

```text
C=[[1,1,2],[3,2,4],[2,1,3]],
R=[[0,1,1],[1,0,1],[1,2,0]],

H_1=[[0,1,1],[1,0,2],[1,1,0]],
H_2=[[0,0,1],[2,1,1],[1,0,2]],
H_3=[[0,0,0],[0,0,1],[0,0,0]].
```

The arrow matrix is source-by-target and every radical-layer matrix is
target-by-source.

For fixed labeled arrows and length-left-lex order, the exact completely
reduced presentation universe is

```text
46 factorial normal languages,
68,160 raw GF(2) tail assignments,
62,316 overlap failures,
5,844 valid dimension-19 quotients.
```

Every valid quotient has a nonzero fourth syzygy of a QPA right simple. The
first-witness distribution has `40` dimension vectors in vertex order
`(v0,v1,v2)`, with total multiplicity `5,844`. There is no within-bound
coefficient vector.

If the left global dimension were at most three, it would be finite and
equal the finite right global dimension. The nonzero right fourth syzygy is
therefore a contradiction. Every algebra in this fixed profile over
`GF(2)` has

```text
gldim(A)>3.
```

This proves only a bounded, field- and profile-specific exclusion. It does
not prove infinite global dimension or close the other dimension-19
profiles.

## Execution and checks

The run used the maintained generic factorial-language, reduced-overlap, and
QPA-construction API from `lib/cartan_search`, followed by
`bounded_right_global_dimension(...,bound=3)`. QPA was the `qpa-rust`
Python package `0.1.0`, over `GF(2)`, with left-to-right path products and
right modules.

The `46` languages were processed as separate atomic checkpoints. Every
checkpoint checked overlap validity, QPA admissibility, dimension, Cartan
matrix, and the bounded resolution. The aggregate verifier confirms

```text
sum(per-language raw)=68,160,
sum(per-language valid)=5,844,
sum(Omega^4 witness multiplicities)=5,844.
```

An independent numerical critical-pair reducer reproduced all `46`
per-language raw/valid pairs and the aggregate overlap counts without
importing the maintained symbolic ANF implementation. A stratified
16-presentation QPA timing sample exceeded the bound throughout; the
remaining homology calculations rely on the maintained exhaustive QPA run.

The complete record and direct reproduction command are in
[`rank-three-dimension19-arrow7-gldim3-gf2-next-68160.md`](../../../results/cartan-determinant-counterexample/rank-three-dimension19-arrow7-gldim3-gf2-next-68160.md).

## Canonical implications

- Close the fourth nonempty seven-arrow dimension-19 profile over `GF(2)`.
- Retain `136` numerical profile orbits in the current binary frontier.
- Measure the `177,723`-assignment profile before launching it.
