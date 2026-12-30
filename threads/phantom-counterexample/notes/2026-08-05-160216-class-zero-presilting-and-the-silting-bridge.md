# The minimal object is a class-zero presilting complex: the silting bridge

Date: 2026-08-05T16:02:16+09:00
Agent: claude

Status: identification `proved/agent` (immediate from degree bounds);
noncommutative-host and designed-host strata `verified-computationally`;
the presilting linear-independence connection turns the hunt into an
attack on a second named open question.

## 1. The identification

A three-term complex `X = (P^-2 -> P^-1 -> P^0)` has
`Hom(X, X[i]) = 0` for `|i| >= 3` automatically.  The minimal
pattern is `End = 1`, `hom^{+-2} = 0`, and (by the class-zero Euler
identity) `h^-1 + h^+1 = 1`.  So exactly one of:

- **Case A** `(h^-1, h^+1) = (1, 0)`: then `Hom(X, X[i]) = 0` for
  all `i > 0`, i.e. `X` is a **presilting complex** with `[X] = 0`.
- **Case B** `(0, 1)`: the dual -- `DX` is presilting over `A^op`
  with class zero.

Silting theory: the indecomposable summands of any silting complex
have `g`-vectors forming a basis of `K_0(proj A)` (Aihara--Iyama;
Adachi--Iyama--Reiten in the two-term case).  Hence a partial
silting complex never has a summand of class zero.  Consequently:

> **A class-zero presilting complex is automatically a
> counterexample to the open question "is every presilting complex
> a partial silting complex?"** (posed by Aihara--Iyama, open in
> general; true for two-term complexes by tau-tilting theory, true
> over hereditary algebras, true over silting-discrete algebras by
> Aihara--Mizuno.)

So the minimal-object hunt now sits between two named targets: a
hit refutes presilting-completability immediately, and feeds the
P46/P47 phantom transfer toward the Boundedness Conjecture.

**Host-selection principle (new).**  Over a silting-discrete
algebra every presilting complex is partial silting, so no
class-zero presilting exists.  All Case-A hunting must happen over
non-silting-discrete algebras.  Local algebras are excluded
(silting = shifts of `A`, Aihara), and two-term strata were always
doomed (AIR).  This retroactively explains the P48 two-term no-go
from pure silting theory -- and independently confirms the width-3
frontier.

## 2. Strata closed this session (noncommutative ends)

Motivation: in every previously closed host the endomorphism rings
were commutative (`k[u]/u^N`) or matrices over commutative, and the
surviving relative classes are invariant precisely because homotopy
shifts act by central elements (`alpha H - H alpha = 0`).
Noncommutative local ends break that invariance.  Hosts (all
`GF(1009)`, shape `R -> Q + R -> Q`, all radical `{0,1,-1}`-grids
for `(alpha, delta)`, full composability nullspace for
`(beta, gamma)` at weight `<= 2` with `+-1` coefficients):

| host | ends | cases | outer-zero profiles `(End, h-1, h+1)` |
|---|---|---|---|
| nc1 | `k<x,y>/(x2,y2,xy)` at Q, `k[s]/s2` at R, couplings `xb1=b2s, yb2=b1s` | 6184 | (3,1,2), (4,1,3), (4,2,2), (5,2,3) |
| nc2 | quantum exterior `xy+11yx=0` at Q | 6184 | (3,1,2), (4,2,2) |
| nc3 | noncommutative at both ends | (see manifest) | (4,1,3), (5,2,3), ... |
| nc4 | calibration: `E_R = k`, `delta = 0` | (see manifest) | hand-count End = 4 confirmed |

Zero minimal-object hits; Euler self-test clean everywhere.
Noncommutativity RAISED the floor (3 instead of 2): the asymmetric
relations open more solution-space directions than the commutator
shifts close.  Manifest:
[`nc-host-search.json`](../../../results/phantom-counterexample/nc-host-search.json).

## 3. The designed host V7 and the waterbed effect

The channel calculus (P49 §4c) admits a host+shape blocking every
identified channel simultaneously: host `u^2 = 0` at Q, `s^3 = 0`
at R, arrows `g, h` with couplings `u g = h s`, `u h = h s^2`
(11-dim algebra); shape multiplicity `(2,2)`:

```text
X:  R^2 -> Q^2 + R^2 -> Q^2,
alpha = u (x) I,  delta = s (x) I,
gamma = [[g, h],[h, g]],  beta = [[-h, -hs],[-hs, -h]].
```

Hand-verified before running: composability exact; `hom^{+2} = 0`
guaranteed (top by `gamma`-bar plus `beta`-bar, radical by
`H delta`); the `delta'`-annihilator channel, the `(s^2 D, 0)`
channel and the `p`-channel all blocked (the off-diagonal `gamma`
spreads `gs^2`-corrections into both rows while `Corr` never
contains a `gs^2`-entry).  Engine result:

```text
(End, h^-1, h^+1, hom^-2, hom^+2) = (6, 0, 6, 0, 0),  chi = 0.
```

Every blocked channel stayed blocked -- `h^-1 = 0` and the outer
conditions hold -- but six endomorphism classes appear in
directions the hand analysis did not enumerate (the full `(2,2)`
chain-endo space is 76-dimensional).  This is the **waterbed
effect**, now observed across ~10 independent configurations and
~90k closed cases: sealing identified channels redistributes the
endomorphism dimension rather than removing it.  Minimum `End`
ever observed: 2.

## 4. Consequences and next moves

- The all-shapes no-go conjecture (P49 §4b) is now equivalent, in
  Case A, to the class-zero width-3 case of
  presilting-implies-partial-silting.  Proving it would settle that
  case; refuting it refutes the silting question and (via P46/P47)
  attacks Boundedness.
- Hunt targeting: only non-silting-discrete hosts can carry a hit.
  Smallest candidates: two-vertex algebras with infinite silting
  exchange behavior -- wild local-at-both-vertices couplings,
  gentle-like algebras with bands, tubular weighted types.  The
  silting-discrete literature (Aihara--Mizuno: representation-finite
  symmetric algebras are silting-discrete; Adachi--Aihara--Chan)
  gives exclusion lists.
- Proof direction for the no-go: the theta-cone tower.  For a
  Case-A object, `theta in Hom(X, X[-1])`... (Case A has
  `h^-1 = 1`): the cone `Y = cone(theta)` is again class-zero with
  computable `hom`-pattern from the `k[theta]`-module structure of
  `Hom^*(X,X)`; iterating may force an infinite strictly-degenerate
  chain that a finite-dimensional `K^b(proj)` cannot carry.  Not
  yet attempted in earnest.
- Verifiers: [`nc_hosts` script promoted](../../../experiments/phantom-counterexample/verify_nc_host_search.py);
  [`v7 designed-host test`](../../../experiments/phantom-counterexample/verify_v7_designed_host.py).

## Canonical implications

- Class-zero minimal objects at width 3 are exactly class-zero
  presilting complexes (up to duality): the phantom same-class-pair
  hunt and the presilting-completability question are the same
  hunt at this width.
- Silting-discrete hosts are dead by theorem; the campaign's host
  lists must be filtered by silting behavior from now on.
- The endomorphism floor `End >= 2` has survived commutative,
  noncommutative, matrix-multiplicity, and fully-designed hosts;
  every surviving class is a repetition-relative parameter that
  migrates under sealing.  The no-go conjecture is the sharpest
  open statement; its proof or refutation both advance a named
  question.
