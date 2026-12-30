# Three-vertex routing, the sink-absorption lemma, and the bounded-ladder class

Date: 2026-08-05T13:40:14+09:00
Agent: claude

Status: the diamond forcings, the sink-absorption lemma, and the
transport-match analysis are `proved/agent`; the coupled-sink `t`-line is
`verified-computationally` with exact scope; the mirror, twisted-mirror,
scatter, and split-sink outcomes are `verified-computationally` on the
listed pilot case lists; the strengthened conservation statement is
`observed/conjectural`.

Conventions as in P41/P42: right modules, traversal-order products,
`GF(1009)`, `q = 11`, corner `L_q = k<u,v>/(u^2, v^2, vu - q uv)`.

## 1. Motivation: where P42 left the mismatch problem

P42 showed the loop ladder of `S_x` survives whenever the two reductions
of `a^3` agree exactly, and that a transport mismatch requires a kill.
In two-vertex designs every mismatch kill spawned x-recirculating debt.
The three-vertex architectures here create new kill slots whose debt is
routed away from `x`.

## 2. The mirror-corner family and the bounded-ladder class

Route the return through a second corner: `a: x->x`, `b: x->y`,
`c: y->z`, `d: z->x`, with `L_q` at `y` (loops `u,v`) and `L_{q'}` at `z`
(loops `s,t`), zeta-cell `a^2 = bcd`, theta `ab = b(u+v)`, and transports
`uc = c tau_1`, `vc = c tau_2` with `tau_i` linear in `s,t`.

Forced structure (all by Bergman diamonds, `proved/agent`):

- Quantum commutation `vuc = q uvc` forces `tau_2 tau_1 = q tau_1 tau_2`
  in `L_{q'}`; for `tau_1 = s + theta t`, `tau_2 = phi s + t` this is the
  Moebius constraint `q' = (q - theta phi)/(1 - theta phi q)`
  (`theta phi != 1`).  The two rigid mirrors are `(tau_1,tau_2) = (t,s)`
  with `q' = q^{-1}` and `(s,t)` with `q' = q`.
- `aaa` forces `da = (tau_1 + tau_2)d`; `aab` forces `cdb = (1+q)uv`;
  `daa` forces `dbc = (1+theta)(1+phi)(1+q')st`.
- No kill is forced anywhere: `dim P_x = 13` is odd automatically
  (`e_xAe_x = {e,a,a^2,a^3,a^4}`), so parity (P42) is satisfied for free.

But the forced transport match `da = (tau_1+tau_2)d` makes
`k_1 a = k_2 cd` exactly, where `k_1 = (a, -cd)` and `k_2 = (b, -u-v)`
generate `Omega^2`.  Hence `(a, -cd)` recurs in every kernel: the
resolution is self-similar and the Betti tops are constantly `(1,1,0)`
from degree one.  Verified for the rigid mirrors (`q in {11,2,5}`, both
orientations) and nine twisted `(theta,phi)` pilots: all bounded, all
identical.  This is a **fourth outcome class** -- bounded ladder -- next
to growth, socle-period, and matrix-factorization periodicity, and it is
conjecture-consistent (`Ext^i(S_x,S_x)` is one-dimensional for every
`i`).

The scatter variant (kill `uc = 0`, keep `vc = cs`, `q'` free) removes
the `u`-term from both sides of the `aaa` diamond simultaneously, so the
transports still match: the same bounded class for all seven tested `q'`.

## 3. The sink-absorption lemma and the parity gadget

**Lemma (sink absorption).**  Let `z` be a sink vertex (no arrows out),
so `P_z` is the one-dimensional simple projective.  Then any relation
whose left factor ends at `z` (a "kill into the sink") spawns only
kernel elements ending at `z`, whose branches are covered by `P_z` and
terminate immediately.  Kills into a sink are debt-free.

*Proof.*  A kernel element ending at `z` generates a quotient of
`e_z A = k e_z`, hence is either zero or spans a one-dimensional branch
isomorphic to the projective `S_z`; its projective cover is an
isomorphism and the branch contributes nothing to any later syzygy.  QED

Consequently a sink arrow `f: x -> z` is a **parity gadget**: it adds an
odd-dimensional projective and makes `dim P_x` odd without any of the
b-narrowing kills that doomed the P42 families, and the landing target
extends to `add{Z_lambda} + (copies of S_z)`, which has both parities.
The parity obstruction is fully dissolved by sinks.

## 4. Engagement fails: the funnel core is invariant

Split attachment (`af = 0`, or `f: y->z` with any monomial kills) makes
the sink branch a direct summand: the `x`-column is bit-for-bit the
generic-`t` period-four profile.  Non-split coupling via the transport
`af = bcf` (the `aaf` diamond then forces the companion sink-kill
`b(cf - ucf - vcf) = 0`, which is debt-free by the lemma) engages the
sink at every stage, yet the funnel core is still invariant.

**Closed stratum.**  The coupled sink family over all `1008`
`t in GF(1009)^*`: `1006` values give the period-four class
(`dim A = 20`, except `dim 21` at `t = -1`); `t = 1` gives the bounded
ladder (`dim 23`); `t = q^{-1}` gives growth with `x`-prefix exactly
`1,1,1,1,2,2,2,3,4,4,5,7,8` -- the same universal growth sequence as the
P42 sparse-odd family.  No value terminates the `x`-column.

## 5. The strengthened conservation picture

Across every architecture now closed (P36, P40, P41, P42, and the three
families here), the outcome of the marked resolution is always one of:

1. **bounded ladder** -- transports match exactly, `(a, -...)` recurs,
   `x`-column constantly 1;
2. **socle period** -- a mismatch kill breaks the ladder locally, the
   funnel collapses onto a socle line, `x`-column `(1,1,1,0)`-periodic;
3. **growth** -- the mismatch debt recirculates and compounds, with the
   universal prefix `1,1,1,1,2,2,2,3,4,4,5,7,8,...` (or Fibonacci in the
   P42 `mu = 1` degeneration).

The `x`-column never terminates.  Strengthened conjecture: for any
finite-dimensional algebra assembled from a marked loop vertex,
quantum-exterior corners, and sink vertices by transport and pairing
relations, `Ext^i(S_x, S_x) != 0` for infinitely many `i` -- that is,
the Extension Conjecture holds on this whole architecture class, and the
mechanism is the diamond-forced transport match (bounded case) or the
kill-debt recirculation (other cases).

## 6. Verification

- Program:
  [`verify_three_vertex_routing.py`](../../../experiments/phantom-counterexample/verify_three_vertex_routing.py)
- Manifest:
  [`three-vertex-routing.json`](../../../results/phantom-counterexample/three-vertex-routing.json)
- Engine: `qpa-rust 0.1.0` Python binding, right modules, traversal-order
  products, `GF(1009)`.  Full run about three minutes.

## Canonical implications

- The sink-absorption lemma and the parity gadget are reusable positive
  tools: parity is no longer a constraint on any future design.
- The mirror-corner, scatter, and coupled-sink families are closed (exact
  scopes above).  Both known obstructions are now dissolved separately
  (parity by sinks, kills by sinks/corner-routing), yet the ladder
  persists through the diamond-forced transport match: the two needs --
  mismatch and debt-freedom -- have not been achieved simultaneously,
  and Section 5 conjectures they cannot be within this architecture
  class.
- Next moves on this front: prove the Section 5 conservation statement
  (ILP-trace style) as the closing theorem, or leave the drift-corner
  transfer program and rotate to another campaign front (P38 boundedness
  wall, P39 AR-deformation, numerical GARC/AC, Yamagata).
