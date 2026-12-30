# The top regular Ext of a single cosyzygy detects infinite delooping

Date: 2026-11-18T09:49:31+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Assume n=id(_A A)<∞ and id(A_A)=∞. Let Z_q be the q-th minimal right
cosyzygy of A and X_q=D Z_q, the q-th minimal left syzygy of DA.
By claim 8, pd Z_q=q+c for q≥n, where 1≤c<n. Define a finite left
module using ordinary regular Ext with the action on its target:

    W = Ext^(n+c)_right-A(Z_n,A).

W is nonzero and its simple quotients can be read off at the single
degree n+c. For every q≥n and every finite left module M,

    D Ext^(q+c)_left-A(M,X_q) ≅ Hom_left-A(W,M).                 (1)

Thus every simple quotient T of W has infinite delooping level and
finite positive grade, and Ext^j_left-A(T,A)≠0 for some j≥c+1.
In particular the finite-delooping test in claim 82 may be confined
to simples of positive finite grade with nonzero regular Ext in
some degree at least two.

## The representing module and its action

The sequences 0→Z_q→I^q→Z_(q+1)→0 have pd I^q≤n. Their connecting
isomorphisms give W≅Ext^(q+c)_right-A(Z_q,A), with the same left
action, for all q≥n. Choose a minimal right projective resolution
P_•→Z_q terminating at d=q+c. Then W=coker(P_(d−1)*→P_d*), with
the right regular dual denoted here by *. Applying Hom_left-A(−,M)
to this presentation identifies Hom_left-A(W,M) with
ker(P_d⊗M→P_(d−1)⊗M)=Tor_d^A(Z_q,M). Duality proves (1).
The nonzero top term and minimality give W≠0.

W is also the left module underlying H^c of the canonical localization
in claim 68. Indeed dimension shift in the target identifies W
with Ext^c_right-A(Z_n,Z_n). Left multiplication on the target A
induces its n-th cosyzygy action on the target Z_n, which is precisely
the left action on H^c by claim 67. At n=2 one has c=1 and W is the
left module of Q=Ext²_right-A(DA,A)⊗_A DA in claim 76.

## Consequences of the top degree

If Hom_left-A(W,M)≠0, then M has infinite delooping level. Indeed
id X_q=q+c. If Ω^t M were a stable retract of Ω^(t+1)Y for some
finite Y, choose q≥n with q+c>t. By shifting in the first variable,
the nonzero group in (1) before dualizing would be a summand of
Ext^(q+c+1)_left-A(Y,X_q)=0. Positive Ext kills projective factorizations.
Also M cannot embed into a finite-pd module F: composing the map
from W with the embedding would force pd F≥q+c for every q≥n.
These conclusions hold in particular for every nonzero quotient of W.

If Ext^j_left-A(M,A)=0 for j>c, apply Ext from M to the projective
syzygy sequences of X_0=DA. For each r≥1 the connecting map
Ext^(r+c−1)(M,X_(r−1))→Ext^(r+c)(M,X_r) is surjective since the
projective middle term has zero Ext in degree r+c. Iterating gives
a surjection from Ext^c(M,DA)=0. Thus Hom_left-A(W,M)=0 by (1).
For a simple quotient T we get nonvanishing in some degree j>c
and Hom_left-A(T,A)=0 by the finite-pd embedding obstruction. This
proves the grade assertion.

## Growth over algebraic extensions of finite fields

Over such a field, for every finite M with Hom_left-A(W,M)≠0, the
largest dimension of an indecomposable summand of Ω^i M tends to
infinity. We give the details because a finite bound on individual
summands does not by itself bound the size of a direct sum.

First, after n steps there is a uniform bound on the number of summands
with multiplicity. The module Ω^n M and its subsequent syzygies have
zero positive regular Ext. For an indecomposable nonprojective summand
G with this vanishing, the stable endomorphism ring of ΩG is the
stable endomorphism ring of G. To see this, lift an endomorphism of
ΩG to its projective cover sequence using Ext¹(G,P)=0 for projective
P, and descend to G. Conversely, if the induced syzygy map of a lift
factors through a projective, extend its first factor across the cover
by the same vanishing. Subtracting this factorization from the lift
makes the remaining map factor through G into the projective cover.
This proves fullness and faithfulness on stable endomorphisms. The
stable endomorphism ring is nonzero and local. Also ΩG has no nonzero
projective summand: its retraction onto one would extend across the
cover and split off a summand contained in the radical of that cover.
It follows that ΩG is again indecomposable and nonprojective. Projective
summands of Ω^n M disappear at the next step.

If the largest summand dimensions were bounded on a subsequence,
the total dimensions would therefore be bounded there. Descend A
and M to a finite subfield containing their multiplication and
action constants. Minimal projective resolutions over that finite
subfield remain minimal after scalar extension: its semisimple
quotient is separable, so the radical extends to the radical.
Hence the same total syzygy dimensions are bounded on the subsequence
over the finite field. Finitely many module types exist in these
dimensions there. Two syzygies with distinct indices are isomorphic,
and this isomorphism persists over the original field. The earlier
syzygy is then a higher syzygy, giving M finite delooping level, a
contradiction.

In fact the bounded-subsequence argument gives finite Gorenstein-
projective dimension for any such bounded-subsequence module under
the same field and left-id assumptions. Choose the repeated syzygies
after n. The periodic projective resolution splices in both directions,
and its regular dual is exact since the high syzygies have vanishing
positive regular Ext. This is a complete resolution. Combining this
observation with claim 84 gives a second conclusion: in a counterexample
at least two distinct finite-grade left simples have largest
indecomposable syzygy summand dimensions tending to infinity.

## Canonical implications

Claim 85 records the fixed module detecting the infinite-delooping
simples and the growth of their indecomposable syzygies over locally
finite fields. An unrestricted bound on these syzygies is open.
