# Computation: finite-global-dimension terminal-overlap controls

Date: 2026-07-29T22:24:20+09:00

Agent: codex

Status: verified-computationally

## Question and scope

Verify over `GF(2)` the algebra dimensions, Cartan matrices, and right-simple
projective dimensions of the two controls used to refute a profile-only
terminal-overlap closure:

```text
A_1=k(0 --a--> 1 --b--> 0)/(ba),
```

and the displayed four-arrow `KK_2` presentation

```text
c1,c2:0->1,       b1,b2:1->0,
all b_i c_j b_l=0,
c1b1=c2b2=b2c1=0,       b1c2+b1c1=0.
```

This computation verifies those presentations over `GF(2)`. Orlov's
literature theorem for the `KK_n` family is separately stated over an
infinite field. The radical-layer and arrow-channel calculations are direct
path-basis arguments in the linked proof note rather than outputs of this
verifier.

## Program and command

Verifier:

```text
experiments/cartan-determinant-counterexample/
  verify_terminal_overlap_controls.py
```

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
verify_terminal_overlap_controls.py
```

Ignored machine-readable output:

```text
data/cartan-determinant-counterexample/
  terminal-overlap-controls-gf2.json
```

The deterministic verifier reconstructs both quotients, checks their
dimensions and QPA Cartan matrices, computes complete right-simple minimal
resolutions through termination, transposes the QPA row-projective Cartan
convention into the repository row-simple convention, and checks determinant
one.

## Result

| Presentation | Dimension | Repository Cartan matrix | `(pd S0,pd S1)` | Global dimension |
|---|---:|---|---|---:|
| `A_1` | 5 | `[[2,1],[1,1]]` | `[1,2]` | 2 |
| `KK_2` | 12 | `[[3,2],[4,3]]` | `[5,4]` | 5 |

Both Cartan determinants are one. Thus the two presentations are genuine
finite-global-dimension controls over `GF(2)`, but neither belongs to the
determinant-minus-one counterexample branch.

## Software and conventions

- Field: `GF(2)`.
- Module side: right.
- Path multiplication: left-to-right.
- Python: `3.12.11`.
- QPA engine: `qpa-rust 0.1.0`, Python binding `import qpa`.
- Coverage caps and nondeterminism: none.

The mathematical interpretation and the direct terminal-overlap/channel
calculations are in
[`2026-07-29-215255-terminal-overlap-boundary.md`](../../threads/cartan-determinant-counterexample/notes/2026-07-29-215255-terminal-overlap-boundary.md).
