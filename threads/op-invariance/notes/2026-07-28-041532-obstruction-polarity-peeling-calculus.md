# Corrected obstruction polarity, the peeling calculus, and the plateau bridge program

Date: 2026-07-28T04:15:32+09:00
Agent: claude
Thread: op-invariance
Depends on: `notes/2026-07-28-035037-state-level-transfer-law.md` (corrects
its Section 2), `notes/2026-07-28-040305-star-plateau-lemma-proved.md`.

## 1. Polarity correction (important)

Section 2 of the transfer-law note states the replay obstruction
backwards.  Corrected statement, same frame (`x = (P.t).omega`,
`p = P.omega`, value `gamma = rev(omega).alpha_t`, climb letter `f`
with `(gamma, alpha_f) = -1`, transported root
`alpha_f* = omega.alpha_f`):

- `alpha_f in p  <=>  alpha_f* in P` (as a state membership, so
  smallness of `alpha_f*` is part of the condition);
- `alpha_f in x  <=>  alpha_f* + alpha_t in P`;
- `gamma + alpha_f in x  <=>  alpha_f* in P`  (transport the tower:
  `omega.(gamma + alpha_f) = alpha_t + alpha_f*`, and
  `t.(alpha_t + alpha_f*) = alpha_f*`).

So **the shadow can strip `f` iff the RAISED tower `gamma + alpha_f`
lies in `x`** — not the other way round.  Moreover, when the
excursion does strip (`alpha_f in x`, so `alpha_f* + alpha_t in
N(P)`), biconvexity plus `alpha_t notin N(P)` (`P` is a
`t`-preimage) force `alpha_f* in N(P)` ALWAYS.  Hence

**Obstruction `<=>` `alpha_f* in N(P) \ Sigma`: a pure smallness
failure of the transported letter.**

Two checks.  (i) At the first trade `omega` is empty, `alpha_f* =
alpha_f` is simple, hence small: the first trade never obstructs —
consistent with the star-plateau bridge and the census.  The old
polarity would make the first trade always obstruct, absurd.
(ii) The both-sides-fail signature is accordingly NOT
`gamma + alpha_f in x cap y` but its complement-flavoured mixed form
(each shadow fails iff the raised tower is missing from ITS strip
side); the census NEITHER bucket is the set where both raised towers
are absent.

Corollary (smallness screening).  `alpha_f*` is built from `alpha_f`
by the burial steps; by B1 (pairing `-1` up-steps stay small), B3
(down-steps stay small), and pairing-0 steps being trivial, the
transported root can only leave `Sigma` at a step of pairing
`<= -2` (B2).  **An obstruction requires a `-2` step inside the
burial.**  Excursions whose burial acts on the letter root with all
pairings `>= -1` replay freely.

## 2. The shared-coordinate principle

Fix an excursion trade with letter `f`.  Each of the two shadows
(x-side deletion `(p, Y)` sharing the excursion's `y`-path; y-side
deletion `(X, q)` sharing its `x`-path) is burdened in EXACTLY ONE
coordinate:

- the shared coordinate imitates the excursion verbatim (same
  advance, or same preimage choice) — no condition;
- the private coordinate owes: **strip-existence** `alpha_f in
  (private state)` when the excursion strips that side, or
  **advance-definedness** `alpha_f notin (private state)` when the
  excursion advances it.

A trade of side `x>y` burdens the x-shadow with strip-existence and
the y-shadow with advance-definedness; side `y>x` dually.  Both
shadows can fail simultaneously (the NEITHER bucket); the resolution
there is the collision-persistence family, not verbatim replay.

## 3. The peeling calculus

All membership derivations in Lemmas 7/8, the conjugated-collision
closure, and the star-plateau bridge reduce to two moves on
`N = N(z)` for a state `z` (using `Sigma`-membership only at the
final, simple or explicitly-small step):

- **(P) Prime split.**  `beta_1 + beta_2 in N` with `beta_i` positive
  roots `=>` `beta_1 in N` or `beta_2 in N`  (complement of an
  inversion set is closed under positive combinations).  The split
  may be CHOSEN: any decomposition into two positive roots works.
- **(C) Complement peel.**  `R in N`, `alpha notin N`, `R - alpha` a
  positive root `=>` `R - alpha in N`  (contrapositive of
  complement-closure applied to `(R - alpha) + alpha`).

Kills for the wrong branches come from **consumed letters**: if `z`
sits in a strip chain, `alpha_u notin z` for the letter `u` it is a
`u`-preimage of, and such non-memberships transport through later
links exactly when the link letter is orthogonal (else they become
unknown tower conditions).  The star-plateau bridge is literally:
transport the excursion's existence data into the chain (step lemma),
then (P)/(C) with consumed-letter kills.

## 4. Free advances

On a shadow's private strip chain, an advance by `f` is
obligation-free in two cases:

- **Pop**: `f` equals the letter of the chain's top link — defined by
  preimage-hood, returns one level up (the fiber jumps E3/E4 and all
  palindromic descents);
- **Slide**: `f` orthogonal to the letters above its cancellation
  partner in the chain — the slide square commutes it down (the
  star-plateau `s`/`v` interchange).

Plateau rigidity constrains the remaining case (non-pop,
non-commuting advances) to plateau exits with `f' adj f`, which at
height `>= 3` do not exist, and at height 2 are the proved
Lemma-7/8 shapes.

## 5. Chain towers: the worked shape after the star

Path `a - b - c` (`t = a`), values `alpha_a -> tau_ab -> T =
alpha_a+alpha_b+alpha_c`; the kind-(ii) flat letter of `T` is its
middle `b` (`<b, T> = 0`); exits are `a` (letter-changing, to
`tau_bc`) or `c` (back down).  For the exit-`c` shape [climb `c`,
`b`-fiber jump, descend `c`]:

- the two `b`-jump states collide under `b` (`y_2.b = y_4.b`), and
  the level-`tau_ab` endpoints collide under `cb` — the strip
  principle instance;
- the x-shadow owes `alpha_c` and `alpha_b` strip-existences; the
  jump-advance and the descend are pops (free).  By Section 1 the
  first obligation is `T in x_1 <=> tau_ab in x_2`: value
  retention.  When it holds, the star-plateau-style bridge closes the
  shape (same eight-trade pattern with `s, v` replaced by the chain
  letters);
- when BOTH shadows obstruct, the configuration satisfies the
  collision-persistence hypotheses verbatim: a `b`-collision
  conjugated by `c adj b` (preimage direction, as in the
  conjugated-collision closure's preimage variant).  So the NEITHER
  cases of the chain shape are exactly the persistence family —
  consistent with the census, where bull (which contains induced
  `A_3` and `P_4` chains) closed completely under the proved moves.

## 6. Program status

The general Lemma 9 now has a definite architecture: measure
induction (max height, count, length) with slide/rigidity/reroute
normalization; at each irreducible plateau, per-trade shadow choice
governed by the corrected obstruction calculus; NEITHER resolved by
persistence bridges; ladders reconciled at interior crossings by
splitting.  The remaining mathematics is (i) the general plateau
bridge for arbitrary kind-(ii) flat structure (Laplacian-zero
letters of the value), with star and chain towers now both closed,
and (ii) the L-end/mirror bookkeeping when the shadow switches sides
mid-excursion.  Both are now local, finitely-structured problems.
