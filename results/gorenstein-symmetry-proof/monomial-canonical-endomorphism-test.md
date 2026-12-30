# Natural endomorphism modules for 311 monomial presentations

Date: 2026-09-12T22:32:32+09:00
Agent: /root
Status: verified-computationally, the exact GF(2) scope below

All 311 natural modules satisfy the proposed 2-tilting conditions.
There are 263 projective cases and 48 cases of projective dimension
one; every positive self-Ext vanishes. None reaches projective dimension
two, so this diagnostic does not test the most difficult part of the
proposed general lemma. No GSC counterexample or new symmetry theorem
is asserted.

## Scope and presentation

The quiver has vertices 1,...,5 and exactly one arrow a_ij:i->j for
each i<j. Products are in traversal order. Enumerate its ten paths of
length two in the order obtained from lexicographically ordered edges:

```text
a12 a23, a12 a24, a12 a25, a13 a34, a13 a35,
a14 a45, a23 a34, a23 a35, a24 a45, a34 a45.
```

A mask selects a nonempty subset of these paths as monomial relations.
Retain it exactly when no selected relation's second arrow is the first
arrow of another selected relation. There are 311 retained masks. Each
input is A=GF(2)Q/(selected paths), with no additional relations.
These are presentations, not a census of isomorphism classes.

The nonoverlap condition ensures global dimension at most two. Indeed,
the radical of a right vertex projective is the direct sum of its
outgoing arrow ideals. The kernel of the projective cover of an arrow
ideal aA is the direct sum of bA over relations ab. Each such bA is
projective: nonoverlap forbids every relation starting with b, so the
map e_target(b)A->bA is injective. A nonzero relation makes a simple's
minimal second projective term nonzero. Thus global dimension is exactly
two. Independently, the engine checks pd(DA_A)=2 on every input.

For each A, set T=DA and V=Tr(Omega T)=Ext_right-A^2(T,A), a left
A-module. The diagnostic uses the right module V over
E=End_left-A(V)^op. Taking direct sums after decomposing the contributions
from individual injectives preserves add(V). Residual repeated summands
are removed blockwise before constructing the natural action. The
recorded preliminary V and E dimensions therefore need not be basic
dimensions. The homological results are invariant under these Morita
reductions.

## Manifest

- Maintained program: `experiments/gorenstein-symmetry-proof/monomial-canonical-endomorphism-test.py`.
- Reproduction command: `uv run python experiments/gorenstein-symmetry-proof/monomial-canonical-endomorphism-test.py`.
- This command resumes an incomplete checkpoint and validates coverage
  when the checkpoint is complete. Add `--fresh` to recompute all inputs.
- Local output: `data/gorenstein-symmetry-proof/monomial-canonical-endomorphism-test.json`.
- Engine: QPA Rust Python bindings, `qpa-rust` 0.1.0; Python 3.12.11;
  field GF(2). The session QPA preflight passed.
- Shared natural-action code: `lib/natural_endomorphism_qpa.py`.
- Targeted tests: `uv run python -m unittest tests.test_natural_endomorphism_qpa`.
- Original completed run: `uv run python .research-scratch/gorenstein-symmetry-proof/2026-09-12-endomorphism-followup/run_monomial_probe.py`.
  Its completed records were migrated without repeating the census.
  The maintained worker was checked against original inputs 88 and 120.

QPA supplies every module and algebra operation. The natural action is
constructed from the endomorphism algebra's quiver generator images,
using row matrices. This convention gives the opposite of usual map
composition, as required for the natural right action. Block identities
are checked to induce idempotents, and natural-action conversion is
checked to preserve the dimension of each reduced block module.

Operational failures are retained in the output: an initial decomposition
timeout and two API/precondition failures were repaired and retried.
All 311 retained masks now have completed records. The per-input timeout
stops loudly with a checkpoint and does not turn an unfinished input into
a passing result. Repeating the command retries that input.

## Expected invariants and checks

| Endomorphism algebra | Inputs | Natural module pd | Positive self-Ext |
|---|---:|---:|---|
| semisimple | 263 | 0 | zero |
| nonsemisimple | 48 | 1 | zero |

For nonsemisimple inputs, the output records all natural-module syzygy
vectors through degree two and the Hom counts computing Ext^1 and Ext^2.
Since pd is at most one, all higher self-Ext vanish. In a semisimple
endomorphism algebra every module is projective, so no resolution is
needed. The universal regular-E coresolution from claim 114 then supplies
the remaining tilting axiom in every case.

Input 88 has relations a13 a34, a13 a35, a23 a34. Its A-dimension
is 24, E-dimension is 3, and radical dimension is 1. The natural-module
syzygy vectors are (14,4), (0,10), (0,0). The degree-one Hom counts
are (40,196,156), giving self-Ext dimension zero.

Input 120 adds a14 a45. Its two reduced blocks have natural-module
dimensions 17 and 7. Their projective dimensions are 1 and 0. The
degree-one Hom counts are (36,169,133) and (0,49,49), respectively.

The shared helper's tests also include a deliberately noncanonical
negative control. For the right projective e2A over
A=k(1 <-> 2)/(ab), its natural module over End_A(e2A)^op=k[t]/(t^2)
is the regular module plus the simple. The test detects dimension-one
self-Ext in degrees 1,2,3 and nonprojectivity through the same range.
Another test checks separate blocks and repeated summands. These tests
check the computational boundary; they do not independently certify the
311 algebra computations.

## Consequence for the campaign

This completes the selected diagnostic without refuting the canonical
tilting hypothesis. It provides no general projective-dimension bound,
no general self-Ext vanishing, and no vanishing of the Tor groups with
the canonical coefficient Hom_A(V,Q).

The theory step cannot be replaced by the mere existence of a short
coresolution. The definition of a quasi-generator in Tiago Cruz,
*Higher Morita--Tachikawa correspondence*, arXiv:2304.01370v1,
`source/HigherMT.tex:409-424`, additionally requires exactness after
applying Hom(-,M). Even for self-orthogonal quasi-generators, the general
projective-dimension bound is posed as a conjecture there
(`source/HigherMT.tex:522-554`), not supplied as a theorem. This does not
identify the canonical hypothesis with that conjecture; it identifies
an unjustified general inference that must be avoided.

The next mathematical requirement remains a vanishing argument using
the full DA coupling. Further examples from this monomial family have
diminishing value for that requirement.
