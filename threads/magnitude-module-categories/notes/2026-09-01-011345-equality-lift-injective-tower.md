# Equality lift: the noninjective case closes, the tower case remains

Date: 2026-09-01T01:13:45+09:00

Agent: Claude (Fable 5)

## Scope and status

The one-step equality criterion (rejection-equality localization
note, formula (6)) asks whether every almost-split sequence of the
special biserial quotient `B = A/S` satisfies `b + m_P <= 2`, where
`P = U/S` is the new projective.  This note closes the case where
`P` is noninjective over `B` and reduces the equality strand to a
single tower configuration.  `proved/agent` for Proposition 1,
cover-free (functorial filtrations, no coverings).

**Proposition 1.**  Let `B` be a representation-finite special
biserial algebra and `P` an indecomposable projective noninjective
`B`-module.  Then every almost-split sequence of `B` having `P` as a
middle summand satisfies `b + m_P <= 2`.

*Proof.*  By Butler--Ringel's classification of the almost-split
sequences of a special biserial algebra (functorial filtration
methods; representation-finite, so no band modules), every
almost-split sequence either has a projective-INJECTIVE middle
summand — the ARS V.5.5 sequence `0 -> rad Q -> Q + rad Q/soc Q ->
Q/soc Q -> 0` of a nonsimple projective-injective `Q` — or is a
canonical string sequence whose middle has at most two
indecomposable summands in total.  A sequence with the noninjective
`P` in its middle is of the second kind, so its total middle
multiplicity is at most two, and `b + m_P <= 2`.  ∎

**Corollary 2 (the only obstruction is a tower step).**  In the
one-step criterion, the only sequences that can violate `b + m_P <=
2` are V.5.5 sequences of nonsimple projective-injective
`B`-modules `Q` with `P` among the middles, i.e. `P = Q` itself
(if `P` is projective-injective over `B`) or `P` a summand of
`rad Q / soc Q`.  For `P = Q` the violation reads: `rad_B P / soc_B
P` has two nonprojective indecomposable summands.

*Proof of the case split.*  A V.5.5 middle is `Q + rad Q/soc Q`.  If
`P != Q` occurs there, `P | rad Q/soc Q`, and `b` counts the OTHER
nonprojective summands: `b + m_P <= 2` holds iff at most one
summand of `rad Q/soc Q` besides `P`'s copies is nonprojective —
with at most two summands total this can only fail when both
summands are nonprojective, which contradicts `P` being one of
them.  So only `P = Q` can violate.  ∎

**The residual equality lemma.**  Exclude: `A` representation-finite
with nonsimple projective-injective `U`, `soc U = S`, `B = A/S`
special biserial, such that `P = U/S` is again projective-INJECTIVE
over `B` and `rad_B P / soc_B P` has two nonprojective summands.
Note the provenance constraints: `P` projective-injective over `B`
forces `soc(U/S)` simple, i.e. the second socle layer of the
biserial `U` is simple; and `rad_B P = R/S` with `R = rad U`.  The
diamond incidence algebra shows the abstract shape (a special
biserial `B` whose projective-injective top has two nonprojective
branch quotients) is realizable, so the exclusion must use the
provenance of `P` from the rejection, not special biseriality alone.
Equivalently: equality must fail for the parent `A` of any such
tower, or the tower cannot arise over an equality algebra.

## The tower attack (mapped, one verification pending)

The induction makes the residual lemma equivalent to: the bad
configuration forces `B` NOT special biserial (then `B`'s equality
contradicts the induction hypothesis at the smaller algebra, so the
bad mesh never occurs over an equality algebra).  Mechanism found:

- Any nonzero submodule of `U` contains `soc U = S`, so both
  branches `R_1, R_2` of `rad U` contain the second socle layer
  `T_2` (indeed `R_1 cap R_2 = T_2` exactly, since `soc_B P =
  T_2/S` is simple).  Both branches therefore end with the SAME
  final arrow `alpha: v' -> v` into the socle vertex.
- Over `B = A/S` only the one-dimensional ideal `k e` is killed,
  `e` the socle path.  The two length-two continuations
  `beta_1 alpha`, `beta_2 alpha` (the last-but-one branch arrows
  composed with `alpha`) survive in `B` unless they are identified
  with scalar multiples of `e` by relations.  If both survive, the
  special biserial condition fails at `alpha`: two arrows continue
  into it.  The worked example `A = incidence(1 < {2,3} < 4 < 5)`
  (diamond with a tail; `U = P_1 = I_5`) shows the violation
  concretely: `2->4->5` and `3->4->5` are both nonzero in `B`.
- The ideal is confirmed against the BHK text (their Lemma DK,
  `magnitude.tex` 526--551): `soc U` is a two-sided ideal, and for a
  basic bound path algebra it is the span of one socle element `e`
  in `e_v A e_w`.

**Proof sketch of the exclusion (two named gaps).**  Since
`soc_B P = T_2/S` is simple, the layer-2 part of `rad U` is the line
`k t`, so the two branch chains are linearly independent at every
Loewy layer from 3 up and merge exactly at `t`.  Let `xi_1, xi_2` be
independent layer-3 elements with arrows `eps_i: y_i -> v'` and
`eps_i xi_i` in `k t` minus zero.

- If `eps_1 != eps_2`: both length-two composites `alpha eps_i` are
  nonzero in `A` (uniserial pushdowns) and survive in `B`: killing
  one means `alpha eps_i` lies in `k e`, which forces `y_i = w` by
  right multiplication with `e_{y_i}`; then `xi_i` lies in `U_w`,
  which for an acyclic support is the top line, forcing Loewy length
  three and `R_i = T_2` — not the bad case.  So the special biserial
  condition fails at `alpha`: two arrows continue into it.
- If `eps_1 = eps_2 = eps`: the combination `rho = c_2 xi_1 - c_1
  xi_2` is nonzero with `eps rho = 0`.  The submodule generated by
  `rho` must contain the essential socle, and a layer count (an
  arrow drops at least one Loewy layer, and the layer-2 part of
  `rad U` is `k t`) shows the only route is a SECOND arrow
  `y -> v'`.  A double arrow in a representation-finite special
  biserial algebra is impossible: the two arrows with their
  composites dead or alive always carry a Kronecker band.

Gaps to close before claiming: (g1) the layer bookkeeping for `rho`
(elements versus layer cosets) and for "uniserial pushdowns are
nonzero"; (g2) the cyclic-support sub-case, where `U_w` can exceed
the top line and one composite can genuinely die in `B`, leaving an
asymmetric configuration to exclude by other means.

HOLE FOUND in the `eps_1 = eps_2` case (same night, on rigorizing
g1): besides the second-arrow-to-`v'` route, the submodule generated
by `rho` can reach the socle DIRECTLY through an arrow
`eps': y -> v` with `eps' rho` a nonzero multiple of `e`.  That
route breaks nothing: with `eps' xi_1 = e` and `eps' xi_2 = 0` the
length-two composites through `eps'` die or vanish in `B`, and the
special biserial conditions can all hold.  The distinct-arrows case
and the double-arrow exclusion stand; only this shared-arrow
sub-route is open.

**Decisive test model.**  Quiver `w -> x_1 -> y`, `w -> x_2 -> y`,
`y -> v'`, `y -> v`, `v' -> v`; relations `eps p_2 = eps p_1`,
`eps' p_1 = alpha eps p_1`, `eps' p_2 = 0`, where `p_i` are the two
paths `w => y`.  If this (or a variant) is representation-finite
with `U = P_w` projective-injective, `B = A/soc U` special biserial,
and `P = U/soc U` projective-injective over `B` with two
nonprojective branch quotients, then the residual equality lemma is
FALSE as stated and the equality lift must detour (or the
conjecture itself is threatened at `A`).  If the model always fails
one condition, the failing condition is the missing lemma.  This is
the next computational experiment for the equality strand.

RESOLVED (same night): note
2026-09-01-014458-tower-exclusion-acyclic.md proves the tower
exclusion for acyclic quivers.  The test model (and every
shared-vertex variant) is representation-INFINITE — two independent
branch elements at one vertex make `e_w A e_y` two-dimensional with
scalar side-algebras, non-distributive, hence infinite type by
Jans.  The shared-arrow hole lived entirely in that vacuous case.
The distinct-vertex case dies by the special biserial predecessor
bound at the socle arrow `alpha`.  Gap (g1) is closed; (g2)
(cyclic supports) remains.

## Canonical implications

- The equality strand now has exactly one open local statement: the
  projective-injective tower exclusion above.  Everything else in
  the one-step lift is proved (formulas (3)-(6) of the localization
  note plus Proposition 1 here).
- Candidate route: iterate the rejection at `P` itself (it is again
  nonsimple projective-injective), and compare the two V.5.5 meshes
  of `U` over `A` and `P` over `B`; the second socle layer being
  simple should force one branch quotient of `P` to be the new
  projective of the NEXT rejection step, hence projective after one
  more quotient — a chain argument down the rejection tower.
