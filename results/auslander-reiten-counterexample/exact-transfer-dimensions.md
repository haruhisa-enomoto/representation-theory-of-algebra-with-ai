# Finite checks for the exact transfer dimensions

Date: 2026-10-10
Agent: /root

## Scope

The [dimension proof](../../threads/auslander-reiten-counterexample/notes/2026-10-10-085618-exact-algebra-and-module-dimensions.md)
determines the exact rational algebra/module pairs ARC 7708/110, WTC
8917/7818, SNC/GNC 8917/1, symmetric Tachikawa II 15416/1196, and
Tachikawa I 17834/17834. Those are proved/agent consequences, not direct
large-matrix computations by this verifier.

The finite scope is the 190-dimensional diagonal corner, its primitive
projectives, the quotient Q=(R e_p)/soc(R e_p), and the 18-dimensional
left module J=h A_5 e_q obtained from the deleted vertex. Native Python
QPA computes their dimensions, the socle of J, and the Hom/Ext1 spaces
listed below. The final transfer dimensions are separately labeled
proof-dependent arithmetic in the JSON output.

The program does not compute the final algebras' action matrices, the
110-dimensional witness's endomorphisms directly, or any all-degree Ext
vanishing. In particular, the proof of the rank-one socle action on its
lower component and the complete-resolution identity are mathematical
inputs, not assertions certified by the small module calculation.

## Reproduction

Backend: Python QPA (`qpa-rust` 0.1.0), Python 3.12.11, field Q.
Mathematical left modules are encoded as right modules over the opposite
algebras. Path products use QPA's traversal convention.

Generate from the two existing core certificates:

```text
uv run python experiments/auslander-reiten-counterexample/check_exact_transfer_dimensions.py --output data/auslander-reiten-counterexample/exact-transfer-dimensions.json
```

The inputs are
`data/auslander-reiten-counterexample/factor-swap-core-corner.json` and
`data/auslander-reiten-counterexample/factor-swap-full-basic.json`.
The output embeds both input presentations, so verification does not
require either original input file:

```text
uv run python experiments/auslander-reiten-counterexample/check_exact_transfer_dimensions.py --verify data/auslander-reiten-counterexample/exact-transfer-dimensions.json
```

The data output is local and ignored by Git. If it is unavailable, generate
the input certificates with the procedures in
[the corner manifest](factor-swap-core-corner.md) and
[the full-basic regeneration instructions](arc-8536-quotient.md), then run
the command above.

Generation completed successfully in 52.67 seconds. The saved certificate is
673592 bytes, with SHA-256
`6ce05711a1aa3b8530e4139d9802382a42044c9fae2bb2f323523ab78a86181d`.
Verification from the saved certificate also passed all finite checks and
proof-dependent arithmetic. This replay uses the same engine and is not an
independent mathematical audit.

## Required finite values

In vertex order (0,1,m,p), the expected values are:

```text
dim R                          190
dimvec Q                       (6,2,8,5)
dimvec J                       (2,6,8,2)
dimvec soc J                   (0,0,1,0)
dim Hom_R(Q,R e_i)             (6,2,8,5)
dim Hom_R(Q,J)                 2
dim Hom_R(X,J)                 0
dim Ext_R^1(Q,J)               0
```

Using the recorded left decomposition of the connecting bimodule, the
program also checks its corner matrix and obtains
`dim Hom_R(Q,F e_j)=(256,256,400,152)`. The decomposition is inherited
proof input; the program does not materialize F to establish it anew.

The proof-dependent dimension values are `dim End_Lambda(Z)=13`,
`dim Hom_Lambda(Z,Lambda)=1086`, `dim M=1196`, and
`dim End_A(M)=26`. They give `dim H=8917` and `dim Gamma=17834`.
