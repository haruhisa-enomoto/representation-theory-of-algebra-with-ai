# Full ordinary-End ramification certificate

Date: 2026-10-27. Agent: `/root/canonical_engineering`; promoted by `/root`.
Status: verified-computationally at the finite scope below.
Engine: qpa-rust 0.2.1; exact rationals. QPA preflight passed this task.
Conventions: native right modules over the commutative coefficient algebra;
row-action matrices. The quartic field is represented on the ordered rational
basis (1,mu,mu²,mu³), with mu^4=1-(3/2)mu.

Program [js_full_end_ramification.py](../../experiments/commutative-auslander-reiten/js_full_end_ramification.py): 11322 bytes, SHA256
`14539d545a8894187413a9039537f5cdb1aa9cb27794213171487c99b3550c54`.

Certificate `data/commutative-auslander-reiten/js-full-end-ramification.json`: 12229 bytes, SHA256
`92b92376f4cc18e3c60903a59223f68e96fa075329070d83ca020ba9307929ea`.

Generation:

```bash
uv run python experiments/commutative-auslander-reiten/js_full_end_ramification.py --generate data/commutative-auslander-reiten/js-full-end-ramification.json
```

Generation exited 0, reported 0.244 seconds, and had empty stderr. It checks
all of the following:

- The quartic scalar companion relation.
- The ramification Jacobian rank eight and augmented rank twelve over Q,
  and the explicit obstruction functional.
- A native 64-dimensional coefficient module B_Q^4 plus L_Q^4, its commuting
  S,T actions, T^4=beta(S), and T^8=0.
- The complete 112-by-108 correction matrix rank 104 and rank 108 after
  adjoining all 192 rational coefficient-parameter rows.
- The 39-dimensional coefficient gauge image and that every extended gauge
  right side lies in the correction image.
- A nine-class coefficient Ext basis, its 36-by-4 rational obstruction
  matrix of rank four, and eta's nonzero image spanning the target over K.

Standalone replay:

```bash
uv run python experiments/commutative-auslander-reiten/js_full_end_ramification.py --verify data/commutative-auslander-reiten/js-full-end-ramification.json
```

Replay exited 0, reported 0.232 seconds, and had empty stderr. It reconstructs
all inputs and every mathematical field. No source document, previous
experiment, external module handle, or optional symbolic package is used.
Engine version is recorded, not used as a revision allowlist.

The negative control changes the first saved nonzero full-correction-matrix
coefficient to 999. Replay exited 1 with the intended
`certificate mismatch: full_correction_rows`. Logs are
`generate-output.jsonl`, `generate-error.log`, `verify-output.jsonl`,
`verify-error.log`, `negative-output.jsonl`, and `negative-error.log`.

Scope: alpha=2, lambda=1, mu satisfying 2mu^4+3mu-2=0, the displayed
monogenic R-action, and its complete first-order restriction-lifting map.
The rank-one K-obstruction and eight-dimensional restriction image are
interpreted using the all-lifts reduction proved in [the constructing note](../../threads/commutative-auslander-reiten/notes/2026-10-27-180537-ramified-action-and-coefficient-obstruction.md). No full
self-Ext dimension, rigidity, higher-degree vanishing, or ARC witness is
asserted. The structural agent's relative-action tangent is separate
constructing evidence cited there.

The certificate is local and ignored by Git; regenerate it with the command above.
The program and this manifest are tracked. No full Ext resolution is computed.
