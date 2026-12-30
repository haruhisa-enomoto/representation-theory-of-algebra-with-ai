# Source-only certificate for the weighted 48-dimensional ADR repair

Date: 2026-10-24T06:26:55+09:00
Agent: /root/graded_realization (construction); /root (promoted verification)
Status: verified-computationally for the stated GF(2) calculation; the
rank-preservation implication is proved/agent. Not independently audited
or owner-checked.

For R=GF(2)<x,y>/(x^2,y^3,yx-xy^2) and A=ADR(R), the verifier constructs
four minimal source projective resolutions and a positive multiplicative
filtration under which all four remain exact after associated grading.
The resulting simple projective dimensions are 1,2,3,4. Thus the graded
algebra has global dimension four and the same Cartan matrix as A.
The [proof note](../../threads/cartan-determinant-proof/notes/2026-10-24-062655-explicit-source-weights-and-rank-minors-for-the-adr-repair.md) gives the shifted projective terms,
actual differential matrices, and the general filtered-top criterion.

## Exact scope and certificate

The known repaired filtration guided the choice of weights and path
representatives. Verification constructs only A, its multiplication and
its modules; it neither constructs nor assumes a finite resolution over
the target. This separates the provenance of the chosen candidate from
the data needed to certify it. There is no general ADR or field-wide CDC
claim, and no extension of this finite calculation beyond GF(2).

The forty-eight explicit paths form a weighted Peirce basis. Their
arrow weights are (1,2,2,2,2,2,5,3), with maximum basis weight thirteen.
Every nonzero structure coefficient has output weight at least the sum
of input weights. Exactly nineteen terms have strict inequality.
The augmented differentials have surviving maximal-rank minors of
zero total weight gap and determinant one in GF(2).

| Check | Exact count |
|---|---:|
| Source basis products | 2304 |
| Nonzero products | 231 |
| Simple source resolutions | 4 |
| Projective terms and augmented rank witnesses | 14 |
| Adapted cover-coordinate isomorphisms | 10 |
| Nonzero-kernel short-exact-sequence checks | 10 |
| Terminal isomorphism and two-term homology checks | 4 |

Ranks, starting with the augmentation, are (1,14), (1,13,14),
(1,11,25,14), and (1,6,18,25,14), respectively. The JSON includes the
weighted basis, source presentation and Cartan matrix, source module and
map matrices, selected minor indices, weights, determinants, and the ten
coordinate isomorphisms to the standard projective covers.

All algebra, module and scalar-space operations use the source-faithful
QPA API through qpa-rust 0.2.1. Scalar ranks and minors use
ComplementInFullRowSpace; no floating-point or alternate elimination
routine is used. Nonzero kernels use the ordinary QPA exact-sequence
check. For zero kernels the retained API workaround checks that the
cover is an isomorphism and its two-term complex has zero homology.

## Reproduction and retained output

The qpa preflight and promoted run passed with Python 3.12. Reproduce:

```bash
uv run python tools/research_preflight.py --profile qpa
timeout --signal=TERM --kill-after=5s 180s uv run python \
  experiments/cartan-determinant-proof/verify_source_weight_construction.py \
  --certificate data/cartan-determinant-proof/source-weight-construction/certificate-GF2.json
```

The [self-contained verifier](../../experiments/cartan-determinant-proof/verify_source_weight_construction.py)
imports no experiment and defaults to disposable scratch output unless
the output path is selected. It imposes a 180-second wall guard and a
1536-MiB address-space limit. The promoted run took
0.14052102700225078 seconds, with peak RSS 41,800 KiB. Runtime metadata
varies on regeneration.

The local, untracked output is
`data/cartan-determinant-proof/source-weight-construction/certificate-GF2.json`,
494,884 bytes, SHA-256
`6b21e7dbfcf236248d303288b2bb67feffcb689802d21494d911f429c2092131`.
This is the sole data output of the present construction checkpoint.
