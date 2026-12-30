# Exceptional parameters in the mixed quotient-module family

Date: 2026-10-10T04:42:53+09:00
Agent: /root
Status: verified-computationally for the displayed rational matrices and finite module tests

The exact parameter calculation finds socle maps at parameters 1/6 and −1/6
that the earlier twelve-value sample did not test. Their displayed image
modules fail the necessary perpendicularity tests. A 15-dimensional
extension embeds in the test module but has nonzero Ext²; the next
35-dimensional extension has nonzero Ext¹ in the reverse direction and
cannot embed. No smaller ARC algebra is constructed.

The [mathematical note](../../threads/auslander-reiten-counterexample/notes/2026-10-10-044253-parity-corners-and-exceptional-quotient-modules.md)
defines the family, the 106-dimensional test module and the finite scope.
Here X is the right simple S_p over the 190-dimensional corner R.

| Parameter | Source dimension vector | Hom dimension to the test module | Rank of all socle images |
|---|---|---:|---:|
| 0 | (4,4,6,2) | 13 | 0 |
| 1/6 | (4,4,6,2) | 14 | 2 |
| −1/3 | (4,4,7,3) | 15 | 0 |
| −1/6 | (4,4,7,3) | 17 | 3 |
| infinity | (4,4,6,2) | 13 | 0 |

The displayed nonzero mixed-socle image modules have vectors (4,4,5,1)
and (2,4,5,1). Their pairs
`(dim Ext¹(X,I), dim Ext¹(I,X))` are (1,0) and (0,1), respectively.
The first vector occurs at both exceptional parameters. The saved Hom-basis
indices specify the particular maps; no classification of their arbitrary
linear combinations is asserted.

The 15-dimensional extension has vector (4,4,5,2), simple socle S_m,
Hom dimension 13 to the test module and socle-image rank one. Both Ext¹
groups with X vanish, but `dim Ext²(X,N)=1`. The next extension has vector
(10,6,13,6), socle S_m² and Hom dimension 32. Its socle images span only
one dimension, so it admits no embedding into the test module. Its Ext¹
pair is (0,1).

Regenerate from the repository root:

```bash
uv run python experiments/auslander-reiten-counterexample/check_mixed_exceptional_quotient_modules.py \
  --output data/auslander-reiten-counterexample/mixed-exceptional-quotient-modules.json
```

Backend: Python QPA, distribution `qpa-rust` 0.1.0, Python 3.12.11. The field
is Q and q=2; modules are right modules and paths multiply in traversal
order. QPA performs every algebra and module computation. SymPy factors a
scalar matrix-pencil determinant and checks a rational-matrix identity used
to select parameters. No GAP was used. The complete generation took
48.21 seconds. Saved numerical invariants were also checked directly.

The input is `data/auslander-reiten-counterexample/arc-7708-quotient.json`,
from [arc-7708-quotient](arc-7708-quotient.md), SHA-256
`68d19853477739a01cb43fc45ff73b2e985511c364f90cc8d22143c46131d9ee`.
The output records the test module and all displayed module actions,
socles, Hom ranks, matrix-pencil data and finite Ext obstructions.

Local output: `data/auslander-reiten-counterexample/mixed-exceptional-quotient-modules.json`
(71277 bytes), SHA-256
`fccd744a8821ead842643dbb8fdcd5e31452871d973a77890ab1f5e215856c71`.
The output is ignored by Git; the program and this manifest are tracked.
