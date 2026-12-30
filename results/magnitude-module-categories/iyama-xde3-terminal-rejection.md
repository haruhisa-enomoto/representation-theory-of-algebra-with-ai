# Iyama XDE(3): exact terminal-rejection certificate

Date: 2026-08-21T08:37:13+09:00

## Command

```text
uv run python \
  experiments/magnitude-module-categories/verify_iyama_xde3_terminal.py
```

The verifier uses the repository `qpa` Python binding to the source-faithful
Rust QPA engine.  The session preflight reported port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  The coefficient field is
`GF(2)`.  QPA uses right modules and traversal-order paths.  Indecomposables
are obtained by uncapped Auslander--Reiten knitting; no bounded-length module
census is used.

## Algebra and scope

The algebra is Iyama IV, Example XDE(3): two vertices, a loop `b:1->1`,
arrows `a:1->2` and `c:2->1`, and traversal-order relations

```text
ac=b^2,                 b^4=0,                 ca=cba.
```

These are `ca=b^2`, `b^4=0`, and `ac=abc` in Iyama's right-to-left path
notation.  The program reconstructs the complete AR quiver, simulates every
order of Drozd--Kirichenko rejection at nonsimple projective--injective
vertices, and checks the resulting finite translation quiver.

## Certified output

The initial AR quiver has

```text
N=20, A=34, E=18, rank=2, surplus=2, PI=2, beta=3.
```

Rejecting the dimension vectors `(2,2)` and `(4,2)` in either order gives the
same terminal state.  It has

```text
N=18, A=30, E=16, rank=2, surplus=2, PI=0, beta=3.
```

The terminal AR quiver still has an oriented cycle.  Its stable part has 12
vertices, 18 internal arrows, AR Euler characteristic 6, and four tau-orbits
of length three.  The orbit graph has three edge classes and degree sequence
`(1,1,2,2)`, hence tree class `A4`.  The transient part has six vertices, no
internal arrows, and four meshes, hence raw surplus 8; twelve cross-arrows
reduce the total to `6+8-12=2`.

The local adjacent-mesh-slot matching covers only 28 of the 30 terminal
arrows (and 32 of 34 initially).  Thus neither absence of nonsimple
projective--injectives nor local slot matching reduces the conjecture to the
directed or special-biserial case.

