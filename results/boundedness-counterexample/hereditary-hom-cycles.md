# Hereditary Hom-cycle source computations

Date: 2026-09-13T16:49:11+09:00
Updated: 2026-09-13T17:32:56+09:00
Agent: /root
Status: verified-computationally only at the completed scopes below

## Sources and exact evidence

Two explicit hereditary algebras over GF(2) were tested.

`a31` is the path algebra of 0→1→2→3 and 0→3, of dimension eleven
and rank four. The fourteen modules are the four projectives, four
injectives, and six thin modules with dimension vectors

    (0,1,0,0), (0,0,1,0), (1,0,0,1),
    (0,1,1,0), (1,0,1,1), (1,1,0,1),

all supported arrows acting by one. The first six form the displayed
rank-three-tube pattern; the calculations use these matrices directly.

`d5` is the nineteen-dimensional, rank-six path algebra of
2→0←3, 0→1, and 4←1→5. Its thirty-module pool is defined and proved
individually exceptional over every field in the
[construction note](../../threads/boundedness-counterexample/notes/2026-09-13-164911-hereditary-hom-cycles-and-inner-gradings.md).
The QPA cross-Hom and cross-Ext tables have only GF(2) scope.

Completed exact decisions:

| Source and scope | Vertices | Edges | Target excluded | Search nodes |
| --- | ---: | ---: | ---: | ---: |
| a31, all fourteen modules, unshifted tensor square | 196 | 9,821 | 17 | 196,158 |
| Six regular modules, unshifted tensor square | 36 | 189 | 5 | 9 |
| Six regular modules, unshifted tensor cube | 216 | 8,073 | 9 | 3,627 |
| Six regular modules, unshifted tensor fourth power | 1,296 | 380,295 | 17 | 176,824,371 |

The fourth-power decision took 106.75 seconds. These regular-only
thresholds test excess over the restricted Euler-pairing rank 2^t;
they are not the ambient Boundedness threshold 4^t. No all-power
conclusion follows from these finite decisions.

Two larger decisions were interrupted after the short-tensor proof below
covered their scopes: a31 tensor
square with shifts 0,1,2 (588 vertices, 96,538 edges, target 17), and
the full d5 unshifted tensor square (900 vertices, 250,832 edges,
target 37). Neither completed with solver UNSAT. Their process
termination records are in `short-searches-interrupted.json`.

## Short-power proof and an eight-cycle construction

The later [internal-degree theorem](../../threads/boundedness-counterexample/notes/2026-09-13-173256-internal-hom-degree-bounds-all-hereditary-tensor-powers.md)
strengthens the a31 result below to every tensor power and arbitrary
shifts over every field. Its source certificate assigns path-length
gradings to all fourteen modules, checks their homogeneous QPA Hom
bases, and verifies a strict internal-degree potential on every
Hom-nonzero/Ext-zero pair. The eight-cycle's graded Euler determinant
is 1−z^12. This theorem does not automatically transfer to d5.

The [proof note](../../threads/boundedness-counterexample/notes/2026-09-13-171252-short-tensor-bounds-and-a-cyclic-self-orthogonal-family.md)
now gives the Boundedness bound for both complete recorded source pools
through tensor length three, with arbitrary integer shifts, over GF(2).
It checks that the Hom-nonzero/Ext-zero graph has only one nontrivial
strongly connected component, the same directed six-cycle in each pool.
The regular square and cube graph decisions, plus three finite short-cycle
decisions, exclude Hom cycles through tensor length three. Triangularity
by shift and then by Hom order gives the rank bound.

A separate fixed-candidate calculation verifies eight sixfold products
of the six regular `a31` modules with all positive Ext zero and Hom
matrix I+P_8. Their endomorphism algebra is the radical-square-zero
oriented eight-cycle; its Cartan rank is seven. A determinant-one
minor of their class matrix proves primitive independence. The thin
source presentations have field-independent Hom/Ext tables, so the
note proves this construction over every field. The ambient rank is
4096, not seven: this is not a Boundedness counterexample.

Finally, an exact rank-cut certificate excludes dependent classes for
any compatible directed eight-cycle of words in these six regular
letters, in arbitrary tensor length. The reduction uses 56 possible
normalized columns and the fact that adding nonzero tensor factors
preserves independence. The certificate has 201 independent column
subsets of size two or three. Its verifier checks their explicit
8×9 or 8×27 tensor matrices over Q and then checks the remaining
Boolean problem is UNSAT. Discovery used Gram matrices, so verification
does not reuse that rank calculation. Both Boolean checks use Z3;
there is no independent SAT-proof checker. The full scope and
field-independence argument are in the note.

## Conventions and exactness

All modules are right modules, matrices act on rows, and paths are
traversed left to right. The algebras are hereditary, so the computed
Hom and Ext¹ matrices determine every graded Hom group of the source
modules. Every source has End=k and Ext¹=0. Graded Künneth then
determines all positive Ext between tensor words. With shifts, the
compatibility test uses the exact highest-degree inequalities from
`lib/graded_tensor_words.py`.

The all-shifts problem is not identified with the range 0,1,2. The
latter is explicitly a finite shifted scope. A target clique would be
a candidate needing its module presentations and distinctness audited.

## Manifest

Program:
[hereditary-hom-cycle-pools.py](../../experiments/boundedness-counterexample/hereditary-hom-cycle-pools.py).
The exact Rust graph decision program is
[max_clique.rs](../../experiments/boundedness-counterexample/tensor-word-capacity/max_clique.rs).
The algebra and module computations use qpa-rust 0.1.0 through its
Python binding; Python version 3.12.11. All coefficient calculations
are over GF(2). The completed original runs were promoted from scratch
with their original commands and output timestamps, not repeated for
byte comparison. The promoted command-line program was checked against
the cached source records.

Local data under `data/boundedness-counterexample/hereditary-hom-cycles/`:

- `a31-profiles.json`: all 196 ordered-pair profiles and source labels;
- `d5-profiles.json`: all 900 ordered-pair profiles and explicit matrices;
- `a31-t2-s0.json`: the completed full unshifted square decision;
- `a31-regular-results.json`: the three completed regular-only decisions.
- `cycle-bound-certificate.json`: source component checks, two small
  regular graph decisions, and the three short-cycle decisions;
- `cycle-bound-regular-t2.clq`, `cycle-bound-regular-t3.clq`: the two
  exact regular compatibility graphs used by that verifier;
- `eight-cycle-certificate.json`: six source QPA tables, all 64 Ext
  polynomials through degree six, the Hom matrix and class minor;
- `eight-cycle-class-independence.json`: 201 rank cuts and their
  explicit-matrix and Boolean verification;
- `internal-degree-bound.json`: explicit fourteen-module graded
  presentations, all homogeneous Hom-basis degrees, the strict
  potential and the eight-cycle degree sum;
- `short-searches-interrupted.json`: operational termination record
  of the two large searches covered by the new short-power proof.

The new programs use Python 3.12.11, qpa-rust 0.1.0 for source module
computations, NetworkX 3.6.1, Sympy 1.14.0 and Z3 5.0.0.
The rank-cut discovery completed in 1.73 seconds with
1469 small Gram-rank checks; it was preserved and then checked against
explicit tensor matrices, not rerun merely for byte identity. Exact
commands used for the new certificates:

```bash
uv run python experiments/boundedness-counterexample/hereditary-tensor-cycle-bound.py --clique-solver .research-scratch/boundedness-counterexample/2026-09-13-derived-orthogonal/max-clique
uv run python experiments/boundedness-counterexample/self-orthogonal-eight-cycle.py
uv run python experiments/boundedness-counterexample/eight-cycle-class-independence.py --verify .research-scratch/boundedness-counterexample/2026-09-13-tube-cycle/eight-rank-cuts-result.json
uv run python experiments/boundedness-counterexample/hereditary-internal-degree-bound.py
```

For a fresh rank-cut discovery, omit `--verify`; the same tracked
program searches and verifies the resulting certificate. To recheck
the preserved result without scratch, pass
`--verify data/boundedness-counterexample/hereditary-hom-cycles/eight-cycle-class-independence.json`.
The fixed eight-cycle verifier regenerates its source data directly
with QPA; the short-power verifier takes the two earlier source
profiles as inputs.
The internal-degree verifier regenerates the fourteen modules, takes
the earlier source Ext table and fixed eight-cycle words as inputs,
and checks Hom-basis degree and potential inequalities. All its
source arrow matrices are partial permutations. The proof explains
why the GF(2) Hom/Ext and homogeneous-degree checks therefore hold
over every field.

The tracked source program regenerates the presentations, including
the projective and injective modules not listed by matrices here. To
generate fresh profiles without disturbing the preserved outputs, use
a different `--data-dir`:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/boundedness-counterexample/hereditary-hom-cycle-pools.py d5 --profiles-only --data-dir .research-scratch/boundedness-counterexample/hom-cycle-replay
mkdir -p .research-scratch/boundedness-counterexample/hom-cycle-replay
rustc -O experiments/boundedness-counterexample/tensor-word-capacity/max_clique.rs -o .research-scratch/boundedness-counterexample/hom-cycle-replay/max-clique
```

Representative complete decisions, from the repository root:

```bash
uv run python experiments/boundedness-counterexample/hereditary-hom-cycle-pools.py a31 --clique-solver .research-scratch/boundedness-counterexample/hom-cycle-replay/max-clique
uv run python experiments/boundedness-counterexample/hereditary-hom-cycle-pools.py a31 --regular-only --tensor-length 4 --target 17 --clique-solver .research-scratch/boundedness-counterexample/hom-cycle-replay/max-clique
```

The same regular-only command with tensor length 2 and target 5, or
length 3 and target 9, reproduces the smaller completed decisions.
The two now-unnecessary graph decision commands were:

```bash
uv run python experiments/boundedness-counterexample/hereditary-hom-cycle-pools.py a31 --max-shift 2 --clique-solver .research-scratch/boundedness-counterexample/hom-cycle-replay/max-clique
uv run python experiments/boundedness-counterexample/hereditary-hom-cycle-pools.py d5 --clique-solver .research-scratch/boundedness-counterexample/hom-cycle-replay/max-clique
```

Their mathematical scopes are covered by the short-power proof above;
repeating them is unnecessary. The separate temporary class-relation
integer search was also interrupted after the rank-cut certificate
excluded its entire scope. It is not another solver UNSAT result.
