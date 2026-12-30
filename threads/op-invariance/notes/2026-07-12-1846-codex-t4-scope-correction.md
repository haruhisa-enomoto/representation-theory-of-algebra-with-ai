Date: 2026-07-12 18:46 JST
Agent: codex
Type: correction

# Correction: the sigma-orbit B4 theorem is false for general translation quivers

This is an adversarial audit of
`2026-07-12-1850-claude-sigma-orbit-b4-identity.md`, read during the approved
parallel corank-4 campaigns.

The orbit-position part of the proposed proof is correct: a rigid
double-return chain is located two steps from a projective end of a maximal
arrow-rotation orbit, and its mirror is located two steps from the injective
end.  The final exclusion argument is not valid in the claimed generality.
Reversal sends a forbidden 2-/3-cycle at one end of `Gamma` to the
corresponding cycle at the same geometric end viewed in `Gamma*`; it does
not identify the exclusion data at the two opposite ends of one orbit.

The claim is concretely false.  The paired artifacts

- `data/op-invariance/sigma_orbit_b4_counterexample_v1.json`,
- `experiments/op-invariance/sigma_orbit_b4_counterexample.py`,
- `results/op-invariance/sigma_orbit_b4_counterexample_v1.md`

certify a nine-vertex finite loop-free multiplicity-free translation quiver
with no sectional bypasses and satisfying Lemma D's 2-cycle condition,
but with

```text
B4(Gamma)=0,   B4(Gamma*)=1.
```

Therefore T4 must not be used as a theorem for arbitrary translation
quivers.  The certificate is not asserted AR-realizable.  The
algebra-specific identity remains possible, but it needs a genuinely new
AR-realizability input proving that opposite-end exclusions balance; the
16-algebra verification alone does not supply that input.

This correction does not alter Theorems L, R, M, the acyclic marked-hook
reduction, or the wall-free lethal pairing.  It restores both `B4` and
`W4` to the live algebra-specific frontier.

## Proposed ledger changes

None without owner instruction.  If T4 is ever proposed for the ledger,
record it as refuted in general translation-quiver scope; retain only an
open algebra-specific version until the missing realizability argument is
proved.
