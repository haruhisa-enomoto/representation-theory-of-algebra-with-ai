# Stable scalar ideal of the rigid module U31

Date: 2026-10-27 14:21:29 JST
Agent: /root/structural_route; promoted by /root
Status: verified-computationally over GF(2), in the exact finite scope below.

## Input and result

Let A30 and U31 be the recorded Böhmler–Marczinzik algebra and module.
The [input manifest](quartic-seed-width.md) supplies their deterministic
quadratic relation and module-presentation supports. The program reconstructs
the commutative quotient as a one-vertex quiver algebra over GF(2), then
forms U31 as a native cokernel. QPA uses right modules and row action
matrices; commutativity identifies these with the source's left modules.

For E=stableEnd_A30(U31), J=rad E and I=(rad A30)E, the result is:

| Invariant | Dimension over GF(2) |
|---|---:|
| A30 | 30 |
| U31 | 31 |
| Ordinary End | 47 |
| Radical of ordinary End | 46 |
| Stable End E | 31 |
| Scalar ideal I | 14 |
| JI | 0 |
| Span of the fourteen linear scalar images | 14 |

The residue division ring of E is GF(2), so I requires fourteen generators
as an E-module. In particular the scalar annihilator is m², where
m=rad A30. For an arbitrary tuple from m, its image ideal in E requires
exactly as many generators as the dimension of its linear span modulo m².
The [summand theorem](../../threads/commutative-auslander-reiten/notes/2026-10-27-142129-summands-of-scalar-koszul-constructions.md) explains how this controls
scalar Koszul constructions. These data alone do not determine higher dg
operations or a counterexample to ARC.

## Generation and replay

Backend: qpa-rust 0.2.1, read at runtime, via its Python binding. All algebra,
module, radical, quotient, multiplication and span calculations use native
QPA. The routine QPA preflight passed. No projective resolution is computed.

From the repository root, after generating the input listed in its manifest:

```bash
uv run python experiments/commutative-auslander-reiten/u31_stable_scalar_ideal.py --input data/commutative-auslander-reiten/quartic-seed-width.json --output data/commutative-auslander-reiten/u31-stable-scalar-ideal.json
```

The certificate bundles the original presentation, the scalar-coordinate
rows, and spanning rows for I and JI. It can therefore be replayed without
reading the input file or paper source:

```bash
uv run python experiments/commutative-auslander-reiten/u31_stable_scalar_ideal.py --verify data/commutative-auslander-reiten/u31-stable-scalar-ideal.json --output /tmp/u31-stable-scalar-ideal-replay.json
```

Local certificate: `data/commutative-auslander-reiten/u31-stable-scalar-ideal.json`, 480298 bytes.
SHA256: `4eab045b6bd2102aa4cf86b7cb6f81045d601f8ce1389893e7fffee32ca4448a`.
Schema: `commutative-arc-u31-scalar-ideal-v1`.
Run timing and input-path provenance may differ on regeneration; verification
compares all mathematical result fields and every quotient-coordinate row.

Promoted replay passed in approximately one second. A negative control
changing the generator count from 14 to 13 was rejected. This is a consistency
check using the same engine, not an independent mathematical audit. The
certificate remains local and ignored by Git; this manifest and the program
are the tracked regeneration record.
