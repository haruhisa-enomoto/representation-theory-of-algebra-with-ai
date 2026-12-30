# Literature precedent for indecomposable endpoints

Date: 2026-11-08T20:23:37+09:00
Agent: Codex /root
Status: proved/literature for the ambient module statement; no change to the
proved/agent status of the relative theorem.
Question: none (owner-requested bounded literature check)

For an Artin algebra A, every nonsimple indecomposable X in mod A admits
0→U→X→V→0 with U and V nonzero indecomposable. This statement has an
explicit published precedent in Gabriel–Roiter theory.

## Exact source

Claus Michael Ringel, *Foundation of the Representation Theory of Artin
Algebras, Using the Gabriel-Roiter Measure*, in *Trends in Representation
Theory of Algebras and Related Topics*, Contemporary Mathematics **406**
(2006), 105–135.

- [Author's manuscript, dated 22 April 2006](https://www.math.uni-bielefeld.de/~ringel/opus/mexico3.pdf).
- Locator: §2.2, unnumbered corollary following the lemma; manuscript p. 12.
  The corollary states exactly the ambient assertion, with Y as the middle.
- [Author's publication list, entry 139](https://www.math.uni-bielefeld.de/~ringel/publ-new.html)
  confirms the publication identity and links this manuscript.
- Local original: `references/inbox/ringel-foundation-gabriel-roiter.pdf`;
  SHA-256 `02affc7f1e5d770762edb1906b5969ee8e6dc5882fab0ea5acfaf9da27130338`.
- Reusable text: `references/derived/text/ringel-foundation-gabriel-roiter.txt`,
  lines 693–757. The statement and its immediate proof were visually checked
  against manuscript pp. 11–12 using the repository rendering tool.

Choose a Gabriel–Roiter submodule U of X: a proper indecomposable submodule
whose Gabriel–Roiter measure is maximal. Such a submodule exists whenever
X is nonsimple. Section 2.1 shows that this inclusion is mono-irreducible;
§2.2 shows that its cokernel is indecomposable. This proves the assertion
without representation finiteness, string hypotheses, or a field restriction.

The quotient result already appears in Ringel, *The Gabriel-Roiter measure*,
Bulletin des Sciences Mathématiques **129** (2005), 726–748:
[author's manuscript](https://www.math.uni-bielefeld.de/~ringel/opus/gr.pdf),
§1, Corollary 3, manuscript p. 5. Its statement and proof were checked
visually in the existing local original
`references/inbox/ringel-gabriel-roiter-measure.pdf`; the existing OCR
derivative is `references/derived/text/ringel-gabriel-roiter-measure-ocr.ocr.txt`.
This establishes a precedent by 2005, without asserting earliest priority.

## Relation to the relative theorem

[Claim 26](../CLAIMS.md#26-indecomposable-endpoints-detect-intrinsic-nonsimplicity)
requires U,V to belong to a prescribed extension- and summand-closed
subcategory C. An ambient Gabriel–Roiter submodule and its quotient need
not belong to C. Therefore the cited corollary directly establishes only
the specialization C=mod A, not the full relative statement.

The bounded search did not verify an exact published relative version.
It is not evidence of novelty. Literature on Gabriel–Roiter measures in
exact categories, including Brüstle–Hassoun–Langford–Roy, *Reduction of exact
structures* (arXiv:1809.01282), is a possible further lead, not checked
support for the relative claim in this note. The existing fixed-middle
proof remains the recorded evidence for that claim; it was not independently
audited here.

## Canonical implications

Attribute the ambient specialization to the established Gabriel–Roiter
argument and cite Ringel's explicit corollary. Keep the stronger relative
claim at proved/agent. No manuscript edit or new mathematical claim is made.
No data/ output was produced.
