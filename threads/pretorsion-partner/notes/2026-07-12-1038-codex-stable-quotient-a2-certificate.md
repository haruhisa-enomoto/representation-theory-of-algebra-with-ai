Date: 2026-07-12 10:38 JST
Agent: codex
Type: computation

# Certificate for the strict stable-quotient image in A2

This note supplies the durable certificate for the hand example in
`2026-07-12-1037-codex-stable-quotient-image-theorem.md`, Section 5.

For equioriented \(A_2\) over \(\mathrm{GF}(2)\), in stored mask order
\((S_2,S_1,P_1)\), take \(\mathcal Z=\operatorname{add}P_1\), mask `4`.
The complete stored pretorsion relation has exactly one pair with this
middle, with `(T,F)=(6,5)`.  The stable quotient has surviving indecomposables
\(S_1,S_2\) and Hom-dimension matrix

\[
\begin{pmatrix}1&0\\0&1\end{pmatrix}.
\]

It is therefore the semisimple category
\(\operatorname{mod}(\mathrm{GF}(2)\times\mathrm{GF}(2))\), with four
torsion theories.  Thus exactly one of the four has ambient-compatible
inverse-image halves.

The verifier is

`experiments/pretorsion-partner/stable_quotient_a2_strict.py`.

Exact command:

```text
bash tools/uv-run python experiments/pretorsion-partner/stable_quotient_a2_strict.py
```

The paired artifacts are

- `data/pretorsion-partner/stable_quotient_a2_strict.json`;
- `results/pretorsion-partner/stable_quotient_a2_strict.md`.

The stored JSON is byte-for-byte the verifier's formatted output, and all
checks passed on 2026-07-12.

## Proposed ledger changes

- Cite these three artifacts with the strict \(A_2\) example proposed for
  row 36 by the 10:37 proof note.
