# The shared ladder of a radeq pair and the K0 top-capture theorem

Date: 2026-09-01T06:26:29+09:00

Agent: Claude (Fable 5)

## Scope and status

Structure theory for Claim 100's case (gamma): the two radeq
columns' co-corridors form a SHARED LADDER, with a proved K0
identity and a proved top-capture theorem at dimension-1 levels;
a 37-pair census (`verify_gamma_pair_ladder.py`, 151 algebras)
confirms every consequence and locates the exact remaining gap of
residue `(A)`.  K0 pieces `proved/agent`; ladder census
`verified-computationally`.

## The shared ladder

At a `(3,3)` mesh `0 -> R -> P+P'+B -> X -> 0` with radeq columns
`P`, `P'`, assume slot-freeness along the lines (condition (H1),
level by level).  Then by Claim 100's Lemma 3, inductively:

- LINE MESHES (one-meshes, k >= 0 while alive):
  `0 -> tau^-k P -> tau^-k X -> tau^-(k+1) P -> 0`, same for `P'`;
- RUNG MESHES: `mesh(tau^-k X)` has middles exactly the alive
  translates `tau^-k P, tau^-k P', tau^-k B` (mesh symmetry:
  `alpha(tau^-k X) = out(tau^-(k-1) X)`).

Both lines climb the SAME rungs `tau^-k X`.  A line dies at its
first injective translate (level `m` resp. `m'`); a line BRANCHES
(exits thinness) exactly when `slots(tau^-k P) >= 1` — full
condition (H1) is equivalent to both lines staying thin.

## Proved: the K0 ladder identity and top capture

From the exact line meshes, in the Grothendieck group:
`[tau^-k X] = [tau^-k P] + [tau^-(k+1) P] = [tau^-k P'] +
[tau^-(k+1) P']`, hence

```text
[tau^-k P] - [tau^-k P'] = (-1)^k ([gamma] - [gamma'])
```

(k = 0 is `[P] - [P'] = [gamma] - [gamma']` since
`rad P ~ rad P' ~ R`).  In particular the two lines have EQUAL
dimension sequences `p_k = p'_k`, equal dimension VECTORS up to
the gamma-swap, and `gamma !~ gamma'` is automatic (distinct
indecomposable projectives have distinct tops).

**Top-capture theorem.**  If both lines are alive and thin at a
level `k` with `p_k = 1`, then `{tau^-k P, tau^-k P'} =
{gamma, gamma'}`: two simples whose K0 difference is
`+-([gamma] - [gamma'])` must BE the pair, since simples form a
basis of K0.  Consequently the level-(k-1) one-meshes have
cokernels `gamma` and `gamma'` — SECOND occurrences — so BOTH
tops are anchored and neither leaks.

**Corollary.**  A double leak (case gamma, under (H1)) requires
both lines thin with `p_k >= 2` at every level.

## Census (37 gamma-pairs, 151 algebras)

- Both-thin pairs (26 of 37): death levels ALWAYS equal
  (`m = m'`), dimension sequences identical, and both tops ON the
  ladder at the SAME level — either each on its own line
  (`gamma = tau^-k P`, e.g. D4 `[2,3,1]`, k = m = 2) or crossed
  (`gamma = tau^-k P'`, e.g. D5 `[2,3,4,1]`, k = 3).  In EVERY
  case the capture level is the unique dimension-1 level, as the
  theorem predicts.
- Socle synchrony `soc tau^-k P = soc tau^-k P'` (dimension
  vectors) holds at every level BELOW the capture level and breaks
  exactly there (where the modules are the two distinct simples).
- EXTENDED (07:00): D7, D8 added to the fixtures — two more thin
  pairs, captured at their dimension-1 death levels, 28/28 thin
  lines total.  The own/crossed pattern follows the K0 parity
  exactly: at a capture level `k`,
  `U_k - U'_k = (-1)^k([gamma]-[gamma'])`, so even `k` gives
  own-capture (`U_k = gamma`) and odd `k` crossed — confirmed
  D4(own@2), D5(crossed@3), D6(own@4), D7(crossed@5), D8(own@6).
- Branched pairs (11): a line hits an `alpha = 2` mesh (a radical
  slot on the line); tops may live off the truncated window and
  are anchored by other mechanisms (Law C's 39%).  A thin line
  with a branched partner can avoid dimension 1 entirely
  (inc6_79: `[3,4,2,6]`) — so `p_k = 1` is a PAIR phenomenon, not
  a single-orbit one.

## The exact remaining gap

Residue `(A)` now reduces to (H1) plus:

**Never-dim-1 exclusion (open).**  Both lines thin with
`p_k >= 2` for all `k` is impossible for a LEAK pair.  Attack
shape: socle synchrony starts at level 1
(`soc tau^- P = soc B = soc tau^- P'`, Claim 100 Lemma 4) and, in
the census, persists until the capture level; if synchrony could
be propagated to the death level in a never-dim-1 ladder, then
`soc I = soc I'` would give `I ~ I(soc) ~ I'` and
`P ~ tau^m I ~ tau^m I' ~ P'` — absurd.  So the gap is a
SYNC-PROPAGATION lemma: at a thin shared level with
`p_k >= 2`, socle equality ascends one level.  (The K0 identity
constrains the failure: the two socles' K0 difference is
constrained by `+-([gamma]-[gamma'])` restricted to the socle
layers.)

Alternative formulation: the boundary injectives of the two lines
satisfy `[I] - [I'] = +-([gamma] - [gamma'])`; excluding this for
`I !~ I'` with neither top captured is the same gap.

## Canonical implications

- Residue `(A)` is now: (H1) slot-freeness along both lines +
  the never-dim-1 exclusion.  Both are sharp, local, and heavily
  verified (condition 1: 8/8 leak orbits; ladders: 26/26 thin
  pairs captured at dim 1).
- The K0 identity is the first tool that sees BOTH columns at
  once; it should also constrain Lemma B' Case I (the (0,3)
  sibling K0 relations are the dual computation).
- The D4 anchoring mechanism (`P = tau^m(top)`) and the crossed
  mechanism (`P = tau^m(top')`) are the two capture patterns; Law
  C's injective-anchor statistics are explained by capture at the
  terminal level (`k = m`, top = boundary injective).

## Addendum (06:32): the cross-SES theorem — the B-line interleaves

**Theorem (proved).**  At a case-(gamma) pair with slot-free
levels (so the rung mesh at level `k` is
`0 -> W_{k-1} -> U_k + U'_k + B_k -> W_k -> 0` with the line
meshes exact), there are exact sequences

```text
0 -> U'_{k-1} -> B_k -> U_{k+1} -> 0
0 -> U_{k-1} -> B_k -> U'_{k+1} -> 0
```

(level 1: `0 -> P' -> tau^- B -> tau^-2 P -> 0` and its mirror).
Proof: quotient the rung mesh by the monic column
`v_1: U_k -> W_k` (its image quotient is the line mesh cokernel
`U_{k+1}`), giving the exact
`0 -> W_{k-1} -> U'_k + B_k -> U_{k+1} -> 0` with left map
`(u'_k, u_B)`; restrict to `U'_{k-1} = ker(u'_k)`: the map to
`B_k` is monic (the total map is monic), and the induced quotient
identification `B_k / U'_{k-1} ~ U_{k+1}` follows since the
`W_{k-1}/U'_{k-1} ~ U'_k`-copy has invertible first component (a
graph subgroup).  Verified: 4/4 fixtures (D4, D5, D6, inc4_5),
both orientations of the claim, reverse orientations 0/8.

Consequences:

- `[B_k] = [U'_{k-1}] + [U_{k+1}]` (K0 check of the identity);
  the B-line dimension recursion `b_k = p_{k-1} + p_{k+1}` is
  exact, not just numerical.
- `B_k` SURJECTS onto both next-level line modules and CONTAINS
  both previous-level ones: the two P-lines are stitched through
  the B-line at every level.  The two submodule copies
  `U_{k-1}, U'_{k-1} <= B_k` are distinct (equality would give
  `P ~ P'` after applying tau), so their sum is strictly larger
  and both tops of the next level are quotients of `top B_k`.
- The sync-propagation gap now has a concrete carrier: if
  `U'_{k-1}` is ESSENTIAL in `B_k` (and mirror), then
  `soc U_{k-1} ~ soc B_k ~ soc U'_{k-1}` — socle synchrony at
  level `k-1` for free.  Essentiality is automatic when the coker
  `U_{k+1}` is simple (the captured case) and is exactly the open
  content in a never-dim-1 ladder.
