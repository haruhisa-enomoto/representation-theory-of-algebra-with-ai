# The exchange bridge: braid merge and the backward ladder close letter-changing exits

Date: 2026-07-28T04:43:11+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-043342-height2-base-value-absence-induction.md`.
Scratch: `decode_exit_a.py`, `verify_exchange.py` (paw 42 / C4 288 /
bull 2272 instances, zero failures on every sub-claim).

Residue item 2 of the assembly note (letter-changing exits with
jumps) is CLOSED for the chain configuration, in both exit-side
variants.  Configuration: path `a - b - c`, crossing `c0 = (X, Y0)`
value `alpha_a`; climb `b`, climb `c`, `b`-jump (strip + advance,
collision `Y4 != Y2`), then exit DOWN THE OTHER LEG: descend `a`,
descend `b`, ending at `c1 = (X6, Y6)` with value `alpha_c`.

## 1. The y>x exit is EMPTY

If the exit descends were `y>x` (the `x`-side advancing `a`), the
excursion would need `alpha_a notin X2`.  Impossible: the jump datum
forces `alpha_b in X2 <=> tau_bc in X1 <=> alpha_c in X` (Prepend
note Section 1), the crossing gives `alpha_a in X`, E1 gives
`alpha_b in X`; CONVEXITY of inversion sets (`beta_1, beta_2 in N`
and `beta_1 + beta_2` a root imply the sum is in `N`) then yields
`tau_ab in X`, hence `alpha_a in X1`, hence (`a orth c`)
`alpha_a in X2`.  Census: 0 openings anywhere.  So WLOG the exit is
`x>y` (mirrors by the global `x <-> y` symmetry).

## 2. Forced data dictionary (x>y exit)

Every definedness/existence requirement of the excursion transports
to crossing-level facts by the two-way step lemma:

```text
E2  <=>  tau_bc in X          E3(x)  <=>  alpha_c in X
E3(y): alpha_b notin Y2  <=>  alpha_c notin Y0
E5(y): alpha_a notin Y4  <=>  alpha_a notin Y2  <=>  tau_ab notin Y0
E6(y): tau_ab notin Y4   <=>  alpha_a notin Y3  <=>  T notin Y0
E3(x): alpha_b in X2     ==>  tau_ab in X5  <=>  alpha_a in X6
X1 b-preim               ==>  tau_bc notin X2 => T notin X6
X5 a-preim               ==>  tau_ab notin X6
```

## 3. The backward ladder

Choose ANY `P4 in preim[c][X6]` (exists: `alpha_c in X6` is the
`c1`-value) and ADVANCE it back: `P3 = P4.b`, `P2 = P3.c`,
`P1 = P2.a`, `P0 = P1.b`.  Each transition is defined, by the
dictionary: `alpha_b notin P4 <=> tau_bc in X6` (false);
`alpha_c notin P3 <=> tau_bc in P4 <=> alpha_b in X6` (false);
`alpha_a notin P2 <=> tau_ab in P4-chain <=> T in X6` (false);
`alpha_b notin P1 <=> T in P4 <=> tau_ab in X6` (false); and
`alpha_a notin P0 <=> alpha_c in P4` (false: `c`-preimage).  Also
`alpha_a in P4 <=> alpha_a in X6` (true).

**L-end identity.**  The excursion gives `X = X6.(b a c b)`, so

```text
P0.a = P4.(b c a b a) = P4.(c b a c b) = X6.(b a c b) = X ,
```

using the group identity `bcaba = cbacb` (braid `bab = aba` and
`bcb = cbc`... concretely: `cbacb = cbcab = bcbab = bcaba`) together
with REDUCED-WORD TRANSITION INVARIANCE: along any reduced word with
additive length the automaton state depends only on the group
element (`z.w = N((uw)^{-1}) cap Sigma`), and length-additivity is
word-independent.  So the backward ladder lands `P0` exactly in
`preim[a][X]`: the bridge's two feet stand on the two crossings'
deletion realizations SIMULTANEOUSLY, with no compatibility condition
left over.

## 4. The bridge and the braid merge

```text
(P0, Y0) -b-> (P1, Y0.b) -a-> (P2, Y0.ba) -c-> (P3, Y0.bac)
        -b-> (P4, Y0.bacb) -a-> (P5, Y0.bacba) -a, y>x-> (P4, Y6)
```

All `x>y` trades are valid: the `P`-side preimages exist by
construction (plus `P5 in preim[a][P4]` from `alpha_a in P4`), and
the `y`-side advances are unblocked by the dictionary
(`alpha_b notin Y0`; `tau_ab notin Y0`; `alpha_c notin Y0.ba <=>
alpha_c notin Y0`... via `a orth c` and E2; `alpha_b notin Y0.bac
<=> T notin Y0`; `alpha_a notin Y0.bacb <=> alpha_c notin Y0`).
The final strip lands on the excursion's own `Y6` by the **braid
merge**: `a orth c` slides give `Y0.bacba = Y2.aba`, and the jump
collision `Y2.b = Y3 = Y4.b` plus `aba = bab` give

```text
Y2.aba = Y2.bab = Y3.ab = Y4.bab = Y4.aba = Y6.a .
```

(`alpha_a notin Y6` is forced: `alpha_a in Y6 <=> alpha_b in Y4`,
false by `b`-preimage-hood.)  So the endpoint `(P4, Y6)` with
`P4.c = X6` is an `x`-side `c`-deletion realization of `c1`:
`D(c0) = D(c1)`.  QED.

Machine check: all 2602 census instances (paw 42, C4 288, bull 2272),
every choice of `P4`: zero failures on definedness, `P0.a = X`,
`alpha_a in P4`, and the merge `Y6.a = Y0.bacba`.

## 5. Method note and remaining scope

Two new tools entered here, both general:

- **Backward ladder**: build the bridge's private chain from the FAR
  crossing's deletion and advance it home; the L-end condition
  becomes a reduced-word identity instead of a rendezvous problem.
- **Braid merge**: jump collisions are absorbed by `m = 3` braid
  moves at the state level (reduced-word transition invariance); the
  deleted letter migrates through the braid, which is exactly how a
  deletion changes its letter (`a`-deletions become `c`-deletions).

Remaining letter-changing scope: towers of height `>= 4` and exits
through longer legs — the same construction should apply with the
transport word generalizing `bacba` (the reduced word conjugating the
entry letter to the exit letter through the tower); to be proved with
the Prepend-style transport dictionary.  Remaining overall (updated
assembly list): mid-excursion anchoring / mixed sides (L-side),
non-squarefree towers and the `u = t` stall, general-height
letter-changing exits, and then the link-graph induction is complete.
