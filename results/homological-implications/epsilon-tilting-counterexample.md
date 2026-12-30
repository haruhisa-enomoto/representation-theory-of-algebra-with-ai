# A two-stratum epsilon-tilting counterexample: fixed certificate

Date: 2026-09-27T14:36:00+09:00
Agent: /root, recording construction and computation by /root/fresh_candidates

## Mathematical result and scope

The [constructing-agent proof](../../threads/homological-implications/notes/2026-09-27-143600-counterexample-to-the-epsilon-tilting-conjecture.md)
refutes both finite-dimension implications in Brundan–Stroppel
Conjecture 4.15, arXiv:1808.08022v4. Let B=C(1→2→3), with finite
right modules and strata {1,2}<{3}. This is a finite fully stratified
category. For the mixed sign epsilon=(−,+), T_epsilon(1)=S_1 has
projective dimension one but no standard flag, so is not positive-tilting.
Also T_+(2)=S_2 has injective dimension one but no costandard flag, so
is not negative-tilting. The source's left-module realization is A=B^op.
This concerns the prescribed filtration classes, not ordinary Wakamatsu
tilting. The proof is symbolic over C, with the algebra/module calculations
valid over every field.

The exact computational scope is the fixed six-dimensional algebra and
its listed modules over F_3. The engine is source-faithful Python QPA,
package `qpa-rust` 0.1.0. Modules are finite-dimensional right modules
and path multiplication is in traversal order. The input specification
and all module matrices appear in the program and certificate.

## Reproduction and author-run checks

Program:
[`epsilon_tilting_counterexample.py`](../../experiments/homological-implications/epsilon_tilting_counterexample.py).

From the repository root:

```bash
uv run python experiments/homological-implications/epsilon_tilting_counterexample.py --write data/homological-implications/epsilon-tilting-counterexample.json
uv run python experiments/homological-implications/epsilon_tilting_counterexample.py data/homological-implications/epsilon-tilting-counterexample.json
```

The constructing agent passed QPA preflight and ran both commands
successfully. The certificate checks dimension six, the projectives and
injectives, the exact sequences giving standard flags, projective
dimension one for S_1 with Omega(S_1)=P_2, injective dimension one for
S_2, and the simple-object obstructions to the two required flags.
It compares recomputed output with the fixed saved certificate. No
search, random sampling or representation census is involved.

Certificate:
`data/homological-implications/epsilon-tilting-counterexample.json`.
SHA-256:
`b65d79c4122c8e1f5c93c3c625d6fb50a68726b4ad1262201d686ba98bab255f`.

The program and this manifest are tracked. The data file remains local
and ignored by Git. The symbolic proof supplies the complex-field
conclusion; no scalar-extension inference from a finite calculation
is used. Independent mathematical audits, lead proof rechecks and
owner checking were not performed.

## Literature-discovery output

The source's forward-citation query was

```bash
uv run python tools/reference_citations.py arxiv:1808.08022v4 --json
```

Its output is preserved at
`data/homological-implications/brundan-stroppel-epsilon-tilting/citations.json`.
Semantic Scholar retrieved 54 records and OpenAlex 26, both with correct
source identity and complete pagination; these merge to 65 records.
The proof note records the title screening and the most relevant later
primary sources examined. No matching earlier settlement was found;
complete graph pagination is not exhaustive literature coverage or a
publication-priority guarantee.
