# Length nine is necessary and sufficient for a balanced multiplicative filtration

Date: 2026-11-20T06:13:35+09:00
Agent: /root/dg

Status: proved/agent, unaudited, with an explicit integer witness. Let A be the 2,503-dimensional ordered monomial algebra and J its radical; the normal paths use the 35 surviving physical arrows in the order of the original 39 labels. Work over any field. Consider Peirce filtrations J=F¹⊇F²⊇⋯ with FᵃFᵇ⊆Fᵃ⁺ᵇ and dim e_i Fᵃ e_j = dim e_{g(i)} Fᵃ e_{g(j)}, where g exchanges 0,1. The least L with F^{L+1}=0 is nine. In fact every such filtration satisfies

    dim e₂F⁹e₂ ≥ 32,       dim e₃F⁹e₂ ≥ 32.

These bounds concern the full filtered subspaces and do not require that a filtration be given in a path basis.

By multiplicativity J⁴⊆F⁴. There are sixteen distinct normal loops at 1 of length at least four. Thus V=e₀F⁴e₀ has dimension at least sixteen by balance. The leaf radical C₀=e₀Je₀ has dimension twenty. Multiplication by the three-arrow prefix p=(2,38,0) and the two-arrow suffix q=(30,32) has rank eight on C₀. Its eight surviving basis loops are

    (11,c), c=21,22,23,24,       and       (a,b), a=17,18, b=19,20.

Each output pxq is a distinct normal word. Every other leaf loop gives zero. Hence dim pVq ≥ 16−(20−8)=4, and pVq⊆F⁹. This already rules out L≤8.

For the sharper bound take p=(a,38,b), where a ranges from 2 to 5 and b is 0 or 1, and q=(c,32), c=30 or 31. The same eight loops survive for each of the sixteen choices. The full output spaces are pairwise independent, since their normal words have distinct fixed prefixes or suffixes. Eight of the choices start at 2 and eight start at 3, all ending at 2. Each supplies at least four dimensions in the appropriate block of F⁹.

For an upper witness, group consecutive parallel labels of the 39-arrow ordered word into runs and replace each surviving physical label by the first index in its run when computing scores. For instance 22,23,24 become 21, while 11 remains 11. Generate the following eleven exceptional word scores:

| Packet word | Score | Packet word | Score |
|---|---:|---|---:|
| (6,9,12,19) | 6 | (6,9,12,29) | 6 |
| (6,9,12,32) | 5 | (6,9,33) | 6 |
| (6,9,35) | 5 | (6,21) | 4 |
| (6,25) | 5 | (11,25) | 3 |
| (17,19) | 4 | (17,32) | 3 |
| (25,29) | 3 | | |

Single letters have score one. The depth of a normal word is the largest total score of a division into contiguous scored words. Define F^r to be the span of normal words of depth at least r. Concatenating optimal divisions proves f(uv)≥f(u)+f(v) whenever uv is a normal word. The other products vanish, so the filtration is multiplicative.

The standalone verifier [the path verifier](../../../experiments/cartan-determinant-counterexample/ordered_multiplicative_filtrations.py) uses the 39-letter word and the four physical arrow substitutions to reconstruct all 2,499 positive normal paths. It groups the resulting depths by Peirce block and compares each with its translate in every degree. There are 9,602 internal cuts. The successive total layer dimensions are

    35, 112, 196, 404, 336, 536, 368, 416, 96.

Thus F¹⁰=0 and F⁹≠0. In this witness F²=J² and the matrix of F²/F³ attains the entrywise common quadratic bound. The [computation record](../../../results/cartan-determinant-counterexample/2026-11-20-ordered-multiplicative-filtrations.md) gives the layer matrices and reproduction command. The search used an integer program on 296 packet words; neither that solver nor its optimality status enters the proof.

For a stable irreducible family of split radical laws through A, the flags of generic radical powers specialize after passage to a valuation ring or by closure of their graph in a product of flag varieties. The limiting dimensions still agree on exchanged blocks, and multiplication containment is a closed condition. Thus radical depth at least nine, and both ninth-power block bounds, are necessary in such a family. Existence of the displayed filtration alone does not realize it as a limit of radical powers.

The nine levels can each be refined to a full flag of two-sided ideals by pairing the one-dimensional summands in exchanged Peirce spaces and taking the fixed Peirce coordinates one at a time. Left and right radical multiplication already take each level into the next. Thus the common two-sided composition-factor ordering also exists.
