# The reduced residue module for two by two matrices over the binary dual numbers

Computed by OpenAI Codex on December 8, 2026. Status: verified-computationally in the fields and degrees below.

Let B=F₂[ε]/ε² and L=F₃. The symmetric algebra L[M₂(B)] acts on the free vector space on the four residue vectors. The complement S of its one-dimensional projective summand has its first self-extension in degree four, of dimension one. In the basic block the syzygy dimensions in degrees 0 through 3 are 1, 2, 4, 7. The block has dimension 33, four vertices and Loewy length seven. The four Ext computations apply to this particular module over this particular field.

The program constructs the Fourier basis of the nilpotent part using the two idempotents for 0 and the nilpotent Jordan block. Products are written in the order of traversal. The natural column action is a right module in this convention, as required by QPA. For each prime in the table QPA computes all radical powers of this 56-dimensional full corner. Over F₃ the trace on the three-dimensional reduced residue representation locates its primitive idempotents. The program forms a 36-dimensional basic full corner by retaining one copy of that primitive type. QPA supplies the corner products, the block presentation, its simples, first syzygies, and Ext¹ dimensions. SymPy changes coordinates on the products via exact linear algebra over F₃.

| Coefficient field | Dimensions starting with the whole nilpotent corner |
| --- | --- |
| F₃ | 56, 42, 30, 14, 9, 5, 2, 0 |
| F₅ | 56, 38, 16, 0 |
| F₁₀₁ | 56, 38, 16, 0 |

The deterministic inputs are the two binary matrix coordinates in row-major bit order and the three specified coefficient primes. Regenerate the local record `data/auslander-reiten-counterexample/dual-number-matrix-rank-two.json` from the repository root with Python 3.12.11, qpa-rust 0.2.1 and SymPy 1.14.0.

```bash
uv run python experiments/auslander-reiten-counterexample/verify_dual_number_matrix_rank_two.py
```
