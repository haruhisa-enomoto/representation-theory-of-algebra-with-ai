# Verification of the nonpure projective-brick example

Date: 2026-09-05T11:38:11+09:00
Agent: Codex (GPT-6)

Status: verified-computationally over GF(2) and GF(3). The all-field
construction and algebraically closed counterexample have the separate
[agent proof](../../threads/ringel-brick-chain-filtrations/notes/2026-09-05-113620-one-point-cones-and-nonpure-projective-bricks.md).

The tracked
[certificate](nonpure-projective-brick-certificate.json)
contains the quiver, zero relation, integer module matrices, expected
solid-cut dimension vectors, facets and filtration length counts.

Command, from the repository root:

```text
uv run python experiments/paper-conjecture-resolutions/verify_nonpure_projective_brick.py --output data/paper-conjecture-resolutions/nonpure-projective-brick.json
```

Engine: QPA Rust Python binding, distribution `qpa-rust` version 0.1.0.
The `qpa` preflight passed. Convention: right modules, row-vector arrow
matrices, traversal-order path multiplication. Fields: GF(2), GF(3).

Both runs verify:

- the quotient algebra has dimension 8;
- the (1,2,2)-dimensional representation is the projective at vertex 0
  and has endomorphism dimension 1;
- the simple projective dimensions are 2,1,0, giving global dimension 2;
- the complete solid-submodule set has six elements, including 0 and P;
- the proper-cut complex has exactly the facets {a,b,d} and {c,d};
- its six brick filtrations have length counts 1,2,2,1 in lengths 1--4.

QPA enumerates all submodules (17 over GF(2), 21 over GF(3)) and computes
solidity and compatibility by Hom spaces to its actual cokernels. For
homogeneous-factor recognition, old-vertex factors belong to type A2,
where homogeneous modules are isotypic sums of its three rigid bricks;
factors containing the new vertex are cyclic brick quotients of P.
The script uses QPA decomposition and isomorphism testing under these
proved restrictions. No claim of a general homogeneous-recognition
algorithm is made.

All checks passed in one complete run. The field-independent matrices
and the hand classification of solid cuts in the proof establish the
counterexample over every algebraically closed field. Finite-field
enumeration by itself would not establish that scope.

Machine-readable output, ignored by Git:

`data/paper-conjecture-resolutions/nonpure-projective-brick.json`
