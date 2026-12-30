Date: 2026-07-13 (sequence ID 0005; wall clock 2026-07-12 ~20:50 JST)
Agent: claude
Type: proof

# Species laws consolidated: sharp constants, proof inventory, and the paper skeleton for the extreme-level combinatorics of L_Q

Consolidates notes 2000/2050/2135/2358 and batteries v1–v2
(`results/bh-campaign/extended_mesh_battery_v2.md`). Conventions of note
1910. All chain counts are in transport coordinates `(P, u, m)`.

## 1. The species laws — final form and status

For `u` a noninjective indecomposable summand of `rad P`:

**(L1) Transport bijection** — chains `(P; y→z)` ↔ triples `(P,u,m)`;
`m = P` stratum = `B` exactly. PROVED (note 2000 §1–2).

**(L2) Theorem PP** — `Ch_pp ≤ Σ_y C(d_y,2) + Σ_x C(in_x,2)`.
PROVED (note 2050 §1); equality on 20 of 21 certified rep-finite algebras
(crossing the exception); the r_u = 3 stress case d4_sink is exact.

**(L3) Branch law, local species** — for `u` LOCAL:
`#internal chains at (P,u) of epi type ≤ ℓ(top(rad u))`
(= the number of branches of `u`; 0 for simple `u`).
- PROVED when `u` is projective, for ALL internal chains at `(P,u)`:
  by mesh, internal `m` at projective `u` satisfy `τm | rad u`, and the
  number of noninjective summand classes of `rad u` is
  `≤ ℓ(top rad u)` by the radical-summand bound (note 1910 Lemma 1
  applied to `u`).
- RESIDUE: `u` local nonprojective (all battery instances comply:
  kx4/kx5, nak2c3/2c4/3c4/3c5, A4_line, lollipop_dual, crossing).

**(L4) W-injection** — the uniserials
`W = [S_{x(P)}/S_{top u}/S_l]`, `S_l | top(rad u)`, exist unconditionally
as explicit quotients of `P`, and the assignment
`(P, u, branch l) ↦ W` is injective across all `(P,u)` (disjoint-top
principle twice). Hence `U_3 ≥ Σ_{(P,u): u local} ℓ(top rad u)`.
PROVED (notes 2135 §3, 2358 §2). With (L3) this gives
`#(local epi chains) ≤ U_3`, complete except the (L3) residue.

**(L5) Non-local law** — for `u` NON-local:
`#internal chains at (P,u) ≤ ℓ(top u)`.
CONJECTURE, now with the constant PINNED: diamond3 (poset `0<1,2,3<4`,
n = 22) has a non-local `u` with `ℓ(top u) = 3` carrying EXACTLY 3
chains — so the previously conjectured `2(ℓ−1)` is not sharp (they agree
at `ℓ = 2`, the only previously available case; 6/6 instances match
`ℓ(top u)`). Since `ℓ ≤ 2(ℓ−1)` for `ℓ ≥ 2`, either form funds the
assembly.

**(L6) Ext-forcing, mono species** — a mono internal chain at a SIMPLE
`u = S_l` forces a quiver arrow `j → l` for some composition factor
`S_j` of `m/u`: `m/u` is indecomposable (cokernel of an irreducible
mono), the extension `0→S_l→m→m/u→0` is non-split, and
`Ext¹(m/u, S_l) ≠ 0` descends to a composition factor by induction on
length. PROVED; the in-pair `{x(P)→l, j→l}` is genuine iff `j ≠ x(P)`
(RESIDUE: exclude or budget the degenerate case, plus no-double-booking
against (L2)'s in-pair usage). Mono chains at nonsimple local `u` exist
(v2_bislack3) and need the same treatment.

**Refuted along the way** (certified): sharp (†) (note 1950); global
INT-law and the epi↔U_3 dichotomy (note 2135, v2_bislack); "≤ 1 chain
per local (P,u)" (note 2358, hereditary D4); `2(ℓ−1)` as sharp constant
and "v ≤ 2 ⟹ a₃ = a_{n−3}" (battery v2: diamond3, v2_bislack3 with
Δ₃ = 1).

## 2. Assembly status (BH at level 3)

`Δ₃ = (|Q₁|−a(A))(v−1) + [ΣC(out,2) − ΣC(d(P),2)] + dyp + inp + U₃ + B −
Ch` (exact, machine-verified 26/26). Given (L2) + (L3 incl. residue) +
(L4) + (L5) + (L6 incl. booking): every chain is funded, using
`Σ_{u nonlocal} ℓ(top u) ≤ 2·slack ≤ slack·(v−1)` for `v ≥ 3`. So:

> BH at level 3 for `v ≥ 3` is reduced to THREE precise residues:
> (R1) branch law at local nonprojective `u`;
> (R2) the non-local bound (either constant);
> (R3) mono-species booking (degenerate `j = x(P)` + disjointness from
> Theorem PP's in-pairs, + nonsimple mono).
> `v = 1` is proved; `v = 2` is genuinely strict (Δ₃ = 1 occurs) and
> needs its own argument.

## 3. Paper skeleton (per owner goal; TeX out of scope)

Working title: *Extreme levels of the lattice of quotient-closed
subcategories: exact identities, bottom-heaviness, and the boundary with
abstract convex geometries.*

Proved core (this program): Theorem BH2 with equality characterization
and the palindromy obstruction; the chain-transport bijection with the
bad-chain identification; Theorem PP; W-existence/injection and the
projective-u branch law; the Ext-forcing lemma; the v = 1 chain law; the
trivial half of the cyclotomic law; the exact Δ₃ identity. Imported
audited inputs: bottom-ranks ≤ 3, corank ≤ 3 formulas (op-invariance).

Counterexample sections (all certified with re-verification scripts):
abstract convex geometries fail U, BH (known) and strongly Sperner (new
here), with exact minimality — ground set 5, minimal distributive
witness `J(bowtie ⊔ pt)`, 13-element non-distributive record; the
five refuted intermediate laws of §1 as scope-sharpeners.

Evidence sections: 26 mesh-certified algebras; 278/278 cyclotomic law
with the Mahler-measure reformulation; 510-geometry abstract census.

To finish for publishability: (R1)–(R3) of §2 (or publish BH₂ + the
abstract boundary alone — already self-contained); the v = 2 case;
exact literature for the distributive non-Sperner example (Engel) and
for `a_{n−2}`-type coefficient results; a worked-example section
(comm_square, hereditary D4 both orientations, diamond3 are the
narrative examples).

## Proposed ledger changes

None without owner instruction. If recorded: rows for (L1)–(L6) at the
statuses of §1; the assembly reduction of §2 as the standing frontier;
the refutation list of §1; and the §3 skeleton as the program's
consolidation record.
