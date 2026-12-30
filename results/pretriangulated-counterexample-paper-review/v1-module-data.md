# Computation: arXiv:2608.09777v1 module data

Date: 2026-08-11T14:58:30+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Verify over `GF(2)` the finite-dimensional module calculations used in
Propositions 3.3 and 3.6 of Chen--Liu--Lu--Zhang,
arXiv:2608.09777v1. The computation checks the displayed module `M`, constructs
the Auslander--Reiten middle term `A` and the unique nonsplit extension middle
term `B`, and checks exactly the syzygy, stable-Hom, and stable-endomorphism
claims used in the failure of the four-by-four property.

The computation does not verify the abstract Heller correspondence or the
categorical four-by-four argument; those are audited in the thread note.

## Conventions and encoding

- Coefficient field: `GF(2)`.
- Algebra: the 35-dimensional preprojective algebra `Pi(A_5)` with vertices
  `1,...,5`, arrows `a_i:i+1->i` and `b_i:i->i+1`, and the five relations in
  arXiv:2608.09777v1, TeX lines 476--500.
- Module side: finite-dimensional right modules.
- Matrices act on row vectors. For an arrow `i->j`, the action matrix has shape
  `dim(M_i) x dim(M_j)`.
- The paper composes paths right-to-left. QPA multiplies paths in traversal
  order, so the paper's `a_1 o b_1` is entered as `b_1 * a_1`.
- `A` is constructed as the middle term of the QPA almost-split sequence
  ending in `Omega(M)`. `B` is the pushout representing the unique nonzero
  class in `Ext^1(M,A)`.

## Implementation

- Program:
  [`verify_v1_module_data.py`](../../experiments/pretriangulated-counterexample-paper-review/verify_v1_module_data.py)
- Backend: the repository's `qpa` Python binding to the source-faithful Rust
  QPA port. The required preflight reported port commit
  `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99` and passed its smoke computation.
- Exact commands from the repository root:

  ```text
  uv run python tools/research_preflight.py --profile qpa
  uv run python experiments/pretriangulated-counterexample-paper-review/verify_v1_module_data.py --output data/pretriangulated-counterexample-paper-review/v1-module-data.json
  ```

- The computation is deterministic and uses no random seed.

## Output

- Machine-readable artifact:
  `data/pretriangulated-counterexample-paper-review/v1-module-data.json`
  (ignored by Git, as required by repository policy).
- Verification program: the program above recomputes the data and stops on
  any failed assertion.
- Decisive invariants:

  ```text
  dim Pi(A_5) = 35

  dimvec M       = (2,2,2,1,0)
  dimvec Omega M = (0,1,2,2,2) = dimvec M_nu
  Omega M ~= M_nu,   Omega^2 M ~= M

  stable End(M) ~= F_2[rho]/(rho^2)
  stable Hom(M,Omega M) = 0 = stable Hom(Omega M,M)

  dimvec A = (2,3,4,3,2)
  dimvec B = (4,5,6,4,2)
  dim Ext^1(M,A) = 1
  Omega^2 A ~= A,   Omega^2 B ~= B

  stable Hom(Omega M,A) has dimension 1
  stable Hom(Omega M,B) = 0 = stable Hom(B,Omega M)
  stable End(A) ~= F_2[x]/(x^2)
  stable End(B) ~= F_2[x,y]/(x^2,y^2)
  ```

## Result

Every finite module assertion used by the paper's twist and relative-filler
argument was reproduced exactly. In particular, the computation fills the
paper's terse "applying stable Hom" passage at TeX lines 899--905: the stable
endomorphism algebra of `B` has basis `1,x,y,xy`, with `x^2=y^2=0`,
`xy=yx` nonzero, and radical cube zero.

## Canonical implications

This computation supports the v1 correctness verdict in
[`pretriangulated-counterexample-paper-review`](../../threads/pretriangulated-counterexample-paper-review/LEDGER.md).
