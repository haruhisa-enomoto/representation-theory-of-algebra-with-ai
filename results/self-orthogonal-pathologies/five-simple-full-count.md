# Arithmetic for the five-simple full-count nontilting example

Date: 2026-12-05T05:30:04+09:00
Agent: Codex, using the matrix triples and minor calculation of three_levels
Status: verified-computationally for the two indicated triples and the stated exact arithmetic

The [construction and the field argument](../../threads/self-orthogonal-pathologies/notes/2026-12-05-053004-a-five-simple-42-dimensional-full-count-nontilting-module-over-every-field.md) use three modules E,F,G on a three-level coefficient algebra. For the first matrix triple five integral path actions form a unimodular basis. The twenty relations in the certificate are therefore generators of the common relation lattice after arbitrary base change. The integral matrices of vertex maps, arrow maps and relation maps are the Hom complex obtained from the two-step diagonal resolution. Nonzero maximal minors establish their ranks away from the listed prime factors; the identity maps on equal modules and the complex condition give the opposite rank inequalities. The file records the chosen rows and columns of every minor.

The finite QPA checks are over ℚ, 𝔽₂, 𝔽₃, 𝔽₅, 𝔽₇, 𝔽₁₁, 𝔽₁₃, 𝔽₂₉, 𝔽₁₁₃ and 𝔽₂₅₀₅₇. The second triple is used in characteristics 3,5,7,11,29. In each case the coefficient algebra has dimension 18, and top E and soc G have multiplicities (2,0,0) and (0,0,2). Nonzero Hom occurs only on the diagonal, where it is one-dimensional. Every first Ext vanishes. The second Ext dimensions are 5 from E to F, 20 from E to G, 5 from F to G, and zero otherwise. The argument using the integral minors and extension of scalars is what extends the finite checks to all fields.

Reproduce from the repository root with the [exact program](../../experiments/self-orthogonal-pathologies/five_simple_full_count.py).

```sh
uv run python experiments/self-orthogonal-pathologies/five_simple_full_count.py --output data/self-orthogonal-pathologies/five-simple-full-count.json
```

The run used qpa-rust 0.2.1, NumPy 2.5.1 and SymPy 1.14.0. The SHA-256 of the indicated JSON is b67c8d17b23304a02bdb1760f2cc3fe3357989226e4fa4ee1f01f50607ffeb0f.

## Uniform integral forms in dimensions 35 and 42

For the [35-dimensional example](../../threads/self-orthogonal-pathologies/notes/2026-12-05-062953-a-faithful-five-summand-nontilting-module-in-dimension-35.md), a four-by-four tensor and three tuples of endpoint maps have thirty nonzero coefficients, all equal to one. The four-dimensional path basis, three middle factorizations of ranks 6,5,6, and all eighteen group-differential ranks have integral unit minors. QPA checks every ordered pair and both endpoints over ℚ, 𝔽₂ and 𝔽₃. The upper triangular second-extension multiplicities are 4,12,4. The [uniform 42-dimensional example](../../threads/self-orthogonal-pathologies/notes/2026-12-05-062953-three-marked-slices-of-an-integral-five-by-five-tensor.md) has unit minors for all its analogous tests and was also run through QPA over ℚ and 𝔽₂.

```sh
uv run python experiments/self-orthogonal-pathologies/five_simple_full_count.py --four-arrows --output data/self-orthogonal-pathologies/five-simple-dimension-35.json
uv run python experiments/self-orthogonal-pathologies/five_simple_full_count.py --uniform --output data/self-orthogonal-pathologies/five-simple-full-count-uniform.json
```

SHA-256 for the two JSON files in command order is 0d235fb109370da0553090b850c3d20cf975350a584742d0dbb7ab6f26c0ed4d and 606a93f01953bcc247eb50c24a572388b15d274b240e78cc52c9feb168417927.
