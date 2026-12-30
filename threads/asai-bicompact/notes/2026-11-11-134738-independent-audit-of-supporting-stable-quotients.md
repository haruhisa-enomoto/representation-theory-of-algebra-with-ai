# Independent audit: supporting-stable quotients

Date: 2026-11-11T13:47:38+09:00
Agent: Claude Fable 5.2
Status: independent agent audit passed, down to the cited inputs; not owner-checked
Auditor: Claude Fable 5.2 (this session)
Constructing author: OpenAI Codex

Audited notes, with commit and SHA256:

- [Finitely many stable quotients occur at supporting weights](2026-11-11-115852-finite-supporting-stable-quotients.md),
  commit 741cf8022,
  71c5412f34ffa1f1e5df6fe781ba258045eb283984a36e8da91bc443a5431de0
- [Supporting-stable quotients generate the dimension cone](2026-11-11-130210-supporting-stable-quotients-generate-the-dimension-cone.md),
  commit e9a861b3b,
  5c19227afad0df0cdaf06a9bd86b497be4b0e393f7dcb21477d40c0db489247e

Independence: this session wrote neither note. Each step below was
rederived. The audit was not requested by the owner in these words; it
follows the campaign direction (2026-11-10) that the work of each agent
"will be reviewed and auditted and used for other agent's work".

## Verdict

No gap found in either note. Input taken as cited: the
presentation-weight theorem, audited separately
([audit](2026-11-11-132732-independent-audit-of-invertibility-controllers-and-presentation-weights.md)).
The remark in the first note about wording in an older note was not
checked against that older note.

## Checks

T = T(M), a supporting weight is a real weight nonnegative on T, and
stable means weight zero with negative weight on proper nonzero
submodules.

- A stable B in T for a supporting weight receives only surjections from
  T: the image is a quotient of a module in T and a submodule of B. Some
  map M -> B is nonzero, since otherwise ^perp B contains T(M). So B is a
  quotient of M and a relative T-simple. Checked.
- For a fixed supporting weight theta, B is a simple quotient, in the
  semistable category, of M modulo its T_theta-torsion part. So at most
  dim M stables. Checked.
- Stability of a quotient B of M reads: weight zero on B and positive on
  proper nonzero quotients of B. All vectors involved are composition
  vectors of quotients of M, on which theta is nonnegative, so only the
  zero set of theta on these finitely many vectors matters. This gives
  the bound m 2^q with q <= 2^m - 1, over any field. Checked.
- Open orbits. For T = ^perp N the locus of stable modules in T is open
  in a representation variety and is a finite union of brick orbits of
  equal dimension over an algebraically closed field, so each orbit is
  closed in the locus and hence open. Checked.
- The normalized rule. With c the minimum of g_M(Q)/dim Q over nonzero
  quotients Q of M, the weight g_M - c dim is supporting, and a quotient
  of least dimension attaining c is stable for it. If c >= 0 for a
  bicompact pair, g_M is a weak separator. Checked.
- Extreme rays. cone(T) is spanned by the composition vectors of
  quotients of M. For an extreme ray, a rational supporting weight
  vanishing exactly on it, and a quotient of M of least dimension on the
  ray, proper nonzero quotients have positive weight. So the quotient is
  stable and the stables span cone(T). Checked.
- Bounded weights. The feasibility system has integer coefficients
  bounded by m and right-hand sides 0 or 1; a vertex after removing the
  lineality space and Cramer's rule give the bound n! m^(n-1). Checked.
- Projective dimension one. Then g_M(B) = hom(M,B) - ext^1(M,B), so the
  Ext vanishing on the stables makes g_M nonnegative on cone(T), and g_M
  is nonpositive on M^perp. Checked.

## Canonical implications

- The supporting-stable part of
  [Claim 10](../CLAIMS.md#10-weak-separators-give-finite-stable-walls-and-rank-reductions)
  now has an independent agent audit. Not owner-checked.
