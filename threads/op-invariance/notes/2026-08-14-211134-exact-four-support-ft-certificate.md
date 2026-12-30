Date: 2026-08-14T21:11:34+09:00
Agent: Codex
Type: certified computation and proof compression
Campaign: computer-assisted cosize-proof compression

# Exact finite certificate for the four-support F/T classification

## Result

The current paper's local classification of killed projectively rooted
four-sets admits an exact exhaustive computer-assisted proof using only the
R1--R8 local Auslander--Reiten constraints.  No R9--R11 nonrealizability
filter from the older hook-only proof is used.

For every rooted decorated pattern on four labelled vertices which satisfies
R1--R7 and whose positive factor ladders terminate (R8), the computation
verifies all of the following.

1. A pattern is killed exactly when it has a hook or is one of the paper's
   hookless packets F and T.
2. F and T are disjoint, hookless, killed, and uniquely labelled.
3. There are at most two hooks.
4. Two hooks occur exactly as the uniquely labelled consecutive double hook.

Consequently the local identity

```text
K_4 = W_4-B_4+F_4+T_4
```

is certified on an over-approximation containing every actual induced
four-vertex pattern in the unvalued Auslander--Reiten quiver of a
representation-finite algebra over an algebraically closed field.

The evidence status is `verified-computationally` for the exact R1--R8
pattern universe, together with the human soundness reduction below.  The
underlying cosize-four theorem retains its existing `proved/agent` status.

## Exhaustive scope and outcome

The generator enumerates all `2^12` loop-free arrow sets, all nonempty
projective markings, and every partial internal translation on the
nonprojective vertices.  An undefined value records that the ambient
translate lies outside the four-set.  It retains projectively rooted patterns
and imposes:

- R1: loop-free, multiplicity-one arrows;
- R2: the translation is defined only off the projective marking and is
  injective on internal values;
- R3: internal mesh incidence
  `N_D^-(X)=N_D^+(tau X)`;
- R4: absence of a transitive triangle;
- R5: every two-cycle has a translation-fixed member;
- R6: a projective on a two-cycle is injective and hence does not lie in the
  image of the internal translation;
- R7: there is no arrow `tau X -> X`; and
- R8: the positive factor ladder terminates.

The complete result is:

| quantity | labelled patterns | isomorphism classes |
|---|---:|---:|
| terminating rooted | 6,933 | 329 |
| killed | 1,272 | 53 |
| hookless killed | 96 | 4 |
| F | 72 | 3 |
| T | 24 | 1 |
| double hook | 96 | 4 |

There are 5,757 patterns with no hook, 1,080 with one hook, and 96 with two
hooks.  The 48 excluded nonterminating patterns are detected by an exact
repeated ordered ladder state, not by a numerical iteration cutoff.  There
are zero classification violations, zero F/T overlaps, and zero nonunique
F, T, or double-hook labels.

The four canonical hookless killed patterns are stored explicitly in the
JSON certificate.  Three are the allowed F variants and one is T.

## Why every actual four-set is in the finite universe

Let `D` be a projectively rooted four-set in the AR quiver of an algebra in
the campaign scope.

- Squarefreeness of almost-split middle terms and projective radicals gives
  R1.
- The ordinary domain, injectivity, and mesh-arrow correspondence for `tau`
  give R2 and R3 after restriction to `D`.
- A length-two bypass of an arrow is either sectional and excluded by the
  no-sectional-bypass theorem, or has first vertex `tau X`, in which case its
  chord is the R7-forbidden arrow `tau X -> X`; hence R4 is necessary.
- The paper's local two-cycle lemma gives R5 and R6.
- Mesh correspondence and absence of loops gives R7.
- Iyama's artinian factor-tau-category theorem gives R8.  A repeated nonzero
  pair of consecutive ladder terms would make the deterministic recurrence
  periodic, so an actual factor ladder cannot have such a pair.

Thus the program checks a harmlessly larger universe than the actual one.
No realizability assertion about the extra patterns is needed.

## Artifacts and verification

Generator and original hook-only regression check:

```text
experiments/op-invariance/cyclic_hook_law_constrained_check.py
```

Permanent certificate and summary:

```text
data/op-invariance/four_support_ft_exact_v1.json
results/op-invariance/four_support_ft_exact_v1.md
```

An independent bit-mask implementation re-enumerates the whole universe,
recomputes the ladders and classifications, canonizes every isomorphism
class, and checks the JSON:

```text
experiments/op-invariance/verify_four_support_ft_certificate.py
```

Commands from repository root:

```text
bash tools/uv-run python \
  experiments/op-invariance/cyclic_hook_law_constrained_check.py \
  --contact-blocker-audit --write-current-certificate

bash tools/uv-run python \
  experiments/op-invariance/verify_four_support_ft_certificate.py
```

The first command reports 6,933 terminating patterns and zero violations.
The independent verifier reports 329 isomorphism classes and zero
violations.  The generator's pre-existing R1--R11 mode was rerun and retained
its old output: 6,837 terminating patterns, 48 periodic exclusions, and zero
hook-only violations.

## Paper-compression consequence

After owner authorization to edit the manuscript, this certificate can
replace the proofs of parts (4) and (3) of the current four-support lemma,
from the heading `Part (4): classification when H(D)=empty` through the end
of the consecutive-double-hook argument.  The lemma statement, the short
human proof for at most three vertices, the R1--R8 soundness paragraph, and
the deduction of `K_4=W_4-B_4+F_4+T_4` should remain.

No manuscript file was edited in this campaign checkpoint.

## Subsequent marked-contact extension

The same exhaustive universe now includes a marked preliminary-exit audit.
Its 528 labelled exits split into 384 survivors, 48 fixed returns, 72
diagonal returns, and 24 T-configurations, with no other blocker state.  The
independent verifier checks this table as well.  Its proof-compression use is
recorded in
`2026-08-14-212341-unified-contact-flow-compression.md`.
