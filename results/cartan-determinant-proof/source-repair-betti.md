# The successful 48-dimensional image repair preserves every simple Betti number

Date: 2026-10-24T05:57:33+09:00
Constructing agent: /root/graded_realization; promoted verification: /root.
Status: verified-computationally over GF(2) for the tables; the final
filtered-lifting consequence is proved/agent using Claim 81. No independent
proof audit or owner check.

For the actual source A=ADR(R), where

    R=GF(2)<x,y>/(x^2,y^3,yx-xy^2),

and the repaired corner D15=B15^op, all minimal simple projective Betti
multiplicities agree. In particular the successful repair requires no
contractible projective disks in the source resolutions. This is stronger
than the previously known equality of the four projective dimensions.

## Exact tables

Use QPA right modules and the original common labels P0,P1,P2,P3 and
S0,S1,S2,S3. The presentation vertices of D15 are in reverse order.
The projective terms below are listed from degree zero upwards; the same
table holds for both algebras.

| Simple | Degree 0 | Degree 1 | Degree 2 | Degree 3 | Degree 4 |
|---|---|---|---|---|---|
| S0 | P0 | P1 | 0 | 0 | 0 |
| S1 | P1 | P0 + P2 | P1 | 0 | 0 |
| S2 | P2 | P0 + P1 + P3 | P0 + 2P2 | P1 | 0 |
| S3 | P3 | 2P2 | P0 + P1 + 2P3 | P0 + 2P2 | P1 |

Entries P0,...,P3 denote the four indecomposable projectives. Thus the simple
projective dimensions are 1,2,3,4 on both sides.

With the [cancellation convention](../../threads/cartan-determinant-proof/notes/2026-10-24-055733-stabilized-source-resolutions-and-rees-cancellations.md) supplied by /root,

    beta_D15(n)=beta_A(n)+gamma_n+gamma_(n+1),

where gamma_n is the multiplicity vector of contractible disks in degrees
n and n-1, gamma_1=0 and the recursion gives

    gamma_n=0 for every n and all four simples.

The script checks this entrywise, including terminal zero conditions.
It also checks the ordinary Euler identities against the common Cartan
matrix.

## What the result does and does not imply

By Claim 81's strict lifting theorem, the finite minimal D15-resolution
of each simple lifts to a finite strict projective resolution over the
source equipped with its repaired filtration. Its projective terms have
exactly the multiplicities in the table. Since these already equal the
minimal A-resolution multiplicities, there are no contractible summands
to cancel; the lifted source resolution is itself minimal.

Consequently the repaired filtration does admit simultaneous strict
minimal source resolutions, after the appropriate A-linear identifications
of their projective summands. The unchanged-Betti version of the source-
minor criterion can therefore apply to this actual repair, with an adapted
algebra basis and suitable projective-generator coordinates. It is not
necessary to stabilize the source complexes in this example.

This calculation does not provide those filtered coordinate changes or
solve the weight/minor system for the particular matrices selected by QPA.
It does not extend the Betti assertion to other fields: the existing
characteristic-two extension argument for the repaired algebra is a separate
input, and is not used to enlarge this finite computation's stated scope.
Claim 74's good targets of global dimension three from a source of global
dimension two still show that stabilization is needed for some other fixed
filtrations.

## Inputs, engine operations, and reproduction

The source is reconstructed directly by QPA's ADR operation on the displayed
six-dimensional quotient R. The target is reconstructed from its certified
eight-arrow bound-quiver presentation. The identification of that presentation
with the repaired corner is the previously established input

[the certified repair](../../threads/cartan-determinant-proof/notes/2026-10-24-042812-one-projective-map-image-repairs-the-graded-corner.md).

The comparison does not rebuild the 15-object category or independently
audit that identification. No experiments program is imported as a library.

All projective covers, kernels, top multiplicities, and exactness checks
use qpa-rust 0.2.1. Nonzero kernels retain the full QPA short-exact-sequence
check. For zero kernels, the established API boundary workaround checks
that the cover is an isomorphism and its two-term complex has zero homology.
The certificate includes both presentations, all source and target syzygy
and projective matrices, cover and kernel-inclusion matrices, the complete
Betti tables, and every cancellation vector. There are eight complete
simple resolutions, 28 checked projective covers, 20 nonzero-kernel
short-exact-sequence checks, and eight terminal isomorphism/two-term
homology checks. The full JSON certificate is 506431 bytes.

The qpa preflight and promoted verification passed. The self-contained
[verifier](../../experiments/cartan-determinant-proof/verify_source_repair_betti.py)
uses Python 3.12 and qpa-rust 0.2.1. Reproduce from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
timeout --signal=TERM --kill-after=5s 180s uv run python \
  experiments/cartan-determinant-proof/verify_source_repair_betti.py \
  --certificate data/cartan-determinant-proof/source-repair-betti/certificate-GF2.json
```

The verifier imposes a 180-second wall guard and a 1536-MiB address-space
limit. The promoted run took 0.093757 seconds with peak RSS
41,388 KiB. Runtime metadata varies on regeneration.

The local, untracked certificate is
`data/cartan-determinant-proof/source-repair-betti/certificate-GF2.json`,
506,432 bytes, SHA-256
`f295c7fa5a2de9c9f02f974c19a752420417bf27d1a5c6fe20a902717c076f81`.
