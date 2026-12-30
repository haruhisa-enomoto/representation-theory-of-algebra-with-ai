Date: 2026-08-30T13:44:23+09:00
Agent: Codex
Type: audit

# Second audit of the repaired conceptual proof

## Scope

This audit checks the repair-phase proof document
[`PROOF.md`](../PROOF.md) through commit `e1b0b853`.  It asks whether the
document closes the six gaps in the first audit and proves the
non-characteristic-two multiplicative-basis theorem under the campaign
contract.  It accepts the exact mathematical statements of the parent
thread as `proved/agent`, but checks that the new document quotes them
correctly, uses only their stated conclusions, and reports their dependencies
honestly.  It does not audit the characteristic-two extension.

Commit `20344d5b`, made after the proof document, formalizes the final transfer
from the tree occurrence criterion to representation-infinite type.  It does
not change `PROOF.md` and does not formalize either relation-bearing source 27
or the long-diamond sources 28--29.

## Verdict

The repaired proof **does not pass the second audit**.  The graded-deformation
architecture and the final linear algebra remain viable, but the document's
fold equation omits possible internal live positions by importing a stronger
statement than the parent proves.  Consequently its classification of valued
equations and its triangular assembly are incomplete.  Durable Claims 1 and
2 remain `unverified`.

There is also a separate dependency failure.  The proof now openly retains
parts of parent Proposition 7.1, but it understates how much of the finite
certificate remains load-bearing.  Thus the proof does not meet the
campaign's certificate-free requirement even after the fold equation is
repaired.

No counterexample to Theorem H or to the multiplicative-basis theorem was
found.  The first defect below looks locally repairable; the certificate
defect requires either new proofs or a change of campaign scope by the owner.

## What the repair did establish

1. **Scope is repaired.**  Theorem H is now stated for `P=ray(A)` with the
   categorical radical degree, not for an arbitrary mild category without
   the required degree data.
2. **The long-side case is no longer silently discarded.**  The document
   retains parent Proposition 7.1(2), and Proposition 7.1(3) for diamond
   privacy.  This is a valid theorem-level repair if those parent statements
   and their certificate are accepted.
3. **Source 27 is substantially repaired.**  Lemma 3.1′ gives the needed
   Schurian coefficient-projection criterion, and Remark 3.1″ lists the ten
   concrete factorization alternatives.  Comparing them with the displayed
   eight-object source gives the expected branch-source and branch-target
   cases.  The proof omits only the easy sentence that a minimal bad triple
   cannot have both outside factors equal to identities; badness itself
   excludes that case.
4. **The ray-only interface is now stated.**  The document applies the local
   results to `A` and replaces the one explicit use of a literal zero product
   in the fold calculation by the corresponding zero ray product.  I found no
   second explicit use of the zero-detecting presentation in the cited
   classification passages.
5. **The final solve is written, not merely announced.**  Once the asserted
   equation list and sharing statements are granted, the three stages for
   critical pairs, diamonds, and bridge/fold components are correct linear
   algebra.

In the repair contract, the source-27, ray-only-interface, and scope gaps are
therefore closed or reduced to minor exposition.  The long-side gap is closed
only by retaining the parent package.  The fold-support replacement and the
consolidated classification are not closed because of the next finding.

## Load-bearing finding 1: the fold equation drops internal live positions

At `PROOF.md:399--406`, the document reports parent Proposition 6.2 as saying
that no nonbase vertex of the simple fold cycle carries a nonidentity
endomorphism ray.  The parent statement at
`paper/multiplicative-bases-away-from-two/body.tex:2597--2601` says only that
no such vertex has a **loop**; in this context that is an ordinary loop arrow.
Its proof at `body.tex:2888--2896` likewise excludes an ordinary arrow joining
a cycle vertex to itself.  It does not exclude a composite corner parameter
ray represented by a path through other objects.

This distinction is load-bearing.  If an internal cycle object `p_j` has its
degree-`i` corner ray `g_{p_j}` and insertion

`(prefix) g_{p_j} (suffix)`

is nonzero, the adjacent arrow position or positions on the simple side are
live.  The fold equation is then

`2c_r − D(u) = M(u) − M(r²)`,

where `D(u)` contains those internal live-position coefficients as well as
the two endpoint coefficients.  The displayed equation (F) at
`PROOF.md:523--534` keeps only `c_β` and `c_δ`.  The assertions at
`PROOF.md:572--577` that there are no other valued positions and at
`PROOF.md:588--601` that distinct folds share no unknown therefore do not
follow.

The thread's own earlier general-case note had the correct warning: it wrote
fold forms with a possible interior `B`-arrow term `(+c_e)` and explicitly
said that the live positions of the simple side can include interior
`B`-arrows.  The parent normalization also anticipates changes on a fold
cycle away from its base (`body.tex:4286`).

This does not appear to destroy the elimination strategy.  A likely repair is
to keep every coefficient in `D(u)` and move the non-loop terms to the
right-hand side in stage (iii).  All non-loop arrow coefficients can be fixed
or left free before the base-loop variable is solved, and the coefficient of
that loop remains `2`.  On that route full disjointness of completed fold
supports may still be unnecessary.  But the document must prove the ordering
and controlled sharing for the actual internal terms; it cannot declare them
dead.

## Load-bearing finding 2: the certificate dependency is understated

The document contains an internal correction which it does not propagate.
At `PROOF.md:416--427` it says that Proposition 7.1(1) and (3) are not used.
In fact:

- Proposition 7.1(1) is used at `PROOF.md:557--566` to exclude further
  relative arrows and the endomorphism ray at the fourth diamond object;
- Proposition 7.1(3) is imported at `PROOF.md:639--646` and is the sole
  justification of the private diamond pivot in Lemma 5.3; and
- the dependency table correctly retains all of Proposition 7.1(1)--(3).

More importantly, Section 7.3 says that only D05 and D06 remain as
load-bearing certificate enumerations.  The retained parent proof also uses:

- D01, the 21-path rewriting and context table, and D02, the additional-arrow
  separated-graph enumeration, for Proposition 7.1(1);
- 120 coefficient equations (and 128 after the reverse-arrow extension) for
  source 28, and 73 equations for source 29, for Proposition 7.1(2); and
- D05 and D06 for Proposition 7.1(3).

The parent text explicitly delegates these checks to the finite calculation
at `body.tex:4017--4047`, `4124--4172`, and `4193` onward.  In particular,
the claim in `PROOF.md:424--426` that source 28's alternatives are listed and
refuted in the parent text is false: the parent records the counts but does
not display the 120 or 128 equations.  The new Schurian criterion explains
what must be checked, but it does not itself perform this source-specific
enumeration.

The same issue occurs more broadly inside the imported Lemma 6.1 and local
classification packages: their statements may be accepted from the parent,
but their proofs repeatedly rely on certificate-generated exhaustiveness.
Thus one may describe the repaired theorem proof as conditional on the
parent's certified local structure.  One may not describe it as satisfying
the campaign mandate “no finite certificates as load-bearing steps,” nor drop
the certificate proposition and appendix from the honest dependency count.
The later Lean tree-transfer theorem does not change this conclusion because
these sources are not covered by the tree presentation interface.

## Smaller defect: the zero-path scalar is defined before it is justified

At `PROOF.md:189--195`, `M(p)` for an arbitrary zero path is defined using a
single common insertion ray `val(p)`.  Lemma 2.3 states this common-value
claim, but its proof explicitly handles zero paths only after Corollary 3.3′,
when the relevant minimal zero path has length two and only one internal cut.
Thus the definition and Lemma 2.2 are presently written in a forward circle.

This is an organizational defect rather than evidence against the method.
It can be removed by first reducing to minimal zero paths, applying
Corollary 3.3′, and only then defining the scalar `M(αβ)` for a critical pair;
or by defining the first-order correction as a vector until uniqueness of its
ray is proved.

## Status of the six original gaps

| Gap | Second-audit status | Reason |
|---|---|---|
| Fold supports | **not closed** | The proposed replacement discards internal live cuts using a stronger statement than Proposition 6.2. |
| Long-side diamonds | **closed only by retained parent package** | Proposition 7.1(2) is retained, with its finite coefficient checks. |
| Source 27 | **closed up to a minor omitted sentence** | The Schurian criterion and the ten alternatives now appear. |
| Ray-only hypotheses | **provisionally closed** | The direct zero-detection use is replaced and no second one was found in the cited passages. |
| Consolidated classification and elimination | **not closed** | The fold rows are incomplete, although the final matrix solve is sound for the rows displayed. |
| Scope | **closed** | The categorical radical degree is now part of Theorem H. |

## Dependency and length assessment

The calculation “about 4600 retained lines plus 500 new lines” is internally
consistent with the projected 62 pages, but it omits the certificate material
needed to validate the retained local propositions.  Even on its own terms,
62 pages versus 69 does not yet establish the campaign target of a
substantially shorter certificate-free proof.  No completion page estimate
should be promoted from this draft.

## Next checkpoint

A third completion claim should do both of the following:

1. restore the internal live terms in every fold equation and verify that the
   ordering of non-loop variables before the base-loop solve handles all
   sharing; and
2. choose an honest dependency route for Proposition 7.1 and the other local
   packages: either retain and count their finite certificates, or replace
   each load-bearing enumeration by an explicit argument satisfying the
   campaign exclusion.

The zero-path definition should also be reordered before the proof is treated
as a finished document.

## Canonical implications

Keep both durable claims `unverified`.  Mark the repair phase as having failed
the second audit, with the fold equation as the immediate mathematical repair
and the retained certificate as a separate contract-level obstruction.
