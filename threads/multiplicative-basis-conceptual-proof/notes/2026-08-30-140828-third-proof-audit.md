Date: 2026-08-30T14:08:28+09:00
Agent: Codex
Type: audit

# Third audit: fold and zero-path repairs

## Scope

This audit checks the changes to [`PROOF.md`](../PROOF.md) in commits
`bc3511eb` and `bef0d6bf` against the findings of the
[second audit](2026-08-30-134423-second-proof-audit.md).  It checks the
repaired fold equation, the reordered zero-path argument, and the corrected
dependency admission.  As before, the exact parent local propositions are
accepted as `proved/agent`; whether their certificate-dependent proofs satisfy
the conceptual campaign contract is assessed separately.

The intervening formalization commits `846fd281` and `d533a4f9` check finite
tree and cycle certificate data in the sibling formalization thread.  They
strengthen the evidence for those certificates, but they do not replace a
load-bearing finite certificate by a conceptual argument and do not alter the
proof document audited here.

## Verdict

The **substantive mathematical repair succeeds**.  The revised fold equation
contains every live position of the simple cycle, and the new pivot order
makes sharing of its non-loop unknowns harmless.  The vector-valued treatment
of a general zero path also removes the forward circle identified in the
second audit.  I found no new load-bearing gap in this repaired elimination.

The proof document nevertheless does **not yet pass as written**, for two
reasons:

1. three explicit assertions left elsewhere in the document contradict the
   repaired argument, although the argument needs only their evident weaker
   versions; and
2. the proof remains conditional on the parent's certified local structure.
   The new admission of that dependence is basically honest, but under the
   currently approved campaign contract it is an unresolved obligation, not
   merely a neutral route choice.

These conclusions do not refute Theorem H.  The remaining mathematical-text
repairs are small.  Replacing the certificate-dependent local packages is a
separate and potentially large task.

## 1. The fold repair is correct

Section 4.2.1 now distinguishes an ordinary loop arrow from a composite
corner parameter at a nonbase cycle vertex.  For a fold `r²∼u`, it defines
`D(u)` as the sum over all live arrow positions and uses the correct equation

`2c_r − D(u) = M(u) − M(r²)`.

The description of live cuts is consistent with the categorical degree:
the fold can be valued only at offset `i=deg r`, and every nonzero internal
insertion has the unique ray of that degree below `u=r²`, namely `r³`.
Lemma 2.3 correctly makes an arrow between two live cuts type `B`; an arrow
adjacent to exactly one live cut is a potential.

The new elimination order also resolves the sharing problem:

1. assign all non-pivot unknowns;
2. solve each critical pair for its type-`F` arrow;
3. solve each diamond for an arc private among diamonds; and
4. solve each bridge/fold component for its ordinary loop variables.

Every coefficient in `D(u)` is a non-loop coefficient, so it has been fixed
before stage 4.  The fold equation still has coefficient `2` on its base loop.
Two folds may therefore share non-loop coefficients without coupling their
loop pivots.  Together with at most one fold base in each bridge component,
this proves the required triangularity without parent Proposition 6.3(1).

Thus the first load-bearing finding of the second audit is closed.

## 2. The zero-path ordering repair is correct

For a general zero path `p`, the proof now writes the first-order correction
as a vector `N(p)` in the span `V(p)` of all insertion rays.  It does not
assume that those rays coincide.  The zero-path equation is correspondingly a
vector equation.

Lemma 2.2′ then reduces a longer zero path to a minimal zero subpath by
multiplying its first-order equation by the stable outside contexts.  After
Corollary 3.3′ makes a minimal zero path a length-two critical pair, `V(p)` is
one-dimensional and the scalar equation

`c_α+c_β=−M(αβ)`

is justified.  This ordering removes the definitional circle in the previous
version.

## 3. Three contradictory sentences remain

These are local corrections, but they prevent the present file from being a
literally valid finished proof.

### 3.1 The imported fold statement is still overstated

At `PROOF.md:409--416`, the summary of parent Proposition 6.2 still says that
no nonbase cycle vertex carries a nonidentity endomorphism ray.  The repaired
fold section at `PROOF.md:539--545` correctly says the parent excludes only an
ordinary loop arrow and allows a composite corner parameter.  The import must
be changed to the latter statement.

This stale sentence is no longer used in the repaired equation, so it is not
a new load-bearing gap.

### 3.2 The preliminary zero-path sentence still asserts common value

At `PROOF.md:165--168`, Section 2.1 still says that all nonzero insertions of a
zero path have the same ray “by Lemma 2.3.”  The repaired Lemma 2.3 is now
correctly restricted to stable paths, and Section 2.2 deliberately introduces
the possibly multidimensional space `V(p)`.  The common-value sentence should
be deleted; `D(p)` as a scalar sum is needed only for stable paths and
contours.

### 3.3 Lemma 5.3 claims too much about a diamond pivot

Lemma 5.3 at `PROOF.md:682--689` says that a diamond has an arc arrow live in
no other equation of `S`, and its proof says arc arrows are absent from folds.
But Lemma 5.3.0 immediately above correctly allows an arc arrow to occur as an
interior arrow of a fold cycle, and Sections 5.4 and 6 explicitly rely on that
possibility.

The elimination needs only the weaker true statement: every diamond has an
arc arrow used by no other diamond; this arrow is neither a critical-pair nor
a bridge or loop pivot, though it may occur in a later fold equation.  Parent
Proposition 7.1(3) supplies exactly that statement.  Replacing Lemma 5.3 by
this weaker version makes its proof and the stage ordering agree.

## 4. Dependency admission: improved but not a completed campaign

The corrected “Residual dependence” paragraph is substantially honest.  It
now names D01, D02, the 120/128 and 73 coefficient checks for sources 28--29,
D05, D06, and the certificate-generated exhaustiveness used in the earlier
local packages.  It also accurately describes the present proof as
conditional on the parent's certified local structure.

Several older sentences still contradict that admission:

- Section 7.2 says the certificate proposition and appendix are no longer
  load-bearing;
- the K1 bullet says the source-28 alternatives are generated by hand and
  refuted in the parent text, although Section 3.4 and the residual paragraph
  correctly say they are not displayed;
- the status of the long-side gap again attributes source 28 to Lemma 3.1′
  rather than to the retained certificate; and
- the page paragraph still attributes the saving to removal of the
  certificate as load-bearing text.

Those statements should be aligned with the residual-dependence paragraph
before any dependency or length claim is used.

More importantly, the campaign contract already says “no finite certificates
as load-bearing steps.”  Therefore the sentence presenting “retain and count”
and “replace” as an undecided owner route is not the current canonical
direction.  Retaining and counting would require the owner to revise the
mandate.  Under the mandate now in force, the certified local enumerations
must still be replaced by explicit admissible arguments.

## Status after this audit

| Obligation | Status |
|---|---|
| Internal fold terms and fold sharing | **mathematically closed** |
| Zero-path scalar ordering | **closed** |
| Source 27 | **closed up to the already noted one-sentence identity case** |
| Long-side diamonds and diamond privacy | **available conditionally from parent Proposition 7.1 and its certificate** |
| Consolidated positive-degree elimination | **coherent conditional on the retained parent local structure** |
| Certificate-free conceptual proof | **not achieved** |
| Finished proof document | **not yet**, because of the three contradictory sentences and stale dependency summaries |

## Canonical implications

Record that the mathematical fold and zero-path repairs pass this audit.  Keep
the durable claims `unverified` until the contradictory statements are
removed and the proof's status is stated under one consistent dependency
contract.  Under the existing owner mandate, certificate replacement remains
an active obligation; admission of the dependence does not complete it.
