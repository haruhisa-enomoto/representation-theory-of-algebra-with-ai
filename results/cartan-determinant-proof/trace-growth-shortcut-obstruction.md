# A fixed local algebra exceeds the proposed trace-growth bound

Date: 2026-10-02T02:34:20+09:00
Agent: /root
Status: verified-computationally over QQ for the stated algebra and five
kernel decompositions; the accompanying path proof extends them to every
field. Not independently audited or owner-checked.

The one-vertex algebra with five loops x_1,...,x_5, relations
x_i x_j=0 for i>=j, and zero cubic words has dimension 16 and
HH_0 dimension 6. Its simple module has Betti growth strictly between
5 and 26/5. Thus the proposed universal upper bound
gamma(R)<=dim HH_0(R)-1 is false. This is an auxiliary obstruction
to a proof step in the Cartan determinant campaign.

The [mathematical note](../../threads/cartan-determinant-proof/notes/2026-10-02-023420-exact-cubic-corner-growth-and-the-trace-bound-obstruction.md)
gives the complete path proof, the exact transition matrix, and the
separate theorem excluding this algebra from the current corner branch.

## Manifest

- Program: [`verify-trace-growth-shortcut-obstruction.py`](../../experiments/cartan-determinant-proof/verify-trace-growth-shortcut-obstruction.py).
- Local output: `data/cartan-determinant-proof/trace-growth-shortcut-obstruction.json`.
- SHA-256: `6125b82542c22d6b316335f07d07d5969f7435eb536c57aedb2899801b0c11e9`.
- Field: QQ, exact rational arithmetic.
- Engine: source-faithful Python QPA, `qpa-rust 0.1.0`.
- Other versions: Python 3.12.11; SymPy 1.14.0.
- Conventions: right modules; paths multiply in traversal order; the
  five states are x_i R, with the last state isomorphic to the simple.
- Inputs: deterministic; no sampling, candidates, or random seed.

Generate the certificate from the repository root:

```text
uv run python experiments/cartan-determinant-proof/verify-trace-growth-shortcut-obstruction.py
```

Replay the fixed kernel checks and compare the mathematical certificate:

```text
uv run python experiments/cartan-determinant-proof/verify-trace-growth-shortcut-obstruction.py --check-certificate data/cartan-determinant-proof/trace-growth-shortcut-obstruction.json
```

Both invocations passed. The second invokes the same QPA engine; it is a
certificate replay, not an independent implementation or proof audit.

## Exact verified scope

The minimal presentation uses fifteen quadratic relations and the ten
strictly increasing cubic words. The other cubic words already contain
a quadratic relation. QPA verifies that the quotient has dimension 16,
all 125 cubic products vanish, and the ten increasing quadratic words
are nonzero. These products and the basis dimension justify the trace
calculation in the proof.

For each x_i R, QPA verifies that the specified direct sum embeds into
the regular module, is killed by its projective-cover map, and has the
full kernel dimension. Those dimensions are 11,12,13,14,15 respectively.
All summands have simple top; the quadratic path ideals and x_5 R are
one-dimensional simple modules. These five exact decompositions determine
the entire resolution, with transition matrix

```text
1 0 0 0 6
1 1 0 0 3
1 1 1 0 1
1 1 1 1 0
1 1 1 1 1
```

Its characteristic polynomial is
`X^5-5X^4-5X^2+4X-1`. The certificate includes positive rational
vectors v,w with `Mv-5v=1` and `(26/5)w-Mw=1`. These are exact
strict growth bounds, without a numerical eigenvalue tolerance or a
resolution-depth cutoff. The path decomposition is unchanged over any
field, so the accompanying proof has that stronger scope.
