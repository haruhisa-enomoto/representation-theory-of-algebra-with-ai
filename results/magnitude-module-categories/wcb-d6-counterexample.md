# Computation: hereditary D6 counterexample to one-bridge waist-cut balance

Date: 2026-08-31T10:19:17+09:00

Agent: Codex (GPT-5.6)

Status: verified-computationally

## Question and scope

Verify a single explicit counterexample to the proposed one-bridge
waist-cut balance `(WCB)`.  The computed category is the complete module
category of the hereditary Dynkin `D6` path algebra

```text
0 -> 2 <- 1,                    2 -> 3 -> 4 -> 5
```

over `GF(2)`.  This refutes the unrestricted `(WCB)` statement.  The run does
not test or refute the magnitude conjecture or the minimum-over-two-escapes
depth transfer `(DT)`.

## Conventions and encoding

The calculation uses finite-dimensional right modules and left-to-right path
composition.  AR knitting is uncapped and exhausts at 30 indecomposable
modules.  Each irreducible monomorphism is represented by its cokernel
quotient and each irreducible epimorphism by its kernel inclusion.  For a
fixed charge, the verifier constructs the entire factorization order by exact
Hom-space linear algebra.  Depth is the number of strict covers from the
canonical one-middle anchor.

## Implementation

- Program: `experiments/magnitude-module-categories/verify_wcb_d6_counterexample.py`
- Backend: source-faithful QPA Rust port through the `qpa` Python binding
- Coefficient field: `GF(2)`
- Preflight: `uv run python tools/research_preflight.py --profile qpa`
- Exact command: `uv run python experiments/magnitude-module-categories/verify_wcb_d6_counterexample.py`
- Nondeterminism: none

## Output

- Local machine-readable certificate:
  `data/magnitude-module-categories/wcb-d6-counterexample.json`
- Verifier: the program above reconstructs the AR category and checks every
  factorization and cut depth rather than trusting the stored certificate.
- Decisive invariants: 30 indecomposables, 45 AR arrows, 24 meshes; a type
  `(0,2)` mesh with near/far monic depths `0,1`, complementary epic escape
  depths `0,2`, and one bridge cut at mono/epi depths `0,2`.

## Result

The verifier finds a mixed bridge `eta` with

```text
m(eta)=0,                         e(eta)=2.
```

Thus `|e(eta)-m(eta)|<=1` is false.  The same nonlocal continuation has a
second complementary escape at depth zero, so the witness satisfies `(DT)`.
The near and overshooting escape middle modules have dimension vectors
`(1,1,1,0,0,0)` and `(1,1,2,1,0,0)`.

The Dynkin modules in the witness are absolutely indecomposable, and the
linear factorization ranks are unchanged by scalar extension.  Hence the
witness persists over the algebraic closure of `GF(2)`, which is enough to
refute `(WCB)` under the campaign's algebraically closed-field hypothesis.
The recorded computation itself has the exact `GF(2)` scope stated above.

## Canonical implications

- Treat single-bridge `(WCB)` as refuted.
- Retain the two complementary bridges jointly; the minimum-depth statement
  `(DT)` remains open.
