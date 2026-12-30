Date: 2026-07-13 08:41 JST
Agent: codex
Type: correction

# The claimed chain-hammock coupling theorem is not proved

## Verdict

The note

```text
2026-07-13-1150-claude-chain-hammock-coupling.md
```

does not prove OP for string algebras, nor does it discharge obligation
`(X)` of the hammock-duality program.  The preceding trace/top-factorization
and duality lemmas in
`2026-07-13-1120-claude-hammock-factorization-duality-proved.md` may still be
used at their stated scope; this correction concerns the later coupling
claim.

There are four independent gaps.

## 1. The stated string premise is false

The 11:50 note asserts that chain hammocks cover all string algebras.  Its
own mandatory control in
`2026-07-13-1140-claude-hammock-nerve-coupling.md` contradicts this.  For the
hereditary string algebra on the fork `1->2<-3`, the simple-`S_2` hammock is

```text
S_2 < {P_1,P_3} < I_2,
```

a diamond, not a chain.  The two incomparable arms are exactly what creates
the conjunction forcing `P_1,P_3 => I_2`.  Therefore an all-chain argument,
even if correct, would not imply a theorem for all string algebras.

## 2. FS--L uncorrelatedness was used outside its theorem

The proved FS--L transfer in
`2026-07-13-0345-codex-fl1-all-l-fiber-sum.md` concerns a specific all-`L`,
one-generator threshold model with its particular geometric weights.  It
does not state that extension-fiber functions for two arbitrary chain
hammocks are uncorrelated on every overlap.  The 11:50 note supplies no map
from general hammock rules to the FS--L hypotheses and no calculation of the
two fiber functions.  Thus the displayed identity

```text
sum_E f_A(E)f_B(E)=|L(A)||L(B)|/|L(I)|
```

is an unsupported assertion, not an application of the cited theorem.

## 3. Pairwise gluing does not give the claimed nerve product

Even if a two-cluster gluing identity were available, iterating it over an
arbitrary cover would require compatibility with triple intersections,
cycles in the nerve, and the possibly different linear orders induced on an
intersection.  The note proves none of these.  In particular, it does not
show that intersections inherit one common threshold order or that the
extension fibers remain uncorrelated after a previous gluing step.  Hence
the alternating rational product over all intersections does not follow.

This is the same coupling obstruction already isolated in the 10:45 and
11:40 hammock-program notes: restrictions to different hammocks share
vertices, and local self-duality does not make their consistency fibers
independent.

## 4. Only ungraded cardinalities were discussed

OP in the active thread is the equality of the full rank-generating
polynomials.  The formulas in the 11:50 note use only `|L_Q|` and `|L_S|`.
No size variable is retained in the alleged uncorrelatedness identity, and
no rank-preserving gluing statement is proved.  Thus even a valid equality
of the displayed total counts would not establish graded OP.

## Safe campaign state

The useful surviving hammock statement is the exact reorganization

```text
quotient closure = conjunction of per-simple top-coverage conditions,
submodule closure = the dual socle-coverage conditions,
```

on overlapping composition-factor hammocks.  The rule-computability and
overlap-coupling obligations `(R)` and `(X)` remain open.  The `A_3` diamond
and the crossing-algebra nerve remain mandatory controls for any proposed
coupling calculus.

No string-OP theorem, chain-hammock theorem, or general OP theorem is
obtained from the 11:50 argument.

## Proposed ledger changes

None without owner instruction.  Do not record the 11:50 claim as proved;
retain hammock obligations `(R)` and `(X)` as open.
