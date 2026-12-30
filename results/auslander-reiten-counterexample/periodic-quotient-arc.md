# Computation: four modules for the dimension-9,688 ARC algebra

Date: 2026-10-09T16:35:34+09:00
Agent: /root
Status: verified-computationally, for the finite scope below

## Question and scope

Compute the projective-free right E-modules that give the four left tops
of a representative of the modified induction object I'[−2]. Here E is
the established 200-dimensional rational core. Their dimensions determine
the size of the new connecting bimodule in the
[construction proof](../../threads/auslander-reiten-counterexample/notes/2026-10-09-160349-arc-below-ten-thousand.md).

The finite certificate contains four projective-resolution prefixes and
five minimal injective cosyzygies for each. A verifier checks these maps
directly. The final 9,688-dimensional algebra is not materialized. Its
dimension and the all-degree ARC assertion are deductions in the proof;
the computation does not replace that argument with a finite Ext window.

## Conventions and inputs

Use exact rational coefficients, QPA right modules, traversal-order paths,
and vertex order ee,ef,fe,ff. The input certificate
`data/auslander-reiten-counterexample/tensor-first-core.json` specifies E
with 13 arrows and 26 relations. Its first 12 arrows and 21 relations
specify B=C⊗C, of dimension 100.

For C with x²=0, utu=3xu, tut=6tx, put n=tu/3 and let

    M=fC/n fC,       s=the right f-simple.

The four B-modules and associated shifts are

| Row | B-module N | Shift d | Last projective degree 8−d |
|---|---|---:|---:|
| ee | M⊗M | 2 | 6 |
| ef | M⊗s | 1 | 7 |
| fe | s⊗M | 1 | 7 |
| ff | s⊗s | 0 | 8 |

Each is constructed as a quotient of the ff-projective by the two
images specified by n or t in the corresponding tensor factor.
For its minimal B-projective resolution P, induce the final differential
to E, take

    c=coker(P_(8−d)⊗_B E→P_(7−d)⊗_B E),

and take five minimal injective cosyzygies over E.

## Generator and verifier

Program:
[check_periodic_quotient_arc.py](../../experiments/auslander-reiten-counterexample/check_periodic_quotient_arc.py).
Backend: Python QPA, distribution `qpa-rust` 0.1.0; Python 3.12.11.
All module operations use that engine. No GAP or random choices are used.

If the input is absent, regenerate it first:

```bash
uv run python experiments/auslander-reiten-counterexample/check_tensor_first_core.py --output data/auslander-reiten-counterexample/tensor-first-core.json
```

Generate the finite maps and verify them:

```bash
uv run python experiments/auslander-reiten-counterexample/check_periodic_quotient_arc.py --generate --output data/auslander-reiten-counterexample/periodic-quotient-arc.json
```

Verify the saved certificate without recomputing resolutions or injective
envelopes:

```bash
uv run python experiments/auslander-reiten-counterexample/check_periodic_quotient_arc.py --verify --output data/auslander-reiten-counterexample/periodic-quotient-arc.json
```

The certificate stores the augmentation, projective descriptions, path
coefficients of the differentials, and sparse vertex matrices of the
five injective embeddings, together with the final arrow actions. The
first two embeddings are induced from the available resolution differentials;
their injectivity and essentiality are checked. The last three are obtained
from QPA's injective envelopes. Targets are stored as projectives or duals
of projectives, retaining the basis in which each map was computed. The
verifier checks that the augmentations are projective covers, consecutive
differentials compose to zero, their images equal the previous kernels,
and the positive differentials are minimal. It reconstructs each induced
cokernel. Each saved embedding is checked to be injective into its displayed
projective-injective module and to induce equality of socle dimensions;
this certifies that it is an injective envelope. Its cokernel is then
computed by QPA before checking the next saved map.

Projective maps are constructed by QPA module action on projective
generators followed by `hom_from_projective`, avoiding the documented
coefficient-tip limitation of the high-level projective-matrix converter.

## Decisive invariants

The four final dimension vectors are

    [[ 2, 2, 2, 2],
     [16,14,16,14],
     [16,16,14,14],
     [48,32,32,18]],

with totals 8,60,60,130. Minimal cosyzygies over the selfinjective core
are projective-free. The proof identifies these with the four left tops
of the projective-free bimodule V.

The projective prefixes are exact at the input modules and at projective
degrees 0 through 5,6,6,7, respectively; all displayed positive
differentials are minimal. No assertion about further computed terms is
made.

Using the core projective dimensions 72,48,48,32 gives dim V=10496.
Adding two regular branches gives dim F=10896 and an unreduced triangular
algebra of dimension 11296. The proof supplies the equivariant multiplicity
trace matrix [[0,−2],[−8,−4]]; the script labels this as proof-supplied
input, not as an output of its ungraded module calculations. Corner
arithmetic then gives dimensions 190 and 9308 for the two block types,
hence 2·190+9308=9688 for the final algebra. An upper bound of 9900 follows
without the exact trace input.

Local untracked output:
`data/auslander-reiten-counterexample/periodic-quotient-arc.json`.
It records the input hash, versions, all finite maps, verification results,
and separately labeled dimension consequences. The generation and
verification commands above require no scratch files.

The saved-map verifier passed for all four rows on 2026-10-09. The final
certificate is 482029 bytes, with SHA-256
`15ffe2b47663f99454716e3ce1af6392dedf6170c9bd946d89e8c3e1482e9d05`.
Its core-input SHA-256 is
`2929e40f2f5deb468eadec1f1dea1f8ae60ea5e044359cd789046c3eb7bbcfc0`.
