# Relative repairs at the edge of the 58-dimensional endomorphism algebra

Date: 2026-12-02 JST
Agent: Codex /root/finite_side
Status: verified-computationally for four specified algebras over ℚ. The accompanying proof establishes the infinite entries in the 58-dimensional case and extends its primitive lists to every cycle length m≥3.

## Question and scope

The original 41-dimensional algebra has two right injectives of infinite projective dimension. The verifier checks three natural corrections from the endomorphism t and the correction obtained by taking the free part of the top. The last correction leaves exactly one right injective of infinite projective dimension and five on the opposite side.

## Inputs and orientation

At each vertex i of the directed three-cycle take arrows x_i,y_i,z_i from i to i+1 modulo three. All products of differently labelled arrows vanish, and the three equal-label products starting at i agree. Paths are multiplied from left to right. The rational base R has dimension 15. Use right modules and row-vector actions. Let B=ℚ[t]/t². The distinguished module U on edge 0 has top B⊕ℚ, bottom B, and maps x(b,c)=b, y(b,c)=tb, z(b,c)=ct. The four cases all mark the regular R-module and its three simples. Their remaining summands are the letters in the case name, in that order:

* A is the actual image tU and is the point (1,0,0).
* K is the actual kernel of t, with top span(t,c), bottom span(t), and arrow columns (1,0)ᵀ,0,(0,1)ᵀ.
* J has top B⊕0 and full bottom B, with matrices I₂,E₁₂,0. The quotient U/J is the top simple.

The endomorphism algebra E is taken with ordinary composition. QPA's converted path algebra has right projective rows dim Hom_R(G_i,G_j), so it is Eᵒᵖ. The program checks its Cartan matrix and the transpose for E, as well as every projective's simple top and every injective's simple socle. The arrays below list projective dimensions of injectives over right E and right Eᵒᵖ, respectively. Thus their maxima equal the left and right regular injective dimensions of E.

## Implementation and certificate

Use qpa-rust 0.2.1 through the Python binding on exact rational matrices. The program is verify_nonbrick_edge_corrections.py. Inputs are explicit, with no random search. On the local edge it gives independent coordinates for I₂ and τJ and checks them against QPA's Auslander–Reiten translates. It constructs the two maps in the proof using the displayed bottom blocks and verifies all arrow equations, kernels, cokernels and surjectivity on Hom from U and J. It also checks the incoming I₁ map and the obstruction dimensions directly. For each full algebra it requires a complete endomorphism presentation at bound 14 and verifies the algebra dimension against the sum of all original Hom dimensions. The finite injective projective dimensions are checked through degree six. The program labels an entry infinite only where the proof gives the obstruction; failure to stop at a finite bound is never used.

Run the verifier from the repository root.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/gorenstein-symmetry-counterexample/verify_nonbrick_edge_corrections.py --output data/gorenstein-symmetry-counterexample/nonbrick-edge-corrections.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_nonbrick_edge_corrections.py --verify data/gorenstein-symmetry-counterexample/nonbrick-edge-corrections.json
```

The JSON records both local maps by their bottom matrices and nonpivot top-coordinate order, the Hom tests, the parity witnesses, all four vertex orders and lists, and the installed QPA and Python versions. For the local map to I₂ the target top consists of triples (x',y',z') in (ℚ³)³ with x'₁+y'₂+z'₃=0. For τJ the triples belong to (ℚ⁴)³ with y'₁+z'₃=0 and −x'₁+y'₂+z'₄=0. The top map is determined by the bottom matrix and the three arrows. Sparse coordinate indices in the JSON are zero-based.

## Result

All lists begin with P₀,P₁,P₂,S₀,S₁,S₂, then the marked proper summands.

| Case | Dimension | Right E-injective pds | Right Eᵒᵖ-injective pds |
|---|---:|---|---|
| U,J | 58 | 0,0,0,6,5,4,∞,6 | 0,0,0,∞,∞,∞,∞,∞ |
| U,A | 50 | 0,0,0,6,5,4,6,6 | 0,0,0,5,6,4,3,3 |
| U,K | 53 | 0,0,0,6,5,4,6,6 | 0,0,0,5,6,4,3,3 |
| U,A,K | 63 | 0,0,0,6,5,4,6,6,6 | 0,0,0,5,6,4,3,3,3 |

For U,J the local Hom matrix is [[2,1],[2,2]]. A finite right local resolution would have an even J-coordinate, whereas dim Hom(J,τU)=9. Over the opposite it would have an even U'-coordinate. The values at I₁,I₂,τU',τJ' are 3,7,7,9. The two additional simple-indexed injectives cross the empty edges and reach I₁, which proves their infinite projective dimensions. In the finite orientation the map U⊕J→I₂ has kernel one bottom simple and cokernel three top simples. The map U⊕J²→τJ has kernel two bottom simples and the same cokernel. These kernels and cokernels, together with the incoming U→I₁ approximation, give the exact finite primitive values in the all-cycle proof.
