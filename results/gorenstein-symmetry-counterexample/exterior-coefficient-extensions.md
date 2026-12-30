# Two extension groups for a 528-dimensional square-zero algebra

Date: 2026-12-01
Agent: Codex /root
Status: verified-computationally over ℚ for the modules and maps below.

Use the five-vertex algebra Γ and its original bimodule J. Write W for the transposed two-dimensional matrix representation on the first edge with s=2I, and U=DW. The scalar edge Aᵢ(q) and matrix edge Zᵢ(q) are specified in the [construction and proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-091847-nonsplit-coefficients-and-a-return-after-two-tensor-products.md#choosing-the-two-coefficients). Here Zᵢ means Zᵢ(1/2).

The right row S is an extension of A₀(4) by A₁(2)⊕A₁(4)⊕A₁(6). It uses the first basis vector in each QPA Ext¹ space, of dimensions 1,2,1. The right row V is an extension of Z₀ by Z₁³. Its three classes have coefficients (−1,−1,2,2,3), (3,−2,2,−2,2), (−2,3,−2,2,2) in the QPA basis. Both modules are formed by a pushout along a syzygy inclusion. Composing each class with the basis of maps from its summand to W gives connecting matrices of sizes 6 and 12 with determinants −1/3 and −1503395/32. Both Hom and Ext¹ to W vanish on the resulting rows.

Put T₂=A₂(4), T₃=A₃(4). For B=S⊕V⊕T₂⁹⊕T₃³ the dimension vector is (3,12,18,12,3) and the determinant of the ideal-graded Cartan matrix is one as a polynomial. In the table, the first pair gives the dimensions of Ext¹ over Γᵉ, first from J to U⊗X and then in the reverse order. The last column lists the dimensions of H⁰, H⁻¹, H⁻² of X⊗ᴸJ⊗ᴸU.

| X | Two bimodule Ext¹ dimensions | Dimension vector of X⊗J | Dimension vector of Tor₁(X,J) | Two-step tensor with U |
|---|---|---|---|---|
| S | 0, 0 | 0 | (0,6,14,10,2) | 0, 12, 0 |
| V | 0, 0 | 0 | (0,12,28,20,4) | 0, 24, 0 |
| T₂ | 0, 0 | (0,2,4,2,0) | 0 | 4, 0, 0 |
| T₃ | 0, 8 | (0,0,2,4,2) | 0 | 0, 0, 0 |

For the first extension order the verifier computes W⊗J=0, Tor₁(W,J) of vector (12,36,40,20,4), and zero Hom from it to all four rows. For the reverse order the vectors of R₀=Hom(U,J) and R₁=Ext¹(U,J) are (0,0,1,4,3) and (12,56,101,84,27). Hom(X,R₁) is zero throughout. The reverse numbers are therefore Ext¹(X,R₀). These calculations use the duals of the original bimodule columns, with pushout or pullback on Ext as dictated by the variance. For the last column the verifier pairs both cohomology modules of X⊗ᴸJ with W, computing Hom and Ext¹. The injective dimension of W is at most one.

For upper attachments, the pairs (dim Ext¹(X,T₂),dim Ext¹(X,T₃)) for X=S,V are (1,0) and (0,0). There is a unique nonsplit extension V′ of V by Z₂ up to isomorphism. Its vector is (2,8,8,2,0). The first Ext dimensions into Z₃ from V,V′,Z₂ are 0,0,5. The bimodule first Ext vanishes in both orders for U⊗V′. The derived tensor Z₂⊗ᴸJ⊗ᴸU is eight-dimensional in degree zero. Let Σ be the vertex-two simple and let C₀=Hom(J,W) on right Γ-modules. Its vector is (4,8,4,0,0). Applying Hom(−,C₀) to the extension for V′ gives a connecting map of rank eight. The Yoneda pairing Ext¹(V,Σ)⊗Hom(Σ,C₀)→Ext¹(V,C₀) has rank 16, with dimensions 4,4 for the factors and 24 for the target.

## Reproduction

From the repository root, the [original presentation verifier](../openai-homological-counterexample-audit/gamma336-verification.md) supplies the input. The following exact computation is deterministic.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/gorenstein-symmetry-counterexample/verify_two_matrix_row_regular_comparison.py --exterior-coefficient
```

The input is `data/openai-homological-counterexample-audit/gamma336-verification.json`, SHA-256 `638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b`. The verifier reverses the source's traversal words and arrows to model right modules by row matrices increasing from zero to four. QPA performs quotient, module and homological operations over the exact rational field. SymPy computes the displayed determinants and pairing rank. The run used Python 3.12.11, qpa-rust 0.2.1 and SymPy 1.14.0. The local output is `data/gorenstein-symmetry-counterexample/exterior-coefficient-extensions.json`; its metadata identifies the source and verifier by SHA-256. The infinite-resolution consequences use the mathematical argument linked above.
