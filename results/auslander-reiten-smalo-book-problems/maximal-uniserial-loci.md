# Maximal-uniserial obstruction ideals and QPA checks

Date: 2026-09-06T06:26:36+09:00
Agent: codex
Status: verified-computationally at the scope below

The [P4 proof](../../threads/auslander-reiten-smalo-book-problems/notes/2026-09-06-062412-maximal-uniserial-length-criterion.md)
gives an unrestricted theorem over algebraically closed fields. This record
checks its explicit equations on five algebras.

## Reproduction and conventions

Run from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-reiten-smalo-book-problems/maximal_uniserial_loci.py --output data/auslander-reiten-smalo-book-problems/maximal-uniserial-loci.json
```

The QPA preflight passed. The complete run finished at
2026-09-06T06:21:34+09:00.

- Source: [maximal_uniserial_loci.py](../../experiments/auslander-reiten-smalo-book-problems/maximal_uniserial_loci.py).
- Output: `data/auslander-reiten-smalo-book-problems/maximal-uniserial-loci.json`.
- Algebra and module engine: source-faithful QPA Rust port, Python binding
  `qpa-rust 0.1.0`.
- Polynomial engine: SymPy 1.14.0, Gröbner ideals over QQ.
- Module checking field: F_3; algebra dimensions and Loewy lengths also
  checked over QQ.
- Module side: QPA right modules, equivalently the proof's left modules
  over the opposite algebra. Input paths are listed in traversal order;
  formal column matrices are transposed to obtain QPA row actions.

SymPy constructs the formal relation and extension equations and performs
commutative ideal arithmetic. QPA constructs the actual algebras and checks
the specialized modules, including their relations and radical series.

## Scope and results

Every short-uniserial chart and every possible rank stratum is processed.
Branches are pruned only after a Gröbner basis certifies the unit ideal.
There is no coverage cap. Nonempty obstruction strata and their Gröbner
bases are preserved in the output. The symbolic ideal computations decide
the property over C for these presentations, by the proof's base-extension
and Nullstellensatz argument.

| Algebra | Dimension | Loewy length | Every maximal uniserial has that length over C |
|---|---:|---:|---|
| Two loops, all length-three paths zero | 7 | 3 | Yes |
| Exterior algebra on two generators | 4 | 3 | No |
| Path algebra of 0->1->2 and 0->3 | 8 | 3 | No |
| Path algebra of 0->1->2 | 6 | 3 | Yes |
| Two isolated vertices | 2 | 1 | Yes |

For the exterior algebra, the complete length-two charts on either loop
are obstructed. For the unequal-branch quiver, the chart on 0->3 is
obstructed. The positive examples have no nonempty obstruction stratum.
The accompanying proof also verifies these conclusions directly.

The separate QPA comparison exhausts the normalized chart points and all
one-simple extension assignments over F_3:

| Quantity | Count |
|---|---:|
| Short-uniserial chart points, with chart repetitions retained | 26 |
| Extension matrix assignments | 2,118 |
| Assignments satisfying the algebra relations | 1,254 |
| Assignments with uniserial middle module | 924 |

For every assignment, the linear relation test agrees with QPA's checked
module constructor. For every valid module, the adjacent-coordinate test
agrees with QPA's radical-layer test for uniseriality. All comparisons pass.
These counts concern chart representatives and assignments, not isomorphism
classes.

The finite-field enumeration does not establish the theorem over other
fields. The general proof and the symbolic ideal calculations have their
separate scopes stated above.
