# Computation: constraints on the ARC dimension-5,000 target

Date: 2026-10-09T17:49:29+09:00
Agent: /root
Status: verified-computationally for the finite scope below

## Scope and mathematical use

Reconstruct the four saved right modules G_i over the rational 200-dimensional
core E and check their socles. Also verify exact Cartan identities and
multiplicity arithmetic used in the
[reduction-obstruction proof](../../threads/auslander-reiten-counterexample/notes/2026-10-09-174708-arc-five-thousand-reduction-obstructions.md).

The proof deduces projective-freeness of every connecting extension in the
current family, lower bounds for specified fixed-evaluation replacements, and
an obstruction to the specified simultaneous two-term core mutations. These
are constructing-agent deductions, not direct computations with the final
connecting bimodule. The dimension-9688 ARC pair remains unmaterialized.
No all-degree Ext vanishing or global minimum is inferred from these tests.

## Program and inputs

Program:
[check_arc_5000_obstructions.py](../../experiments/auslander-reiten-counterexample/check_arc_5000_obstructions.py).

Run from the repository root:

```bash
uv run python experiments/auslander-reiten-counterexample/check_arc_5000_obstructions.py
```

Backend: Python QPA, `qpa-rust` 0.1.0, Python 3.12.11. All algebra and module
operations use QPA over Q. SymPy verifies scalar polynomial identities in
twelve variables; no numerical optimization is used by the verifier. The
output records its SymPy version. No GAP or randomness is used.

The two local inputs are

- `data/auslander-reiten-counterexample/tensor-first-core.json`, SHA-256
  `2929e40f2f5deb468eadec1f1dea1f8ae60ea5e044359cd789046c3eb7bbcfc0`;
- `data/auslander-reiten-counterexample/periodic-quotient-arc.json`, SHA-256
  `15ffe2b47663f99454716e3ce1af6392dedf6170c9bd946d89e8c3e1482e9d05`.

Their regeneration and full saved-resolution verification commands are in the
[periodic-quotient manifest](periodic-quotient-arc.md). This new check reads the
saved final action matrices; it does not rerun the four resolution searches.
Use QPA right modules, traversal-order paths, and vertex order ee,ef,fe,ff.

## Checks and output

The program reconstructs E and confirms dimension 200 and its Cartan matrix.
It then reconstructs each G_i, verifies its dimension vector, and computes
the following socles:

    G_ee: (0,0,0,1),       G_ef: (0,0,1,2),
    G_fe: (0,1,0,2),       G_ff: (1,2,2,0).

Every same-vertex socle multiplicity is zero. The cited proof explains why
this and the inherited projective-freeness of G_i exclude projective summands
in every extension by two copies of its corresponding simple.

The exact identities give dim V≥4256 when the evaluated kernel has fixed
dimension vector (48,32,32,18). Adding two regular branches and the two
diagonal copies of E gives the lower bound 5056 for the unreduced triangular
algebra. Preserving the evaluation on both sides gives the stronger bound
dim V≥5384, including integrality, and triangular dimension at least 6184.
These are restricted bounds, not bounds on all ARC examples or on subsequent
corners.

The program also checks positivity of all left and right projective
multiplicities of the existing F. It records the formal mutation Euler value
3456 as explicitly **not** a counterexample. The proof supplies the nonzero
shifted Hom obstruction. Finally, the corner Cartan matrix has determinant
4096 and its forced first left multiplicity is −17/2, excluding side
projectivity of the connecting bimodule after the corner.

Local untracked output:
`data/auslander-reiten-counterexample/arc-5000-obstructions.json`.
The successful 2026-10-09 output has 3338 bytes and SHA-256
`6c52f2485cc087052409759f18a7e47fe87172492f3240f862ad76f592f21551`.
It records the versions, input hashes, exact finite checks and scope. The
timestamp changes on regeneration; byte-identical output is not required.
