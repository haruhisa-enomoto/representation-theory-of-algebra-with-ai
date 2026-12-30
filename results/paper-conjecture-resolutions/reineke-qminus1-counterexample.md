# Reineke `q-1` positivity counterexample

Date: 2026-08-20T15:23:42+09:00
Agent: Codex (GPT-5)
Status: verified-computationally

## Question and scope

Verify the symbolic point count for the quiver

```text
0 <-> 2 <-> 1
```

with one arrow in each displayed direction and dimension vector `(2,2,2)`,
and independently check the resulting absolutely irreducible matrix-pair
counts over `GF(2)` and `GF(3)`. The unrestricted refutation follows from the
field-independent counting proof in the linked mathematical note, not by
extrapolation from these two fields.

## Conventions and encoding

All four vertex maps are invertible in a simple representation. After base
change, the representation is encoded by a pair `(X,Y)` in `GL_2(q)^2`, up to
simultaneous conjugacy. Absolute simplicity is equivalent to `X,Y`
generating the full matrix algebra after scalar extension. Over the prime
fields in the finite check, the verifier tests that the unital algebra they
generate has dimension four.

## Implementation

- Program: `experiments/paper-conjecture-resolutions/verify-reineke-qminus1-counterexample.sage`
- Backend: SageMath 9.5, Python 3.10.12
- Arithmetic: exact polynomial and finite-field arithmetic; no randomness
- Exact command from the repository root:

```text
sage experiments/paper-conjecture-resolutions/verify-reineke-qminus1-counterexample.sage --output data/paper-conjecture-resolutions/reineke-qminus1-counterexample.json
```

## Output

- Machine-readable artifact:
  `data/paper-conjecture-resolutions/reineke-qminus1-counterexample.json`
- Certificate/verifier:
  `experiments/paper-conjecture-resolutions/verify-reineke-qminus1-counterexample.sage`
- Decisive invariants:

```text
P(q) = q^5 - 3q^4 + 3q^3 - 2q^2 + 2q - 1
P(x+1) = x^5 + 2x^4 + x^3 - x^2
GF(2): 18 absolutely irreducible pairs, 3 conjugacy classes
GF(3): 1632 absolutely irreducible pairs, 68 conjugacy classes
```

## Result

The symbolic computation verifies

```text
# absolutely irreducible pairs
  = q(q-1)^3(q+1)(q^3-q^2-1),
```

and division by `|PGL_2(q)|` gives the displayed counting polynomial. Its
`(q-1)^2` coefficient is `-1`. The two finite-field orbit enumerations agree
with the symbolic formula.

## Canonical implications

Together with the mathematical reduction and count in
`threads/paper-conjecture-resolutions/notes/2026-08-20-152342-reineke-qminus1-positivity-counterexample.md`,
this verifies the explicit counterexample refuting Reineke's Conjecture
`conjpos` in arXiv:0802.2147v1.
