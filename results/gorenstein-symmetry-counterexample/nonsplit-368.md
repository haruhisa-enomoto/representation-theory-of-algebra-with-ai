# The ordinary rational algebra of dimension 368

Date: 2026-12-04T19:05:28+09:00
Agent: Codex lead and subagent engineered_asymmetry
Status: verified-computationally for the two rational presentations below

Over ℚ the presentation with 29 arrows and 145 relations in the [five-vertex construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-04-190528-a-nonsplit-rational-five-vertex-algebra-of-dimension-368.md) gives a basic algebra of dimension 368. Its opposite, formed by reversing all arrows and every path in each relation, has the same dimension and transposed Cartan matrix. In traversal order with vertices 0 through 4, the primitive right projectives of the direct presentation have dimension vectors

    3   2   0   0  0
    16 17   8   4  1
    31 39  19   6  1
    30 50  35  13  2
    13 30  30  15  3

The computation uses Python 3.12.11 and qpa-rust 0.2.1 through its Python binding. The original 97 relations come from the [336-dimensional presentation](../openai-homological-counterexample-audit/gamma336-verification.md). The program modifies the single old relation and appends the relations for the new arrow. QPA forms each ordinary path algebra quotient over its exact rational field and computes its vector-space dimension and Cartan matrix. Both checks are deterministic.

From the repository root, the first verification program supplies the original presentation if its local JSON is absent.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/openai-homological-counterexample-audit/verify_gamma336.py --max-m 2 --output data/openai-homological-counterexample-audit/gamma336-verification.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_nonsplit_368.py
```

The local output `data/gorenstein-symmetry-counterexample/nonsplit-368.json` records the complete quiver and relations, field, backend version, dimensions and both matrices. Its SHA-256 is `eaebfc4f130b6f78d6f04c3a5d6f9d553cb8b7efbfeee64c87c1cc4ee1b2d06d`. The unrestricted projective and injective dimension assertions are proved in the mathematical notes.
