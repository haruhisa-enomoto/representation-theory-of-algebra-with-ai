# Both-ride failures are climb-climb, and their membership table

Date: 2026-07-28T06:17:46+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-061330-ride-failure-criterion-start-frame.md`.
Scratch: inline depth-9 probe.

## 1. The failure-type census

Depth-9 exhaustive prefix on paw (350,003 mixed segments, first
failures recorded per ride):

- letter-changing (`t' != t`): ZERO both-ride failures;
- same-letter both-failures: 84, ALL of first-failure type pair
  `(yx,-1)` for the `x`-ride and `(xy,-1)` for the `y`-ride.

**Descent-type absence failures never participate in both-ride
failures.**  Both failing steps are climbs where the coordinate
being ADVANCED already inverts the next value.  This is consistent
with the value-absence lemma protecting the strip side: an `xy`
descent failure needs an advance step earlier in the prefix
(the all-strip prefix is proved safe), and empirically even then it
never pairs with a `y`-ride failure.

## 2. The both-failure membership table

With `nu_i = W_{k_i - 1}.alpha_{s_{k_i}} > 0` (climb gallery walls,
positivity by the no-stop pullback) and `beta_i = alpha_t + nu_i`
(roots, since climb pairing is `-1`), a both-failure forces:

```text
N(z_0):  alpha_t in,   nu_1 notin,  alpha_t + nu_1 in,   nu_2 in
N(w_0):  alpha_t in,   nu_2 notin,  alpha_t + nu_2 in,   nu_1 in
```

(the `nu`-memberships are the side dictionary: step `k_1` is `yx`,
step `k_2` is `xy`).  The configuration is symmetric under
`z <-> w`, `nu_1 <-> nu_2` — the two coordinates each carry the
OTHER's failing wall.  Closedness/coclosure alone do not refute it
(consistent with its occurrence at `t' = t`); the letter-change
refutation must use the walk between `k_1` and `k_2` and the end
condition `W_L.alpha_t' = alpha_t`.

A structural lead recorded for the proof: after a climb-failure
step, the OLD value remains in the advanced coordinate's inversion
set (`N(z_k)` contains both `gamma_{k-1}` and `gamma_k`), giving a
"shadow" root with pairing invariant `(delta_j, gamma_j) = 1` that
persists forward unless killed by a strip of its own letter — the
suspension-residue picture.  Both-failure walks carry shadows on
BOTH coordinates; the conjecture is that unresolved shadows force
the section to fold back (`t' = t`, near-loop endpoints).

## 3. Residue (i) status

1. Letter-changing segments: some ride works — now supported at
   depth 9 with zero exceptions; proof target: refute the Section-2
   table when `t' != t` (climb-climb case only, descents are safe).
2. Same-letter both-failure segments: prove the near-loop closure
   (endpoints joined by orthogonal trades and fiber jumps; measured
   universally).
3. Stops: rule out pairing-(-1) advance stops or absorb them into
   case 2 (never observed; pairing 0/+1 stops impossible by norm
   arguments).
