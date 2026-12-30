# Dimension-19 direct-`(4,2)` P6 closure over `GF(2)`

Date: 2026-07-24T10:04:57+09:00
Agent: codex, with exact computation by `direct42_p6_repeated_anchors`,
characteristic-free analysis by `direct42_p6_theory`, compact packaging by
`direct42_p6_anchor_audit`, and an independent verifier audit by
`p6_verifier_audit`
Status: verified-computationally over `GF(2)`, with proved/agent
characteristic-free reductions

## Outcome

Let `A` be a split basic algebra over `GF(2)` with repository Cartan matrix

```text
[[4,3],[7,5]]
```

and four arrows `0->1` and two arrows `1->0`. Every algebra in the
radical-layer profile

```text
P6=(4,2)|(2,3)|(3,1)|(1,1)
```

has infinite global dimension. This lowers the binary dimension-19 frontier
from `16` to `15` profiles. The arbitrary-field frontier remains `28`.

The closure combines a characteristic-free tensor trichotomy and explicit
right-module second-syzygy splits with an exact `GF(2)` homogeneous,
tail-gauge, stabilizer, and QPA computation.

## Quotient-dual setup and module convention

Let `X,Y` be the actual arrow spaces from `0` to `1` and from `1` to `0`,
and put

```text
U=X*,  dim U=4,       V=Y*,  dim V=2.
```

The quotient-dual radical layers have

```text
E <= U tensor V,                 dim E=2,
F <= V tensor U,                 dim F=3,
P <= U tensor V tensor U,        dim P=3,
Q=kq <= V tensor U tensor V,
W0=k(a tensor q),                W1=k(q tensor ell),
H5=0.
```

All syzygy statements in this note concern right modules. A computation
labelled `opposite` uses right modules over `A^op`. Paths multiply
left-to-right in QPA.

## Characteristic-free cubic trichotomy

Flatten `q` in `V tensor (U tensor V)`. The incidence

```text
a tensor q in E tensor E,        dim E=2
```

leaves exactly three tensor types over every field:

1. `q=b tensor u tensor c` is pure;
2. `q=b tensor s`, where `s in U tensor V` has tensor rank two;
3. `q in V tensor u tensor V`, with full rank two in the two outer
   `V` factors.

Indeed, if the first flattening rank is one, write `q=b tensor s`; the rank
of `s` is one or two because `dim V=2`. If the first flattening rank is two,
its contraction space is all of `V`. Both middle-cut contraction planes of
`a tensor q` lie in the two-plane `E`, so they equal `E`; hence the common
middle factor is a line and the outer matrix has rank two.

Over `GF(2)` these three types split into the six exact cubic orbits used
below.

## Repeated-pure tail split

In the repeated-pure branch write

```text
q=b tensor u tensor b,
p0=a tensor b tensor u,
p1=u tensor b tensor ell.
```

The two quadratic tails are cosets

```text
tau0 in (U tensor V)/E,
tau1 in (V tensor U)/F.
```

Cubic lifts of the `U` arrows change them by

```text
(tau0,tau1) -> (tau0+phi0 tensor b, tau1+b tensor phi1).
```

The functionals `phi0,phi1` are independent exactly when `p0,p1` are
independent. Cubic lifts of the `V` arrows give the coupled gauge

```text
(tau0,tau1) -> (tau0+a tensor psi, tau1+psi tensor ell).
```

The tensors `p0,p1` are proportional precisely when
`ka=ku=kell`; in particular `a=ell!=u` is an independent case.

Fix `tau0` in an independent case, let `Z` annihilate the left contraction
support of `E+k tau0`, and set

```text
T=F^perp intersect (V tensor Z).
```

If `T` is nonzero, choose a filtered quadratic relation with leading term
in `T`. Its leading coordinates are killed on the right by every arrow.
The possible quartic tail can be represented by a cubic coordinate dual to
`p1` and killed by `p0`, using their independence. The resulting nonzero
top vector is killed by the radical, and the top functional retracts it:

```text
S1 | Omega_A^2(S1).
```

For the all-equal anchor the two `U`-arrow gauges are coupled. For an actual
tail assignment let `K0,K1` be the exact tail-free quadratic kernels and put

```text
Z={z : z tensor V <= K0},
T_actual=K1 intersect (V tensor Z).
```

Then `T_actual!=0` gives the same right-module split. Membership in `K1`
removes the quartic tail, so this criterion does not use a false independent
gauge.

When `a` is not proportional to `u`, normalizing

```text
E=span(a,u) tensor b,       tau0=t tensor c
```

shows that the split fails only in a transverse four-vector incidence. In
particular, the anchors `a=ell!=u` and the three-distinct-line coplanar
anchor split for every tail over every field. These results are
`proved/agent`; they do not close all of P6 over an arbitrary field.

## Exact homogeneous and tail census over `GF(2)`

The six cubic orbits contain

```text
6,668,865 raw homogeneous flags,
      632 homogeneous arrow-change orbits,
   65,176 pre-stabilizer tail-gauge cosets.
```

Every flag has eleven raw quadratic-to-quartic tail coordinates. There are
no cubic-to-quintic tails because `H5=0`.

The five nonrepeated cubic orbits contribute

```text
383,670 raw homogeneous flags,
     47 homogeneous orbits,
  1,752 tail-gauge cosets.
```

Their exact exclusive screen is

| Certificate | Gauge cosets |
| --- | ---: |
| path-length graded | `47` |
| other positive weight | `789` |
| quadratic top-socle | `877` |
| residual | `39` |

Exact homogeneous-stabilizer saturation puts nineteen of the residual
cosets in three mixed orbits containing screened representatives. Seven
wholly residual orbits cover the remaining twenty residual cosets and have
raw flag-tail weight `27,095,040`.

The repeated-pure cubic orbit contributes

```text
6,285,195 raw homogeneous flags,
      585 homogeneous orbits,
   63,424 tail-gauge cosets.
```

The characteristic-free split partitions these as

```text
five independent anchors: 28,480 = 25,288 split + 3,192 residual,
all-equal anchor:          34,944 = 25,392 split + 9,552 residual,
total:                     63,424 = 50,680 split +12,744 residual.
```

On the `12,744` theory residuals, the exact cheap screen gives

| Certificate | Gauge cosets |
| --- | ---: |
| path-length graded | `3` |
| other positive weight | `7,374` |
| quadratic top-socle | `1,899` |
| residual | `3,468` |

The `3,468` residual cosets occur in `211` homogeneous rows. Stabilizer
saturation gives `609` mixed orbits, excluding `1,888` residual cosets
through screened partners, and `435` wholly residual orbits covering the
remaining `1,580` cosets. An independent direct-action replay checked all
`211` row actions and their raw weight `691,891,200`.

Combining the two cubic families gives the exact partition

```text
65,176 tail-gauge cosets
 = 50,680 characteristic-free T splits
 +     50 path-length gradings
 +  8,163 other positive weights
 +  2,776 quadratic top-socle obstructions
 +  3,507 basis-dependent residuals.
```

The residuals meet `612` mixed stabilizer orbits and `442` wholly residual
orbits. The latter cover `1,600` residual cosets and raw flag-tail weight
`718,986,240`.

## QPA closure

Every one of the `442` wholly residual representatives was reconstructed
through the `qpa` Python binding, distribution `qpa-rust 0.1.0`, over
`GF(2)`. Each quotient is admissible, has dimension `19`, Loewy length `5`,
radical profile P6, QPA Cartan matrix `[[4,7],[3,5]]`, and repository Cartan
transpose `[[4,3],[7,5]]`.

The exclusive witness distribution is

| Witness | Direct | Opposite | Total |
| --- | ---: | ---: | ---: |
| root-simple syzygy cycle | `360` | `17` | `377` |
| indecomposable syzygy-summand cycle | `65` | `0` | `65` |
| **total** | **`425`** | **`17`** | **`442`** |

Both simple orientations were tested through depth four. The generic
indecomposable search, invoked only for the remaining `65`, used
`max_nodes=max_expansions=64`; every invocation returned a cycle whose
access and cycle edges were rechecked as direct summands. A successful
cycle, not exhaustion of the search bound, is the certificate.

The compact verifier passed all `442` records in `199.37` seconds. It
reconstructs each relation presentation and QPA quotient, checks structural
invariants, and deterministically replays every selected syzygy witness. It
also checks that the compact category and stabilizer records are disjoint,
exhaustive, and have the stated counts and weights.

The broad census programs, rather than the compact verifier, are the
evidence for the screen predicates and homogeneous-stabilizer actions. The
verifier does not independently recompute those two large classifications;
its boundary is compact integrity/linkage plus full structural and QPA
replay.

## Reproduction

The promoted programs under
`experiments/cartan-determinant-counterexample/` reproduce the homogeneous,
tail, stabilizer, and QPA stages. A fresh run may place intermediate files
under `.research-scratch/`; the compactor accepts every intermediate path
explicitly and writes the four canonical artifacts under `data/`.

The final compact verification from the repository root is:

```text
uv run python tools/research_preflight.py --profile qpa

RAYON_NUM_THREADS=1 uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-4x2-p6-cycles-gf2.py

uv run python -m unittest tests.test_syzygy_cycles_qpa
```

The exact discovery stages are the following promoted programs, in order:

```text
rank-two-dimension19-direct-4x2-p6-homogeneous-gf2.py
rank-two-dimension19-direct-4x2-p6-repeated-homogeneous-gf2.py
rank-two-dimension19-direct-4x2-p6-repeated-five-anchor-split-gf2.py
rank-two-dimension19-direct-4x2-p6-repeated-uu-split-gf2.py
rank-two-dimension19-direct-4x2-p6-nonrepeated-tail-screen-gf2.py
rank-two-dimension19-direct-4x2-p6-repeated-tail-screen-gf2.py
rank-two-dimension19-direct-4x2-p6-nonrepeated-stabilizer-gf2.py
rank-two-dimension19-direct-4x2-p6-repeated-stabilizer-gf2.py
rank-two-dimension19-direct-4x2-p6-nonrepeated-qpa-gf2.py
rank-two-dimension19-direct-4x2-p6-repeated-qpa-gf2.py --all
rank-two-dimension19-direct-4x2-p6-compact-artifacts-gf2.py
```

Each has a required output path and explicit upstream input paths; the
canonical compact artifacts record the complete promoted generator list and
source conventions. The main exact stage timings were `127.89` seconds for
the nonrepeated homogeneous quotient, `328.20+88.77` seconds for the
repeated homogeneous quotients, `62.29+205.88` seconds for the two residual
screens, `16.01+176.61` seconds for stabilizer saturation, and
`6.03+147.80` seconds for the broad QPA stages. No hash is required.

## Canonical implications

- Close direct-`(4,2)` P6 over `GF(2)`.
- Record the characteristic-free cubic trichotomy and corrected right-module
  repeated-pure tail splits.
- Set the binary dimension-19 frontier to `15` profiles.
- Keep the arbitrary-field dimension-19 frontier at `28` profiles.
- Under the new owner strategy, do not require another complete
  infinite-global-dimension closure before advancing: begin the bounded
  `gldim <= 3` audit and reuse this package as permanent exclusion evidence.
