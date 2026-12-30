# Ordinary shortcut placement: dimensions and zero Euler return

Date: 2026-10-10T06:34:03+09:00
Agent: /root
Status: verified-computationally for the exact rational matrix input below.

The [ordinary construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-063403-ordinary-two-path-placement-with-a-full-preimage-generator.md)
provides the300-dimensional base Γ, its ordinary selforthogonal module H,
and all finite-global-dimension hypotheses. The [actual complete-seed proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-063403-ordinary425414-mirror-and-persistent-phantom-seeds.md)
gives two infinite regular injective dimensions. The computation here
certifies dimensions and zero Euler action only; it cannot decide the
surviving phantom complexes.

The auxiliary algebra has vertices(d0,d1,d2,d3,s,i), arrows
 d0→d1→d2→d3→s and d0→i→s, and all length-two paths zero.
It has dimension12. Tensor with the rational A25, taking each auxiliary
vertex followed by the three A25 vertices. The18 ordinary generator
columns are the three retained staircase modules, twelve projective disk
columns, and three universal extensions. All are included in G.

The exact output is

| Quantity | Value |
| --- | ---: |
| dim Γ | 300 |
| dim H | 10682 |
| dim End_Γ(H) | 403450 |
| mirror dimension | 425414 |
| det G | -1 |
| det E | 1 |

The three staircase dimensions are(1441,263,32); the three universal
extension dimensions are(4377,2900,1444). For ambient Cartan C,
selforthogonality gives E=GᵗC^(-t)G. Every entry of E is nonnegative.
The verifier reconstructs the module class columns from the exact short
extensions, checks the saved inverse E⁻¹, and proves

    Q_* = CᵗC⁻¹−G E⁻¹GᵗC⁻¹ = 0.

It does not replace actual module selforthogonality by this identity.
The18 displayed summands are indecomposable by the constructing proof;
the mirror therefore has36 simples.

```text
uv run python experiments/gorenstein-symmetry-counterexample/shortcut_full_preimage_euler.py --output data/gorenstein-symmetry-counterexample/shortcut-full-preimage-euler.json
uv run python experiments/gorenstein-symmetry-counterexample/shortcut_full_preimage_euler.py --verify data/gorenstein-symmetry-counterexample/shortcut-full-preimage-euler.json
```

Generation and separate verification passed. Only deterministic exact
integer/rational matrix operations are used, with no random input.
Backend: Python3.12.11, SymPy1.14.0. Run: 2026-10-10T06:27:47.942202+09:00.
Data: `data/gorenstein-symmetry-counterexample/shortcut-full-preimage-euler.json`.
SHA-256: `781369efa8d75a142b3f60febbc34efbe5ae0a587ac8d4094a5965daa809d042`.
