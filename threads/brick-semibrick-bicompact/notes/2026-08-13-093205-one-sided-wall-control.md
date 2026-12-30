# One-sided wall control: the finite-stable theorem needs no separator

Date: 2026-08-13T09:32:05+09:00
Agent: claude (Fable 5)

## Statement

This note strengthens the claim 75 theorem
(`2026-08-13-090837-weak-separation-finite-stable-walls.md`) by
weakening its hypothesis to one side.  Notation as there.

**Theorem (one-sided upgrade).**  Let `(T, F)` be a torsion pair and
`theta in K_0(proj A)_R` with `theta >= 0` on the classes of `T` only
(no condition on `F`).  Then:

1. *(Trichotomy)*  Every `theta`-stable module lies in `T` or in `F`.
2. *(Edge semistability)*  Every `X in T` with `theta([X]) = 0` is
   `theta`-semistable; thus `T intersect theta^perp = T intersect
   W_theta`, and this is a torsion class of `W_theta` whose perp in
   `W_theta` is `F intersect W_theta`.
3. *(Compact-side finiteness)*  If `T = T(M)`, then
   `T intersect W_theta = T_{W_theta}(M_W)` for
   `M_W = M/t_{T_theta}(M)`, and the `theta`-stables lying in `T` are
   exactly the `W_theta`-simple factors of `M_W`: finitely many, at
   most `dim_k M`.

Dually, if `theta <= 0` on the classes of `F` only: stables split into
`T` and `F`, every `Y in F` with `theta([Y]) = 0` is semistable, and if
`T^perp = F(N)` the stables lying in `F` are the finitely many
`W_theta`-simple subobjects of the maximal `W_theta`-submodule `N_W`
of `N`.

## Proof

The claim 75 proofs go through verbatim; one only has to observe where
each inequality was used.

(1)  For a stable `B`, the torsion part `t(B)` lies in `T`, so
`theta(t(B)) >= 0` uses only the `T`-side hypothesis; `t(B) <= B` and
semistability give `theta(t(B)) <= 0`; stability then forces
`t(B) in {0, B}`.

(2)  `X in T` has all factor modules in `T`, so all factors have
`theta >= 0`; with `theta(X) = 0` all submodules have `theta <= 0`,
which is semistability.  For the torsion-pair statement: if `Z in
W_theta` has `Hom(T intersect W, Z) = 0`, its torsion part `t(Z)` has
`theta(t(Z)) >= 0` (it is in `T`) and `theta(t(Z)) <= 0` (submodule of
a semistable), so `t(Z)` is a `W`-subobject lying in `T intersect W`,
hence zero, and `Z in F intersect W`.

(3)  The filtration argument for `B in T = Filt(Gen M)` stable used
only `theta >= 0` on factors (they lie in `T`) and stability of `B`;
likewise the `t_{T_theta}`-killing argument and the top argument.  The
identification `T intersect W = T_W(M_W)` similarly.  QED.

Only the *cogeneration* statement for `F intersect W` genuinely needs
the `F`-side inequality, and dually.  Claim 75's two-sided version is
the conjunction of the two one-sided versions.

## Consequences for the entangled branch

Let `(T, F) = (T(M), F(N))` be bicompact with entangled cones (no
nonzero weak separator).  The upgrade still applies to every supporting
hyperplane of each cone separately:

- For every face of `cone T` with supporting weight `theta`, the part
  of `T` with classes on that face is `T_{W_theta}(M_W)`, a wall
  torsion class compactly generated inside the semistable category,
  and only finitely many `theta`-stables lie in `T`.  The stables in
  `F` at such `theta` are *not* controlled: this is the exact
  asymmetry of the entangled regime.
- Dually at every face of `cone F`.

In rank 2 with `S_1 in T`, `S_2 in F` (the only nontrivial split), the
cones are arcs `[0, alpha]` and `[beta, 90]` of slopes, and
entanglement means `beta < alpha`.  Both extremal rays `alpha` (of
`cone T`) and `beta` (of `cone F`) then lie inside the other cone, so
each edge carries equal-class pairs; at the `alpha`-edge the `T`-side
is wall-controlled and the `F`-side free, at the `beta`-edge the
reverse.

## Sharpened entanglement constraints over `Omega_1`

Over `Omega_1` (claim 77 setting) there are no arrows into vertex `1`,
so for every module `X` the vertex-1 part of its top is all of `X_1`.
Hence any torsion class containing a module with `X_1 != 0` contains
`S_1`.  For a counterexample pair (`S_1 in T` forced by claim 17 since
`S_1 = I(1)`): every `Y in F` has `soc(Y)_1 = 0`, i.e. `b` acts
injectively on `Y_1`, so `dim Y_1 <= dim Y_2`: all `F`-slopes are at
least `1`.  Combined with claim 77: an entangled counterexample over
`Omega_1` has `cone F` inside the slope interval `[1, infinity]` and
`cone T` reaching a maximal slope strictly between `1` and `4`, with
the crossing region `[beta, alpha]` inside slopes `(1, 4)`.

## Canonical implications

- Claim 75 is strengthened in place to the one-sided form; the
  two-sided statement remains as the special case used by claims 76
  and 77.
- The entangled branch now has edge control: on each extremal ray of
  either cone, the owning side is a compactly generated wall torsion
  class with finitely many stables, and the equal-class overlap pairs
  living on that ray pair a wall-controlled side against an
  uncontrolled one.  The next targets are the uncontrolled sides.
