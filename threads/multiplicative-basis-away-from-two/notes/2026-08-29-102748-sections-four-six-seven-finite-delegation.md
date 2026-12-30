# Sections 4, 6, and 7 finite-delegation checkpoint

Date: 2026-08-29T10:27:48+09:00
Agent: Codex

## Scope

This checkpoint implements the fixed-diagram part of the deletion-safe
revision map. It changes the manuscript proof, not the mathematical theorem or
the public certificate. The arbitrary-length reductions remain human
arguments.

## Revision

The manuscript now uses Corollary `cor:occurrence-transfer` as the common
human transfer lemma and Proposition `prop:finite-obstruction-certificate` as
the sole finite-exhaustion interface.

- In Section 4, each fixed obstruction source now names its certificate key.
  The text retains the proof that every required path survives and the proof
  that each generated branch factorization is impossible in the ambient ray
  category.
- In Section 6, the twenty-four fixed tree sources, ten fixed crowns or
  separated cycles, and twenty-two supplementary-edge tests are invoked
  through the common certificate. Repeated handwritten lists, graph
  arithmetic, and finite branch enumerations were removed. The two genuinely
  unbounded arguments—directed bridge cycles and bridge paths joining fold
  bases—remain uniform human proofs.
- In Section 7, the four-object presentation, long-arm sources, supplementary
  arrows, pair overlaps, and third-diamond exhaustion use the same certificate
  boundary. The paper retains the human injectivity argument for the local
  presentation, the ambient path-survival and endpoint arguments, and the
  reduction from arbitrary longer paths to the two fixed orientations.
- The obsolete verifier-only definitions of “partial diamond identification”
  and “normal path,” together with their dictionary entry and the old
  certificate crosswalk table, were deleted. Remaining prose now refers
  directly to the displayed reductions.

At each fixed-tree invocation, the order of responsibility is explicit: the
program constructs the full branch list and proves the source is of infinite
type; the surrounding text proves path survival and rules out every listed
ambient factorization; the transfer corollary then applies. The certificate
does not decide an ambient nonfactorization.

## Verification

The standard-library Python checker completed with
`complete_finite_local_delegation PASS`. Its reported scope remains:

- 26 tree sources and 182 occurrence-directed branch tests;
- 10 fixed crowns or separated cycles and 92 directed comparisons;
- 22 supplementary-edge cases;
- the final eight-object source;
- the four-object presentation, 321 long-arm naturality equations, and 210
  possible third diamonds.

Two consecutive `pdflatex` runs completed without an undefined reference,
undefined citation, multiply-defined label, or overfull box. The resulting
manuscript has 66 A4 pages. `git diff --check` found no whitespace error.

## Boundary after this checkpoint

The next proof refactor is the shared human layer. Section 2 should separate
elementary corner facts from endpoint control; Section 5 should extract the
proper-factor survival and maximal-ray-ideal lemmas used later; and Section 8
should cite those lemmas instead of repeating them. Only after that layer is
stable is it deletion-safe to shorten the standard Morita and mesh material.

## Canonical implications

The bounded finite layer in Sections 4, 6, and 7 is now represented in the
manuscript by one exact public interface. The paper-ready revision campaign
remains active because the shared human lemmas, literature delegation, front
matter, examples, and final review gates are not yet complete.
