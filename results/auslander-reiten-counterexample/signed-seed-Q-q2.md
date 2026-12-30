# Signed-seed checks over the rationals

Date: 2026-10-07T20:26:06+09:00
Agent: /root
Status: verified-computationally, in the finite scope stated below

The QPA computation agrees with the signed seed and dual-resolution
formulas. It does not certify an ARC counterexample or any unbounded
Ext calculation.

## Manifest

- Program: `experiments/auslander-reiten-counterexample/check_signed_seed.py`.
- Output: `data/auslander-reiten-counterexample/signed-seed-Q-q2.json`
  (local, ignored by Git).
- Invocation from the repository root:

  ```text
  uv run python experiments/auslander-reiten-counterexample/check_signed_seed.py --output data/auslander-reiten-counterexample/signed-seed-Q-q2.json
  ```

- Backend: `qpa-rust` 0.1.0 through `import qpa`; Python 3.12.11.
- Run: 2026-10-07T20:20:18+09:00. The QPA preflight passed in this session.
- Coefficients: exact rationals, q=2. Deterministic; no random input.
- Conventions: QPA paths run in traversal order. Paper-left modules are
  represented as right modules over the opposite algebra.

The input quiver has vertices e,f and arrows x:e→e, u:e→f, t:f→e,
with relations x², utu−3xu, tut−6tx. QPA computes dimension 10.
The script expresses the ten named basis vectors in this quotient,
checks all 100 products against the table in the proof note, and
checks that utut is nonzero. The span is an algebra containing the
generators, so the dimension check also establishes that these ten
vectors are a basis.

For the left f-simple s it computes Ext_C^i(s,s), Ext_C^i(s,Ce),
Ext_C^i(s,Cf) in degrees 1 through 8. The only nonzero group in this
scope is Ext_C^2(s,Cf), of dimension one. The two indecomposable
injectives on each side have projective dimensions 0 and 2.

The trivial extension of the opposite has dimension 20; its
nonprojective f-simple has self-Ext dimensions

    degree:     1 2 3 4 5 6 7 8 9
    dimension:  0 0 1 0 0 1 0 0 1.

The output preserves the corresponding syzygy dimension vectors.
The unbounded assertion and the Yoneda products follow from
[the signed-resolution proof](../../threads/auslander-reiten-counterexample/notes/2026-10-07-202606-signed-seed-and-lifting-obstruction.md),
not from extrapolating these nine dimensions.
