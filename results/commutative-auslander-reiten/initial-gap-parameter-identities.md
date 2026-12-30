# Scalar identities for the positive initial Betti gap

Date: 2026-10-27T20:31:24+09:00
Agent: /root/structural_route; promoted and executed by /root.
Status: `verified-computationally` for the scalar identities listed below.
The all-degree module construction has separate `proved/agent` evidence
and has not been independently audited or owner-checked.

The [construction proof](../../threads/commutative-auslander-reiten/notes/2026-10-27-203124-positive-initial-betti-gap.md)
reduces exactness of an infinite sequence of three-by-three matrices to
a rational recurrence and its first two Laurent coefficients. This
experiment verifies those displayed identities. It does not compute
modules, Ext groups, or an infinite sequence of matrices.

Run from the repository root:

```text
uv run python experiments/commutative-auslander-reiten/initial_gap_parameter_identities.py > data/commutative-auslander-reiten/initial-gap-parameter-identities.json
```

The deterministic calculation uses SymPy 1.14.0 and exact rational
functions over Q(q,P,L), with no random seed or floating-point
arithmetic. The recorded run completed successfully in approximately
0.32 seconds. It checked eleven identities: four even-step leading
coefficients, the two normalized first-order coefficients, their
one-variable reduction, and four odd-step leading coefficients. Four
additional scalar checks verify the constants in the closed form and
the nonzero residues used in its modulo-19 argument. Changing the
inhomogeneous first-order recurrence by one is rejected by the included
negative control.

The output is local and ignored by Git:

```text
data/commutative-auslander-reiten/initial-gap-parameter-identities.json
SHA-256 7d8e862a48e76f427667c65913a45c254e9ae45aa2bbfcac3ccaf777fb741f2d
```

The program contains every input and expected identity needed to
regenerate this report. Its truncated Laurent arithmetic raises an
error on a leading cancellation instead of inferring an uncomputed
coefficient. The mathematical proof supplies the nonvanishing
conditions and the induction converting these finite identities into
an all-degree result over Q(ξ). No rational specialization of ξ is
certified in all degrees by this output.
