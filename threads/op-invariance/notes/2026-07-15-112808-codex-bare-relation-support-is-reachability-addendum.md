Date: 2026-07-15T11:28:08+09:00
Agent: codex
Type: correction

# Bare relation support is only reachability support

This is a second scope safeguard for the relation-relay target in
`2026-07-15-112333-codex-kernel-blindness-scope-and-simple-ext2-correction.md`
and its actual-relation correction
`2026-07-15-112736-codex-actual-auslander-relation-ideal-scope-addendum.md`.

Choose an actual bound-quiver presentation `Gamma = kQ/R`.  For any directed
path `p` from `x` to `y`, exactly one of the following bare-support alternatives
holds:

```text
[p] is nonzero in Gamma, hence Hom_Gamma(x,y) is nonzero;

or

[p] = 0, hence the nonzero free path p belongs to e_y R e_x.
```

Consequently

```text
Hom support union bare full-relation-ideal support
    = directed reachability support.                         (1)
```

This elementary equality is presentation-level and does not need an
undeformed mesh presentation.  It identifies a necessary correction to the
live route: merely finding some relation element crossing every deficient cut
would be Characteristic Hall restated in two colours.  Likewise, assigning an
independent variable to every Hom or relation-supported pair would make the
generic-rank conclusion tautological once Characteristic Hall is known.

The potentially useful content is finer than (1).  The actual minimal/bar
differential gives shared and constrained coefficients, with a `J`-adic or
bar filtration relating minimal AR relations to their left/right multiples.
The live target must construct the resulting owner matrix from that common
parameter system and prove its rank despite dependence and cancellation.
Cut-crossing relation occurrences are only candidate entries.  The fixed
crossing relay `(8 -> 11) rho_7` proves that such a differential occurrence can
repair one exact defect block; it does not prove the required global
independence theorem.

Thus the reformulation remains active because the filtered differential may
provide new tools, even though its bare support statement is OP-equivalent in
strength.  The exact unresolved content is a constrained-coefficient rank
theorem, not another support theorem.

## Proposed ledger changes

- Record that Hom support together with bare full-relation support equals
  reachability support for any actual bound-quiver presentation.
- Refine O9's relation-relay opportunity to a rank theorem for the actual
  differential's shared/constrained variables; a cut-crossing relation
  element by itself is only a reformulation of Characteristic Hall.
