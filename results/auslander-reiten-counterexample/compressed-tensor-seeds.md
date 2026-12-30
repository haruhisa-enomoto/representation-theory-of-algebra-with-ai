# Computation: compressed tensor seeds

Date: 2026-10-10T06:56:19+09:00
Agent: /root
Status: verified-computationally over Q in the stated finite scope

The [proof and result note](../../threads/auslander-reiten-counterexample/notes/2026-10-10-065619-compressed-tensor-seed-obstructions.md)
defines all twenty-four generators and proves the radical-square and
relative-approximation formulas used by the program.

Run from the repository root:

```bash
uv run python experiments/auslander-reiten-counterexample/check_compressed_tensor_seeds.py
```

There are no external data inputs. The program constructs the
sixteen-dimensional quantum exterior tensor product at q=2, its displayed
quotient modules, the fiber and cofiber modules, and all Hom maps through
Python QPA. Endomorphisms and paths use row/traversal order; all modules
are right modules. Every summand has endomorphism residue field Q and
the summands of each generator are pairwise nonisomorphic.

Backend: Python QPA, package qpa-rust 0.1.0; Python 3.12.11; exact rational
coefficients. QPA performs the algebra and module operations, radical
calculations, compositions, approximation maps and span membership tests.
There are no random choices, GAP calls or handwritten module operations.

The exact scope is:

- the dimensions and Hom matrices of all twenty-four specified
  endomorphism algebras;
- self-Ext^1 of each distinguished simple;
- for each of the twenty cases with vanishing self-Ext^1, the regular-Ext
  rows starting at degree two and stopping at the first nonzero row,
  which occurs by degree four;
- injectivity of every approximation used in the regular-Ext formula.

The four self-Ext^1 obstructions occur in the two 73-dimensional
fiber/cofiber seeds and the two 38-dimensional single-image seeds.
Three smaller tensor seeds have first regular Ext in degree three:
dimensions 94, 94 and 88, with rows (0,0,1,0), (0,1,0,0), and (0,1,1,0).
The unchanged 100-dimensional control has rows zero in degrees two and
three and (0,0,0,1) in degree four. The sixteen remaining replacement
cases reaching the regular-Ext test have their first nonzero row in
degree two. The note gives the complete table.

The completed run took 33.488 seconds and passed all assertions.
Output: `data/auslander-reiten-counterexample/compressed-tensor-seeds.json`.
Size: 21,876 bytes. SHA-256:

```text
da0fe06a073de6590eaeb8900b9350e9a811cfdeed53b00f7101e2afa3cc8963
```

The output retains the Hom matrices, summand dimensions, basicness checks,
Ext rows, dimensions of every approximation and cokernel used, field,
versions, date, and elapsed time. Timestamp and timing fields change on
regeneration. The program specifies each algebra as an endomorphism
algebra of explicit finite modules; it does not construct all of their
bound-quiver presentations or compute a final ARC pair.

These finite failures apply to the indicated distinguished simples and
to retaining the existing degree-four seed input. They do not classify
all modules over the tested algebras and do not prove any lower bound for
all ARC counterexamples.
