# Verification of the Ringel refinement obstruction

Date: 2026-09-05
Agent: Codex (GPT-6)

The deterministic QPA verification passes over GF(2) and GF(3).
It checks right modules over the two-cycle algebra with all length-four
paths zero, and the delayed-refinement algebras A_2 and A_3 below. The
hand proofs in the thread notes apply over every field.

Exact command from the repository root:

```sh
uv run python experiments/paper-conjecture-resolutions/verify_ringel_refinement_obstruction.py --output data/paper-conjecture-resolutions/ringel-refinement-obstruction.json
```

Engine: qpa-rust Python binding, version 0.1.0. The session's qpa preflight
passed. Coefficients are the two indicated prime fields; paths multiply in
traversal order and row vectors act on the right. For the repository's
left-module interpretation, take the opposite algebra.

The brick B has dimension vector (1,1), with a=1 and b=0. Its self-extension
X has dimension vector (2,2), with a the identity and b the matrix
[[0,1],[0,0]]. Inclusion B->X is [0,1] at both vertices; projection X->B is
the column [1,0] at both vertices. The verifier checks exactness.

Expected invariants, verified in both fields:

- algebra dimension 8;
- dim End(B)=1, dim Ext^1(B,B)=1, and dim Ext^1(S_2,S_1)=1;
- X has radical layers (1,2,1,2), one submodule of each length 0 through 4,
  and no submodule of dimension vector (0,2);
- the proper solid submodules of X have lengths 1 and 3 and are compatible;
- Y with radical layers (1,2,1) has one submodule of each length 0 through 3;
  its proper solid terms have lengths 1 and 2 and are incompatible, with
  dim Hom(S_1,Y/rad Y)=1.

Machine-readable output is in the ignored local file
`data/paper-conjecture-resolutions/ringel-refinement-obstruction.json`.
The script writes the software version, conventions, and complete cut
tables, and regenerates the output without a search. No broader module
census or field-independent computational conclusion is asserted.

The same script also verifies the algebras A_d with loops x,y and arrows
a:1->2, b:2->1, defined by

```text
x^(d+1)=y^(d+1)=0,  xa=ay,  yb=bx,  ab=x^d,  ba=y^d.
```

The exact added scope is d=2,3 over GF(2),GF(3), with a single Jordan block
T of each size r=1,...,d+1. Modules have x=y=T, a=identity, b=T^d.
The output's `delayed_checks` records:

- dimensions 12 for A_2 and 16 for A_3;
- endomorphism dimension r and self-extension dimension 1 at r=1;
- validity of the prescribed vertex-2 cut for r<=d and its failure to
  satisfy the algebra relations at r=d+1;
- submodule count (r+1)(r+2)/2 minus 1 when r=d+1;
- solid dimension vectors (0,0), (0,r), (r,r) for r<=d, and
  (0,0), (0,d), (1,d+1), (d+1,d+1) at r=d+1.

The constructor rejection at r=d+1 is an expected checked obstruction,
not an operational failure. The mathematical note proves the classification
of the two filtration types for all objects of E(B); the script does not
claim a broader classification from its finite checks.
