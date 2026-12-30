Date: 2026-08-24T23:34:11+09:00
Agent: codex
Type: correction

# Fixed-output gates are coupled by whiskering

## Correction

The fixed-output sparsity and contraction lemmas are correct as statements
about the projection of the Hochschild--Mitchell differential to one output
ray.  They do **not** decompose the global correction problem into independent
output-ray blocks.

Indeed, one elementary coefficient `h(s)=s'` contributes

```text
h(s)v = s'v
```

for every admissible right context `v`, and dually contributes `u s'` for
every left context `u`.  Ray cancellation says that for one fixed output
`omega` there is at most one context on each side, but as the output varies
the same scalar coefficient of `h(s)=s'` occurs in many projected gates.
Solving those gates separately would assign incompatible values to one
cochain coefficient.

There is a useful equivalent view.  The output equation for a nonzero product
`uv=s` expresses the correction of the composite `h(s)` in terms of the
corrections of `u` and `v`.  Eliminating all such output columns recursively
therefore expresses corrections of composite rays in terms of corrections of
irreducible rays.  This is exactly the preferred-factorization/Fox circuit
stabilization proved earlier.  After the elimination, the simultaneous
whiskering incidences reappear in the reduced arrow correction matrix.

Thus the all-morphism formulation is a clean sparse resolution of the Fox
matrix, but not by itself a solution of its transport compatibility.  The
fixed-output occurrence matrix remains useful for analyzing one gate or one
left-kernel projection, provided the shared cochain coefficients are retained
when gates are assembled.

Evidence status: **proved/agent**.

## Consequence for the campaign

The global unresolved statement remains a coupled transport theorem.  A
successful proof may use the sparse all-morphism resolution and contract its
degree-two projected transport pieces, but it must then prove compatibility of
the shared columns across all output rays.  Equivalently, it may eliminate the
output columns at once and prove the signed reduction theorem for the resulting
Fox matrix.  No claim of global occurrence-matrix reduction is currently
established.

## Canonical implications

The two preceding notes remain valid after replacing “the full correction
matrix reduces” by “each fixed-output projection reduces.”  Their former
claim that the arbitrary two-flag problem had been completely replaced is
withdrawn.  The preferred-factorization unit stabilization and the
chord-or-thin transit lemma remain the proved inputs to the coupled assembly
problem.
