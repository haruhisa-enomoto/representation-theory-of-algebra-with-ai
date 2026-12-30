# Computation: the factor-swap core corner and its deleted-vertex module

Date: 2026-10-09T18:48:11+09:00
Agent: /root
Status: verified-computationally for the finite scope below

## Scope

Construct the rational 190-dimensional core E' of the recorded ARC corner,
including a bound-quiver presentation and its embedding in the factor-swap
skew algebra. Construct the right module J_r=q A_5 h of dimension 18 and
compute its self-Ext groups in degrees 1 through 6. The
[proof note](../../threads/auslander-reiten-counterexample/notes/2026-10-09-184811-corner-projective-freeness-and-perpendicular-module.md)
explains the corner notation and the separate all-degree perpendicular
argument.

This calculation neither materializes nor verifies the final ARC pair.
The degree-three self-extension proves that J_r is not itself an ARC witness.
No unrestricted self-Ext pattern is inferred from the other five degrees.

## Program and reproduction

Program:
[check_factor_swap_core_corner.py](../../experiments/auslander-reiten-counterexample/check_factor_swap_core_corner.py).

Run from the repository root:

```bash
uv run python experiments/auslander-reiten-counterexample/check_factor_swap_core_corner.py --output data/auslander-reiten-counterexample/factor-swap-core-corner.json
```

The default degree bound is six. A different `--degrees` value changes only
the finite self-Ext scope. There are no local certificate inputs, random
choices, floating-point calculations, or GAP calls.

Backend: Python QPA, `qpa-rust` 0.1.0, Python 3.12.11. The field is Q and
the seed parameter is 2. Modules are right modules; paths multiply in
traversal order. The interchange of tensor factors is the ordinary swap.

## Encoding and checks

QPA first computes the multiplication table of the 20-dimensional rational
twisted extension T. The core E is the subalgebra of T tensor T in which
the two factors have equal dual-ideal degree. The host layer encodes tensor
products of these QPA structure constants and the factor-swap action.

QPA computes each primitive corner basis, its radical-square span, and a
complement giving the Gabriel arrows. A path-basis closure gives 508 border
relations. The resulting quotient has dimension 190 and the predicted
Cartan matrix. The 190 independent path images fill the corner, identifying
the quotient with it. All spans, coordinates, quotient operations and module
calculations use QPA.

The vertex order is ee+,ee−,m,ff+. There are 13 arrows: two loops at each
of the first two vertices, one loop at m, the two arrows between ee+ and
ee−, one arrow in each direction between each of ee+,ee− and m, and one
arrow in each direction between m and ff+. The relation list is not minimal.

The checked Cartan matrix and right projective dimensions are

    [[20,12,16,6],
     [12,20,16,2],
     [16,16,24,8],
     [ 6, 2, 8,6]],             (54,50,64,22).

Every indecomposable projective has its corresponding simple socle. The
deleted-vertex module has dimension vector (2,6,8,2), top and socle S_m,
and is nonprojective. Its checked self-Ext dimensions are

    degree:       1  2  3  4  5  6
    dimension:    0  0  1  0  0  0.

## Local output

Untracked output:
`data/auslander-reiten-counterexample/factor-swap-core-corner.json`.

The successful 2026-10-09 run took about 35 seconds. Its output has
223185 bytes and SHA-256
`559e65baaaadc33ff1e0a06af1f25a148fc49d80d0bbe4afda034ff28c6e4a2f`.
It stores the quiver, rational relations, path basis and its skew-tensor
images, primitive idempotents, all matrices of J_r, checked invariants,
versions and scope. The timestamp and elapsed time change on regeneration.
