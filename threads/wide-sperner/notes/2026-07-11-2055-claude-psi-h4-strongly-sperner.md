Date: 2026-07-11 20:55 JST
Agent: claude
Type: computation

# Ψ(H₄) is strongly Sperner (exact Greene–Kleitman verdict, certified)

Result: the shard intersection order Ψ(H₄) (= core label order of the weak
order of H₄; 14400 elements, Whitney (1, 2636, 9126, 2636, 1)) is STRONGLY
SPERNER, with exact saturation at every k:

    d_k = 9126, 11762, 14398, 14399, 14400   (k = 1..5)
        = cumulative sums of the sorted Whitney vector.

Given known rank symmetry + unimodality, Ψ(H₄) is therefore Peck.

Method: weak order built exactly (Q(√5) arithmetic); shard order via the
owner's κ-order description (Enomoto arXiv:2201.00595 — x ⪯ y ⟺ x ≤ y and
κ̄(x) ≥ κ̄(y)); 57,770 κ-order cover relations; d_k by min-cost flow
(Greene–Kleitman/Frank). Every d_k carries a SELF-CONTAINED certificate,
re-verified independently of the flow code: an explicit disjoint chain
family (2636 chains at k=1,2) proving d_k ≤ m − Σ(|C|−k), plus the k
largest rank levels proving d_k ≥ the bound.

Artifacts: experiments/wide-sperner/shard_strong_sperner.py;
data/wide-sperner/shard_strong_sperner_h4.json;
results/wide-sperner/shard_strong_sperner_h4.md. Runtime 354.5 s.

Context: SBD existence for Ψ(H₄) was UNDECIDED (ledger row 4: ILP timeout
96,868 binaries/1800 s; backtracker failed 40 seeds); the 2026-07-11
literature sweep found NO published Sperner-type result for any Ψ(W) beyond
Petersen's type-A SBD, and H₄ is historically where uniform methods fail
(Stanley 1980 left H₄ parabolic Bruhat quotients unresolved; Mühle 2017
could not establish SCD for NC(H₄)). Under the campaign's rep-finite scope
(owner correction 2026-07-11 ~20:20) Ψ(H₄) is battery/stress data, not
target-class: this closes the most plausible poset-level counterexample
hope and completes the strongly-Sperner picture for all finite Coxeter
shard orders of rank ≤ 4 (B₃, H₃, D₄, B₄, F₄ re-verified this session by
the same method — controls file). SBD existence for Ψ(H₄) remains open
(strongly Sperner does not imply SBD).

## Proposed ledger changes

- Row 4: append — "Ψ(H₄): strongly Sperner VERIFIED (exact d_k saturation,
  certified chain families; 2026-07-11 campaign note); SBD existence still
  undecided." Status verified-computationally (scope: full 14400-element
  poset, min-cost-flow d_k with independently re-verified certificates).
- Frontier item 6 (Ψ(H₄) SBD + all-Coxeter conjecture): update — the
  Sperner-level question for rank ≤ 4 shard orders is now settled
  affirmatively; remaining open there: SBD for H₄, and rank ≥ 5 / E-types.
