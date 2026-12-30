# Verification of the frozen OpenAI homological counterexamples

Date: 2026-10-07T08:56:15+09:00
Agent: /root

## Source and exact scope

The source is the clean clone `openai-math`, at
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`. The audit concerns families
198 and 199 only. The [thread](../../threads/openai-homological-counterexample-audit/LEDGER.md)
links the proof audit and the consequence proofs; the computations below
have their own narrower scope.

## Exact finite certificate

The ARC seed uses the paper's complete structure-constant table, with corners
specified as left/right idempotents. All module statements in the audit use
left modules. The computation itself multiplies algebra elements, not module
resolutions. The engine is `qpa-rust` 0.1.0 through `import qpa`.
The session's `qpa` preflight passed.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/openai-homological-counterexample-audit/check_finite_identities.py \
  --source openai-math \
  --output data/openai-homological-counterexample-audit/finite-identities.json
```

The result is **pass**. Expected invariants are:

| Check | Exact scope |
|---|---|
| Associativity and unit | All 8,000 basis triples of the twenty-dimensional trivial extension |
| Cochain table | 179 distinct inputs, with correct corners and weight -1 |
| Hochschild cocycle | All 104,976 radical four-words; 15,250 composable |
| Twisted boundary | 324 pairs, two coefficients in H, twenty output coordinates: 12,960 equations |
| Nonzero values | `(ut)²≠0` and `q² p(t,x,J)+p(t,y,J)=q³f` |

The Conway field is GF(2⁸), with modulus
`x⁸+x⁴+x³+x²+1`, and q is its degree-eight generator. Every residual
polynomial has degree at most five. Evaluation is therefore injective on
the relevant polynomial space, giving exact identities over F₂[q]. There
is no random seed or sampling. This is not a certificate of infinite Ext
vanishing over a finite field. The independent all-degree proof keeps its
transcendental parameters.

## Lean verification

All three targets compiled successfully (10,232 Lake jobs, including cached
Mathlib dependencies). The transitive axiom report is:

| Theorem | Axioms |
|---|---|
| `OAI.ArExplicit.Statement.main` | `propext`, `Classical.choice`, `Quot.sound` |
| `OAI.Tachikawa.main_theorem` | `propext`, `Classical.choice`, `Quot.sound` |
| `OAI.LittleFinitistic.Main.exists_counterexample` | `propext`, `Classical.choice`, `Quot.sound` |

No `sorryAx` or additional axiom occurs in these theorem dependencies.

The standalone Lake project uses only Mathlib and the unmodified OAI source
symlink. Toolchain: `leanprover/lean4:v4.34.1`. Mathlib revision:
`d13f23b723b8a846827a245b89c10fc7d3f11612`. This avoids unrelated
optional packages in the upstream whole-repository project.

```bash
elan toolchain install leanprover/lean4:v4.34.1
uv run python experiments/openai-homological-counterexample-audit/check_lean.py \
  --source openai-math \
  --workspace .research-scratch/openai-homological-counterexample-audit/lean-check \
  --output-dir data/openai-homological-counterexample-audit \
  --logs data/openai-homological-counterexample-audit
```

Lake must run with that workspace as its current directory, as the script
does, so elan selects the pinned toolchain. The session build and subsequent
axiom check were separate steps; `--skip-build` reproduces just the final
check after a successful build. `--inventory-only` regenerates the source
inventory without claiming a kernel check.

| Solution target | Local import closure | Lines |
|---|---:|---:|
| `OAI.Algebra.AuslanderReiten.All` | 732 | 55,531 |
| `OAI.RingTheory.Tachikawa.Counterexample` | 31 | 28,942 |
| `OAI.Algebra.Finitistic.Main` | 546 | 45,195 |

The union contains 1,309 local files. External import roots are only
Mathlib and Lean. A comment/string-aware token scan finds no `sorry`,
`admit`, `axiom`, `sorryAx`, `unsafe`, `implemented_by`, or `native_decide`
in these local source closures. The scan supplements the actual Lean check.
The upstream Comparator challenge placeholders are separate from the
solution sources and are not evidence of an incomplete solution.

ARC's statement definitions match its challenge verbatim; Tachikawa's
match after whitespace normalization. FDC's supremum and quantified
projective-dimension statement were compared manually. Comparator and an
independent kernel implementation were not run. The asymmetry target and
Tachikawa's later field-extension and endomorphism consequences were not
included in this Lean run; their evidence is the separate paper proof audit.

## Local output manifest

All machine-readable outputs remain untracked in
`data/openai-homological-counterexample-audit/`:

- `finite-identities.json`: exact finite certificate and backend version.
- `lean-source-inventory.json`: import counts, scan, statement comparison,
  and per-file SHA-256 values of all 1,309 local Lean sources.
- `lean-check.json`: theorem names, transitive axioms, toolchain and timestamp.
- `paper-source-manifest.json`: SHA-256 values of the three papers' TeX,
  bibliography and PDF artifacts, pinned by the Git commit above.
- `lean-build.log`: successful compilation output.
- `lean-axioms.log`: raw transitive axiom output.
- `lean-cache.log`: Mathlib cache restoration output.
- `record-paths.json`: dated audit and consequence-note paths.

SHA-256 values of this run’s records (timestamps and build timings can
change on a new run):

| File | SHA-256 |
|---|---|
| `finite-identities.json` | `41ddc16d647e26d8ce357b3c92994e5943eff6902868d744547de9861300e685` |
| `lean-source-inventory.json` | `4104a71655380ddb7b40d530d6e33dbd12ef0f54fdc0026d2a29dd9aa4d22e52` |
| `lean-check.json` | `3d2e2a07a9a36514c6135c9213c783891e0c565142cee02b94f7c201e5c24503` |
| `paper-source-manifest.json` | `58721b565bb89ad53e7db778f35926f73bb8f23aaaca8a55e953ab0a3fea4c56` |
| `lean-build.log` | `3cab388b2e69e6768f2b4edc10300cc748bb86c96bde59ce27f343b25a48d83f` |
| `lean-axioms.log` | `492b37e3f335a99b2469cab4c7c027105651ca5e436d7a76cb3de6f604588911` |


The pinned Git commit reconstructs all source inputs if the local outputs
are unavailable. The two checked-in experiment scripts regenerate the finite
certificate, Lean inventory, build, and axiom record. No search or candidate
enumeration is needed. The kernel result certifies the formalized statements;
the human proof/definition audit supplies their mathematical interpretation.
