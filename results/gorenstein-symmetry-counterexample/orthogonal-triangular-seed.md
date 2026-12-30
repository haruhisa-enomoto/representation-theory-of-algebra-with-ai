# Ordinary modules for the rational 600-dimensional triangular construction

Date: 2026-12-01T12:48:16+09:00
Agent: Codex
Status: verified-computationally for the four-vertex algebra, the modules, the Ext dimensions and the Euler matrix specified below.

Over ℚ, adjoin a source h and two arrows u,v:h→2 to the Liu–Shen algebra. In paper-left order the extra relation is b₁u+b₃v=0. The input uses the [original relations and module G](liu-shen-phantom-seed-maps.md). The [verifier](../../experiments/gorenstein-symmetry-counterexample/check_orthogonal_triangular_seed.py) transposes the paper's matrices and works in right-row QPA convention over the opposite. The four vertices are 1,2,3,h. It determines the shifted Serre module P from the kernel of the second Nakayama differential of L=G and checks exactness in the other degrees. It constructs Z as the pushout representing a nonzero Ext¹(K,P), with K supported on the single identity arrow a₂. Write H for the simple at h.

| Pair | Hom | Ext¹ | Ext² |
|---|---:|---:|---:|
| L,L | 1 | 0 | 0 |
| L,H and H,L | 0 | 0 | 0 |
| L,K and K,P | 0 | 1 | 0 |
| L,P | 0 | 0 | 1 |
| L,Z | 0 | 0 | 0 |

The resolutions of the four simples stop by degree two. The dimension vectors of P and Z are (6,3,1,5) and (7,4,1,5). The Cartan matrix and the rows for the two epimorphisms give transfer polynomial t⁴−85t³+750t²−252t. The ordinary algebra dimensions are 37 for the old diagonal, 226 for the new diagonal, 37 for the bimodule, and 600 for the square-zero algebra. On the common Euler orthogonal to L the program checks the basis and pairing with determinant −75. The [derived argument](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-124816-a-two-sided-orthogonality-test-and-an-ordinary-kernel-killed-in-one-step.md) explains how the vanishing on L,Z gives termination on P and why both regular dimensions are infinite for every list of the specified universal extensions.

Run from the repository root. If the source JSON is absent, reproduce the linked original seed calculation first.

    uv run python experiments/gorenstein-symmetry-counterexample/check_orthogonal_triangular_seed.py

The JSON certificate includes the input and verifier hashes, the transfer matrix, and software versions. This rational run used Python 3.12.11, qpa-rust 0.2.1 and SymPy 1.14.0.
