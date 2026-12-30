# Gendo hosts over trivial-extension bases: the K2 half and the sharpened target

Date: 2026-07-22
Agent: claude
Engine: qpa-rust Python binding (`import qpa`), right modules, GF(2).
Program: `experiments/boundedness-counterexample-claude/selfinjective-base-gendo-sweep-python-qpa.py`.

Setting: the recorded escape hatch of the gendo survey (note
2026-07-22-010144) — 2-simple self-injective bases `B`, hosts
`A = End_B(B ⊕ M)` of rank 3 with 2 projective-injectives, where by
claims 8 and 11 a certified self-orthogonal pair of non-projective
non-injective `A`-modules is a witness.  Base here: `B = T(kK₂)`, the
trivial extension of the Kronecker algebra (symmetric, dim 8).

## 1. The K2 half is closed (measured, no witness)

All 12 indecomposable non-projective `B`-modules of dimension ≤ 3 were
used as generators.  Outcome:

- Simple generators `M0 (1,0)`, `M1 (0,1)`: host-dim 11, SIX certified
  self-orthogonal non-projective non-injective classes — the richest
  certified set of the campaign, and the first time the certified count
  exceeds the host rank (6 > 3).  Zero witness pairs; all 15
  cross-pairs blocked.
- `M8 ≅ Ω(M1)`, `M9 ≅ Ω(M0)` (dv (2,1)/(1,2)): host-dim 15, identical
  blocked profiles after relabeling — syzygy-shifting the generator
  gives a stably equivalent host, so the wall is a stable invariant
  measured twice.
- `M10, M11` (the second τ-row of (1,2)/(2,1) pullbacks): the
  Nakayama-flip mirror of the same wall (profiles mirror-imaged).
- Tube generators `M2..M7` (dv (1,1)): barren hosts, exactly one
  certified class, no pairs.  Consistent with the periodicity lemma
  (Ω-periodic modules are never self-orthogonal; tube-side supply dies).

Structure of the wall on the rich hosts (numbers from the sweep logs;
degrees 1–3 in each direction, direction with early stop = finite pd):

- The blocked graph is a PARTIAL order, no longer total: opposite-side
  τ-translates at stable distance ≥ 3 block in BOTH directions
  (profiles like ab `[0,16,0]` vs ba `[3,0,0]`).  Every previous
  stratum showed a total Ext-order; this is the first partial one.
- The longest one-way-vanishing chain has length exactly 3 = rank,
  matching the codex `boundedness-counterexample` claim-18 boundary
  (nonnegative semiorthogonal sequences never exceed rank; claim-17
  composition would need > rank).
- Opposite-side blocks grow geometrically along τ-distance:
  dims 5 → 16 → 48 (≈ ×3 per step).  Probing deeper into the τ-orbit is
  strictly worse.  This growth also proves the host Ext-dynamics is NOT
  a disguised tame stable-Hom computation (tame growth is linear).
- Homological asymmetry: the τ⁻-side certified classes (e.g.
  `τ⁻¹S₃`) have FINITE projective dimension (pd ≤ 2) with fully
  certified one-way vanishing; the τ⁺ side has infinite pd.  The
  minimal miss on the whole host is a single group
  `Ext²(τ⁺¹S₃, τ⁻¹S₃) = 5`.

## 2. Tube pullbacks over T(K₂): off-diagonal orthogonality is free

Engine-verified (degrees 1–6 through syzygies): the six (1,1)
indecomposables over `T(kK₂)` pair into three tubes (partners `X, ΩX`
with cross-Ext `k` in every degree); modules from DISTINCT tubes have
Ext = 0 in ALL degrees in BOTH directions.  Self-Ext is `k` in every
degree (periodicity).  So tubes supply arbitrarily large mutually
Ext-orthogonal families whose only failure is the diagonal.  (No direct
witness over `B` itself: `B` is self-injective, so that shape is
ARC/TC2-territory by claim 11 — the point is what gendo-fication can do
to the diagonal.)

## 3. The gendo arithmetic lemma (why multi-generator hosts don't help)

For a base with `m` simples and `s` added indecomposable generators,
the host has rank `m + s`, exactly `m` projective-injectives (claim 8),
so a witness needs a clique of `s + 1` certified non-proj-non-inj
classes.  Empirically each added generator contributes ≈ 1 independent
certified class (its own simple's neighborhood; classes from one
generator are mutually blocked).  Need − supply = 1, independent of the
base and of `s`.  Hence the axis reduces to a sharp question:

  find ONE generator `M` whose host certifies TWO mutually orthogonal
  classes.

Multi-tube or tube-plus-transjective generator combinations do not
escape this arithmetic; they were not separately swept.

## 4. Sharpened mechanism to hunt: finite pd truncates the Baer tail

Over `T(B)` with `B` hereditary of infinite type, direct pairs die by
Hom-density: for tame `B`, one-way stable Homs never vanish between
transjectives; for wild `B`, Baer/Kerner give `Hom(X, τ^{-m}Y) ≠ 0` for
all `m ≫ 0`, so all-degree vanishing fails at high syzygy degree even
when low degrees are clean.  BUT a host class of FINITE projective
dimension has only finitely many Ext-conditions.  Wild hereditary
algebras have genuine Hom-vanishing WINDOWS (`Hom(X, τ^m Y) = 0` for
`m` in a finite range) — a finite condition list can land inside a
window.  Target: rank-3 gendo hosts over `T(kK₃)` whose certified sets
contain ≥ 2 finite-pd classes (early-terminating profiles) with
cross-vanishing.  Any such pair is immediately a witness.

Status: trivext-K3 sweep (44 generators of dim ≤ 3) running; results to
be appended to `data/boundedness-counterexample-claude/selfinj-base-gendo-trivext-d3.json`.
