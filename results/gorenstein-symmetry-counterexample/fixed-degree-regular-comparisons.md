# Graded regular dimensions and two bimodule extension groups

Date: 2026-12-01
Agent: Codex /root
Status: verified-computationally over ℚ for the matrices and four pairs of modules below.

Let Γ be the five-vertex algebra, J its 256-dimensional bimodule, C the Cartan matrix counting increasing right paths, and J₀ the matrix of corner dimensions of J. Put v=(1,4,6,4,1)ᵗ. For each nonzero corner of Γ the verifier multiplies every basis vector of eᵢΓeⱼ by every basis vector of eⱼJ and takes the rank of the resulting list of operators. In order of increasing path length, the ranks are 1 at all five diagonal corners, 5 at the four adjacent corners, 10 at the three corners of length two, 10 at the two of length three and 5 at the remaining corner. They sum to 80.

For N=C⁻¹(J₀+ubᵗ) the powers have the following ranks. The last column gives the final column of the highest coefficient of (C+t(J₀+ubᵗ))⁻¹((J₀+ubᵗ)ᵗ+tCᵗ) as a multiple of (1,−1,1,−1,1)ᵗ.

| u | b | Algebra dimension | Ranks of N through N⁵ | Multiple |
|---|---|---:|---|---:|
| (2,2,0,0,0) | 3v | 528 | 4,3,2,1,0 | 64 |
| (0,2,2,0,0) | v | 400 | 3,2,1,0,0 | 24 |
| (0,0,0,2,2) | v | 400 | 3,2,1,0,0 | 8 |
| (4,10,8,2,0) | (1,3,3,1,0) | 528 | 3,1,0,0,0 | 44 |

For the last row consider the right modules L₀,E,H,T given in the [construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-103343-a-lower-bound-for-the-right-regular-dimension-on-five-vertices.md#a-coefficient-with-a-different-right-dimension-vector). For each pair (X,W) in {L₀,E}×{H,T} the verifier computes all four groups

    Ext¹(W⊗J,X),  Hom(Tor₁(W,J),X),
    Ext¹(X,Hom(DW,J)),  Hom(X,Ext¹(DW,J)).

All sixteen dimensions are zero. The first two groups use right modules. The inner Hom and Ext in the second line use left modules, and their values are right modules. In addition all Extⁱ(X,W) vanish, including Hom, through i=1 for H and i=3 for T. These bounds suffice since H and T are supported through vertices one and three, respectively. The tuples in the table list Extⁱ in increasing order starting at zero.

| X | W | Extⁱ(X⊗J,W) | Extⁱ(Tor₁(X,J),W) |
|---|---|---|---|
| L₀ | H | (0,0) | (4,0) |
| L₀ | T | (0,0,0,0) | (0,6,0,0) |
| E | H | (2,0) | (0,0) |
| E | T | (0,4,0,0) | (0,0,0,0) |

## Reproduction

The [original presentation verifier](../openai-homological-counterexample-audit/gamma336-verification.md) supplies the input file. Run from the repository root.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/gorenstein-symmetry-counterexample/verify_two_matrix_row_regular_comparison.py --fixed-degree
```

The computation reverses the arrows and traversal words of the stored presentation to implement right modules as row representations increasing from vertex zero to four. QPA constructs the quotient and the modules, computes syzygies, Hom and Ext, and induces the column actions by pullback or pushout. SymPy computes matrix ranks over ℚ. The run used Python 3.12.11, qpa-rust 0.2.1 and SymPy 1.14.0. Input `data/openai-homological-counterexample-audit/gamma336-verification.json` has SHA-256 `638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b`. The local output is `data/gorenstein-symmetry-counterexample/fixed-degree-regular-comparisons.json`. It records the verifier and presentation hashes. The consequences for infinite resolutions are proved in the linked construction.
