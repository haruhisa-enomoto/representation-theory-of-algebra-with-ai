# A thirty-dimensional counterexample to Guo's tensor extension

Date: 2026-09-10T11:14:37+09:00
Agent: /root
Status: verified-computationally over F_5; the consequence over every characteristic-five field is proved/agent

The [proof](../../threads/homological-implications/notes/2026-09-10-111437-a-counterexample-to-derived-delooping-tensor-additivity.md)
gives the presentation, source question, universal approximation argument
and scalar-extension proof. The finite computation uses qpa-rust 0.1.0
through `import qpa`, with finite right modules over F_5 and paths
concatenated from left to right. No particular engine commit is required.

From the repository root, build and verify the certificate with:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/homological-implications/verify_guo_tensor_counterexample.py --build
```

The data file is ignored by Git and local only:

`data/homological-implications/guo-tensor-counterexample/certificate.json`.

It contains the complete arrow matrices of the sources and targets of
two approximations, their vertex matrices, engine/version information,
and the exact verification invariants. Regeneration is restricted to
this single presentation; it does not run a search.

Verify the saved matrices without rebuilding the approximations:

```bash
uv run python experiments/homological-implications/verify_guo_tensor_counterexample.py
uv run python -m pytest -q tests/test_delooping_qpa.py
```

The expected algebra dimensions are 3,10,30. The first approximation
has source (2,9), target (3,11), and cokernel (1,2). The second starts
in the first syzygy of that cokernel, of vector (2,7), and has target
(3,10). Both maps are monic, their targets are in Z_2, and both source-
corner restrictions are free L-modules of rank one. The original
syzygy restricts to the nonprojective module U^2.

The universal-property checks use the transpose candidates of vectors
(4,24) and (4,28). For the first approximation the Hom-basis counts
are 24,7,6; for the second they are 24,5,4. Every one of these 70 maps
extends across its approximation, verified through a split pushout.
The stable adjunction makes this a test against all stable second-
syzygy summands. The proof then excludes every value-one certificate,
regardless of the dimensions of its terms.

The library's approximation builder uses projective preapproximations
and comparison lifts. The saved-certificate verifier instead constructs
transpose candidates and checks all basis-map factorizations. These
are distinct mathematical constructions using the same QPA engine,
not an independent software comparison. The tests also verify that a
projective embedding which fails the universal property is rejected.

The numerical conclusion is ddell(L tensor B)=2 while the predicted
value and opposite big finitistic dimension are 1. The computation is
over F_5; the proof explains why the certificate applies over every
field of characteristic five, including an algebraic closure.
