# Ladder death: synchronization, typing, and co-top capture

Date: 2026-09-01T06:39:15+09:00

Agent: Claude (Fable 5)

## Scope and status

Three proved theorems about how a case-(gamma) radeq pair's thin
ladder (Claim 102) terminates, plus a 17-pair census of death
anatomy (probe `check_death_anatomy.py`, scratchpad).  Together
they reduce the never-dim-1 exclusion to two sharply described
end configurations.  Theorems `proved/agent`; anatomy
`verified-computationally` (17/17 thin pairs).

Notation as in the ladder note: lines `U_k = tau^-k P`,
`U'_k = tau^-k P'`, rungs `W_k = tau^-k X`, all levels slot-free.

## Theorem 1 (death synchronization)

The two lines die at the same level `m = m'`.  Proof: suppose
`I = U_m` is injective and `U'_m` is not.  If the rung `W_{m-1}`
is injective, then `out(U'_m) = 0` (its only in-arrow has the
injective source `W_{m-1}`, and it is slot-free), impossible for
a noninjective module.  Otherwise the level-`m` rung mesh
`mesh(W_m)` exists and has `I` among its middles; the lower arm
`I -> W_m` cannot be monic (a mono out of an injective splits,
against indecomposability of `W_m`), so it is epic and
`dim W_m < dim I = dim U'_m` — contradicting the monic upper
`U'_m -> W_m` of `P''`s level-`m` line mesh.  QED

## Theorem 2 (death typing)

At the common death level `m`, exactly one of:

- **(D1) rung death:** `W_{m-1}` is injective.  Then its socle
  `sigma` is simple, `sigma <= U_{m-1}` and `sigma <= U'_{m-1}`
  (every nonzero submodule of an indecomposable injective is
  essential), so socle synchrony at level `m-1` holds AS
  SUBMODULES: `soc U_{m-1} = sigma = soc U'_{m-1}`, and
  `I ~ W_{m-1}/U_{m-1}`, `I' ~ W_{m-1}/U'_{m-1}` are injective
  quotients of `I(sigma)`.
- **(D2) mesh death:** `mesh(W_m)` exists; both lowers from
  `I, I'` are epic (Theorem 1's splitting argument), so the mesh
  has at most one monic lower and its type is `(0,0)` or `(0,1)`
  (2- or 3-middle).

Census: 14/17 thin pairs die by (D1); 3/17 by (D2), each with a
TWO-middle all-epic death mesh `0 -> W_{m-1} -> I + I' -> W_m -> 0`
whose lower kernels are one-dimensional.

## Theorem 3 (co-top capture at a (D2) death)

At a (D2) death with the two-middle all-epic mesh, the lower
kernels `delta = ker(I ->> W_m)`, `delta' = ker(I' ->> W_m)`
satisfy `delta = soc I`, `delta' = soc I'` whenever they are
simple (a simple submodule of an indecomposable injective is the
socle) — and K0 forces simplicity structurally in the observed
form: exactness gives `[delta] - [delta'] = [I] - [I'] =
(-1)^m ([gamma] - [gamma'])`, so when `delta, delta'` are simple,

```text
{delta, delta'} = {gamma, gamma'}
```

by the simples-basis argument of Claim 102 — with NO dim-1
hypothesis.  The boundary injectives of a (D2) death are the
injective envelopes `I(gamma), I(gamma')` of the level-0 tops
(up to labels), and Claim 88 (no occurring epi charge is
injective) forces `gamma, gamma'` noninjective there.  Census:
3/3 (D2) deaths have simple kernels, dims `[..., 1, 2]` — the
capture level sits at `m-1` in all observed (D2) pairs.

Note: `(0,0)` 2-middle meshes are NOT covered by Claim 99's
pincers (those are 3-middle statements); the observed simple
upper kernels at these meshes are consistent.

## Consequence for residue (A)

A never-dim-1 leak ladder (the only shape left after Claims
100/102) must die synchronized, in one of two rigid ends:

- (D1) with `p_k >= 2` everywhere: two distinct essential
  submodules `U_{m-1} != U'_{m-1}` of one indecomposable
  injective `I(sigma)`, of equal dimension, K0-difference
  `+-([gamma]-[gamma'])`, with BOTH quotients injective;
- (D2) with `p_k >= 2` everywhere: boundary injectives
  `I(gamma), I(gamma')` and death kernels = the leak tops
  (when the kernels are simple; a non-simple-kernel (D2) death
  would have `q = 1` type `(0,1)` — unobserved).

Both ends now carry the leak simples explicitly, so the leak
hypothesis (unanchored singleton tops) finally interacts with
the ladder end — the remaining work is to close these two ends.

## Cross-SES at the death (proved en route)

Past `P`'s death the surviving cross-SES still holds:
`0 -> U_{m-1} -> B_m -> U'_{m+1} -> 0` needs only `P''`s line
mesh — but by Theorem 1 both lines die together, so at the death
level the valid cross-SESs are the level-`(m-1)` ones:
`B_{m-1} ->> I` with kernel `U'_{m-2}` and `B_{m-1} ->> I'` with
kernel `U_{m-2}`: the last B-module surjects onto BOTH boundary
injectives.

## Addendum (06:54): the (D2) end is self-dual double-radeq

Further proved structure at a (D2) death (labels: `delta = soc I`,
`delta' = soc I'`, `{delta, delta'} = {gamma, gamma'}` by Theorem
3; `U = U_{m-1}`, `U' = U'_{m-1}`, `Y = U + U'` with
`dim(U cap U') = p_{m-1} - 1` from the death-mesh snake):

1. **Socle embeds in the last rung.**  `Ext^1(W_m, delta) != 0`
   (the envelope extension `0 -> delta -> I -> W_m -> 0` is
   nonsplit), and by the AR formula
   `Hombar(delta, tau W_m) = Hombar(delta, W_{m-1}) != 0`, so
   `delta` embeds in `soc W_{m-1}`.
2. **The copy avoids its own kernel.**  `delta not<= U`: otherwise
   `W_{m-1}/delta` would surject onto `I = W_{m-1}/U`, but
   `[W_{m-1}/delta] - [I] = [I'] - [I] = +-([gamma]-[gamma'])` is
   not effective — impossible.  Hence `delta cap U = 0`, the copy
   maps isomorphically onto `soc I`, and
   `0 -> U + delta -> W_{m-1} -> W_m -> 0` is exact.
3. **U-image in the other injective is its socle.**
   `(U + U')/U' ~ Y/U' ~ delta'` is a simple submodule of
   `I' = W_{m-1}/U'`, hence equals `soc I'`.
4. **Shared socle-quotient.**  `W_{m-1}/Y ~ I'/soc I'` (by 3) and
   `W_{m-1}/Y ~ I/soc I ~ W_m` (mirror), so

   ```text
   I/soc I ~ I'/soc I' ~ W_m .
   ```

   Verified 6/6 at the three (D2) pairs (probe
   `check_d2_last_rung.py`): each simple-socle copy of
   `gamma`/`gamma'` in `W_{m-1}` has quotient exactly the OTHER
   boundary injective, i.e. `0 -> delta -> W_{m-1} -> I' -> 0`.
5. **Dual reading.**  `D(I), D(I')` are projective over the
   opposite algebra with `rad D(I) ~ rad D(I') ~ D(W_m)` and
   simple tops `D(delta) != D(delta')`: the dual death mesh
   `0 -> D(W_m) -> D(I) + D(I') -> D(W_{m-1}) -> 0` is a
   TWO-MIDDLE DOUBLE-RADEQ configuration over `Lambda^op`, whose
   ladder is the D-dual of ours reversed.  The never-dim-1
   exclusion is therefore a SELF-DUAL statement: any proof
   mechanism may be applied at either end.
6. **The rung past death.**  `out(W_m) = slots(W_m)` (both
   in-arrows have injective sources), so `W_m` is injective or a
   radical summand of a projective — a (D2) death pins the next
   rung against the boundary as well.

## Addendum 2 (07:06): B-column polarity is mixed; the isotypy shortcut dies

Probe `check_vb_monic.py` (scratchpad, 19 ladders incl. D7/D8): the
B-column lower `v_B: B_k -> W_k` is MONIC at level 1 in all 19
ladders, monic at ALL levels in the D-series and inc6_69, but EPIC
near the death in most incidence ladders (e.g. inc5_4 level 2,
inc6_32 levels 2-3) — the polarity is dimension-driven
(`dim B_k > x_k` forces epi).  Consequence: the sigma-isotypy
descent (propagating the (D1) socle `sigma` down the ladder via
`B_k -> W_k` monic plus the cross-SES embeddings) is NOT a general
mechanism; it works only on all-monic ladders.  REFUTED as a route
to the never-dim-1 exclusion.

Retained from the analysis, both proved:

- at any level, a simple submodule of `W_k` avoiding `U_k` embeds
  in `U_{k+1}`, so `soc W_k` is filtered by consecutive line
  socles;
- **(D1) capture criterion:** at a (D1) death,
  `(U_{m-1} + U'_{m-1})/U_{m-1} ~ U'/(U cap U')` always contains
  `soc I` essentially; it EQUALS a simple iff `U cap U'` is
  maximal in `U'`, and in that case the effective-class argument
  gives `{soc I, soc I'} = {gamma, gamma'}` — the (D1) analogue of
  Theorem 3.  In captured data this simplicity is forced by
  `p_m = 1`; in a never-dim-1 ladder it is exactly what must be
  proved.  Residue `(A)`'s (D1) end is therefore: prove
  `U cap U'` maximal in `U'` (equivalently `U + U'` has
  codimension `p_m - 1` in `W_{m-1}`), then capture kills the
  leak pair.
