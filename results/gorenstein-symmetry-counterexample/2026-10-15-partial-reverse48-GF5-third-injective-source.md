# Partial-reverse dimension48: a certified third injective source over GF(5)

Date: 2026-10-15T15:02:02+09:00
Agent: assistant (pi)
Status: verified-computationally over GF(5); not an independent mathematical audit.

## Exact scope

For the ordinary algebra and coefficient in Sections3–4 of
[141559](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-15-141559-an-off-diagonal-left-source-and-an-active-paired-arrow.md),
with field GF(5), certify an actual split inclusion

    bar N → Ω³D(Ae_1),  dim bar N=(6,4,0,0).

Modules are right modules. Vertices are e0,e1,f0,f1; paths multiply in
traversal order, and matrices act on row vectors. The program contains
the complete ordinary presentation and the actual N action matrices.
The algebra has dimension48, with projective rows

    (4,3,4,3),(1,1,1,1),(7,4,4,3),(6,4,1,1).

The three successive kernel vectors are

    (25,15,12,8), (75,56,48,39), (114,80,109,85).

The source's unique rational projective Euler row is
(1,-3,-1,3)/2. Its nonintegrality is an integer-lattice obstruction,
not a calculation modulo5. The mathematical consequence and field-extension
argument are in [150202](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-15-150202-a-certified-third-injective-source-in-characteristic-five.md).

## Certificate manifest

- Backend: qpa-rust0.2.1, imported as `qpa`; exact GF(5).
- Python: repository `uv run` environment, Python3.12.
- Input and verifier:
  `experiments/gorenstein-symmetry-counterexample/verify_partial_reverse_preprojective_source.py`.
- Local output:
  `data/gorenstein-symmetry-counterexample/2026-10-15-partial-reverse48-GF5-third-injective-source.json`.
- Size at this checkpoint:199369 bytes.
- SHA256:
  `684d4cb7b55f4d14606446cee0115fa99bc5d2cce3aec0ba2fc4ad05d7639933`.

The JSON retains actual source and target arrow actions, all three projective
cover maps and their kernel inclusions, and the section and normalized
retraction as sparse vertex matrices. It contains no random seed or sampling.
The generator selects the previously discovered Hom-basis entries99 and139
and checks their invertible composite before normalization. These indices
are discovery aids, not the verifier's certificate.

## Generate and verify

From repository root:

```bash
uv run python experiments/gorenstein-symmetry-counterexample/verify_partial_reverse_preprojective_source.py --generate
uv run python experiments/gorenstein-symmetry-counterexample/verify_partial_reverse_preprojective_source.py
```

The default verifier does NOT search Hom spaces. It reconstructs the exact
three-cover prefix, checks the recorded maps as module homomorphisms, and
checks section followed by retraction equals the identity. It checks the
projective Euler identity over the rationals. If a backend release changes
the kernel bases, it can transport the recorded target by an actual module
isomorphism; there is no backend-version or Git-hash allowlist.

Generation and a separate verifier invocation both passed. The verifier
reported the target vector (114,80,109,85), identity composite, matching
recorded target basis, and matching saved prefix. This is reproducible
exact evidence, not an independent software or mathematical audit.

The data file is intentionally untracked. Regeneration recreates its
mathematical contents; the embedded runtime timestamp may change its hash.
No computation here certifies other prime characteristics or characteristic0.
