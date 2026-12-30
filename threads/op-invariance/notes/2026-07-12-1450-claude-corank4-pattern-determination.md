Date: 2026-07-12 14:50 JST
Agent: claude
Type: computation

# Corank-4 closedness is pattern-determined (143 classes, 0 mixed) — the unification program's first prediction confirmed

Companion to `2026-07-12-1352-claude-tau-mesh-calculus-program.md` (§3,
"per-level work = characterization only") and
`2026-07-12-1428-claude-kclique-wall-pairing-theorem.md`.

## Statement of the finding

For a deleted 4-set `D ⊆ ind A`, define its **decorated pattern**: the
isomorphism class of (the arrow digraph induced on `D` in `Γ_A`; the
(projective, injective) markers of its members; the internal
τ-relations — for each nonprojective member `w`, whether `τw ∈ D` and
which member it is). Scope: all 4-subsets passing the necessary filters
(at least one projective member; every nonprojective member has a deleted
in-neighbour — both conditions proved necessary by Lemmas A2/A3 + cover
anchoring, which hold for arbitrary `|D|`), over the 16-algebra corank-3
dataset.

**Finding (verified-computationally, exact scope above):** closedness of
the complement is CONSTANT on every decorated pattern class: 143 classes
occur, 103 always-closed, 40 never-closed, 0 mixed. Paired artifacts:
`experiments/op-invariance/corank4_pattern_recon.py`,
`data/op-invariance/corank4_pattern_recon_v1.json` (contains every class
with its verdict and witnesses),
`results/op-invariance/corank4_pattern_recon_v1.md`.

## Why this matters

At corank 3 the analogous statement was the proved badness law
(`bad ⟺ τz = P`, note `2026-07-12-1234-...`). Pattern-determination at
corank 4 is exactly what the τ-mesh unification program predicts: the
non-local trace conditions (defects) resolve into local τ-boundary data
via ladder termination (the unit trick), so the level-k characterization
is finite decorated-pattern combinatorics. Together with Theorem (K) as
the wall-pairing engine, the corank-4 identity should reduce to: (i)
prove the 143-class table (each class's verdict by the A1/A2/unit-trick
machinery, most classes following from a handful of lemmas uniform in the
pattern), (ii) count each class by binomials in local degrees, (iii) pair
the counts side-to-side by (K)-type identities.

## Caveats

- The 16-algebra scope may not realize both verdicts inside a would-be
  mixed class; the corank-3 proof suggests determination is a THEOREM,
  but this note records only the computation.
- The τ-relation decoration is internal to `D`; if a proof attempt at
  corank 4 needs τ²-relations or neighbour-of-neighbour data, the pattern
  notion must be refined — no such need appeared in the data.

## Proposed ledger changes

None without owner instruction. If recorded: a `verified-computationally`
entry under row 29's rank-4/corank-4 frontier: "corank-4 closedness is
decorated-pattern-determined on the 16-algebra scope (143/103/40/0)",
citing this note and the paired artifacts.
