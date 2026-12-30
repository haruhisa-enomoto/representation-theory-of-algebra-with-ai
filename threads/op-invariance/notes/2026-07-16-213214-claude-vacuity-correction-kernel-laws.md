Date: 2026-07-16T21:32:14+09:00
Agent: claude
Type: correction
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Correction: the "full-gates kernel laws" are vacuously scoped; the
# honest populations are G0+G1 strata

Self-caught during the literature pass.  Notes 211331/211934 and the
first wording of claims 112-113 describe the kernel-structure laws
(rigid semibrick, cover-rigidity, stable-once, perpendicular law,
End-dominance) as "exceptionless at full gates".  Because criterion
exactness held on every tested algebra (claim 111), NO non-closed
subset passes full gates, so there are NO full-gates instances with a
missing quotient in any battery: those statements are vacuously true,
and "every violating instance fails G2" is criterion exactness
restated, not a new dichotomy.

## Corrected statements

1. Honest populations: minimal-missing-quotient kernel instances all
   live in the G0+G1 stratum.  Serial batteries: 2,566 + 852
   instances, ZERO violations (kernels are rigid bricks there even at
   G0+G1).  QPA batteries: 3,660 instances, 3,611 satisfy all laws,
   49 violate at least one (star_tail, lollipop, and similar); the
   lollipop instance violates End-dominance itself.
2. What survives unchanged:
   - E-orthogonality: genuinely exceptionless on the full G0+G1
     population (~85,000 instances) — nonvacuous and strong.
   - The corepresentability theorem (claim 113): gate-free, proved,
     and its 3,988/3,988 verification population is honest.
   - The proof PROGRAM: Gate A = derive (A1) E-orthogonality,
     (A2') perpendicular law, (A3') End-dominance from the FULL gates
     inside the contradiction configuration (assumed gates + missing
     quotient), then chain closure contradicts the Schur gate.
     Deriving properties of a configuration that should turn out
     empty is exactly how the contradiction must run; the batteries
     cannot directly witness that configuration.
   - G2 is still load-bearing for (A2')/(A3') in the precise sense:
     the laws are FALSE on the G0+G1 stratum (49 witnesses), so no
     proof from G0+G1 alone can exist; any derivation must use the
     Schur gate.
3. What is withdrawn: any suggestion that the batteries verified the
   kernel laws "at full gates"; the informative open question is what
   distinguishes the 49 violating G0+G1 instances from the 3,611
   conforming ones (proximity to closure? feasibility structure?),
   and whether the laws can be derived from gates in the
   contradiction configuration.

Claims 112-113 status lines, ACTIVE-universal, and
`results/op-invariance/kernel_semibrick_qpa.md` are corrected in this
synchronization.

## Proposed ledger changes

- Rescope claim 112's verified-computationally clause to the G0+G1
  stratum with the 49-violation count; keep the refutations and the
  proved conditional package; keep claim 113 as is (already honest).
