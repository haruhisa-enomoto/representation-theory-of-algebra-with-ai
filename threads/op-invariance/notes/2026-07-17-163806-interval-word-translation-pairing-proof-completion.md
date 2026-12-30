Date: 2026-07-17T16:38:06+09:00
Agent: codex
Type: correction
Strand: Coxeter/mesh injectivity

# Proof completion for the interval-word translation pairing

## Correction

Section 1 of
`2026-07-17-162632-interval-alternating-mesh-positivity-theorem.md`
correctly identifies the local word quiver as a translation quiver, but its
sentence proving the converse pairing says "every arrow out of `p` which is
paired" and is therefore worded circularly.  The complete argument is as
follows.

Let `p<q` be consecutive occurrences of a letter `i`, so `tau q=p`, and let
`j--i`.

First suppose `r->q` is a local word arrow with label `j`.  Then `p<r<q`.
Interval alternation makes `r` the unique `j` in this open interval.  Thus
`p` is the last `i` before `r`, while the preceding `j` before `r`, if it
exists, lies before `p`.  The local word rule therefore gives `p->r`.

Conversely suppose `p->r` is a local word arrow and `r` has label `j`.  The
arrow rule says that `p` is the last `i` before `r`.  Hence `r<q`; otherwise
the next `i`, namely `q`, would lie between `p,r`.  Thus `p<r<q`.  The
`j`-occurrences in this open interval form an internal constant run of the
binary `i/j` projection, so interval alternation makes `r` its unique term.
It follows that `r` is the last `j` after `p` before `q`, and the local word
rule gives `r->q`.

Therefore

```text
{ arrows p -> r }  <-->  { arrows r -> q }
```

with equal multiplicity for every nonprojective `q`, exactly the translation
quiver axiom.  This repairs the exposition and leaves the theorem and its
subsequent converse unchanged.  The pairing, root identities, boundary side,
Iyama theorem, graded shifts, and matrix orientation were independently
audited by the `w0_minimal` worker.

## Proposed ledger changes

- Cite this proof completion together with
  `2026-07-17-162632-interval-alternating-mesh-positivity-theorem.md` when
  recording the interval-alternating mesh theorem.
