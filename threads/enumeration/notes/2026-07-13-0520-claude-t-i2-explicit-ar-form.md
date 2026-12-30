Date: 2026-07-13 05:20 JST
Agent: claude
Type: proof

# T-I2 in closed AR form: the corank-2 coefficient of R_I counts AR arrows at the projective/injective boundary

Addendum to note `2026-07-13-0455`. The trace condition in S_gen is
empirically AUTOMATIC, giving the corank-2 law in fully explicit
AR-combinatorial form — and revealing a convergence with the
bh-campaign's corank invariant a(A).

> **THEOREM T-I2″ (explicit form).** For a rep-finite artin algebra,
>
>   [q^{N−2}] R_I = C(|P∪I|, 2)
>     + #{ {P, X} : irreducible P → X, P projective, X ∉ P∪I }
>     + #{ {J, X} : irreducible X → J, J injective, X ∉ P∪I }
>
> (union of unordered-pair sets). Equivalently: the special pairs are
> exactly the AR-quiver arrows OUT of projectives and INTO injectives
> whose other endpoint avoids P∪I.

STATUS AND PROOF STRUCTURE. By T-I2 (note 0455) the special pairs are
{Z, X} with Z ∈ P (Gen side) or Z ∈ I (Cogen side) and X ∉ P∪I failing
the corresponding half; the trace formula makes Z | E_X necessary
(irreducible Z → X). What remains is the converse ("automaticity"):

  (⋆) X non-projective, irreducible P → X ⟹ X ∉ Gen(ind ∖ {X, P}).

The same condition — pairs {X, P} with ind∖{X,P} quotient-closed —
underlies the bh-campaign's PROVED corank-2 theorem for R_Q
(a_{N−2} = C(s,2) + a(A), a(A) = #(projective → non-projective AR
adjacencies); bh LEDGER row 27, level-2 theorem + independent audit),
whose count being exactly a(A) contains (⋆). Statement here therefore
carries status: proved/agent CONDITIONAL on the bh corank-2
equivalence (cross-thread, audited; independent reproof of (⋆) is the
one outstanding step for unconditional status — reduction already in
place: (⋆) ⟺ im φ′ + φ_P((rad P)^m) ⊊ X for E_X = P^m ⊕ E′, by the
trace formula with t_C(P) ⊆ rad P).

MACHINE VERIFICATION (exact): on all 17 thin censuses (A₃–A₅ all
orientation classes, Nakayama truncations) the predicted pair-set
{AR arrows at the P/I boundary avoiding P∪I} EQUALS the actual
special-pair set — as sets, not just counts (17/17; session
transcript; assertable alongside ri_corank2_check).

CONVERGENCE. For R_Q, bh row 27: a_{N−2} − C(s,2) = a(A). For R_I the
same local objects appear filtered by the boundary condition
"other endpoint ∉ P∪I" and symmetrized (arrows into injectives added).
On hereditary algebras a(A) = |Q_1|, so e.g. linear A_n loses exactly
the arrows P → X with X injective (one: at the sincere corner), giving
#S_gen = n−2 — matching every computed value. The two corank programs
(R_Q at bh, R_I here) are now visibly the same AR-boundary
combinatorics through corank 2; the corank-3 comparison (R_I's
"universal 200" vs bh's corank-3 theorem) is the natural next test of
the parallel.

## Proposed ledger changes

1. Row 22: append T-I2″ (explicit AR form) — proved/agent conditional
   on bh row 27's equivalence (⋆); machine-verified as set equality
   17/17; independent reproof of (⋆) queued.
2. Frontier: reprove (⋆) in-thread (reduction recorded); corank-3 of
   R_I via the blocking principle + bh corank-3 comparison.
