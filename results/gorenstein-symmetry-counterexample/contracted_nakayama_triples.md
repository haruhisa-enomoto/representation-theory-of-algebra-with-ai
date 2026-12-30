# Contracted Massey triples on six cyclic labels

The search uses the bigraded six-label cover of the truncated polynomial algebra k[x,y]/(x³,y²) at primary degree sum −13 and socle degree −4 over F₂. Its input is the presentation in the program. It enumerates rank-one differential words in x, x², y, xy up to reversal, with an anchor for the first member of each triple. Consecutive directed maps multiply to zero, and the two coefficients at a fork are incomparable under divisibility. It retains the shapes with two-dimensional total self-Hom. Among triples with the prescribed one-dimensional lines, zero products, degree sum one, and total auxiliary weight zero, 207, 627 and 1,431 triples survive the filters at bounds three, four and five respectively. Each gives a nonzero identity Massey product. There are 157 eligible shape types at bound five. The [winding calculation](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-08-175025-the-laurent-determinant-and-contracted-massey-triples-on-six-cyclic-labels.md) gives the scope for returning configurations and the proof that indeterminacy is zero.

Run from the repository root:

```sh
uv run python experiments/gorenstein-symmetry-counterexample/contracted_nakayama_triples.py
```

The program first verifies the two ordinary inputs using QPA chronological path multiplication over F₂. The five-vertex directed host has dimension 15. The six-label algebra has dimension 36; its full Cartan matrix, 36 monomials and 216 composable products are checked. For the dg calculation the program constructs the actual graded matrix Hom differentials, composes path-basis matrices, solves for both nullhomotopies by exact binary elimination, and reduces the triple product modulo boundaries. The elementary cone triangle supplies a separate instance in which the identity is the triple product. The larger search checks only the word-complex templates stated above.

The run used Python 3.12.11 and qpa-rust 0.2.1. Output `data/gorenstein-symmetry-counterexample/contracted_nakayama_triples.json` has SHA-256 `fab1eec26d34f3eea3f4edc420e0bf4800300b5f2825094e8cfe4d2ba80ff9f6`.
