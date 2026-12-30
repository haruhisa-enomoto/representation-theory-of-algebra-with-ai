Date: 2026-07-13 08:40 JST
Agent: claude
Type: proof

# The compensation reduction: corank-3 of R_I = C(m,3) + (m−1)E + Λ-defect

Completes the analysis of the D5 compensation (note 2026-07-13-0710).
Notation: m = |P∪I|, partner graph = the bipartite graph of corank-2
special pairs (T-I2″: AR-boundary arrows avoiding P∪I), E = #edges,
d_X / δ_Z its degrees on the outside/boundary sides.

> **LEMMA (binomial collapse).** C(m,2) − C(m−d,2) = dm − C(d+1,2),
> hence Σ_X [C(m,2) − C(m−d_X,2)] = (m−1)E − Σ_X C(d_X,2).
> (Three lines of algebra; C(d+1,2) = C(d,2) + d.)

> **THEOREM (compensation reduction).** For a rep-finite artin algebra
> whose corank-3 strata satisfy the blocking-forest law (row 24; all
> strata proved except the data-dependent chain occurrences):
>
>   [q^{N−3}] R_I = C(m,3) + (m−1)·E + Λ,
>   Λ := #stars − #X-cherries + #chains + #mixed,
>
> where #stars = Σ_Z C(δ_Z,2) (proved = the T1-star census via (⋆)),
> #X-cherries = Σ_X C(d_X,2) (pairs of boundary partners sharing an
> outside module), and #chains/#mixed are the depth-2/mixed-root
> censuses. Since m and E are the corank-1 and corank-2 invariants,
> ORIENTATION-INVARIANCE OF THE CORANK-3 COEFFICIENT IS EQUIVALENT TO
> INVARIANCE OF THE Λ-DEFECT.

D5 verification (both orientations, exact): m = 10, E = 8;
(m−1)E = 72 = T2 + stars at BOTH orientations despite different degree
multisets ({3,1⁵} with 69+3 vs {2,1⁶} with 71+1 — the collapse lemma
in action); chains = 8 = 8; X-cherry and Z-cherry counts coincide at
each orientation (Λ = 0 − 0 + 8 → wait, per the formula: stars −
X-cherries = C(3,2) − C(3,2) = 0 resp. C(2,2)... both multisets equal
per orientation, so the cherry terms cancel and Λ = 8 = #chains both
ways). Total 120 + 72 + 8 = 200 ✓✓.

CONSEQUENCES.
1. The "universal 200" is explained: it decomposes into three
   invariant layers — C(m,3) (corank-1 data), (m−1)E (corank-2 data),
   and the Λ-defect (new at corank 3).
2. The bijection conjecture of note 0710 sharpens to a graph-level
   statement: reflection functors preserve the Λ-defect — on D5 they
   preserve #chains and the cherry BALANCE (d- and δ-multisets swap
   consistently), while freely redistributing the degree multisets
   themselves.
3. In type A the corank-3 coefficient is NOT orientation-invariant
   (135 vs 198 on A5) — and the reduction shows exactly why: already
   m and E differ across A5 orientations (9/6 vs 10/8), so no
   compensation is possible; D-type's rigidity of m and E is what
   makes room for the phenomenon.

## Proposed ledger changes

1. New row (compensation reduction): the theorem above — collapse
   lemma + assembly proved/agent on top of row 24's strata; Λ-defect
   invariance = the remaining conjecture, verified on D5; type-A
   non-invariance explained by m, E variation.
2. Frontier: prove Λ-defect invariance under reflection functors
   (sharp target: chains preserved + cherry balance).
