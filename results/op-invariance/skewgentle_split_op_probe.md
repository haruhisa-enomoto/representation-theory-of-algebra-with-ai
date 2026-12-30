# Skew-gentle split OP probe (new class; GF(2) engine + exact GF(p))

- Scripts: `experiments/op-invariance/skewgentle_split_op_probe.py`
  (rounds 1-2, GF(2) engine),
  `experiments/op-invariance/gfp_exact_op_probe.py` (exact GF(p) core in
  `lib/python/subcat/qpa_closure.py`, tests `subcat/test_qpa_closure.py`).
- Commands:
  `uv run python experiments/op-invariance/skewgentle_split_op_probe.py`
  (`--round2` for the ladder family);
  `uv run python experiments/op-invariance/gfp_exact_op_probe.py`.
- Data: `data/op-invariance/skewgentle_split_op_probe_round1_skewgentle.json`,
  `data/op-invariance/skewgentle_split_op_probe_round2_ladders.json`,
  `data/op-invariance/gfp_exact_op_probe.json`.
- Date: 2026-07-13 (claude, independent OP campaign, session
  `claude-op-independent-20260713`).

## Conventions and class

Right modules; quotient closure = trace of direct sums (Gen criterion);
submodule closure = joint kernel; triple check `profile_Q(A) = profile_S(A)
= profile_Q(A^op)`. Configs are the basic split algebras `kQhat/Ihat` of
skewed-gentle triples via the Labardini-Fragoso–Schroll–Valdivieso recipe
(arXiv:2006.05836 §2.1; special vertices split into ±, gentle relations
lift to binomials at special middles, monomials at ordinary middles).
Design constraints (derived in the script header): interior specials force
their through-relations; connecting words between specials must be blocked
(else symmetric bands: rep-infinite); at least one length-2 path survives
(else rad²-zero, a covered class); data mirror-asymmetric.

These algebras are non-monomial, non-special-biserial, non-incidence, with
non-Dynkin split quivers — outside every proved class (ledger rows 2-6,
5a, DQ, DQ-F) and every recorded census scope (row 19). Rep-finiteness is
certified per-field by AR-knitting termination (no clannish-theory input).

## Round 1 results (GF(2), engine): all OP-match

| config | n | verdict |
|---|---|---|
| sg_line6_sp24_block_tail | 28 | match |
| sg_line6_branch7 | 41 | match |
| sg_line5_sp13 | 23 | match |
| sg_zigzag5_sp2 (incidence control) | 27 | match |
| sg_line7_sp25 | 36 | match |

## Exact GF(p) runs: first odd-characteristic OP verifications in the repo

Anchors: hereditary D4 over GF(3) = reverse Poincaré of W(D4) exactly;
comm_square over GF(2) = engine profiles exactly (independent
implementation cross-validation); every run checks the D-duality identity
`R_S(A) = R_Q(A^op)` internally.

- `comm_square` over GF(3): OP-match (profile equals the GF(2) profile).
- `sg_line5_sp13` over GF(3): OP-match, n = 23; profile equals its GF(2)
  profile (char-free, consistent with the sign-rescaling isomorphism of
  the ± presentation).

## Engine field-scope boundary (incident, recorded as a warning)

A first version patched the engine's GAP field to GF(3) and got garbage
profiles that even violated the D-duality identity — the engine's
downstream linear algebra (bit-packed rows, rust profiler) is GF(2)-only.
Warning now recorded in both scripts and `subcat/qpa_closure.py`. Any
odd-characteristic claim must use the exact GF(p) path.

## Round 2 (ladders): see the round-2 data file

Commutative ladders (2×n grid incidence, Escolar–Hiraoka finite type
n ≤ 4; the 2×4 grid poset has 8 elements, outside the |P| ≤ 6 incidence
habitat of `2026-07-12-0848`) plus non-transitive variants (a square's
commutativity replaced by zero relations — no longer incidence algebras).
CL4 exceeded the engine's default CAP=60 and was rerun with CAP=200.

## Scope

Exactly the configs listed in the data files, over the stated fields.
Positive evidence on a genuinely new class; not a census, not proof input.
