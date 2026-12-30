# Finite checks for the failure of relative right almost split morphisms

Date: 2026-09-07T13:46:08+09:00
Agent: codex

Evidence: verified-computationally in the scope below. The [analytic proof](../../threads/auslander-questions/notes/2026-09-07-134608-finite-projective-dimension-without-right-almost-split.md) establishes the universal obstruction and findim A=1 over every field.

## Scope and outcome

The QPA program constructs the eleven-dimensional algebra with vertices 0,1,2, arrows d:0→1, a,b:1→2, c:2→2, and traversal-order zero paths ac and cc. For each of Q and F_2, it verifies pd S_0=1, ΩS_0=P_1, τS_0=S_1, and ΩS_2=S_2. It constructs eight modules E_n, 1≤n≤8, with dimension vectors (1,n,n), a=identity, b the nilpotent Jordan block, c=0, and d(1)=e_1.

All eight E_n have projective dimension one, projective first syzygy of dimension vector (0,0,2n), and endomorphism-space dimension n. Each quotient f_n:E_n→S_0 is nonsplit and has kernel X_n of projective dimension one. In all 64 ordered pairs over each field, f_n factors through f_m exactly when n≤m; this is checked by the images of QPA Hom bases under composition with f_m. Since Hom(E_n,S_0) is one-dimensional, a nonzero composite is equivalent to factorization after scalar rescaling.

These are finite checks of the proof's explicit objects and a selected family of proposed domains. They do not quantify over all modules E and do not establish findim A=1 by enumeration. Those assertions use the analytic proof. No complete indecomposable census is attempted; the algebra is representation-infinite.

## Reproduction and data

From the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-questions/verify_finite_pd_without_right_almost_split.py
uv run python experiments/auslander-questions/verify_finite_pd_without_right_almost_split.py --verify data/auslander-questions/finite-pd-without-right-almost-split.json
```

The preflight, generation and certificate-verification commands passed. The program checks all assertions while generating the certificate; verification mode compares its mathematical fields with an existing certificate.

Engine: source-faithful QPA Rust port, Python package `qpa-rust` 0.1.0. Fields: Q and F_2. The engine uses right modules, row vectors and traversal-order multiplication. These encode the same arrow representations as the proof's left modules with composition-order multiplication; the proof's relations ca=c²=0 therefore appear as ac=cc=0 in the program. No GAP computation was used.

Data file: `data/auslander-questions/finite-pd-without-right-almost-split.json` (ignored by Git). It contains the presentation, selected chain lengths, all checked invariants, both 8×8 factorization tables, engine version and timestamp. The tracked [verifier](../../experiments/auslander-questions/verify_finite_pd_without_right_almost_split.py), this record and the proof suffice to reconstruct it.
