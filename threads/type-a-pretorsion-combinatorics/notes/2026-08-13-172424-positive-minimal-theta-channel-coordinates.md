# Positive channel coordinates for minimal theta decorations

Date: 2026-08-13T17:24:24+09:00
Agent: codex
Type: exact computation and conjectural finite-state mechanism
Strand: QNEG
Campaign: rational genus-one terrain series

## Summary

The smallest cyclic terrain cores reveal a positive coordinate system behind
Claim 36's signed rational expressions.  Put

```text
W=1/(1-2B),                 Z=B^2 W,
B=x/(1-2B).
```

Here `W` is the generating series of an arbitrary word of `L/R`-coloured
outer-tree pieces.  The factor `Z` is a prospective *triangle channel*: two
mandatory outer-tree pieces followed by an arbitrary such word.

Let `D_H(x)` count bridge decorations of a fixed ordered core `H`, by the
number of off-core vertices, with the endpoints of `H` retained as the
ambient endpoints.  Exact canonical leaf growth verifies the following
candidate formulas:

```text
triangle core:                  D_H=W^3(1+Z),

K_4-e, deleted diagonal:        D_H=W^5(1+Z)^2,
K_4-e, deleted boundary edge:   D_H=W^5(1+2Z).       (1)
```

The triangle formula is verified for `0<=m<=8` off-core vertices.  Each
four-vertex formula is verified for `0<=m<=7`.  Formulas (1) are still
`open` in all ranks: the computation does not prove the uniqueness and
reversibility of the proposed channel normal form.

## 1. Exact profiles

For the unique ordered triangle core, the verified profile is

```text
m:       0       1       2       3        4         5
count:   1       6      37     236     1548     10384

m:       6         7          8
count: 70928    491712    3451136.
```

There are two four-vertex theta cores of each ordered type.  Dividing the
recorded aggregate counts by two gives the per-core profiles

```text
m                         0    1    2    3     4      5       6        7
boundary-edge deletion    1   10   82  632  4752  35360  262080  1940992
diagonal deletion         1   10   82  632  4753  35382  262388  1944512.
```

Thus the two ordered types first separate at four off-core vertices.  This
is exactly the first size at which two channels, each requiring two initial
`B`-pieces, can be simultaneously occupied.

Using `W=(1-2B)^(-1)`, the positive forms in (1) are algebraically
equivalent to

```text
D_diagonal=(1-B)^4/(1-2B)^7,
D_boundary=((1-B)^4-B^4)/(1-2B)^7.                 (2)
```

Indeed `1+Z=(1-B)^2/(1-2B)`.  The difference between the two types is

```text
D_diagonal-D_boundary=B^4/(1-2B)^7=W^5 Z^2.        (3)
```

Equation (3) turns the negative term in (2) into a positive, localized
compatibility obstruction.

## 2. Prospective channel normal form

The maximum-neighbor decomposition of Claim 29 makes the factors in (1)
geometrically natural.

- An ordered triangle has three core edges.  Bridge pieces locally supported
  by one edge should form one arbitrary binary word, giving `W^3`.
- There is one additional way for two bridge pieces to interlace across the
  triangle.  The first two pieces are mandatory and their crossing is
  completed by the outer triangle edge; subsequent nested pieces form an
  arbitrary binary word.  This gives the optional factor `1+Z`.
- A four-vertex theta core is two ordered triangles sharing one edge.  Hence
  it has five distinct edge words and two prospective triangle channels.
- When the missing edge is diagonal, the two channels are nested compatibly,
  giving `(1+Z)^2`.  When the missing edge is a boundary edge, simultaneous
  activation creates an unsupported crossing whose outer completion is the
  missing boundary edge.  Hence at most one channel is active, giving
  `1+2Z`.

At minimal size, the exceptional triangle channel has root-colour word

```text
0*, 2, 0, 1*, 2*.
```

Its two bridge edges cross and are completed by the triangle edge joining
the outer core vertices.  This is the unique extra triangle decoration at
`m=2` beyond the three independent edge-word contribution.

What remains unproved is the all-rank normal-form lemma: every bridge
decoration must admit a unique decomposition into the edge words and the
listed triangle channels, and the displayed compatibility condition must be
the only interaction between the two channels.  Establishing that lemma by
a confluent run-peeling argument would prove (1), not merely rederive its
coefficients.

## 3. Relation to the full genus-one conjecture

Every theta core is a subdivision of a four-vertex theta scheme.  Formula
(1) therefore identifies the correct local states for a scan of Claim 32's
ordered path templates:

```text
ordinary edge word, inactive triangle channel, active triangle channel.
```

Core subdivisions can partially fill a channel's mandatory pair, so the
larger-core scan cannot be replaced by simply multiplying the minimal-core
formula.  It is nevertheless now a finite-state problem with a concrete
compatibility event, rather than an unexplained denominator fit.  The next
proof step is to formulate the run-peeling normal form for a subdivided
theta path and then sum the finite template table.

## 4. Exact verification

The Rust verifier grows every decoration by reversing deletion of the
smallest off-core leaf.  It checks the positive formulas in `W,Z` directly,
not by comparing only their signed rational rewrites.  The complete run
through ambient size `11` verifies the triangle through `m=8` and both
four-vertex theta types through `m=7` while retaining the previously
certified full genus-one rows.

The command is

```text
rustc -O \
  experiments/type-a-pretorsion-combinatorics/terrain_genus_one_series.rs \
  -o /tmp/terrain_genus_one_series

/tmp/terrain_genus_one_series \
  --through 11 \
  --output-json \
  data/type-a-pretorsion-combinatorics/terrain_genus_one_series_v1.json
```

The machine-readable output and scope are summarized in
`results/type-a-pretorsion-combinatorics/terrain_genus_one_series_v1.md`.

## Canonical implications

- Retain the full rational genus-one formula as `open`.
- Record `W` and `Z` as the active positive channel coordinates.
- Replace the vague four-side heuristic by the edge-word/triangle-channel
  normal-form problem, with the boundary-core simultaneous-channel
  obstruction as the first exact discriminator.
