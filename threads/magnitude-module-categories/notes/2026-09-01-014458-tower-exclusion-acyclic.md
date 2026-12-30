# Tower exclusion for acyclic quivers: the equality one-step lemma

Date: 2026-09-01T01:44:58+09:00

Agent: Claude (Fable 5)

## Scope and status

SUPERSEDED IN STRENGTH (same night): note
2026-09-01-015426-tower-exclusion-unconditional.md removes the
acyclicity hypothesis entirely (socle-shift Lemma A replaces Jans
and the purity computation).  This note remains the record of the
discovery path and the model anchors.

The residual lemma of the equality strand (note
2026-09-01-011345-equality-lift-injective-tower.md) is PROVED for
algebras with acyclic quiver.  `proved/agent`, with two computational
anchors (verify_tower_exclusion_models.py, 26/26 checks).  This
supersedes the earlier proof sketch and closes its hole and gap (g1);
gap (g2) (cyclic supports) remains, now with a much smaller surface.

**Theorem.**  Let `A = kQ/I` be a bound quiver algebra with ACYCLIC
quiver, `U` an indecomposable projective-injective right module with
socle `S = ke` (simple, essential), and `B = A/ke` (Drozd–Kirichenko
rejection).  Suppose `P = U/S` is injective over `B` and
`rad_B P / soc_B P` has at least two nonzero direct summands.  Then
`A` is representation-infinite or `B` is not special biserial.

**Corollary (equality one-step, acyclic case).**  In the equality
induction (`A` rep-finite with `chi = n`; `B` special biserial by the
induction hypothesis, since rejection preserves magnitude and rank),
no almost split sequence of `B` violates the BHK one-step criterion
(6).  Hence `A` is special biserial.  Proof: by Proposition 1 and
Corollary 2 of note 2026-09-01-011345 (Butler–Ringel middle bound,
cover-free), the only candidate violator is the V.5.5 mesh of the new
projective `P` with `P` projective-injective over `B` and
`rad_B P / soc_B P` decomposing into two nonzero (necessarily
uniserial, hence indecomposable) summands — exactly the configuration
the Theorem excludes.  ∎

## Setup and notation

Right modules; paths compose left to right.  `U = e_w A` for the top
vertex `w`; its `z`-component is `e_w A e_z`.  Write `v` for the
socle vertex (`e` spans `soc U`, vertex-pure at `v`).  `P`
injective and local (top `S_w`) is indecomposable, so
`soc_B P = k tbar` is simple; let `t` be a lift, `vp` its vertex,
and `T2 = kt + ke` the preimage of `soc_B P` in `rad U` — this is
`soc_2 U`, uniserial of length 2, with `tJ = ke` (nonzero since
`soc U` is essential and `t` is not in it; contained in `soc U`
because `tbar` is in `soc_B P`).  In particular there is an arrow
`alpha` with `t·alpha /= 0`; vertex purity of `t·alpha \in ke`
forces `alpha: vp -> v`.

**Construction of the branches.**  `rad_B P = rad U / ke` and
`rad U / T2 ≅ rad_B P / soc_B P = Y_1 ⊕ Y_2 ⊕ ...` with at least two
nonzero summands.  For `j = 1, 2` pick a simple `S_j ⊆ soc Y_j`,
say `S_j ≅ S_{y_j}` at vertex `y_j`, and let `V_j ⊆ rad U` be the
preimage of `S_j`.  Then:

- `V_j` has length 3, socle `ke` (essentiality), and
  `soc(V_j/ke) ⊆ soc_B P = k tbar`, so `V_j` is uniserial with
  socle series `ke ⊂ T2 ⊂ V_j`.
- `V_1 /= V_2`: their images `S_1, S_2` lie in distinct summands,
  so `S_1 ∩ S_2 = 0`.
- `V_j J = rad V_j = T2`.  Choosing a top generator `xi_j` of
  `V_j`, vertex-pure at `y_j`, we get `xi_j J + ke = T2`, so some
  arrow `eps_j` out of `y_j` has `xi_j eps_j` outside `ke`;
  vertex purity inside `T2 = kt ⊕ ke` forces
  `eps_j: y_j -> vp` and `xi_j eps_j = c_j t` with `c_j /= 0`.
- `y_j /= w`: otherwise `xi_j` is a nonzero element of
  `rad U ∩ e_w A e_w = rad(k e_w) = 0` (acyclicity).

## Proof of the Theorem

**Case 1: `y_1 = y_2 = y`.**  The images of `xi_1, xi_2` in
`rad U / T2` span `S_1 ⊕ S_2`, so `xi_1, xi_2` are linearly
independent in `e_w A e_y` and `dim_k e_w A e_y >= 2`.  Since `Q`
is acyclic and `w /= y`, both `e_w A e_w = k` and `e_y A e_y = k`,
so `e_w A e_y` is a plain vector space as an
`(e_w A e_w, e_y A e_y)`-bimodule and its submodule lattice contains
the modular non-distributive diamond.  By Jans' theorem
(non-distributive algebras have strongly unbounded representation
type; elementary linear-algebra construction, cover-free), `A` is
representation-infinite.

**Case 2: `y_1 /= y_2`.**  Then `eps_1 /= eps_2` (distinct
sources).  For each `j`:

- `eps_j alpha \notin I`, because
  `xi_j (eps_j alpha) = c_j (t alpha) /= 0` in `A`.
- `eps_j alpha \notin I + ke`: it is uniform from `y_j` to `v`
  with `y_j /= w`, and `(I + ke) ∩ e_{y_j} A e_v = I ∩ e_{y_j} A
  e_v` because `e` is uniform from `w` (the ideal `ke` is
  one-dimensional and vertex-homogeneous).

So `eps_1 alpha` and `eps_2 alpha` are both nonzero in `B`: two
distinct arrows into `vp` whose compositions with `alpha` survive.
A special biserial algebra allows at most one arrow `beta` with
`beta·alpha` outside the ideal.  Hence `B` is not special
biserial.  ∎

## Where acyclicity enters

Only twice: `e_w A e_w = k` (gives `y_j /= w`, used in both cases)
and `e_y A e_y = k` (Case 1's scalar side-algebra).  Everything else
is vertex purity and the essential-socle calculus.  Gap (g2) is
therefore exactly: the same two cases when `w` or `y` lies on a
nonzero oriented cycle.  Note the Theorem needs no representation
theory beyond Jans; almost split sequences appear only in the
Corollary through Butler–Ringel.

## Resolution of the shared-arrow hole

The hole recorded the same night in note 2026-09-01-011345 (the
`rho`-submodule reaching the socle through a direct arrow
`y -> v`) lived entirely inside Case 1: a shared arrow forces a
shared source vertex.  Over a representation-finite algebra that case
is vacuous, so the hole needed no patch — the case containing it
collapsed.  The elaborate element chase (predecessor rigidity, the
`rho`-escape analysis) is superseded by the two-line Jans step.

## Computational anchors

`experiments/magnitude-module-categories/verify_tower_exclusion_models.py`
builds the two hand-designed attempts to realize the bad tower over a
special biserial `B` (both put the branch tops at one vertex, the
only shape with any room):

- variant 1 (diamond `w => y` through `x_1, x_2`): keeping `U`
  injective forces the escape relation to the `x_1`-level, which
  keeps `b_1 epsp` alive in `B`: `B` fails special biseriality,
  AND `soc_B P` is 2-dimensional.
- variant 3 (routes through disjoint middle vertices): `B` IS
  special biserial, but the escape path is a second `B`-socle
  element of `P`, so `P` is not injective over `B` — not the bad
  shape.
- BOTH are representation-infinite with QPA reason
  `NonDistributive` — precisely the Theorem's Case 1 diagnosis.

All 26 predicted values reproduced (`ALL OK`, exit 0).

## Canonical implications

- The equality strand's one-step lemma is closed for acyclic quivers,
  cover-free.  The equality half of Conjecture A reduces, along the
  Drozd–Kirichenko rejection induction, to (i) the base of the
  induction and (ii) gap (g2): the same theorem over supports with
  oriented cycles.
- The method (SB predecessor counting at `alpha` + distributivity)
  is purely local to `soc_2 U` and may transfer to the inequality
  strand's boundary-leak configurations, which share the anatomy
  "projective with simple-socle tower" (note
  2026-09-01-005348).
