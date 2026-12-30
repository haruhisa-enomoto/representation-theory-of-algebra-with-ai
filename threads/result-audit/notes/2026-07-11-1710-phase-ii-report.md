Date: 2026-07-11 17:10 JST
Agent: codex
Type: handoff

# Result-audit Phase II report

## Outcome

The owner-approved substantive audit Q6--Q12 is complete.  Every selected
theorem survived independent reconstruction.  No selected claim was refuted,
disputed, or left with a proof gap.

| Item | Package | Verdict |
|---|---|---|
| Q6 | exact pretorsion criterion | pass |
| Q7 | pretorsion residual rigidity | pass |
| Q8 | hereditary residual--Cambrian theorem | pass |
| Q9 | meet/join and mixed-circuit package | pass with minor repair |
| Q10 | selected abstract convex-geometry structure theorems | pass with minor repair |
| Q11 | meet-irreducibles, fringe, and convexity invariants | pass with minor repair |
| Q12 | central Fac-shelling/QH-1 bridge | pass with minor repair |

The seven item notes in this directory are the durable proof records.  The
result-audit ledger and every affected home ledger have been updated at the
actual correctness level: independent agent verification, not owner checking.

## Main mathematical conclusions

1. **The pretorsion package is sound.**  The exact criterion reduces to
   `r(X)=r(t(X))` and the comparison `f(t(X))->t(f(X))` being an isomorphism.
   It is field-independent and forces the relative-exact sequence to be the
   canonical torsion sequence.  Residual equality then gives the strict-length
   iteration proving rigidity in the representation-finite case.

2. **The hereditary residual theorem is sound.**  The two BGP reflection
   branches match Reading's Cambrian recursions with the stated right-module,
   sink-first Coxeter, and right-weak-order conventions.  ORT and Reading were
   exact-source matched.

3. **The selected two-geometry representation theory is sound.**  The Nakayama
   meet theorem, mixed-root classification, image-pincer/splitting theorem,
   interaction diamond, relative co-Krein--Milman statement, and Hom-word join
   geometry all reconstruct.  The unconditional arc-poset/Catalan/SYT clauses
   pass; the both-sided strongly-QH interpretation remains outside the verdict.

4. **The selected abstract convex-geometry structure theory is sound.**
   Dependency acyclicity exactly characterizes supersolvability and its
   topological orders; the left-modular straddling criterion, deletion-kernel
   quotient theorem, forcing formula, Boolean and semidistributive dichotomies,
   and canonical join representations all pass.

5. **The trace-bounded meet side is sound.**  Copoints at `x` are exactly the
   classes `K(x,H)` for coatoms `H` of `Lambda_x`; this proves the inherited
   copoint-count theorem as well as the meet-irreducible classification.  The
   canonical fringe intersection and its droppability criterion pass.

6. **The selected convexity invariants are sound.**  Helly is `s`, Radon is
   `s+1`, independence is the maximum down-degree, and convex dimension is the
   width of the copoint poset.  The `D_4` witness genuinely separates
   independence from Helly.

7. **The central QH bridge is sound.**  Fac-shellings are exactly the maximal
   total right rejective chains associated with total orders and hence exactly
   the right-strongly quasi-hereditary total orders on the Auslander algebra.
   Automatic cosemisimplicity is correct.  The Iyama and Tsukamoto inputs were
   exact-source and convention matched.

## Repairs established by the audit

These repairs have already been applied to the relevant ledgers and audit
records.  They have not been applied to frozen or otherwise unauthorized paper
prose.

- In the mixed-root sufficiency proof, choose each maximal kernel to contain
  the other selected socle summands; arbitrary maximal avoidance is
  insufficient.  Qualify `coex(C) != empty` by `C != empty`.
- A dependency cycle obstructs a maximal chain consisting entirely of
  left-modular elements.  It does not in general prove that one entire rank is
  left-modular-free; that stronger rank-gap conclusion is retained only for
  the named examples where it is proved.
- Under the positive-integer Caratheodory convention, use
  `max(1, maximum rooted-circuit stem size)`, or explicitly declare the maximum
  of the empty circuit family to be `1`.
- Attribute the convex-dimension/copoint-width theorem to Edelman--Saks.
  Edelman--Jamison supply the total-order representation and definition.
- QH-1 concerns maximal/saturated total rejective chains attached to total
  orders.  A general total rejective chain may skip several indecomposables;
  it can be refined to a maximal one but need not itself delete one per step.

None of these repairs changes the corresponding principal theorem.

## Literature status

- CFY definitions and pretorsion nonemptiness were matched to arXiv:2511.19223;
  the exact criterion itself is not a CFY theorem, and the located CFY source is
  a preprint.
- ORT and Reading inputs for the hereditary residual theorem are exact-source
  matched.
- Armstrong's min-augmentation/supersolvability theorem is exact-source matched
  to “The Sorting Order on a Coxeter Group,” JCTA 116 (2009), 1285--1305.
- The convex-dimension width theorem is exact-source identified as P. H.
  Edelman and M. E. Saks, “Combinatorial representation and convex dimension of
  convex geometries,” *Order* 5 (1988), 23--32.
- Iyama's quotient-closed/right-rejective Proposition 1.5.2 and Tsukamoto's
  total rejective/right-strong heredity/right-strong QH correspondences are
  exact-source matched.  Tsukamoto's published paper is *Nagoya Mathematical
  Journal* 237 (2020), 10--38.

## Deliberately excluded or still open

The Phase II verdict gives no promotion to the following:

- Q10's unselected Tutte, flip-connectivity, and broader critical-cone claims;
- Q11's support-envelope/exact-structure application beyond dependencies used;
- Q12's projective-injective visibility lemma, unperformed both-sided TG2
  audit, counting/branching/mutation corollaries, and folklore or novelty
  claims;
- any theorem in the conditional or outside layers of the audit map.

Computational-only claims retain their recorded finite scope.  No research
campaign or further audit phase is authorized by this completion.

## Repository handoff

The Phase II item commits are:

```text
040e0d1  Audit exact pretorsion criterion
4304c50  Audit pretorsion residual rigidity
937a4a5  Audit hereditary residual Cambrian theorem
d11345a  Audit meet join mixed circuit package
5b1008f  Audit selected convex geometry theorems
54c8b70  Audit meet irreducibles and convexity invariants
9c57988  Audit the Fac-shelling QH bridge
```

Other working-tree changes visible at handoff belong to concurrent sessions and
were neither modified nor included in these commits.

## Proposed ledger changes

- Mark Phase II complete and return the result-audit thread to `dormant`.
- Leave the closed source threads closed; the audit provenance is already
  recorded in their scoped rows.
- Apply the five prose repairs above only under a separate paper-writing
  instruction.

