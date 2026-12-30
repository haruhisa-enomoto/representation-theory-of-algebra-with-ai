# Computation: brick reductions of the rational homological seeds

Date: 2026-10-10T18:30:46+09:00
Agent: pi / openai / gpt-6-astra
Status: verified-computationally for the finite scope below

## Scope and mathematical evidence

The [constructing-agent proof](../../threads/brick-semibrick-bicompact/notes/2026-10-10-182757-homological-seeds-and-affine-brick-quotients.md)
classifies all bricks of the rational ten-dimensional seed C and its
twenty-dimensional sign-twisted extension T. It also constructs an infinite
three-dimensional semibrick and a generic brick on the 190-dimensional core
R, the 7708-dimensional ARC algebra, and its symmetric trivial extension.
This computation verifies the finite identities used in that proof; it is
not a bounded search presented as an exhaustive classification.

Exact computational scope:

- C: specified central nilpotent quotient sequence of dimensions 10,9,5,4;
- T: specified central nilpotent quotient sequence of dimensions 20,17,16;
- all endomorphism and mutual Hom dimensions of the four/six displayed
  modules, their distinctness, self-Ext-one dimensions, and semibrick subsets;
- the input core presentation has dimension 190, and every one of its 508
  relations maps to zero in the seven-dimensional unbound affine path algebra;
- three members, at parameters 0,1,2, of the displayed affine family.

The central generators are checked directly against every algebra generator
and raised to a proved-sufficient nilpotence test bound. No centre-basis
heuristic is used. All algebra multiplication, quotient reductions, module
relation checks, Hom and Ext calculations use Python QPA.

## Input and reproduction

The sole external computation input is the existing local certificate

    data/auslander-reiten-counterexample/factor-swap-core-corner.json

with SHA-256

    559e65baaaadc33ff1e0a06af1f25a148fc49d80d0bbe4afda034ff28c6e4a2f.

It supplies the vertices, arrows and rational border relations of R. Its
[own manifest](../auslander-reiten-counterexample/factor-swap-core-corner.md)
identifies it with the corner construction. If absent, regenerate it first:

```bash
uv run python experiments/auslander-reiten-counterexample/check_factor_swap_core_corner.py \
  --output data/auslander-reiten-counterexample/factor-swap-core-corner.json
```

Then run the new, finite verifier from the repository root:

```bash
uv run python experiments/brick-semibrick-bicompact/check_homological_seed_brick_reductions.py \
  --output data/brick-semibrick-bicompact/homological-seed-brick-reductions.json
```

`--corner-input` selects another regenerated copy of the same mathematical
presentation. The verifier records its actual digest; it does not require a
fixed QPA Git revision or the old input's package version. Recreating the
upstream certificate can change its timestamp and hash without changing the
presentation. This session reused it rather than rerunning its discovery.

Backend: `qpa-rust` **0.2.0**, imported as `qpa`; exact rational coefficients.
The qpa preflight passed. Paths multiply in traversal order and modules are
right modules with row matrices. There is no randomness, floating-point
arithmetic, GAP calculation, broad enumeration, or added dependency.

## Expected invariants

The seed module order is S_e,S_f,R_u,R_t, followed for T by B_u,B_t.
Their self-Ext-one dimensions are

    C: 1,0,1,1
    T: 2,0,2,2,0,0.

All displayed endomorphism dimensions are one. Each list has only one
semibrick of size two, {S_e,S_f}, and none larger; together with singletons
and the empty set, the totals are six and eight. Completeness of the module
lists follows from the top--socle proof, not these finite tests.

The affine quotient kills v3 and all arrows except a2,a3,a9, whose images
are the direct arrow 0->1 and the two-step path's arrows 0->2->1. All 508
source relation images vanish. For parameters 0,1,2, the Hom matrix is the
identity matrix. Self-Ext-one over the hereditary target is (1,1,1), whereas
self-Ext-one over R is (2,1,1). Thus the check does not incorrectly identify
Ext groups before and after inflation.

## Output and evidence boundaries

New local output:

    data/brick-semibrick-bicompact/homological-seed-brick-reductions.json

The successful October 10 run produced 6505 bytes, SHA-256

    0473c9157e9533fab8b9deffb4d6affa898de5391324c7c24d72a546f0788012.

The file contains the central generators and dimensions, all displayed
module matrices, Hom matrices and Ext dimensions, semibrick subsets, the
core input digest, the quotient generator map, and finite family checks.
It is intentionally untracked. The tracked program and this manifest
specify its reproduction without assuming that a clone contains `data/`.

The note separately proves the exhaustive brick classification, the entire
parameter family, the generic brick, characteristic-zero scalar extension,
and transfer through the large algebras' quotient maps. No final ARC module
or full connecting bimodule is materialized here. No independent audit of
these new proofs was performed. No counterexample to Asai or another
campaign target has been established.
