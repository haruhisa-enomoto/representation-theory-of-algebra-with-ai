# Thread: linear Nakayama enumeration

Status: complete (illustrated nine-page manuscript complete 2026-08-12)
Active mode: none
Last updated: 2026-08-12T23:05:15+09:00 by Codex GPT-5.6-Sol
Claim catalog: [`CLAIMS.md`](CLAIMS.md)
Active state: none

## Owner direction

Prepare a manuscript for Klász--Marczinzik answering their explicit-enumeration
problem for Auslander-regular linear Nakayama algebras.  Before drafting the
manuscript proof, audit the existing functional-equation argument and seek a
simpler formula or proof.  This thread, rather than the paper-resolution
umbrella, owns that work.

## Conventions

The counted objects are Morita-equivalence classes of connected basic split
linear Nakayama algebras over a field.  Equivalently, they are the connected
linear quiver algebras determined by their Kupisch series.  The enumeration is
field-independent in this split scope.  Do not silently extend the statement
to nonsplit Nakayama species.

## Current theory map

The proof audit passes.  A connected linear Nakayama algebra has a
nondecreasing breadth-first parent word.  Auslander regularity translates into
a local leaf condition at every iterated pruning stage.  Shen's
`2`-Gorenstein and syzygy-filtration theorems supply the homological recursion;
the translation to parent words has been checked directly.

Let `D(x,y)` count connected recursively admissible parent words by nonroot
leaves and nonroot nonleaves, and put `B(x,y)=yD(x,y)/x`.  Then

```text
B(x,y) = y/(1-x+y-B(xy,y(1+x))),
```

and `B(z,z)` is the desired ordinary generating function.  A direct
pruning-fiber lemma now gives the equation without introducing the former
auxiliary exceptional-level statistic: a skeleton with `lambda` nonroot
leaves, `nu` nonroot nonleaves, and `k` algebra components has expansion
series

```text
x^lambda (1+x)^(nu+1)/(1-x)^(k+1).
```

This is the preferred proof for the manuscript.

No genuinely simpler scalar formula is established.  A univariate continued
fraction exists, but it requires a nonlinear auxiliary polynomial sequence
and is less transparent.  The bivariate refinement is structurally natural:
the pruning fiber depends on the number of leaves as well as the rank.  This
does not rule out a future unrelated scalar formula or bijection.

The first fourteen coefficients are independently verified by the complete
Kupisch-series census, with an additional Coxeter check through rank eleven.

## Manuscript

The live nine-page manuscript is at:

- `main.tex`
- `main.pdf`

Supporting artifacts from the preceding eight-page checkpoint remain at:

- `proposed-email.md`
- `files.zip`

The owner directed that this illustration pass update the paper alone, so the
archive, README, and proposed email were intentionally not refreshed. The
older archive contains its matching PDF, LaTeX source, reproducibility README,
and deterministic Python verifier. The live source compiles without errors,
undefined references, or overfull boxes, and every page has been inspected
visually.
The proof citations have been checked against the versioned arXiv sources.
The owner assigned the manuscript author name `Codex GPT-5.6-Sol`.
The coefficient recurrence is written in a positive form with the initial
condition `b_(0,1)=1`, rather than with an indicator or a cancelling negative
term.  Two hand computations precede a rectangular initial coefficient array
with `r` indexing rows and `s` indexing columns.  The bold antidiagonal
illustrates the computation of `a_6`; in general, `a_n` is the sum over
`r+s=n`.
The abstract now advertises the explicit finite coefficient recurrence, and
the introduction points actual computation to Corollary 4.1: compute the
coefficients `b_(r,s)` in increasing total degree and sum those with `r+s=n`.

The post-review illustration pass adds a single running example linking the
Kupisch series `(2,3,2,2,1)` to its parent tree, pruning, syzygy-filtered
components, and one concrete pruning-fiber expansion. A complete gallery of
the five rank-four trees marks the unique inadmissible tree and visually gives
`a_4=4`. The fiber of `(0,1)=(0)*(0)` displays the mandatory, optional, and
repeatable insertion positions and computes that there are thirteen inverse
images obtained by inserting three leaves. These claims were checked against
the repository verifier before compilation.

The owner later superseded the earlier waiver and authorized a forward-blind
first-reader review with one fresh reader. The review completed without a
process incident and found the overall exposition sound, with no apparent
proof gap. Its requested repairs have now been applied: the Shen
syzygy-filtration bridge is locally self-contained, the pruning-fiber
bijection includes the missing insertion and component-cut arguments, and the
finite recognition tests are explicit. The full journal, supervisor
synthesis, and repair outcome are in the
`review thread`.

A second owner-supplied review performed a different task: a reported
correctness, citation, and independent-computation audit. Its citation check
exposes one mandatory correction missed by the source-blind first-reader
protocol: the enumeration question in arXiv:2508.19079v1 is Problem 1.8.2,
not Problem 1.8.1. Its pruning audit also isolates an unstated compatibility
fact: global pruning of a concatenation splits every surviving bridge vertex
into an admissible rank-one component, so global iteration agrees with the
componentwise recursion; the fiber proof should additionally rule out
inserting a leaf between old children. These points were checked, recorded,
and repaired in the manuscript; the survey citation now reads Problem 1.8.2
and the compatibility and exclusion arguments are explicit. They are also in
the `supervisor assessment`.
The external review's independent code was not supplied, so its computational
claims are corroboration rather than a repository computation record.

## Durable claims

See [`CLAIMS.md`](CLAIMS.md).

## Current opportunities

- A simpler scalar formula or a natural bijection remains welcome if a new
  structural idea appears, but further blind sequence guessing has low present
  value.

## Corrections and durable obstructions

The old proof's functional equation and coefficient recurrence are correct,
but its exposition separates the exceptional-level statistic from component
bookkeeping unnecessarily.  The direct fiber formula above subsumes both
steps.  Rank alone does not close this pruning recursion: admissible
three-vertex skeletons already occur with different leaf counts and hence
different expansion series.
