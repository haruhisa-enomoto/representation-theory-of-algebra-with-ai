# Maximal-annihilator coupling designs cannot reach all-degree rigidity

Date: 2026-07-22T00:03:05+09:00
Agent: claude

Context: continuation of the exotic-rigidity program
(`2026-07-21-234709-exotic-rigidity-frontier.md`).  The target was a rigid,
ultimately self-orthogonal module with exotic End-residue built as a layered
twisted extension of Kronecker point modules, over the admissible algebra
with the most relations available — the truncated maximal annihilator.
This note records the closure of that specific route with its data.

## Construction scheme

On bipartite two-vertex quivers (forward arrows acting block-diagonally by
the layer structures, return arrows acting by strictly triangular
intertwiner couplings), take `M` with layer pattern given by a
Frobenius-orbit of Kronecker point structures, and let the algebra be
`F_2 Q / (Ann-relations up to the shift-truncation length)`.  Since
`Ext^1` only shrinks under passing to quotient algebras, this minimizes
`Ext^1(M,M)` over all admissible hosts of `M` on the given quiver.

## Results (machine, GF(2))

- Two layers, `F_4` (`t^2+t+1`), quiver `(a,b;c)` then `(a,b;c,d)`:
  `Ext^1(M,M) = 2` at the tailored algebra `A*` (11-dim) and still 2 at the
  full truncated annihilator (12-dim).  Diagnostic: the surviving channels
  are the `(a,b)` corner blocks (top layer to bottom layer); any relation
  word contains a return arrow, and its differential against a corner
  perturbation overshoots the two-step filtration, so these channels are
  relation-immune on every admissible host.  With both boundary layers at
  the same point (forced for `F_4`, Frobenius period 2), the corner
  channel survives coboundaries: floor `Ext^1 >= 2`.
- Three layers, `F_4`: same floor 2 (period 2 makes layers 1 and 3
  isomorphic; the new corner reproduces the same immunity).
- Three layers, `F_8` (`t^3+t+1`, layers at `z, z^2, z^4` pairwise
  distinct): the corner now dies against coboundaries (the Sylvester
  operator `T -> ZT - TZ^4` is invertible precisely because the boundary
  points differ).  Machine floor across coupling configurations
  (one, two, three independent couplings; non-collinear coupling triples
  in the intertwiner plane; an extra forward arrow made things worse):
  `Ext^1(M,M) = 3`, one `F_8`-line of joint multi-arrow deformations not
  visible to per-arrow analysis.
- **Higher degrees explode.**  At the best configuration
  (`Ext^1 = 3`, algebra dimension 35):

  ```text
  Omega^1 M = (18,24),  Ext^2(M,M) = 12,
  Omega^2 M = (27,36),  Ext^3(M,M) = 30,
  Omega^3 M = (63,84),  Ext^4(M,M) = 60,
  Omega^4 M = (126,162), Ext^5(M,M) = 120.
  ```

  The truncated annihilator minimizes `Ext^1` but is homologically wild:
  syzygies of `M` grow geometrically and higher self-extensions grow
  linearly-exponentially.  Even a hypothetical `Ext^1 = 0` variant would
  be nowhere near all-degree self-orthogonality.

## Lesson and reorientation

Minimizing `Ext^1` by relation-saturation optimizes the wrong functional:
all-degree vanishing requires the ambient algebra to give `M` a controlled
resolution (finite or periodic), which the annihilator truncation
destroys.  The exotic-End hunt should therefore be homology-first:

1. start from algebra classes where some modules have finite or periodic
   resolutions with all-degree self-orthogonality achievable (the
   campaign's other axes), and look for exotic End-residues there; or
2. search higher module dimensions of ordinary wild algebras for
   Frobenius-conjugate rigid orbit pairs directly (End-residue-flagged
   enumeration; existing scans reach dimension 6-7 only); or
3. abandon the exotic route for the current session and press the other
   axes (parameter-generic families, semi-Gorenstein orthogonal pairs,
   commutative `m^4` rings).

No claim-level statement is recorded from this note beyond the machine
data; the "floor" statements are verified only in the computed
configurations (the 2-layer immunity argument is proof-shaped but its
write-up is not load-bearing for anything downstream yet).
