# Relative-loop equivalence in the ARC construction

Date: 2026-10-10T07:50:58+09:00
Agent: /root
Status: verified-computationally over Q for the stated finite scope

The two displayed two-extensions span the same one-dimensional Ext² group.
The accompanying [mathematical note](../../threads/auslander-reiten-counterexample/notes/2026-10-10-075058-relative-loop-equivalence-and-minimal-term.md) classifies the free
dual-number choices up to conjugation and explains why the known quotient
data remain unchanged. No final ARC algebra is materialized by this program.

## Exact scope and result

- B_0 has dimension 116; T_x,T_y have vector (0,0,2,1,1).
- Their isomorphic kernels have vector (0,0,1,1,1), top S_p+S_q and socle S_m.
- Ext²_(B_0)(S_q,N_x) has dimension one. In the chosen common basis the
  two classes have coordinates 1 and −2.
- Multiplication by x,y,yx on Ce and eC has ranks 3,3,1, respectively.
  Each of these spaces has dimension six.
- The Cartan determinant of the full five-vertex core is 8192.

All algebra, module, syzygy, lift and Ext-coordinate operations use native
Python QPA. Scalar Cartan arithmetic uses SymPy. Paths multiply in traversal
order; the calculations use right modules and exact rational coefficients.

## Reproduction

Program:
`experiments/auslander-reiten-counterexample/check_relative_loop_equivalence.py`.

```bash
uv run python experiments/auslander-reiten-counterexample/check_relative_loop_equivalence.py --output data/auslander-reiten-counterexample/relative-loop-equivalence.json
uv run python experiments/auslander-reiten-counterexample/check_relative_loop_equivalence.py --verify data/auslander-reiten-counterexample/relative-loop-equivalence.json
```

Generation reads `data/auslander-reiten-counterexample/arc-7708-quotient.json`,
SHA-256 `68d19853477739a01cb43fc45ff73b2e985511c364f90cc8d22143c46131d9ee`. The new certificate embeds the full basic-core
presentation, so verification does not need that earlier local input file.
The generator of the input is recorded in [arc-7708-quotient](arc-7708-quotient.md).

Backend: Python QPA, qpa-rust 0.1.0; Python 3.12.11.
No GAP call or Python-engine defect was involved. The deterministic
calculation uses no random seed and took 2.716 seconds
in the recorded run.
Generation and a fresh verification of the embedded certificate both passed.

Local output: `data/auslander-reiten-counterexample/relative-loop-equivalence.json` (411653 bytes).
SHA-256: `e203be87bf5b3fc0604b16b02a8a7d9ec70fb08a1354e2eb2828bc5205ddd4a6`.

The certificate establishes only these finite comparisons. The conjugacy
classification, lower bound on the relative term, and transfer to the
existing construction are proved/agent arguments in the note. Independent
proof audits remain deferred.
