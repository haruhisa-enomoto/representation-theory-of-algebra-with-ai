# No gaps for all D₆ and E₆ preprojective quotients

Date: 2026-10-04T17:33:40+09:00
Agent: Codex /root (generation and integration); /root/brick_nogap_search (replay); /root/brick_nogap_sources (thin-support witnesses and sources)
Status: verified-computationally over F₅; the mathematical argument extends
the result to every quotient over its algebraic closure

[Mathematical note and literature inputs](../../threads/brick-conjectures/notes/2026-10-04-173340-no-gap-for-all-d6-and-e6-preprojective-quotients.md).
The claim concerns all quotient algebras, not merely the preprojective
algebras themselves. It does not assume or certify representation-finiteness.

## Verified scope

The certificates contain all 530 D₆ bricks and all 1,272 E₆ bricks over F₅.
Replay reconstructs the signed doubled-quiver algebras, checks End dimension
one and 125,435 same-vector nonisomorphism pairs, and verifies 1,790
annihilator-compatible predecessors of dimension one less. It also checks
a thin brick on precisely the same support for every one of the 1,802 bricks,
with the required annihilator inclusion. The IRRT brick-count theorem gives
exhaustiveness over the algebraic closure. Every ideal of either algebra is
covered, including ideals not defined over F₅.

This establishes no-gap and a further hereditary quotient on each brick's
support. It does not establish brick accessibility, another characteristic,
or the unrestricted representation-finite no-gap conjecture.

## Programs and local certificates

- [Generator](../../experiments/brick-conjectures/generate_preprojective_quotient_no_gap.py)
- [Certificate verifier](../../experiments/brick-conjectures/verify_preprojective_quotient_no_gap.py)
- `data/brick-conjectures/preprojective-quotient-no-gap-D6-F5.certificate.json`:
  SHA-256 `ab4de6e90bd5923c59a17bdf4d88e9de6059deccf7023a4508996675c4d7c2c6`
- `data/brick-conjectures/preprojective-quotient-no-gap-E6-F5.certificate.json`:
  SHA-256 `0ad7df1e8a4ba7f712da067c49a19142b20591a0725c597b0028f3b888d04cd9`
- Replay output: `data/brick-conjectures/preprojective-quotient-no-gap.replay.json`.

Run from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-conjectures/generate_preprojective_quotient_no_gap.py --kind D --rank 6 --field 5 --output data/brick-conjectures/preprojective-quotient-no-gap-D6-F5.certificate.json
uv run python experiments/brick-conjectures/generate_preprojective_quotient_no_gap.py --kind E --rank 6 --field 5 --output data/brick-conjectures/preprojective-quotient-no-gap-E6-F5.certificate.json
uv run python experiments/brick-conjectures/verify_preprojective_quotient_no_gap.py data/brick-conjectures/preprojective-quotient-no-gap-D6-F5.certificate.json data/brick-conjectures/preprojective-quotient-no-gap-E6-F5.certificate.json --require-thin-full-support --output data/brick-conjectures/preprojective-quotient-no-gap.replay.json
```

Generation uses reversed ideal products for right-module layers. Replay does
not trust their words or ideal construction: distinct absolute bricks plus
the exact literature count suffice. Its Weyl-group closure uses left matrix
multiplication, separately from the generator's right weak-order traversal.
Both programs use QPA for all algebra and module operations. Backend:
qpa-rust 0.1.0; coefficient field F₅; right modules, row matrices,
traversal-order paths. Inputs are deterministic and have no random seed.
Timestamp and timing metadata can change certificate hashes on regeneration.

The complete producer runs took approximately 37 seconds for D₆ and 308
seconds for E₆. The final artifact replay also checks the later thin-support
witnesses; its exact runtime and versions are in the local replay JSON.
No shared library or computational engine was changed. Certificate replay
is not an independent mathematical audit.
