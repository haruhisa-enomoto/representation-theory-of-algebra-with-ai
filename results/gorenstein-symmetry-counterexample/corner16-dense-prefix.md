# Complete bounded injective prefixes for the167-dimensional candidate

Date: 2026-10-09T22:39:23+09:00
Agent: /root/cotilting_construction; /root (archive and durable record)
Status: verified-computationally at the finite scope below; GSC outcome open

The explicit algebra R over F_5 is the complete QPA presentation in the
[construction manifest](corner16-dense-extension.md). QPA-rust0.1.0 read
back that presentation, checked dimension167, and computed all six
indecomposable injectives over R and Rop. The distinguished injective I0
on each side is projective. Each remaining injective is nonprojective
through its second minimal syzygy, so its projective dimension is at least3.
Neither finite nor infinite regular injective dimension has been established.

| QPA algebra | Injective | Constructed syzygy dimensions, degrees0–2 | Exact next dimension, not constructed in this run |
| --- | --- | --- | ---: |
| R | I1 | 49,123,393 | 2326 |
| R | I2 | 75,54,204 | 1353 |
| Rop | I1 | 49,80,221 | 1518 |
| Rop | I2 | 75,54,204 | 1558 |

The degree bound is2 and the module-dimension cap is1000. For each actual
module M, QPA computes its top. The vector of its next minimal syzygy is
then exactly the sum of projective dimension vectors with those top
multiplicities, minus dimvec(M). QPA projectivity was checked against
vanishing of this vector. Every next vector in the table exceeds the cap;
the replay therefore stops before constructing those kernels. These sizes
are not termination or nontermination certificates. One earlier Rust run
did construct the1518-dimensional syzygy, but that extra module is not
part of this bounded archive and supplies no infinitude claim.

All module operations use source-faithful QPA with exact F_5 coefficients,
right row action, and paths multiplying in traversal order. The End
multiplication convention is opposite to ordinary composition. A12GiB
address-space guard was used. GAP/QPA1.36 also supplied part of the earlier
prefix as a performance fallback; that agreement is not treated as an
independent mathematical verification. The final complete run used the
Rust binding. All jobs finished or were stopped before this checkpoint.

From the repository root, after regenerating the input presentation if absent:

```text
uv run python experiments/gorenstein-symmetry-counterexample/check_corner16_dense_prefix.py
```

The successful constructing-agent run used the same module operations and
bounds. The durable program changes input/output paths and consolidates
its14 module snapshots into one ZIP archive. Packaging checked every
snapshot's dimension vector against its metadata; it did not repeat the
completed resolution calculation.

Local outputs and SHA-256:

- `data/gorenstein-symmetry-counterexample/corner16_F5_dense_capped_prefix.json`: `c40819d3ced5d01be714d7514f8069896bbe8a3b93ec737f97c0fd2168a332e5`.
- `data/gorenstein-symmetry-counterexample/corner16_F5_dense_prefix_modules.zip`: `32fd67dcdd6797f279f26ff097ca199336e66881b95d3060f3f3366bfcf93420`.

The archive contains I0 at degree0 and I1,I2 at degrees0,1,2, on each
side. Each JSON member gives the quiver, dimension vector and all arrow
matrices; its exact name appears in the prefix metadata. ZIP timestamps
may change on regeneration. The archive preserves actual modules, not
the cover maps between them; it is a replay checkpoint, not an independent
proof certificate for an infinite resolution.
