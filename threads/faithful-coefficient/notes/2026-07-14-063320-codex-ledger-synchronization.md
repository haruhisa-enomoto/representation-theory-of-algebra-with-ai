Date: 2026-07-14T06:33:20+09:00
Agent: codex
Type: synthesis

# Faithful-coefficient ledger synchronization

## Coverage

This migration starts from the legacy cutoff at 2026-07-11 15:35, which
already incorporates the OGR refutation note at 15:28.  It reads and
consolidates the two later notes:

- `2026-07-11-1928-stable-socle-top-obstruction.md`;
- `2026-07-13-0155-codex-extreme-faithful-coefficients-and-green-deletion.md`.

All pre-existing stable IDs 1--34 are retained.  The one stale scope mismatch
in row 34 is corrected: the 15:28 note explicitly expands the per-algebra
faithful-profile verification from 16 to all 23 case-library algebras, so both
the claim and status now say 23.  FL1 itself remains open in general.

## New durable packages

### Stable-boundary simple-data obstruction

For a basic artin algebra `B`, a coordinate trace `pBe_uB` lying in
`soc(pB)` is inclusion-minimal among nonzero coordinate ideals; dually a
left coordinate trace `Be_uBt` lying in `soc(_B Bt)` is minimal.  These are
one-way criteria only.

The special stable-Auslander marking for hereditary `D_4` refutes every
simple-socle/top converse and support/multiplicity count: both stable-
dominator leaf counts are 7, while the relevant simple supports and
multiplicities are different.  Six of seven row minima and four of seven
column minima are nonsimple.  The mechanism is partial spanning of the full
factorization coordinate, not an FL1 failure.  The proof of the one-way lemma
is field-independent; the exact converse obstruction is certified over
`GF(2)` by paired artifacts.

### Extreme faithful coefficients

Coefficientwise localization through annihilators proves, over the
algebraically closed-field scope inherited from the audited OP coefficient
theorems,

```text
[q^k]F_Q(A;q)=[q^k]F_S(A;q)  for k<=3 or k>=n-3.
```

The top statement is uniform over quotients because coefficients vanish when
`k>|ind B|` and otherwise become corank at most three.  This is a genuine
partial theorem, not an appeal to the full faithful identity.  With
`m=|K_Q|=|K_S|` and `r=n-m`, it yields FL1 whenever

```text
m<=2  or  r<=4.
```

The remaining general range is `m>=3` and `r>=5`, apart from already-proved
full-OP classes.  The result depends on `op-invariance` rows 10 and 29 and
inherits their `proved/agent`, algebraically closed-field scope.

### One-inverse Green deletion formula

For an arbitrary closed core with complement `D`, one principal-cone Green
inverse `G=Phi[D,D]^{-1}` controls every one-point extension.  On the Q side,
with `u^T=alpha_D^T G`, deletion of `x` is closed exactly when

```text
G_xx u_j-u_x G_xj > 0  for all j != x;
```

the S formula is the column-dual inequality using `v=G beta_D`.  Jacobi's
identity and the Schur complement prove nonsingularity and the formula.  At
the faithful core this is an exact one-inverse test for FL1 and retains all
direct-sum trace/joint-kernel data.

The natural pointwise Green/Nakayama signature is nevertheless refuted over
`GF(2)` by the `A_3` fork, hereditary `D_4`, and lollipop.  All 64 individual
deletion predictions pass on five controls; it is the attempted Q/S point
matching that fails.  The aggregate row/column count remains open.

## Claim-lineage consolidation

- The stable-socle/top proposal is closed as a mechanism: keep the one-way
  semisimple-leaf lemma, the exact special-`D_4` obstruction, and the warning
  that the full embedded image diagram is load-bearing.
- The extreme coefficient theorem and its small-core/small-defect FL1
  corollary are separate durable claims because the latter is the usable
  boundary of the standing conjecture.
- The Green deletion theorem is retained separately from the refuted
  point-signature refinement.  Failure of the refinement does not weaken the
  exact inequalities.
- OGR and the full orbit-graded faithful identity remain refuted.  The
  per-orbit killer ballot law remains only an open, computationally supported
  background conjecture; owner steering did not promote it to a campaign.

## Intentionally note-only material

The marked `A_6` sidedness example, the full `D_4` stable-coordinate table,
and the individual Green signature tuples remain in their proof notes and
paired artifacts.  They support the durable theorem/refutation rows but do
not need independent claim IDs.  Historical Schubert/bridge computations
whose scripts live only in archived session scratchpads remain certification
debt rather than being refreshed during this migration.

## Inherited certification debt

- Most structural rows are `proved/agent`, not owner-checked.  Rows importing
  `op-invariance` class or extreme-coefficient theorems inherit those proofs'
  exact field scopes and audit repairs.
- Rows 4 and 14 are refutations reported without standalone repository
  certificates; do not strengthen their computational wording.
- Row 27's invariance corollary remains conditional on the cross-thread
  corank-one theorem and carries its stated pending audit caveat.
- Rows 15--22 include machine checks whose original scripts remain in archived
  session scratchpads; only their audited proof packages support theorem
  status.
- Rows 25, 30, 32--34 and the new stable/Green obstruction data are finite
  `GF(2)` computations.  Field independence is not inferred.

## Proposed ledger changes

- Migrate to canonical metadata and section headings, using this synthesis as
  both synchronization fields.
- Preserve IDs 1--34, correct row 34's scope to 23 algebras, and add durable
  rows for the stable-boundary lemma/obstruction, extreme coefficients,
  small-core/small-defect FL1, Green deletion, and the failed point signature.
- Make FL1 in the remaining range `m>=3,r>=5` the lead opportunity; keep the
  orbit ballot mechanism explicitly background and retain the hereditary
  tower/type-D questions as secondary strands.
- Add the simple-socle/top and Green pointwise refinements to Corrections and
  durable dead ends without claiming an FL1 counterexample.
