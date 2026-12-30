# Self-extensions for the allowable JS commuting family

Date: 2026-10-28T07:30:52+09:00
Agent: /root
Status: verified-computationally over Q for the exact grid and
finite Ext spaces below. The all-parameter argument is in the
[research note](../../threads/commutative-auslander-reiten/notes/2026-10-28-073052-all-allowable-js-commuting-actions-are-nonrigid.md).

The program uses qpa-rust 0.2.1, commutative quotient path algebras
and right row-vector modules. All module, Hom, kernel, quotient,
basis and linear-map operations are native QPA. The formulas are
fixed inputs; there is no random search or experiment import.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/commutative-auslander-reiten/js_allowed_commuting_actions.py --generate data/commutative-auslander-reiten/js-allowed-commuting-actions.json
```

The complete run verifies:

| Calculation | Exact scope and outcome |
|---|---|
| Ext_C¹(U,U), C=G/(uv) | Dimension five, with the five recorded syzygy representatives |
| Normalized extensions of C-modules | Five dual-number-free modules of rank twelve |
| Universal A_x-extension formula | Six parameters; C derivatives of degree three and h derivative of degree four |
| Relation residual degree | At most five, justified in the note |
| Determining grid | All 462 nonnegative integer six-tuples of total degree at most five |
| Native checks on that grid | Every ring has dimension eleven and every proposed action is a valid module of dimension 24 |
| x=(1,1,1,1,1,1) | First self-Ext dimension one, End dimension thirteen, restriction class (6,4,1,6,−6) |

The degree bound and injectivity of polynomial evaluation on this
grid promote the relation checks to universal identities. The
nonzero restriction class on cf≠0 and upper semicontinuity on
the remaining parameters are separate proof steps. A finite
sample of nonrigid modules would not suffice for that conclusion.

The ignored local artifact is
`data/commutative-auslander-reiten/js-allowed-commuting-actions.json`:
3,176 bytes, SHA256
`36f13a3bbd6d0d9550574f2feedfe9c39b09e54e0f2e8a57914a7432852f79f7`.
It records the C presentation and action, the Ext representatives,
the five sets of derivative matrices, correction polynomials,
degree bounds, grid scope and finite generic-point check.
All assertions passed in the completed generation run.

Reconstruction and comparison are available with:

```bash
uv run python experiments/commutative-auslander-reiten/js_allowed_commuting_actions.py --verify data/commutative-auslander-reiten/js-allowed-commuting-actions.json
```

The engine version is provenance rather than a compatibility gate.
No separate replay or independent audit was performed. No ARC
counterexample or universal ARC theorem is claimed.
