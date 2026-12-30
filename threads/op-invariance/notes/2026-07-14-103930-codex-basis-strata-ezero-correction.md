Date: 2026-07-14T10:39:30+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: boundary-moment current
Related strands: occurrence-current conservation

# Correction: include the empty-basis stratum

In `2026-07-14-103840-codex-antimatroid-basis-and-dying-ladder-strata.md`,
the last sentence of Section 3 says that the four terms in the reduced
corank-five diagonal stratify every bad five-set.  This omits the separately
canceling `e=0` term.

The correct statement is:

```text
B[e,5-e], 0<=e<=4,
```

stratifies every bad five-set by the size `e` of its unique maximal good
deleted subset, equivalently by its number `5-e` of dying factor ladders.
The `e=0` stratum consists of five-sets with empty basis, hence five dying
ladders.  It cancels between Q and S because

```text
b_Q(empty)=n-|P|=n-|I|=b_S(empty),
```

so after that independent cancellation the four terms with `1<=e<=4` are
exactly the unresolved reduced diagonal.

No theorem or formula in the earlier note changes; only the quoted
description of the reduced four-term diagonal is corrected.

## Proposed ledger changes

- When recording the canonical-basis package, state the full five-stratum
  partition first and then remove the separately equal empty-basis stratum.
