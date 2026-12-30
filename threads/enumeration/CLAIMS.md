# Durable claims: enumeration

## Canonical claim packages

Historical references to “ledger row `<ID>`” mean the claim with that stable ID in this catalog.

### 1. Imported counting inventory

Status: Source-thread statuses: Coxeter/Catalan literature pointers audited in `bh-campaign:7` / `op-conjecture-paper`; equioriented `A_n` Genocchi/Bell/median-Genocchi counts proved, published in `hexagon:2611.00207v1`, and Lean-verified in `PALOMAR-2026-11-14-000015`; `n!` minimal-middle theorem proved (`proved/agent`, Claim 14 / `type-a-pretorsion-combinatorics:11`); inherited censuses verified-computationally (with `|L_Q|=|L_S|` proved for all rep-finite Artin algebras in `op-invariance:31`).

Statement: **Imported counting inventory.** For hereditary Dynkin algebras, `|L_Q|=|W|` with Coxeter Poincare rank polynomial and torsion-pair count `Cat(W)`; for linearly oriented `A_n`, `#PT=|G_{2n+4}|`, `|im phi|=B_{n+1}`, and `|L_I|=A005439(n+1)`. The `n!` minimal-middle count is proved in Claim 14 (`type-a-pretorsion-combinatorics:11`).

Evidence:
- Mandate note, inventory section; bh-campaign ID 7; pretorsion-partner IDs 7--9, 11, 22, 25--26, 28 (numbering of 2026-10-07); image-closed ID 1.

Dependencies: bh-campaign:7, pretorsion-partner:2, pretorsion-partner:9, pretorsion-partner:8, pretorsion-partner:7, pretorsion-partner:26, pretorsion-partner:25, pretorsion-partner:22, type-a-pretorsion-combinatorics:11, pretorsion-partner:11, pretorsion-partner:28, image-closed:1

### 2. Thin census engine

Status: verified-computationally (calibration scope in evidence)

Statement: **Thin census engine.** For thin representation models, `L_Q`, `L_S`, `L_I`, and the PT test reduce to support combinatorics; the reusable engine reproduces more than twenty stored PT/torsion/image/ORT/Catalan values.

Evidence:
- `2026-07-12-2030-claude-thin-engine-spectrum-and-grids.md`; `lib/python/subcat/thinreps.py`; its tests.

Dependencies: none

### 3. Hereditary type-A orientation spectrum

Status: verified-computationally (all isomorphism classes, `2 <= n <= 6`, `GF(2)`)

Statement: **Hereditary type-A orientation spectrum.** Every quiver-isomorphism class through `n=6` was counted over `GF(2)`.  In this scope, linear orientations minimize `#PT` and `|L_I|`, alternating orientations maximize them, `|im phi|` has the opposite extremizers, and the middle orders for `#PT` and `|L_I|` differ.

Evidence:
- `2026-07-12-2030-claude-thin-engine-spectrum-and-grids.md`; `2026-07-12-2055-claude-n6-spectrum-and-colored-involutions.md`; paired `type_a_orientation_spectrum_v1` artifacts.

Dependencies: none

### 4. Nakayama grids

Status: verified-computationally (exact grid scopes stated)

Statement: **Nakayama grids.** Full `#PT`, torsion, `|im phi|`, and `|L_I|` tables were computed for linear `kA_n/rad^l` (`n<=7` for `l<=3`, `n<=6` for all `l`) and cyclic `Lambda(n,k)` (`nk<=20`, plus `(6,2),(6,3)`), together with the stated orientation-by-truncation table.

Evidence:
- `2026-07-12-2030-claude-thin-engine-spectrum-and-grids.md`; paired `nakayama_grid` artifacts.

Dependencies: none

### 5. LQ product laws

Status: proved/agent (unconditional)

Statement: **LQ product laws.** `|L_Q(kA_n/rad^l)|=prod_a(min(n-a+1,l)+1)` and `|L_Q(Lambda(n,k))|=(k+1)^n`, dually for `L_S`.

Evidence:
- `2026-07-12-2045-claude-capped-transfer-theorems.md`, section 0.

Dependencies: none

### 6. Theorem N1 (capped realizability)

Status: proved/agent conditional on PT-row-1; verified-computationally on 1,500,240 `(T,Z)` pairs over eight grid points

Statement: **Theorem N1 (capped realizability).** For `A_{n,l}=kA_n/rad^l`, pretorsion pairs are described by column-closed `Z` containing the capped stopper set `Z_0(T)`; this gives the capped alpha formula, partner box `prod_d(1+c_d)`, sum formula, and pair criterion.  The uncapped criterion is false already at `(n,l)=(3,2)`.

Evidence:
- `2026-07-12-2045-claude-capped-transfer-theorems.md`; paired `nakayama_capped_box_check` artifacts.

Dependencies: pretorsion-partner:2

### 7. Theorems N2/N3 (linear transfer)

Status: proved/agent conditional on ID 6; exact recurrence calculations verified-computationally at `l=2,3,4,5`

Statement: **Theorems N2/N3 (linear transfer).** A `2^l`-state age-set scan exactly evaluates the PT sum and torsion subcount for `A_{n,l}`.  It proves the stated PT recurrences for `l<=5` and the Catalan-coefficient torsion recurrences for `l<=5`; their exact minimal polynomials were checked on forty terms.

Evidence:
- `2026-07-12-2045-claude-capped-transfer-theorems.md`; paired `nakayama_transfer_dp` artifacts.

Dependencies: enumeration:6

### 8. Nakayama torsion literature split (alias C1)

Status: proved/literature (the recurrence statements in the checked source); verified-computationally (table matches, `r<=5`, overlapping `n`); unverified (AIR bridge and transferred torsion interpretation)

Statement: **Nakayama torsion literature split (alias C1).** Asai's linear recurrence and the Gao--Schiffler cyclic recurrence match the transfer recurrences and all overlapping tables.  Identifying their support-tau-tilting counts with this ledger's torsion-class convention uses the standard AIR bridge, but that exact bridge and its conventions have not been source-checked locally.  Adachi's central-binomial result is likewise retained as a pointer, not an audited bridge.

Evidence:
- `references/items/arxiv/2002.02990/source/sigma20-058.tex`, lines 118--140 and 399--462 plus section 5 tables; `2026-07-12-2045-claude-capped-transfer-theorems.md`.

Dependencies: none

### 9. Theorem C (cyclic trace law; former C2)

Status: proved/agent conditional on PT-row-1 and the classical serial decomposition; verified-computationally on 1,756,447 pairs over seven algebras

Statement: **Theorem C (cyclic trace law; former C2).** For `2<=k<=n`, cyclic capped realizability gives the partner box and sum formula, and `#PT(Lambda(n,k))=tr(M_k^n)`, with the analogous torsion trace.  In particular the PT A327765 identity at `k=2` follows.

Evidence:
- `2026-07-12-2125-claude-cyclic-trace-theorem.md`; paired `cyclic_box_check` and `nakayama_transfer_dp` artifacts.

Dependencies: pretorsion-partner:2

### 10. Radical-square-zero companion data

Status: verified-computationally (cyclic scopes stated); **alias:** linear/PT components merged into IDs 9 and 12

Statement: **Radical-square-zero companion data.** The cyclic identities `|im phi(Lambda(n,2))|=L_{2n}-1` (`2<=n<=6`) and `|L_I(Lambda(n,2))|=A206776(n)` (`2<=n<=6`) remain finite computations.  The linear companions and the PT A221731/A327765 identifications are superseded by the proofs in IDs 9 and 12.

Evidence:
- `2026-07-12-2045-claude-capped-transfer-theorems.md`, section 4.

Dependencies: none

### 11. Alternating-image conjecture (alias C3)

Status: open; verified-computationally for `2<=n<=6`

Statement: **Alternating-image conjecture (alias C3).** `|im phi(A_n^alt)|` is conjectured to be A005425, the number of involutions of `[n]` with two-colored fixed points; the one-flip column begins `14,46,172,717` and has no identified model.

Evidence:
- `2026-07-12-2055-claude-n6-spectrum-and-colored-involutions.md`, section 3.

Dependencies: none

### 12. Theorem F (companion laws)

Status: proved/agent at the conditionalities just stated; engine-certified on the scopes in evidence

Statement: **Theorem F (companion laws).** Finite-state constructions prove `|im phi(A_{n,2})|=F_{2n+1}` and the stated order-four law for `A_{n,3}` (both conditional on PT-row-1), and prove unconditionally `|L_I(A_{n,2})|=A104934(n)` and the stated order-four law for `A_{n,3}`.

Evidence:
- `2026-07-12-2310-claude-companion-law-theorems-and-gap-bell.md`; `2026-07-12-2320-claude-f4-bridge-closed.md`; paired `nakayama_image_li_automata` artifacts.

Dependencies: pretorsion-partner:2

### 13. Gap-capped Bell law (alias C4)

Status: proved/agent conditional on PT-row-1

Statement: **Gap-capped Bell law (alias C4).** For every `l`, `|im phi(kA_n/rad^l)|` counts set partitions of `[n+1]` whose consecutive in-block gaps are at most `l`; `l>=n` gives Bell, `l=2` odd Fibonacci, and `l=3` shifted A287275.

Evidence:
- `2026-07-12-2345-claude-capped-t2-uniform-gap-bell.md`; `2026-07-12-2310-claude-companion-law-theorems-and-gap-bell.md`.

Dependencies: pretorsion-partner:2

### 14. Factorial minimal-middle theorem

Status: proved/agent (codex 2026-08-12), conditional on `pretorsion-partner:2,25` for the minimum-middle interpretation; finite crossing-code theorem unconditional

Statement: **Factorial minimal-middle theorem.** For equioriented `kA_n`,
the distinct minimum middles `Z_0(T)` are counted by `n!`.  Every fiber of
the shifted row-prefix crossing code has a canonical coordinatewise maximum;
if `kappa` counts its top coordinates, then the exact enumerator is
`q(q+1)...(q+n-1)`, so the `kappa=k` stratum has unsigned Stirling number
`[n k]`.  An explicit recursive bijection sends the middles to `S_n` and
`kappa` to left-to-right maxima.  Full coordinatewise join closure remains
open but is not needed for the theorem.  The bivariate size/top refinement is
generated by an explicit divided-difference operator; its ordinary size
polynomial is exactly divisible by `(1+q)^floor(n/2)`, with signed
`floor(n/2)!` residual at `q=-1`.

Evidence:
- `2026-07-12-2150-claude-nfact-fiber-structure.md`; `2026-07-13-0005-claude-z0-join-closure-partial-proof.md`.
- `../type-a-pretorsion-combinatorics/notes/2026-08-12-150937-factorial-minimal-middles-stirling-bijection.md`.
- `../type-a-pretorsion-combinatorics/notes/2026-08-12-152657-minimum-middle-rank-operator-half-parity.md`.

Dependencies: pretorsion-partner:2, pretorsion-partner:25

### 15. Theorem R (Nakayama RQ)

Status: proved/agent (unconditional)

Statement: **Theorem R (Nakayama `R_Q`).** For a basic connected Nakayama algebra with Kupisch series `(c_a)`, `L_Q` is a product of chains and `R_Q(A;q)=prod_a[c_a+1]_q`; hence it is palindromic, unimodal, and log-concave.

Evidence:
- `2026-07-13-0100-claude-theorem-r-nakayama-rq.md`; library tests and `li_rank_and_growth_v1`.

Dependencies: none

### 16. Type-D image-closed census

Status: verified-computationally (both `D_4` and all six `D_5` orientation classes, `GF(2)`)

Statement: **Type-D image-closed census.** `|L_I|` and `R_I` were computed for both `D_4` classes and all six `D_5` orientation classes.  In `D_5`, coranks one through three are uniformly `(10,53,200)` while corank four varies (`596,600,604`).

Evidence:
- `2026-07-13-0120-claude-round4-dynkin-d-ri-a087035.md`; `2026-07-13-0150-claude-d5-tree-strings-universal-tails.md`; paired `dynkin_d_li_census_v1` artifacts.

Dependencies: none

### 17. Early RI tables

Status: verified-computationally (table scopes stated); **alias:** corank-one component merged into ID 21

Statement: **Early `R_I` tables.** Hereditary type-A orientations through `n=5` and linear Nakayama algebras through `n=6` were tabulated; all computed `R_I` are unimodal and only Boolean cases are palindromic.  The former corank-one observation is superseded by ID 21.

Evidence:
- `2026-07-13-0120-claude-round4-dynkin-d-ri-a087035.md`; paired `li_rank_and_growth_v1` artifacts.

Dependencies: none

### 18. Cyclic-Nakayama LI maxima model (alias T-I3)

Status: proved/agent (general maxima structure); verified-computationally (formula scopes just stated); open (all-parameter formulas, general degree/period claim, structural A087035 bijection)

Statement: **Cyclic-Nakayama `L_I` maxima model (alias T-I3).** For every `n`, image-closed subcategories of `Lambda(n,k)` are exactly the valid `n^2` column-residue-maxima tuples with full residue columns and the stated gap conditions.  For `n=2`, the proposed A087035 quasi-cubic matches tuple counts at `2<=k<=25` and the honest engine at `2<=k<=9`; for `n=3`, the proposed period-three quintic matches tuple counts at `2<=k<=22` and the honest engine at `2<=k<=6`.  The all-`k` formulas, the asserted general degree/period law, and a permutation bijection are not proved by these finite interpolations.

Evidence:
- `2026-07-13-0320-claude-ri-corank1-and-lambda2k-theorems.md`; `2026-07-13-0735-claude-lambda3k-reduction.md`; `2026-07-13-0810-claude-lambda3k-closed-form.md`; paired `lambda2k_li_formula` artifacts.

Dependencies: none

### 19. Tree-string census

Status: verified-computationally (listed families)

Statement: **Tree-string census.** The recorded star, caterpillar, and `E_6`-shape thin string families satisfy `|L_Q|=|L_S|`; every tested `R_Q` is palindromic except the four-arm gentle crossing.  The extreme-`R_I` observations are superseded by IDs 21--27.

Evidence:
- `2026-07-13-0150-claude-d5-tree-strings-universal-tails.md`; paired `tree_string_census` artifacts.

Dependencies: none

### 20. Complete small gentle-tree census

Status: verified-computationally (complete stated class)

Statement: **Complete small gentle-tree census.** Among all 138 gentle tree algebras on at most five vertices (38 profiles), the four-arm crossing is the unique non-palindromic `R_Q` profile.  In this scope `(tree,#ind)` determines `R_Q`, whereas `R_I` distinguishes relation placement in 10 of 15 comparable classes; `|L_Q|=|L_S|` throughout.

Evidence:
- `2026-07-13-0230-claude-gentle-tree-class-census.md`; paired `gentle_trees_census` artifacts.

Dependencies: none

### 21. Theorem T-I1 (corank one)

Status: proved/agent (unconditional; no field hypothesis)

Statement: **Theorem T-I1 (corank one).** For every representation-finite artin algebra and indecomposable `X`, deleting `X` leaves an image-closed subcategory iff `X` is projective or injective.  Thus `[q^{N-1}]R_I=#(P union I)`; the quotient-closed analogue is `#P`.

Evidence:
- `2026-07-13-0320-claude-ri-corank1-and-lambda2k-theorems.md`, section 1.

Dependencies: none

### 22. Theorem T-I2 (corank two)

Status: proved/agent (unconditional); set equality verified on the 22 recorded censuses

Statement: **Theorem T-I2 (corank two).** `[q^{N-2}]R_I=C(|P union I|,2)+#(S_gen union S_cog)`, where the special pairs are exactly the relevant boundary AR arrows out of projectives and into injectives.  The automaticity lemma `(star)` is proved in-thread.

Evidence:
- `2026-07-13-0545-claude-star-proved-t-i2-unconditional.md`; `2026-07-13-0455-claude-blocking-principle-t-i2-closed.md`; paired `ri_corank2_check` artifacts.

Dependencies: none

### 23. Blocking principle

Status: proved/agent (unconditional for representation-finite artin algebras)

Statement: **Blocking principle.** If a nonprojective deleted module is not generated by the retained category, then a projective envelope of a top constituent must also be deleted; dually for cogeneration.  Hence the complement of every proper image-closed subcategory contains a projective or injective.

Evidence:
- `2026-07-13-0455-claude-blocking-principle-t-i2-closed.md`.

Dependencies: none

### 24. Corank-three blocking forests

Status: proved/agent (blocking-forest taxonomy, depth-two lemma, and stated strata); verified-computationally (recorded census scopes)

Statement: **Corank-three blocking forests.** The corank-three coefficient decomposes into inherited boundary pairs, rooted stars, mixed roots, and depth-two chains; the depth-two trace lemma characterizes the chain stratum.  The taxonomy is exact on all recorded data.

Evidence:
- `2026-07-13-0645-claude-depth2-lemma-corank3-consolidated.md`; `2026-07-13-0710-claude-d5-certification-compensation.md`.

Dependencies: none

### 25. Compensation reduction

Status: proved/agent (reduction and assembly); refuted/verified-computationally (`D_4` invariance claim)

Statement: **Compensation reduction.** With `m=|P union I|`, partner-edge count `E`, and defect `Lambda=#stars-#Xcherries+#chains+#mixed`, `[q^{N-3}]R_I=C(m,3)+(m-1)E+Lambda`.  The former conjecture that `Lambda` is orientation-invariant is refuted by the two `D_4` classes.  Its type-D conclusion is superseded by ID 26, but the general reduction remains active.

Evidence:
- `2026-07-13-0840-claude-compensation-reduction.md`; `2026-07-13-0905-claude-lambda-refutation-d4-d5-dichotomy.md`.

Dependencies: none

### 26. Branched-tree and type-D corank package

Status: proved/agent (branched-tree theorem and the conditional structural implication); verified-computationally / unconditional at the explicitly certified `4<=n<=6` orientations; unverified input for the general `n>=7` scope

Statement: **Branched-tree and type-D corank package.** A hereditary tree algebra has a projective-injective iff its quiver is linearly oriented type `A`; hence type `D_n` has corank one `2n`.  Under loss-vanishing and coincidence-free boundary tau-orbits, the partner graph is two copies of the quiver boundary, corank two is `C(2n,2)+2(n-1)`, and the blocking-forest/degree-square argument gives `[q^{N-3}]R_I=C(2n,3)+4n(n-1)` for every orientation of `D_n`, `n>=5` (also all-in `D_4`).  The orbit hypotheses were directly certified at the recorded `D_4`, all six `D_5`, and four `D_6` orientations, so those computed specializations are unconditional; the advertised general `n>=7` statement still depends on an unsourced AR-orbit bound and coincidence-free refinement.

Evidence:
- `2026-07-13-1500-claude-degree-identity-d-series-law.md`; `2026-07-13-1130-claude-partner-graph-identified-cherry-proved.md`; `2026-07-13-1330-claude-tail-lemma-allin-law-proved.md`.

Dependencies: none

### 27. Corank-four opening

Status: verified-computationally (two stated `D_5` orientations); open (general depth-three formula)

Statement: **Corank-four opening.** At two `D_5` orientations the coefficient decomposes as `604=210+265+116+13+0` and `600=210+280+103+7+0`.  The T1 taxonomy shows the new mechanism: third moments such as `sum C(delta,3)` differ (`1` versus `0`), while depth-three chain redistribution supplies the remaining orientation-sensitive contribution.  Thus second-moment compensation cannot control corank four.

Evidence:
- `2026-07-13-1600-claude-corank4-imperfect-compensation.md`, including the 16:40 addendum.

Dependencies: none
