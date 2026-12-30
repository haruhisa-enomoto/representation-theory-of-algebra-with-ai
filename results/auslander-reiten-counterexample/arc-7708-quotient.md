# Finite certificate for the dimension-7708 ARC quotient

Date: 2026-10-09T22:26:59+09:00
Agent: /root
Status: verified-computationally over Q at the finite scope below

The certificate supplies the compatible row lifts used in the
[dimension-7708 proof](../../threads/auslander-reiten-counterexample/notes/2026-10-09-222659-arc-7708-compatible-quotients.md).
That proof constructs the 1980-dimensional subbimodule and establishes
all-degree ARC vanishing. This calculation neither materializes the
full final algebra nor extrapolates from a finite Ext window.

## Scope

The program rebuilds the 232-dimensional basic skew core A and its
116-dimensional tensor seed B_0. It forms the two-extension

    0 → N_m → T → K → S_q^r → 0

from the relative complex. Here K has top S_q^r and radical S_m^r,
T has dimension vector (0,0,2,1,1), and N_m has dimension vector
(0,0,1,1,1), in the order ee+,ee−,m,ff+,ff−.

QPA resolves S_q^r through degree eight and N_m through degree six,
constructs the comparison from the two-extension, induces it to A,
and transports it through five minimal cosyzygies. Every lifting and
induced map uses the QPA module operations. Pullback along a minimal
projective cover gives an inclusion i_*:G_*→H_* with

    dimvec G_*=(16,16,30,14,14),
    dimvec H_*=(44,36,62,26,20),
    dimvec top G_*=(0,0,1,2,2),
    dimvec top H_*=(1,0,3,2,1),
    dimvec ker(top i_*)=(0,0,0,0,1).

Multiplication by zeta_r=a14 a9 a4 a1 a2 a7 has rank one on a lift
of this one-dimensional top kernel. The stored row, extension, inclusion,
chosen lift, and nonzero socle image retain their exact rational
coordinates. The program checks that z_m=a12 zeta_r annihilates G_*,
so the socle test is independent of the choice of lift through top G_*.
The mathematical note identifies this extension with

    0 → S_m^r tensor_A V → K tensor_A V → S_q^r tensor_A V → 0.

The program also rebuilds the 190-dimensional corner R and the deleted
projective restriction J_r of dimension eighteen, with simple top and
socle at m. It checks the corner socle products that give J_l→R e_m
and J_r→e_m R, and the 64-dimensional m-projective. The resulting
dimension consequences are

    intersection:       18·18=324,
    removed bimodule:   2·64·18−324=1980,
    connecting quotient: 9308−1980=7328,
    ARC algebra:        2·190+7328=7708,
    symmetric extension: 15416.

The 110-dimensional witness and all-degree statements are inherited
through the proved quotient criterion. They are not additional finite
tests performed by this script. The final connecting matrices and
minimal quiver counts remain unexpanded.

## Regeneration and verification

The input files `factor-swap-full-basic.json` and
`factor-swap-core-corner.json` are documented, with regeneration commands,
in [the previous quotient manifest](arc-8536-quotient.md).
From the repository root, run

```bash
uv run python experiments/auslander-reiten-counterexample/check_arc_7708_quotient.py --output data/auslander-reiten-counterexample/arc-7708-quotient.json
uv run python experiments/auslander-reiten-counterexample/check_arc_7708_quotient.py --verify data/auslander-reiten-counterexample/arc-7708-quotient.json
```

Verification repeats the finite construction from the two presentations
embedded in the saved certificate, then compares the resulting exact
records. It does not require the separate generation inputs. The proof
identification of the relative complex is explained in the linked note.

Backend: Python binding to the source-faithful QPA Rust engine,
`qpa-rust 0.1.0`, Python 3.12.11. The session QPA preflight passed.
All arithmetic is exact over Q; modules are right modules and paths
multiply in traversal order. The mathematical ARC witness uses left
modules. No GAP call or Python-engine defect was involved.

## Local output manifest

The generated file is local and ignored by Git. Its tracked regeneration
record is the program and this manifest. Metadata timestamps can change
its hash on regeneration.

The output is `data/auslander-reiten-counterexample/arc-7708-quotient.json`.
It contains both input presentations, their input hashes, the finite
resolution and cosyzygy dimensions, the exact module and map coordinates,
and the dimension consequences above.

| Bytes | SHA-256 |
|---:|---|
| 838433 | `68d19853477739a01cb43fc45ff73b2e985511c364f90cc8d22143c46131d9ee` |

Generation completed successfully in 382.67 seconds. A fresh verification
from the saved certificate also passed, reproducing the exact records in
319.86 seconds. The certificate was written at 2026-10-09T22:32:28+09:00.
