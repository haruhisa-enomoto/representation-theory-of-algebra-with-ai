# Complete regular-seed obstruction for the projective direct-cube mirror

Date: 2026-10-10T04:38:00+09:00
Agent: /root for exact arithmetic; /root/cotilting_construction for the ordinary construction.
Status: verified-computationally for the stated rational matrices, using
proved/agent Hom inputs. The mathematical arguments are not independently
audited or owner-checked.

The [ordinary construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-043800-projective-cube-mirrors-and-surviving-complete-seeds.md) defines a172307-dimensional algebra over Q with486 simples.
Its staircase-plus-kernel module has dimension40926 and its ordinary
end algebra dimension25655. All243 bottom projective generators are
retained in each regular-seed matrix. Both regular injective dimensions
are infinite; this is a rejected GSC candidate.

The deterministic generator uses SymPy1.14.0 with Python3.12.11
for integer and rational matrix arithmetic. The algebra and module Hom
inputs come from the constructing-agent proof; no module operations
are implemented by this program. The exact run completed in32.50 seconds.
Its six-dimensional reduction has rank6 and annihilating polynomial

    t*(t^5+1451t^4−73979t^3−221329t^2+299536t−5680).

The first complete seed survives the second power on each side, with
first coordinates124006260 and−107718598954. The nonzero constant term
of the factor in parentheses proves that these classes survive all
powers, by the linked proof.

The local certificate is
`data/gorenstein-symmetry-counterexample/projective-direct-cube-mirror-euler.json`,
SHA256 `4848dd568f6c5584a458ec667b759a96cd3255c3f9392ec3f31a8cb50f7d7eb3`.
It contains both six-by-six matrices, their annihilating polynomials,
the exact uNv witnesses, dimensions and coefficient choice. Regenerate
and verify from the repository root:

```text
uv run python experiments/gorenstein-symmetry-counterexample/direct_cube_mirror_euler.py --coefficient projective --output data/gorenstein-symmetry-counterexample/projective-direct-cube-mirror-euler.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_direct_cube_euler.py data/gorenstein-symmetry-counterexample/projective-direct-cube-mirror-euler.json
```

The small verifier passed. It uses standard-library integer arithmetic
to check the polynomial identities, both nonzero witnesses and the
ordinary dimension totals. It verifies this certificate, not the source
Hom computations. No finite resolution cutoff or sampling is involved.
The broader exploratory partial-subset screen is outside this certificate.
