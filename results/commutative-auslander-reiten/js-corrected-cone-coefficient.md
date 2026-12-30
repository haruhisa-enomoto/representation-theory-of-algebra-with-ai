# Corrected-cone coefficient certificate

Date: 2026-10-27. Agent: `/root/canonical_engineering`; promoted by `/root`.
Status: verified-computationally at the finite scope below.
Engine: qpa-rust 0.2.1, exact rationals. Current-task qpa preflight passed.
Conventions: native right modules over commutative quotient algebras; column
presentations; normalized top operators use row-action matrices.

Program [js_corrected_cone_coefficient.py](../../experiments/commutative-auslander-reiten/js_corrected_cone_coefficient.py): 10375 bytes, SHA256
`e1ad70faaa3471b223799f7401c3a285a632b6a93f10f4807a2c26dc6096a618`.

Certificate `data/commutative-auslander-reiten/js-corrected-cone-coefficient.json`: 15362 bytes, SHA256
`b7147b92aa3128141d01303daddf2e756967d3cde814cdb0647c121c96f02389`.

Generation:

```bash
uv run python experiments/commutative-auslander-reiten/js_corrected_cone_coefficient.py --generate data/commutative-auslander-reiten/js-corrected-cone-coefficient.json
```

The successful checked generation exited 0, reported 7.439 seconds, and had
empty stderr. It reconstructed only the 96-dimensional pure corrected target,
then constructed its restriction as a native B-module from the four actual
coefficient actions. It obtained radical layers (24,72), socle dimension 72,
and zero ranks for vx,vy,vz. It verified the three-arrow normalization map,
computed its three 24-by-24 matrices, checked all seven projection identities,
and obtained parameter nilpotent-power ranks (3,1,0). The parameter-space
Jordan sizes are (3,2,1,1,1,1,1,1,1).

Standalone replay:

```bash
uv run python experiments/commutative-auslander-reiten/js_corrected_cone_coefficient.py --verify data/commutative-auslander-reiten/js-corrected-cone-coefficient.json
```

Replay exited 0, reported 7.604 seconds, and had empty stderr. It reconstructs
and compares all mathematical fields, including every normalized matrix. No
source paper, prior experiment, saved certificate or native handle is imported
at runtime. Engine version is recorded without a revision/hash allowlist gate.

The targeted negative control changes the first parameter-power rank from
3 to 4. Replaying `negative-control.json` exited 1 with the intended
`certificate mismatch: normalized_arrows`. Logs are
`generate-output.jsonl`, `generate-error.log`, `verify-output.jsonl`,
`verify-error.log`, `negative-output.jsonl`, and `negative-error.log`.

Finite scope: Q, A/B parameters 2, pure target parameter 2 and cone parameter
1. The certificate preserves the ring presentation, polynomial differential
input, pure target presentation, coefficient layers, socle dimension/actions,
normalized matrices and parameter-power ranks. The B-presentation and Jordan
summands are derived explicitly in [the coefficient-structure note](../../threads/commutative-auslander-reiten/notes/2026-10-27-184241-coefficient-structure-of-the-corrected-cone.md). The nonzero-parameter family
statement is a separate homogeneous-scaling argument, not finite sampling.

No 192-dimensional module, full endomorphism algebra, or unbounded module
decomposition was computed in this task. The local certificate is ignored by Git; the tracked program and manifest
suffice to regenerate it.
