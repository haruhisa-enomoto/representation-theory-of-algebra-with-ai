Date: 2026-07-13 06:15 JST
Agent: claude
Type: correction

# Correction: unrestricted BDB is FALSE (disjoint-union convolution); the conjecture must be stated per connected component

Corrects `2026-07-13-0555-claude-boundary-determines-bulk.md`. The
Conjecture BDB stated there (for A0-A4 translation quivers, profile
agreement at ranks ≤ 3 and coranks ≤ 4 forces full agreement) is FALSE as
stated, by a construction I should have checked before filing: ladder
profiles are multiplicative over disjoint unions, disjoint unions of
axiom-quivers are axiom-quivers, and for specimens `Γ_i, Γ_j` with matched
extreme-coefficient excesses the pair `Γ_i ⊔ Γ_j^op` has difference
`e·B* − f·A*` with tunable vanishing boundary. Among the 68 recorded
specimens alone there are 20 middle-only pairs; e.g. `s101t1598 ⊔
s404t268^op` (n = 25) agrees at ranks ≤ 5 and coranks ≤ 4 with difference
`[0,0,0,0,0,0,2,24,133,455,1081,1897,2546,2663,2187,1407,700,262,70,12,1,0,0,0,0,0]`.
Verification: pure polynomial arithmetic on the committed profile data
(script in session scratch; reproducible from the seed data files in one
line of convolution).

## Standing state after the correction

1. The empirical law survives restated: **no CONNECTED axiom-satisfying
   quiver with middle-only asymmetry has been found** (the 68 specimens
   all touch extreme coefficients). For OP the connected statement is the
   right one anyway: blocks of an algebra are the components of `Γ_A` and
   OP reduces to blocks; profiles multiply on both sides.
2. **Conjecture BDB-c (connected form):** for CONNECTED A0-A4 translation
   quivers, agreement at ranks ≤ 3 and coranks ≤ 4 implies full
   agreement. Status: open; the convolution trick does not apply, but it
   supplies a sharper adversarial instrument — bridged specimen pairs
   (minimal inj→proj connecting arrows preserve the mesh axioms) — whose
   first tests are running. If tuned bridges also produce middle-only
   connected specimens, then no fixed-depth boundary hypothesis suffices
   and the realizability input for the middle coefficients is structural
   (hammock tier), not boundary-count-level.
3. The realizability-boundary findings of the 0520 note are unaffected
   (they concern axiom insufficiency, not BDB).

## Proposed ledger changes

If the previous note's proposed row is recorded, replace its BDB clause
by: "unrestricted BDB refuted by disjoint-union convolution (20 pairs
from committed specimen data); connected form BDB-c open; bridged-pair
adversarial instrument in place."
