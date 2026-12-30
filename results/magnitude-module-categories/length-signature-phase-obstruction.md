# One-mesh length signatures do not determine the tau reserve

Status: `verified-computationally`

Let the underlying `D5` graph have edges

```text
0--2--3--4
   |
   1
```

and compare the hereditary orientations

```text
mask 0: 0->2, 1->2, 2->3, 3->4,
mask 3: 2->0, 2->1, 2->3, 3->4.
```

Over `GF(2)`, exact QPA knitting gives 20 indecomposable right modules for
each orientation.  Both terminal Auslander--Reiten quivers contain a
three-arm mesh with the identical signature

```text
(p,q)                         (0,2)
length(tau X), length(X)      7,5
middle-term length multiset   (3,3,6).
```

In mask 0 the block has types `(02,02,23)` and gaps `(2,0)`, so the shared
mesh occurs immediately before a zero gap.  In mask 3 the block has types
`(00,02,03)` and gaps `(0,2)`, so it occurs immediately after a zero gap.

Any binary one-mesh phase `h` intended to prove interval transport through

```text
d_i >= 1+h_i-h_(i+1)
```

must assign phase zero immediately before a zero gap and phase one
immediately after it.  The identical length signature is therefore forced
to have both values.  No phase determined only by `(p,q)`, the two central
composition lengths, and the multiset of middle-term composition lengths can
work universally.  Every interval inequality succeeds in both examples.

Verifier:

```text
uv run python \
  experiments/magnitude-module-categories/verify_length_signature_phase_obstruction.py \
  --output data/magnitude-module-categories/length-signature-phase-obstruction.json
```

Conventions: QPA Python binding (source-faithful Rust port), right modules,
`GF(2)`, left-to-right path composition, and uncapped knitting.

