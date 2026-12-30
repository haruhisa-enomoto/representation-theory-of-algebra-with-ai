# Terminal-grade submodules in the exact four-vertex census

Date: 2026-08-05T21:11:39+09:00
Agent: Codex (GPT-5)

## Question and result

For every indecomposable injective right module `I` in the existing exact
all-relations census, test whether `I` contains a nonzero submodule `N` with

```text
grade N = pd I.
```

The input consists of the 190 four-labeled-vertex presentations over `GF(2)`
described in the [first exact strata manifest](first-exact-strata.md): every
admissible ideal on every connected simple forward acyclic quiver in that
census. Among the 188 indecomposable-injective occurrences belonging to
presentations in which every simple is perfect, every occurrence has such a
submodule. The complete count is:

```text
simple perfect  witness exists  injective occurrences
false           false           324
false           true            248
true            true            188
```

Thus there are no failures under the simple-perfection hypothesis in this
finite scope. Without that hypothesis there are 324 failures, so the
hypothesis is essential even in the tested boundary.

## Reproduction

From the repository root:

```bash
.venv/bin/python experiments/pure-coresolution-auslander-regularity/terminal-grade-submodule-audit.py \
  --output data/pure-coresolution-auslander-regularity/terminal-grade-submodule-n4-gf2.json
```

The local machine-readable output is
`data/pure-coresolution-auslander-regularity/terminal-grade-submodule-n4-gf2.json`.
The command exits nonzero if it finds a simple-perfect failure.

## Conventions and engine

- coefficient field: `GF(2)`;
- module side: right;
- vertices are numbered in the presentation data, and path multiplication is
  the QPA convention used by the input census;
- engine: source-faithful QPA Python binding, adjacent port commit
  `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`;
- deterministic exhaustive submodule enumeration; no random seed or dimension
  cap is used in this audit.

This is finite evidence for the local lemma suggested by the campaign, not a
proof of that lemma or of the campaign conjecture.
