# Adding or removing injective obstructions at the 58-dimensional algebra

Date: 2026-12-02 JST
Agent: Codex /root/finite_side, with the trace quotient supplied by the lead
Status: verified-computationally over ℚ for 64 specified endomorphism algebras and one specified trace quotient.

## Base and scope

Let R be the rational three-cycle with three arrows xᵢ,yᵢ,zᵢ from i to i+1. Paths are written in traversal order. Every mixed product of length two is zero, and the three equal-label products starting at each vertex are equal. The dimension of R is 15. On the edge from 0 to 1 take B=ℚ[t]/(t²) and the right module U with top B⊕ℚ, bottom B, and actions x(b,c)=b, y(b,c)=tb, z(b,c)=ct. Let J be the submodule with top B⊕0 and full bottom. Form the generator G=R⊕S₀⊕S₁⊕S₂⊕U⊕J. The ordinary-composition algebra E=End_R(G) has dimension 58. Its eight primitive indices, starting at zero, are P₀,P₁,P₂,S₀,S₁,S₂,U,J in generator order.

For each A∈{E,Eᵒᵖ}, let Iⱼ denote the indecomposable right injective at index j. Exactly I₃,…,I₇ are nonprojective. For every subset L⊆{3,4,5,6,7}, form T=A⊕⊕ⱼ∈L Iⱼ and the ordinary-composition algebra D=End_A(T). The 32 subsets in each base orientation include the empty subset, the full injective generator, and the 16 subsets containing I₆. These are 64 labeled cases. All 64 have both regular injective dimensions infinite.

## Certificate

The right projectives of D are Hom_A(T,Tⱼ). Write Cᵢⱼ=dim Hom_A(Tᵢ,Tⱼ). The right projective dimension vectors are the columns of C, and the right injective dimension vectors are the columns of Cᵀ. The primary algebras and the summands used in T are split basic over ℚ. The primitive projective and injective endomorphism residue fields equal ℚ there. A finite resolution of the jth right injective would express column j of Cᵀ as an integral combination of the columns of C, by taking alternating sums. For every case the exact computation gives

    rank over F₂ of [C | Cᵀ] > rank over F₂ of C.

Since C and Cᵀ have equal rank over F₂, neither column space contains the other. Thus D and Dᵒᵖ each have a right injective of infinite projective dimension. This conclusion applies to the rational algebras through their integer dimension vectors.

The JSON includes the full 13×13 matrix of Hom dimensions for each base orientation. Each subset selects a principal submatrix with the eight projectives first, then the added injectives in increasing primary index. For each case the file records the subset, the algebra dimension, determinant, mod-two result, and all failed primitive indices for the two integral lattice tests. The verifier establishes exact integral nonmembership by comparing the column Hermite normal forms of C and [C|v], including the two singular cases over E and the four over Eᵒᵖ. For L={6} over E the dimension is 91 and the determinant is −22. Its failed right columns are 3,4,5,7,8. The failed opposite columns are 3,4,5,6,7. The full choice over E has dimension 152, with only column 11 failing on the right and column 6 on the opposite.

## Deleting the obstructing vertex

The trace quotient F=E/Ee₆E has dimension 21. The verifier removes vertex U and its incident arrows from a complete bound-quiver presentation of Eᵒᵖ, projects every defining relation, and takes the opposite for F. In order P₀,P₁,P₂,S₀,S₁,S₂,J the right injective projective dimensions of F and Fᵒᵖ are respectively

    F      1, 2, 0, 1, 3, 2, 3
    Fᵒᵖ    0, 3, 3, 3, 2, 3, 2

The verifier checks each simple socle, the terminal projective syzygy, and the preceding nonprojective syzygy for a positive degree. Consequently both regular injective dimensions of F are three.

## Reproduction

From the repository root use the Python QPA preflight and the standalone verifier. The presentation bound is 14 and the trace-quotient projective-dimension bound is three. The runtime versions, field, arrow matrices, orientations and timestamp are included in the JSON. The recorded run used qpa-rust 0.2.1, SymPy 1.14.0 and Python 3.12.11 on x86-64 Linux.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/gorenstein-symmetry-counterexample/verify_nonbrick_second_end_cartans.py --verify data/gorenstein-symmetry-counterexample/nonbrick-second-end-cartans.json
```

Replacing `--verify` with `--output` generates a fresh certificate. All operations on algebras and modules run in QPA over ℚ. SymPy handles exact integer lattice membership, determinants and mod-two ranks.
