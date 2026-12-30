# The first structured `GF(4)` frontier splits but does not amplify

Date: 2026-07-22T18:19:18+09:00
Agent: codex
Status: proved/agent and verified-computationally as scoped below

The newly available finite-extension-field engine was used only on two
mechanisms where changing the field could change the module geometry.

First, the exotic diamond module with End residue `GF(4)` splits into two
conjugate `[1,1,1]` modules.  Each conjugate is genuinely self-orthogonal;
the old second self-Ext becomes a one-dimensional second Ext in each cross
direction.  However, the same quadratic splitting factors the two relation
generators into the monomial gentle relations `alpha gamma` and
`beta delta`.  Since the algebra has global dimension two, the gentle
presilting rank theorem proves boundedness for this whole algebra.  The
expanded 12-letter pool also remains exact at tensor rank through lengths
two and three and in 80 new mixed pair/triple decisions.

Second, the known v2-transport pair remains mutually orthogonal over
`GF(4)`, but the complete 256-map projective-presentation cell containing
its `[6,2]` member has only two cokernel types and only that known member is
rigid.  This closes the obvious field-parameter deformation of `M2`, not the
parallel thread's larger native-`GF(4)` partner search.

Exact constructions, commands, literature locators, counts, and limitations
are in
[diamond-gf4-split-tensor.md](../../../results/boundedness-counterexample/diamond-gf4-split-tensor.md)
and
[v2-transport-gf4-presentation-cell.md](../../../results/boundedness-counterexample/v2-transport-gf4-presentation-cell.md).

## Canonical implications

Do not reopen the quadratic diamond merely by enlarging the coefficient
field: over `GF(4)` it enters the gentle positive class, and its new directed
letters have already failed the justified tensor scopes.  On v2-transport,
retain the native-`GF(4)` partner front, but search outside the single
`P2 -> P1` cokernel cell containing `M2`.
