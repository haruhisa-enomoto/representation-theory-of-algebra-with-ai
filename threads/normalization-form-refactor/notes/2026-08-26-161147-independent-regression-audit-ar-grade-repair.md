# Independent regression audit of the AR-grade repair

Date: 2026-08-26T16:11:47+09:00
Agent: Sagan (independent reviewer); recorded by codex
Verdict: PASS at commit `11b896a0`

## Audited closure

The reviewer independently audited the repaired Claim 30 and its attachment
to Claim 31 after the earlier whole-proof audit had passed the unaffected
packages and refuted the common-socle presentation argument.

The complete passing dependency closure is:

```text
Claims 1, 3, 4, 6, 8, 11--13, 27--29;
corollary Claim 28;
repaired Claim 30;
final assembly Claim 31.
```

Failed Claims 18--25 and the disputed fold-toggle/common-socle route are not
load-bearing.

## Findings

### 1. Ray-diagonal AR filtration — pass

For projectives `P_x,P_y`, every full module-category radical layer
`Jⁿ(P_x,P_y)` is stable under both endpoint rings.  Claim 13 makes the
projective Hom-space cyclic over a controlling truncated-polynomial endpoint
ring, hence uniserial.  Its stable subspaces are terminal ray-chain segments.
Thus the filtration lemma concerns the full AR filtration, not the ordinary
Loewy filtration.

### 2. Stable-path grade multiplication — pass

Bretscher--Gabriel define grade for locally representation-finite categories
at derivative lines 105--128 and prove Lemma 1.4 at lines 301--364.  Stable
concatenation gives grade equality for a nonzero ray product.  In the unstable
but nonzero algebra-product case, radical composition gives the weak grade
inequality and Lemma 1.4 excludes equality.  Identity rays are the trivial
grade-zero case.  Their standard-form theorem, beginning at derivative line
892, is not used.

### 3. Iyama realization — pass

Iyama's `τ-Categories I`, Theorem 5.2, preserves the τ-sequence objects and
projective/injective boundaries in the associated graded category; Theorem
9.2 supplies its mesh-category description.  The inherited module-length
function remains additive with full injective boundary.  Iyama's realization
theorem at `TAU4new.tex` lines 677--699 therefore realizes `Gr(mod A)` as
`mod Λ`.  Its projective boundary is the original `P_x`, whose full corner is
the object-fixing associated graded `gr_F A≅kP`.  Hence `kP` is Morita
equivalent to the representation-finite algebra `Λ`.

### 4. Nonzero coefficient fibers — pass after bounded repair

The first submitted local scaling `r↦tr`, `β↦t²β` did not check possible
external contours through `β` and was withdrawn.  The replacement observes
that a coefficient vector with support `Y` is a scalar twist of `kP_Y`.
Claim 29's protected-loop scalar exactness simultaneously normalizes all
nonzero seam coefficients, uses selectors away from marked loops, and does
not assume finite type of the twisted fiber.  Thus the repair is noncircular.

### 5. Openness — pass

The orthogonal cocycles give a polynomial unit-preserving affine family.
Gabriel's open finite-type locus contains its origin `kP`.  Its restriction
to every coordinate subspace is a nonempty open set and therefore meets the
dense coordinate torus.  Scalar exactness identifies such a point with the
prescribed `kP_Y`, proving every marked support representation-finite.

### 6. Classification and exclusions — pass

The intrinsic seam zero/nonzero invariant, ray automorphisms, and the
block-matrix radical formula complete the relative, unmarked, and Morita
statements.  No dimension-vector toggle, Bautista--Salmerón comparison, BGRS
conclusion, failed Claim 18--25, or exploratory-thread result enters the
closure.

The reviewer also required the word `canonically` to be removed: the
associated-graded isomorphism is object-fixing but depends on the chosen
normed representatives.  This precision correction is present at the audited
commit.

## Canonical implications

- Claims 30 and 31 pass the campaign's required independent regression audit.
- The full target of `CAMPAIGN.md` is proved at `proved/agent` evidence level.
- Lean formalization and paper writing remain separate owner-authorized
  phases and were not begun.
