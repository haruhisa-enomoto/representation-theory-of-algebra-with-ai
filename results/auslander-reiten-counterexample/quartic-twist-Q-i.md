# Finite checks for the fourth-root twist

Date: 2026-10-07T21:00:35+09:00
Agent: /root
Status: verified-computationally, for the finite identities below

The Frobenius algebra C⋉(DC)_alpha at q=2 over Q(i), where
alpha(c)=i^deg(c)c, passes the finite identity checks. The computation
represents it as a 40-dimensional Q-algebra by restriction of scalars.

## Manifest

- Program: `experiments/auslander-reiten-counterexample/check_quartic_twist.py`.
- Output: `data/auslander-reiten-counterexample/quartic-twist-Q-i.json`
  (local and ignored by Git).
- Invocation from the repository root:

  ```text
  uv run python experiments/auslander-reiten-counterexample/check_quartic_twist.py --output data/auslander-reiten-counterexample/quartic-twist-Q-i.json
  ```

- Backend: `qpa-rust` 0.1.0 through `import qpa`; Python 3.12.11.
- Run: 2026-10-07T20:51:10+09:00. QPA preflight passed in this session.
- Exact rational coefficients, q=2; deterministic, with no random input.
- Basis: for each letter in `exyzuvtjfnEXYZUVTJFN`, the letter and
  then i times that letter. Capital letters denote the C-dual basis.
- The certificate records the 372 nonzero rational structure constants,
  the signed permutation for the Nakayama automorphism, and the
  real and imaginary parts of all weighted corner traces.

The QPA engine checks all 64,000 associativity triples, the identity,
the central square root i²=−1, all 1,600 identities t(ab)=t(b nu(a)),
and multiplicativity and fourth-power identity for nu. The functional
used over Q is the real part of phi(1); its Gram matrix has rank 40,
computed by QPA. The trace of alpha^(−1) on each of the four
C-corners is zero as a Q(i)-scalar.

The certificate concerns the 20-dimensional Q(i) seed, not the
final triangular algebra or module. Those are defined by finite bar
cokernels, cosyzygies, and kernels in
[the construction proof](../../threads/auslander-reiten-counterexample/notes/2026-10-07-205211-quartic-twist-arc-construction.md).
Their all-degree Ext vanishing is proved there and was not inferred
from these finite checks. No machine verification of the full
counterexample, or Lean formalization, is claimed.
