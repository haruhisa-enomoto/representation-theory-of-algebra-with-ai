# First Rees defect in the fixed image repair

Date: 2026-10-24
Constructing agent: /root/graded_realization; promoted verification: /root.
Status: verified-computationally over GF(2) for the finite corner and module
assertions. The Rees argument is proved/agent from the certified nested
filtrations and common lifts, without independent audit or owner check.

The fourteen-to-fifteen-object image repair changes the outgoing arrow
degrees at exactly one vertex, corresponding to the old simple S3.
They change from (2,4) to (3,5). The associated first-step Rees torsion
is annihilated by t, has length six, and has graded dimension
q^3+3q^5+q^6+q^8. Its fibre is the new first syzygy of that simple,
decomposing as a five-dimensional module of projective dimension one
plus the simple T2 of projective dimension three.

The [proof note](../../threads/cartan-determinant-proof/notes/2026-10-24-053139-fixed-image-repair-saturates-one-first-kernel.md)
identifies the old first-kernel image with t times the correct new kernel.
Saturating this image, equivalently dividing the first differential by t,
repairs this exactness defect. The next kernel and higher chain equations
are preserved by that local operation; higher exactness is not inferred.
This is one fixed repair, not a universal termination theorem.

## Scope and exact inputs

The verifier reconstructs the certified presentations D14=B14^op and
D15=B15^op from the [singular-corner](singular-corner.md) and
[full repair](h15-repair.md) records. It uses right modules and path
traversal order. No original endomorphism algebra is rebuilt.

QPA supplies the weighted homogeneous Peirce path bases, the first simple
cover and kernel, the actual decomposition isomorphism, the two summand
projective dimensions, and the kernel's minimal projective cover. The
certificate checks the two 48-dimensional Cartan-equal inputs, the
one-dimensional Peirce layers used to identify common lifts, and the
defect dimension vector (0,2,2,2) in presentation order, or (2,2,2,0)
in the original source order. The minimal cover is 2Q2 in source labels.

The Rees module itself is not computed by QPA. Its identification is the
constructing-agent argument from nesting and the common-lift criterion.
The program implements no alternate algebra or module engine and imports
no experiment.

## Reproduction

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
timeout --signal=TERM --kill-after=5s 180s uv run python \
  experiments/cartan-determinant-proof/verify_fixed_rees_defect.py \
  --output-dir .research-scratch/cartan-determinant-proof/fixed-rees-defect \
  --certificate data/cartan-determinant-proof/fixed-rees-defect/certificate-GF2.json
```

The [verifier](../../experiments/cartan-determinant-proof/verify_fixed_rees_defect.py)
uses qpa-rust 0.2.1 through Python 3.12, exact GF(2) arithmetic, and a
1536 MiB address-space guard. Preflight and all promoted verification
assertions passed. Runtime was 0.004918 seconds and peak RSS 34,484 KiB.

The local certificate is
`data/cartan-determinant-proof/fixed-rees-defect/certificate-GF2.json`,
4,972 bytes, SHA-256
`78dbdcd47a47941572afee9c7a91145c2aa7bf0893cf272286cdb44e0bc664b2`.
It records the weights, all graded Peirce dimensions, module matrices,
decomposition isomorphism and projective-cover multiplicities. Runtime
metadata varies on regeneration. Data remains local and untracked.
