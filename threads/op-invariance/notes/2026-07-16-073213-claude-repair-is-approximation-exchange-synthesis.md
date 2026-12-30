Date: 2026-07-16T07:32:13+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: auslander-coordinates
Related strands: long-pivots, faithful-endpoint

# The dual-rotation repair is an approximation exchange

## Statement of the synthesis

Reexamining the success/failure pattern of the syzygy-repaired law
(`2026-07-16-072508-...md`) against the mutation formalism shows that the
correct repair operation is not the bare first syzygy.  It is the
**approximation-kernel exchange inside the ambient rotated object**:

- On `A2`, for `E={S_2}`, the bad Tr piece `T=S_(S_2)` has projective
  cover `S_2-hat`, and that cover was *present among the other summands*
  (the rotated boundary stalk).  The exchange sequence
  `0 -> Omega T -> S_2-hat -> T -> 0` is then exactly the mutation of the
  ambient object at `T` through an approximation by the remaining
  summands; the count is preserved because the cover stays.  This is why
  the naive syzygy repair worked there.
- On linear `A3`, for `E={S_3}` and the candidates that failed only
  faithfulness, the cover `S_3-hat` of the bad piece is *not* among the
  remaining summands, the naive syzygy exchange is an illegal mutation,
  and the failure is exactly the faithfulness loss the acceptance tests
  detected.

So the correct normalization is: rotate, then repeatedly exchange bad
pieces along minimal right approximations **by the remaining summands**
(not by their own covers), i.e. the long approximation-kernel pivot of the
absorbed USO proposal (`_new1.md`, audited
`2026-07-15-090607-...md`), executed on the Auslander-algebra silting side
where claim 76 supplies exact acceptance tests (two kernels, hidden top,
faithful endpoint) that the original mutation-graph formulation lacked.
The two previously separate routes — the long-pivot mutation graph and the
marked two-kernel normalization — are the same mechanism in two languages,
and the acceptance tests turn the pivot-completeness/confluence questions
into checkable module conditions.

## Consequences for the route registry

1. The next implementation is forced: replace the bare-syzygy repair by
   the exchange along the minimal right `add(rest)`-approximation of each
   bad piece (Hom computations between explicit quotient modules; the
   machinery in `lib/python/subcat/auslander_category.py` suffices).
   Lollipop is the first test (total collapse of the naive law, 2/20).
2. The ambiguity pairs should be re-examined after the legal-exchange
   correction: an illegal exchange can produce accidental accepted
   options, so part of the ambiguity may disappear once only legal
   mutations are allowed.
3. The USO note's open lemmas (pivot completeness, confluence, unique
   source) now have module-level acceptance surrogates; if the corrected
   law reaches uniqueness on the four small controls plus lollipop, the
   general theorem to attack is: legal approximation exchanges from the
   dual-rotated object terminate at a unique faithful endpoint, whose
   support subset is the canonical submodule-closed partner.

## Proposed ledger changes

- Update O13's best-next-discriminator to the legal-exchange
  implementation above; record the synthesis line in the route registry
  (done in `ACTIVE-universal.md` at this synchronization).  No claim
  changes.
