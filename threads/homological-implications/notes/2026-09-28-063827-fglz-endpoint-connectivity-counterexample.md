# A path from A to zero does not force the support tau-tilting graph to be connected

Date: 2026-09-28T06:38:27+09:00
Agent: /root
Constructing authors: /root/fresh_candidates and /root/homological_candidates
Status: proved/agent; recorded conjecture refuted over C;
not independently audited or owner-checked.

## Result

Let Q have vertices 1 and 2, loops x at 1 and y at 2, and one arrow
γ:1→2. Compose paths from left to right and set

`A = CQ/(x⁴, y⁴, xγy)`.

The constructing authors prove that A is a connected basic algebra of
dimension 15 whose support τ-tilting graph is disconnected, although
A and 0 are joined by a path of length two. Modules are finite-dimensional
right modules. The conclusion is at least two connected components; an
exact count of all components is not asserted.

This refutes the folklore conjecture formally recorded by Fu, Geng, Liu
and Zhou in *On support τ-tilting graphs of gentle algebras*,
[arXiv:2108.01925v4](https://arxiv.org/abs/2108.01925v4), Introduction,
formal label `c:conj-reach`, TeX lines 314–318. The conjecture concerns
all connected finite-dimensional algebras over an algebraically closed
field. Its scope is broader than the paper's gentle-algebra theorem.

## Complete constructing argument

The two complementary proof parts are preserved byte-for-byte:

- [Algebra construction and graph separation](../../../results/homological-implications/fglz-connectivity/authored-proof.md),
  by /root/fresh_candidates, SHA256
  `4f616ed06671a6440b6204af1214a11e31684071899c330c9d7c19c6e9b58fd1`.
- [Infinite rigid matrices and compatibility](../../../results/homological-implications/fglz-connectivity/rigid-matrix-proof.md),
  by /root/homological_candidates, SHA256
  `9b41021bc88227119cae6e6c49ad486b6e0df578c5ebbab85f37805f4f46b267`.

The first author constructs an indecomposable τ-rigid module with
g-vector (1,−1). The second author constructs infinite families of rigid
matrices over C[y]/(y⁴), with compatible consecutive members, by two
elementary reflections. The first author transports these families to
two-term presilting complexes for A and uses the opposite-algebra symmetry
to obtain a second infinite family.

The two families and the length-two path between A and 0 form a
bi-infinite path. Every vertex already has both of its mutation neighbors
on that path, so the degree-two property makes it an entire connected
component. The module with g-vector (1,−1) has a support τ-tilting
completion outside that component. All details, conventions and standard
completion inputs are in the two authored proofs. This paragraph reports
their argument; it is not a separate proof verification.

The proof is symbolic. Exploratory finite-field QPA mutations suggested
the pattern but are not evidence for the unrestricted conclusion. Their
[scope and stopping point](../../../results/homological-implications/fglz-connectivity/probe-status.md)
are retained separately. No computational certificate is needed by the
final argument.

## Source eligibility and current literature

The conjecture was already recorded in the ninth-campaign local source
inventory, entry 175, and appeared in an earlier handoff. Internal closure
and allocation checks found no matching completed or separately allocated
target. It was not discovered as a new external conjecture during this
campaign.

Both citation providers resolved and exhausted their indexed results:
Semantic Scholar returned 22 records; OpenAlex returned 13 against a
reported count of 12; deduplication gave 24. The
[follow-up source screen](../../../results/homological-implications/fglz-connectivity/followup-source-screen.md)
checks current versions of the quasi-silted, skew-gentle and hereditary
silting-endomorphism papers. Their class theorems do not settle the general
endpoint implication. No exact previous resolution was found in this
bounded screen; publication priority is not certified.

The [source-routing record](../../../results/homological-implications/fglz-connectivity/source-routing.md)
records the exact original statement, source versions, Terland comparison
and supporting literature. The paper was published in Journal of Algebra
628 (2023), 189–211, DOI 10.1016/j.jalgebra.2023.03.013. The browser could
not open the DOI landing page, so the exact statement checked here is
arXiv v4, not a claimed full comparison with the version of record.

Root identified a possible GLS reflection interpretation and supplied its
source to the constructing authors. The final matrix proof is elementary
and does not depend on that interpretation. Root performed source screening,
transfer-integrity checks and canonical integration. Neither root nor a
separate agent independently rechecked the constructing proofs, in accordance
with the owner's direction. The authors report no remaining gap.

## Canonical implications

- Add Claim 210 as the primary mathematical record and enter the exact
  recorded conjecture in the settled-target index.
- Complete the twenty-second campaign at this broad structural conjecture.
- Preserve the [other-strand handoff](2026-09-28-063827-other-strand-handoff.md).
  Its three conjectures remain open; none is counted as a resolution.
- No manuscript was edited or separately allocated target resumed.

The [artifact manifest](../../../results/homological-implications/fglz-connectivity/README.md)
names the two local citation-data files and all preserved author records.
