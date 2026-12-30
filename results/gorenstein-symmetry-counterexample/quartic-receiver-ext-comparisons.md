# Exact field comparisons for the cyclic quartic receiver

Date: 2026-11-18T15:48:28+09:00
Agent: Codex /root
Status: verified-computationally over ℚ for the rows specified below, with cubic parameter equal to one.

Let Gᵢ=eᵢΓ and Rᵢ=eᵢJ be the right projectives and original right bimodule rows of the [five-vertex construction](../openai-homological-counterexample-audit/gamma336-verification.md). The main coefficient is H=G₀/(efhs)G₄. Write Eᵢ=Ext¹(Rᵢ,H). Left multiplication in J gives the right Γ-module E by pullback on extensions. The five Hom(Rᵢ,H) vanish and the dimensions of E are (6,28,50,40,12).

All tested intermediate presentations have the original two bottom generators and quartic entries ρ(u)=F(u)(s−2z). In the two-cubic case the extra bottom entries are 0 and ω=efhz. The entries in the generator at one are the ordered pair in the table. The original two relation values have rank 8 in E₄² of dimension 24. Adding only the volume raises the rank to 14.

| Cubic pair | Hom(C,H), Ext¹(C,H) | Original and cubic rank | Rank with volume | Second kernel | Projection onto E₀ |
|---|---|---:|---:|---:|---:|
| −efz−efh+(ef+hz)s, ehz+fz s | 0, 0 | 24 | 24 | 18 | 6 |
| efh+fz s, ez s | 0, 0 | 24 | 24 | 18 | 6 |
| fz s, h(z+e)s | 0, 0 | 24 | 24 | 18 | 6 |

With only the extra volume generator the first Hom and Ext¹ have dimensions 0 and 5. The evaluation of Hom(R₀,E) on either original generator has rank 4. Deleting the second original relation instead gives C of vector (2,10,20,20,9), with first Hom and Ext¹ of dimensions 0 and 2. Both Hom(R₀,E) and Hom(C,E) have dimension 4. Write g:C→R₀ for the quotient. The simultaneous maps

    R₀ e₀ → E₀ → Ext¹(C,H)

are evaluation by a basis of Hom(R₀,E), followed by g*. Their common kernel in the canonical QPA basis of R₀ e₀ is spanned by (1,0). For the linear coefficient H′=G₀/(s−2z)G₁ the five ordinary Homs are (2,8,12,8,2), Hom(C,H′) has dimension 2 and Ext¹(C,H′) has dimension 1. The Hom from R₀ to the right Γ-module with spaces Hom(Rᵢ,H′) has dimension 3.

## Reproduction

The existing [source verifier](../openai-homological-counterexample-audit/gamma336-verification.md#reproduction-and-conventions) regenerates the input presentation if needed. Run these commands from the repository root.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/gorenstein-symmetry-counterexample/verify_two_matrix_row_regular_comparison.py --quartic-receiver
```

The default input is `data/openai-homological-counterexample-audit/gamma336-verification.json`. Its traversal words and arrows are reversed to make right QPA modules represent the paper's right Γ-modules, with arrows increasing in vertex number. The verifier builds the projective presentations from compositions of elementary projective maps. It lifts the left arrow maps on J to projective covers and induces maps of syzygies before taking Ext coordinates. QPA checks the relations of the resulting right Γ-module, the first Homs and extensions, the evaluation kernel and the ranks through the Homs from the indicated cokernels. All inputs are deterministic.

The run used Python 3.12.11 and qpa-rust 0.2.1 over its exact rational field. The local output is `data/gorenstein-symmetry-counterexample/quartic-receiver-ext-comparisons.json`. Its SHA-256 fields identify the source presentation (638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b) and the verifier used (19360de5d0024574e8e738712454d70e7b1a32dee678f35b5b891a413a0cfd37). The [construction argument](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-154832-a-terminal-kernel-clears-two-signed-tensors-and-the-receiver-reappears-in-the-third.md) gives the generic-parameter consequence, the extension obstruction and the all-depth recurrence.
