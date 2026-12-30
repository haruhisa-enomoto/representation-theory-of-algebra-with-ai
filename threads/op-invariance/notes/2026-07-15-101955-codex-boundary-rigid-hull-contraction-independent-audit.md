Date: 2026-07-15T10:19:55+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: active-defect-exchange
Related strands: auslander-coordinates, rewriting-confluence

# Independent audit: boundary-rigid hull contraction

## Verdict

The boundary-rigidity and safe plateau-contraction theorems in
`2026-07-15-101808-codex-boundary-rigid-hull-fiber-contraction.md` are correct
under the stated fixed-rank approximation-coordinate hypotheses.

For a Q-boundary state `R`, equality of hull pairs gives

```text
I_R' subset Fac(I_R')=Fac(I_R)=I_R.
```

Because `R,R'` have equal rank and are disjoint from the common injective wall,
`I_R'` and `I_R` have the same number of basic indecomposable summands.  The
inclusion is therefore equality and `R'=R`.  Dually,

```text
P_R' subset Sub(P_R')=Sub(P_R)=P_R;
```

the two projective walls have equal basic-summand counts, and injectivity of
`tau^-` recovers `R'=R`.  Thus every fixed-rank full hull fiber meeting either
boundary really is singleton, not merely boundary-unique.

Contracting weak components of all equal-hull pivot edges consequently loses
no boundary state or multiplicity.  A retained strict edge cannot become
internal because its endpoints have different hull pairs, and it strictly
raises the hull poset.  Hence the quotient is acyclic.  The previously audited
no-incoming-Q/no-outgoing-S implications for genuine balanced pivots pass to
the quotient because the boundary classes are singleton.  Weak components and
their boundary counts are unchanged under contraction.

The fiberwise alignment criterion also checks: termination plus forward
completeness and local confluence gives one S normal form per relevant weak
component; applying the same finite argument in reverse gives one Q source.
This remains a conditional criterion, not a proof that completeness or
(co)confluence holds.

## Scope correction supplied by the theorem

The length-decreasing plateau orientation remains a valid state-level rewrite,
but is no longer needed for componentwise counting.  Plateau cycles,
non-length-decreasing plateau moves, and absence of a secondary potential do
not obstruct the order-free contracted route.  The live fixed-algebra gap is
now strict-quotient forward/reverse completeness and (co)confluence.

No new computation was used.  The lollipop paths through the nontrivial
classes `{49,97}` and `{51,99}` are already certified by the earlier paired
plateau artifact and are illustrative rather than load-bearing here.

## Proposed ledger changes

- Admit fixed-rank boundary rigidity and unconditional weak contraction of all
  genuine equal-hull pivots at `proved/agent`, independently reproved by codex
  on 2026-07-15.
- Preserve the length rule only as an optional oriented state-level rewrite.
- Refocus O8 on forward/reverse completeness and (co)confluence of the acyclic
  strict quotient; keep fixed-`A` alignment, weak OP, and graded OP open.
