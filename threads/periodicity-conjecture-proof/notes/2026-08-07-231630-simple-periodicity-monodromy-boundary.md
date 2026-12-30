# Simple-periodicity monodromy boundary

Date: 2026-08-07T23:16:30+09:00
Agent: codex

## Scope

Let `A` be a split basic finite-dimensional algebra and suppose

```text
Omega_(A^e)^n(A) ~= _1 A_phi.
```

After a finite power and an inner adjustment, assume that `phi` fixes the
primitive idempotents and hence the simple modules `S_i`. This note records
why the remaining arrow-space attack is exactly the unresolved monodromy of
the simple periodicity operators, and why ordinary Hochschild centrality does
not furnish an independent proof mechanism.

## Conjugation by the simple periodicity operators

The bimodule syzygy isomorphism induces a natural isomorphism between
`Omega^n` and pullback by `phi` on the stable module category. Choose
isomorphisms from the images of the simples back to the same simples. They
give homogeneous periodicity classes

```text
eta_i in Ext_A^n(S_i,S_i).
```

For every class `x in Ext_A^r(S_i,S_j)`, functoriality gives the
semilinear commutation relation

```text
eta_j x = T_phi(x) eta_i,
```

up to the standard suspension sign and the harmless choice of left/right
twist convention. Here `T_phi` is the action induced by `phi`. Changing the
chosen identifications of the simples changes `T_phi` by vertex gauge, which
is exactly the diagonal inner ambiguity. In degree one this action is dual,
up to the same convention, to the action of `phi` on `J/J^2`.

Thus objectwise periodicity of the simples supplies invertible homogeneous
operators but does not make their direct sum graded-central. Its failure of
centrality is precisely the arrow-space monodromy of the outer twist.

## Consequences in positive characteristic

In characteristic `p>0`, claim 2 shows that higher radical layers contain no
additional infinite-order obstruction once the action on `A/J` and `J/J^2`
is torsion. Therefore, modulo vertex gauge,

```text
finite order of conjugation by the eta_i on Ext_A^1(S,S)
    => finite outer order of phi
    => periodicity of A.
```

The missing assertion is consequently not a hidden lower-radical lemma. It
is exactly finite order of this conjugation action. Scalar monodromy around
an ordinary-quiver cycle survives all independent rescalings of the
`eta_i`, so objectwise choices cannot remove it.

## Why Hochschild centrality is equivalent-strength

If a common power of the family `eta_i` came from an ordinary positive-degree
Hochschild class acting on all modules, its action would be graded-central;
the displayed conjugation would become trivial after that power and the
twist would untwist. But for a twisted-periodic algebra, the natural
periodicity class has coefficients in `_1 A_(phi^m)`. It becomes an
ordinary Hochschild class exactly when `[phi]^m=1` in `Out_k(A)`.

Accordingly, asking for the simple periodicity operators to lift through the
ordinary Hochschild characteristic map does not reduce the conjecture. On
the twisted-periodic stratum the standard `Fg` route is likewise
equivalent-strength: `Fg` holds exactly when the twist is already periodic.
The full minimal `A_infinity` structure may encode the monodromy, but no
independent finiteness or centrality theorem currently forces it to be
torsion.

In characteristic zero there is an additional obstruction. Even if the
arrow-space semisimple part is torsion, a radical-raising outer-unipotent
automorphism can have infinite order; its logarithm must be shown inner in
`HH^1(A)`. Stable innerness does not do so.

## Pivot conclusion

The stable, open-orbit, ordinary-Hochschild, and simple-centrality routes all
stop at the same outer-torsion assertion. Claim 2 remains a useful positive-
characteristic reduction, but continuing this stratum would require a new
theorem about the full `A_infinity` monodromy. The umbrella campaign therefore
pivots to the Extension Conjecture, whose one-vertex recurrence problem is
structurally different.

## Canonical implications

- In positive characteristic, the only remaining outer-twist obstruction
  after fixing the simples is the finite-order problem for their induced
  degree-one Ext monodromy.
- Centralizing or Hochschild-lifting a power of the simple periodicity family
  is not an independent reduction; it supplies the desired untwisting itself.
