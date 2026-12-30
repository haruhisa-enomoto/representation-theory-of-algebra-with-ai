Date: 2026-08-08T22:42:43+09:00
Agent: Claude (Opus 5)
Type: synthesis
Revised: 2026-08-08T22:57:47+09:00, on owner direction, to subtract the cases
already settled by theory.  The first version reported raw census totals and
one open gentle case; both were misleading.

# Exact status of computational OP verification

## Question

For how many algebras, and in which classes, has

```text
R_Q(A;q) = R_S(A;q)
```

actually been checked by computation, **after removing the cases that a
recorded theorem already settles**?  The thread ledger says only "finite
positive censuses are bounded evidence only", and the claim catalog carried no
entry for the census scope: a former census row was deleted during a
renumbering and never replaced.

No new census was run; the QPA/GAP censuses cannot be rerun under the
2026-07-25 owner directive.  The subtraction itself is a new computation,
`experiments/op-invariance/op_theorem_coverage.py`, with output
`data/op-invariance/op_theorem_coverage.json` and
`results/op-invariance/op_theorem_coverage.md`.

## Headline

No OP counterexample exists in any recorded scope for a representation-finite
algebra.  The four closed string and gentle censuses contain 810 distinct
verified presentations.  Of those, 438 are settled by theory or by
self-oppositeness.  The genuinely new evidence is

```text
372 presentations  =  186 algebras up to opposite,
```

and 183 of those 186 have an oriented cycle or a loop in the quiver, so they
lie outside the representation-directed theorem as well.  Outside the censuses,
the largest genuinely new block is 35 cluster-tilted `E6` quotients.

Almost everything else that was being carried as evidence is theoretically
trivial.  In particular the three selfinjective "adversarial" examples --- the
preprojective algebra of `A_3`, the three-edge Brauer line algebra, and
Asashiba's nonstandard `Lambda(2)` --- are all **self-opposite**, so their OP
equality is automatic and they are not evidence for the conjecture.

## 1. The subtraction

A verified case carries no new evidence when at least one of the following
holds; all are decidable from the bound-quiver presentation.

| filter | reason |
|---|---|
| `A ~= A^op` | OP is trivial |
| `n<=9` | claim 7 |
| Nakayama, that is in- and out-degree at most one | claim 1 |
| in-degree at most one | claim 4 |
| out-degree at most one | claim 4 applied to `A^op`; `R_Q(A^op)=R_S(A^op)` is `R_Q(A^op)=R_Q(A)` |
| `rad^2=0` | claim 2 |
| acyclic with `ADE` underlying tree | claim 6 |
| branch-separated | claim 3 |

Claims 5 and 14 are not decidable from the presentation and are not applied.
Claim 14 is bounded from one side: an oriented cycle in `Q` gives a cycle of
nonzero non-isomorphisms between indecomposable projectives, so a cyclic quiver
is certainly **not** representation-directed.  A residual case with acyclic
quiver is a candidate for claim 14 and is reported separately.

| stratum | verified | residual | up to opposite | cyclic | acyclic |
|---|---:|---:|---:|---:|---:|
| gentle, at most 4 simples | 356 | 224 | 112 | 218 | 6 |
| monomial string, `rad^3=0`, at most 3 simples | 114 | 54 | 27 | 54 | 0 |
| quadratic monomial string | 44 | 12 | 6 | 12 | 0 |
| long-relation monomial string | 485 | 152 | 76 | 152 | 0 |
| union | 810 | 372 | 186 | 366 | 6 |

Filters firing over the union: in-degree at most one 227, out-degree at most
one 227, self-opposite 210, Nakayama 115, `n<=9` 49, branch-separated 21,
`rad^2=0` 16, Dynkin quotient 16 (a case may satisfy several).

The six acyclic residual cases are three opposite pairs of 4-vertex gentle
algebras whose underlying graph is a triangle with one pendant edge, with
`n=12,13,18`.  They are not Dynkin quotients, and they are the only census
cases whose status depends on claim 14.

So the residual is 183 opposite pairs with a cycle or loop plus 3 acyclic
pairs.

## 2. The closed strata are complete

### 2.1 Gentle algebras with at most four simples: complete

`results/systematic_gentle_rank_v{1,2,3,4}_connected_gentle_rank_le4_connected_2026-07-09.md`
and the paired `data/` JSON.  Connected `kQ/I` with quadratic monomial
relations satisfying the gentle condition; the arrow bound `2v` and the
parallel bound `2` are forced by the gentle condition, so the enumeration is
complete for each vertex count.

| simples | presentations | rep-finite | settled |
|---:|---:|---:|---:|
| 1 | 5 | 2 | 2 |
| 2 | 24 | 6 | 6 |
| 3 | 217 | 38 | 38 |
| 4 | 2777 | 311 | 311 |
| total | 3023 | 357 | **357** |

The run was interrupted with `SIGINT` one case short, at `general_m4_01980`
(4 vertices, 7 arrows, 251 certified string modules).  That case is
self-opposite, hence OP holds for it without computation.  The check is in
`op_theorem_coverage.py`; the same routine reproduces the stored
`canonical_key`/`op_canonical_key` verdict on all 310 computed rows.  Therefore
**every representation-finite connected gentle algebra with at most four
simples satisfies OP**, in the stated presentation sense over `GF(2)`.

Largest computed case: 140 indecomposables, 6,395,330,502 closed sets.

### 2.2 Monomial string algebras with `rad^3=0` and at most three simples

Same wrapper, `L=3` variant.  116 representation-finite presentations, 114
verified.  The run stopped at `loewy_m3_00949` and `loewy_m3_00954`, which are
opposite to each other; they are not self-opposite, so exactly **one statement
remains open**, not two.  Both have 158 certified string modules.  The
four-simple layer was never started.

Largest computed case: 70 indecomposables, 1,894,860 closed sets.

### 2.3 Quadratic monomial string algebras, 2026-07-07

`results/systematic_op_census_2026-07-08.md`, triple check
`R_Q(A)=R_Q(A^op)=R_S(A)`: 7 matched with at most 2 vertices and at most 4
arrows, 37 matched with 3 vertices and at most 4 arrows.  One certified case
at 3 vertices and 5 arrows was not attempted.

### 2.4 Long-relation monomial string algebras

Vertices at most 3, arrows at most 3, relation length up to 16, module cap
`n<=48`: 580 certified, 372 completed and matched; the 208 uncompleted were
skipped by the cap, not by a failure.  Separately the 3-vertex 4-arrow length-3
layer has 117 certified with 113 completed; the four remaining have
`n=56,56,63,63`.

The two known non-Peck string algebras with 11 indecomposables and profile
`[1,3,7,13,18,22,21,18,12,7,3,1]` appear here as `long_m3_00106` and
`long_m3_00107` and both satisfy OP: rank asymmetry does not break OP.

## 3. Verifications outside the censuses, after the same subtraction

| scope | cases | new evidence | why |
|---|---:|---|---|
| cyclic Nakayama, `results/cyclic_nakayama_op_sweep_2026-07-07.md` | 35 | none | claim 1 |
| non-hereditary Dynkin branch quotients, `results/nonsb_op_quotient_sweep_2026-07-07.md` and the generated `D_n` family | 14 | none | claim 6 |
| radical-square-zero cycle configurations inside `results/nondynkin_op_sweeps_2026-07-07.md` | 18 | none | claim 2 |
| loop and loop/exit configurations, `results/nonrad2_op_sweep_2026-07-07.md` and the rest of the non-Dynkin sweep | 20 | not reclassified | older JSON format lacks the generator fields |
| incidence algebras of posets, `4<=\|P\|<=6` plus one at `\|P\|=7` | 24 | none | representation-directed, `incidence-op:6`, so claim 14 |
| all 20 basic tilting modules for hereditary `D4` | 20 | none | representation-directed |
| split skew-gentle algebras | 5 | none certified | acyclic quivers, claim 14 candidates |
| cluster-tilted `E6`, multi-socle and principal-path ideal cages | 35 | **yes** | oriented cycles; the two cores have quiver not isomorphic to the opposite quiver and these ideals lie in `rad^2`, so the quiver is unchanged |
| cluster-tilted `E6`, arrow-ideal cage | 45 | unresolved | killing arrows changes the quiver; self-oppositeness not checked per quotient |
| Asashiba nonstandard selfinjective `Lambda(2)`, `(D_6,1/3,1)`, `n=20` | 1 | **none** | self-opposite |
| preprojective algebra of `A_3`, `n=12` | 1 | **none** | self-opposite |
| three-edge Brauer line algebra, `n=12` | 1 | **none** | self-opposite |
| non-split forms over `GF(4)` and `GF(8)`, weighted Galois-orbit profiles | 15 | separate axis | tests a non-algebraically-closed base; self-oppositeness not checked |
| exact `GF(3)` runs: `comm_square`, `sg_line5_sp13` | 2 | separate axis | only odd-characteristic exact runs in the repo |

The three self-opposite selfinjective examples keep a different value.  For the
preprojective algebra of `A_3` there are 147 quotient-closed and 147
submodule-closed subcategories but only 42 closed on both sides, with a
non-palindromic common polynomial.  That shows the two closure systems are far
apart even when OP is forced; it is not evidence that OP holds.

## 4. Counterexample hunting

`results/op-invariance/legal_rejection_targeted_hunt.md` (2026-07-11) is the one
recorded hunt aimed at manufacturing a failure.  It tested 137 exact legal
deletion pairs for a rooted-total or coefficient mismatch across four
deliberately different mechanisms: 119 exposed-path Dynkin quotient bases
(`D5` 12, `D6` 28, `E6` 24, `E7` 55); 4 chiral/binomial mesh algebras; 4 socle
rejections in the Auslander algebra of `kA_4`, 55 indecomposables each; and 6
edge rejections of a chiral Brauer spider.  No mismatch.  This is a
rooted/coefficient test, not a full-profile OP check on each pair, and the
Dynkin part is covered by claim 6.

The externally supplied ChatGPT package
(`results/op-invariance/chatgpt_counterexample_package_audit.md`) reports 613
full-polynomial runs and 196 additional profiles with no failure.  The audit
found retained certificates for only part of that: 300 gentle/string full
polynomials with `7<=n<=18`, all 20 tilted `D4` choices, and rank/corank
profiles for 77 tilted `D5` choices.  The tilted families are
representation-directed and its two headline controls are self-opposite, so the
package's independent contribution is the 300 gentle/string runs, which the
repository's own censuses largely subsume.

## 5. Where OP does fail

- Representation-infinite algebras: refuted at corank two.  For
  `A=k(1 -a-> 2 -b,c-> 3)/(ac)` over every field, `qbar_2(A)=5` and
  `sbar_2(A)=6` (`rep-infinite-op:2`).
- The abstract translation-quiver strengthening TQ-OP has certified
  counterexamples; see claims 22-28.
- Rigid refinements of OP (lattice isomorphism, a permutation of `ind A`, rank
  reversal, palindromy) are refuted; see claim 10 and `trace-top-peck:19`.

None is a counterexample to OP for a representation-finite algebra.

## 6. Defects found in the existing records

1. **Spurious "Mismatches" tables.**  The three quotient-only summaries
   `results/systematic_gentle_rank_v{1,2,3}_*_2026-07-09.md` list every
   completed case under a `## Mismatches` heading, because the summary writer
   selects rows with `S(A)=None` and the quotient-only mode never computes
   `R_S(A)`.  The listed counts equal the rep-finite counts exactly (2, 6, 38).
   The paired JSON has `mismatched: 0` and `op_ok: True` on every row.
2. **Two censuses were interrupted and never summarized.**  The 4-simple gentle
   layer and the 3-simple `rad^3=0` string layer both ended with `status=130`.
   The first is nevertheless complete, by the self-opposite argument above.
3. **`gentle-op:6` cites only the superseded 2026-07-08 census**, understating
   the closed gentle scope.
4. **Self-oppositeness was never subtracted.**  210 of the 810 census cases and
   all three selfinjective showcase examples are self-opposite.  Several
   records present them as strong evidence.

## Canonical implications

- Claim 30 records the exact residual scope after subtraction.
- Every representation-finite connected gentle algebra with at most four
  simples satisfies OP in the recorded sense; this is now a complete stratum,
  not a partial one.
- The ledger line "finite positive censuses are bounded evidence only" stays
  correct and now has an exact referent.
- No theorem changes.  The campaign remains parked and universal graded OP
  remains open.
