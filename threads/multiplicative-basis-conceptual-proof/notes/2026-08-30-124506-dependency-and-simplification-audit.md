Date: 2026-08-30T12:45:06+09:00
Agent: Codex
Type: audit

# Dependency and simplification audit

## Question

This report separates the simplifications that are already justified from
the stronger removals claimed in the version-2 dependency map.  It assumes
the same parent inputs as the independent proof audit and measures against
the frozen 69-page non-characteristic-two manuscript, not against the later
manuscript containing the characteristic-two extension.

## Safe present dependency map

The graded-deformation route genuinely removes the need to construct and
then preserve one global zero-detecting presentation.  Subject to a complete
Theorem H assembly, it also removes the parent's simultaneous normalization
steps.  The following reductions are supported:

- use the unconditional ray-ideal lifting argument in place of the former
  zero-detecting quotient construction;
- use the arbitrary-`A` additivity argument to identify `gr_J(A)` with a
  scalar twist of `kP`;
- retain degree-zero contour exactness to remove that scalar twist;
- replace literal fold/bridge/diamond normalization by a positive-degree
  linear system; and
- drop the normalization-only parts of Sections 4, 6, 7, and 9 once the
  positive-degree system is completely assembled.

The shortest proof package currently supported by the records still retains
the following local structure, either directly or through an exact rewritten
version:

- Lemmas 4.1--4.2 and Proposition 4.3;
- Lemma 6.1 and the needed parts of Proposition 6.2;
- Proposition 6.3(1)--(3), including disjoint completed fold supports;
- Proposition 6.4;
- the long-side and sharing conclusions of Proposition 7.1(1)--(2);
- the crown and transfer ingredients used inside those results; and
- degree-zero exactness and the mesh/additivity package.

This is essentially the dependency set stated in the first general-case
elimination note.  It is a useful reorganization, but it is not yet the
50-page, certificate-free package claimed later.

## Unsupported removals in version 2

| Claimed removal | Present audit | What is missing |
|---|---|---|
| Proposition 6.3(1) | not established | The separated graph proves one fold per base and per bridge path, but not disjointness for folds at different bases sharing a nonbase cycle vertex. |
| Proposition 7.1 in full | not established | The fan-in/fan-out star argument assumes ordinary arrows; before the long-side reduction the diamond sides are only relative arrows. |
| finite certificate | not established | Naturality for the relation-bearing source `A_27` is left as a task. Lemma 3.3 applies only after its bad-triple equations are actually checked. |
| zero-detecting hypotheses on local imports | not established | The required ray-only restatements and proof-by-proof hypothesis audit have not been written. |

The recent Lean files prove the abstract Hom-retraction transfer theorem and
the general coefficient-projection criterion.  They strengthen the trusted
interface but do not verify a realization of `A_27`, the fold-support
geometry, or the diamond long-side reduction, so they do not change this
table.

## Page estimate

The estimate “about 50 pages” omits the text needed for all four unsupported
removals and for the consolidated global elimination.  It is therefore
`unverified`.  The earlier estimate of about 62 pages is the safer planning
number because it retains the full local sharing package, but it too is a
projection rather than the length of a completed manuscript.

No exact revised number should be recorded until the proof chooses between:

1. retaining the relevant parent propositions and counting them; or
2. supplying the missing direct arguments and counting their actual
   write-up.

The claim “substantially shorter” is consequently open.  It is not presently
an owner-preference question: the mathematical dependency map must first be
made correct.

## What the simplification has achieved

Even with this correction, the work is not merely a reformulation.  It has
isolated a plausible shorter backbone:

`ray ideals → AR degree → gr_J(A) → degree-zero scalar exactness →
positive-degree linear elimination`.

It has also identified the only local information the elimination actually
needs: classification of valued equations, privacy/sharing of fold and
diamond variables, path structure of bridge components, and the order-two
fold coefficient.  That is a meaningful simplification target.  The audit
only rejects the assertion that all of those facts have already been proved
by the proposed replacements.

## Next checkpoint criterion

A renewed completion claim should include one proof document in which:

- the exact hypotheses on `P` and its degree are stated;
- every valued zero-path and contour equation is assigned to a proved local
  form;
- every variable used for triangular elimination has a proved privacy or
  controlled-sharing statement;
- every representation-infinite source used in those statements has an
  explicit natural Hom retraction, with any computer certificate identified
  honestly; and
- the dependency list and page count are derived from that proof document.

## Canonical implications

Use the first general-case dependency set as the conservative current map.
Treat the version-2 dependency map and its page estimate as a proposed target,
not established state.
