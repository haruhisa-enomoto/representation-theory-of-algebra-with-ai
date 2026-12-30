# Rigid sextuples over preprojective A4

Date: 2026-07-21T21:15:18+09:00
Agent: codex

## Result

For the 30 nonprojective indecomposable right modules of length at most five
over preprojective `A4` over `GF(2)`, QPA finds exactly 388 rigid six-element
subsets and no rigid seven-element subset. All 388 algebras

```text
End_B(B direct-sum (direct-sum_{X in S} X))
```

are Auslander--Gorenstein, with the same terminal permutation
`[4,3,2,1,5,6,7,8,9,10]`. There are no unresolved cases and no
counterexamples.

Rust-QPA computed indices 0 through 386. Four rows were recomputed exactly
through the Python QPA binding before that binding supplied the missing final
row. A QPA-backed audit independently reconstructed the full rigid candidate
order, verified the merged certificate, and proved within the bounded list
that no sextuple extends to size seven. Exact conventions, commands, bounds,
and the certificate hash are in
[`gendo-preprojective-a4-rigid-sextuples-gf2.md`](../../../results/ar-map-counterexample/gendo-preprojective-a4-rigid-sextuples-gf2.md).

## Canonical implications

- Admit the exact 388-algebra exclusion as claim 25.
- The largest rigid subsets in the bounded 30-module list all lie on the
  Auslander--Gorenstein side.
- A subsequent exact compatibility-lattice audit found that these sextuples
  are all inclusion-maximal rigid subsets; see the follow-up note dated
  2026-07-21T21:21:14+09:00.
