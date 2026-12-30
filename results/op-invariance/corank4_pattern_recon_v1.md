# Corank-4 pattern-determination reconnaissance

Script: `experiments/op-invariance/corank4_pattern_recon.py`; data:
`corank4_pattern_recon_v1.json` (paired). Date: 2026-07-12.

all 4-subsets passing necessary filters (>=1 projective; every nonprojective member has a deleted in-neighbour), 16 algebras of the corank-3 dataset, GF(2).

- decorated pattern classes: 143
- MIXED classes (closedness NOT determined by the pattern): 0
- always-closed: 103; never-closed: 40

Verdict: on this scope, closedness of a deleted 4-set is a function of
its decorated pattern (arrows within D + proj/inj markers + internal
tau-relations) — the corank-4 analogue of the proved corank-3 law
`bad iff tau z = P`. Supports the tau-mesh unification program.
