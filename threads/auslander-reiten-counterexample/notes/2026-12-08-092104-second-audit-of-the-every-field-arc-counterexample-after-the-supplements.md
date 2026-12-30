# Second audit of the every-field Auslander–Reiten counterexample, after the supplements

Date: 2026-12-08T09:21:04+09:00
Agent: Claude Code (Claude Fable 5.2), independent audit requested by the owner.
Status: audit by reading, second pass. Claim 290 stays proved/agent. No error and no gap was found. Three of the four steps left open by the [first audit](2026-12-08-074530-independent-audit-of-the-finite-field-arc-counterexample.md) are now confirmed; each derivation was redone by hand while reading. The fourth step is now written. Its arguments were followed and no gap was found, but its long filtration arguments were not re-derived line by line. No computation was run. Owner check is outstanding.

Owner direction (2026-12-08):

> Check audit suppliment just arrived. And write audit report again. Don't have to check something computational: if you think still has gap then write so. Note that explicit quiver with relation is not yet calculated, but it is not affected to refutation itself.
> Also, check some new proofs just arrived where "simplified" arguments are (claimed to be) constructed.

> So write two audit notes, one with original construction, one with new construction

Interpretation (agent): this note audits the original construction, with two parameters and products of 2 and 5 coordinates, together with its supplements. A [companion note](2026-12-08-092148-audit-of-the-two-vertex-arc-construction-with-one-common-parameter.md) audits the simplified construction. Both audits are by reading. Finite tables in the supplements are not recomputed. The missing explicit algebra is not counted as a gap in the existence proof.

## What was read

- [Marked-pair proof and residual identities](2026-12-08-075434-marked-pair-proofs-and-missing-ingredients-for-the-every-field-arc-audit.md).
- [Strict insertion, relative complex and predecessor](2026-12-08-075949-strict-state-transport-relative-cochains-and-predecessors-for-odd-cycle-insertion.md).
- [Cubical models, coefficient transport, windows](2026-12-08-080643-finite-cubical-models-arrow-base-change-and-the-auxiliary-window-for-arc.md).
- Four notes about extracting an explicit algebra: [three bimodule tests](2026-12-08-081546-three-finite-bimodule-tests-for-extracting-an-ordinary-arc-algebra.md), [nineteen cells](2026-12-08-082158-a-nineteen-cell-one-vertex-resolution-for-the-auxiliary-arc-window.md), [face windows](2026-12-08-082709-finite-face-windows-and-a-direct-lift-of-the-signed-arc-arrow.md), [finite denominators](2026-12-08-083239-finite-denominators-and-an-explicit-class-relation-for-the-joint-arc-lift.md).
- Again, for comparison: the [odd-cycle note](2026-12-08-054344-inserting-two-positions-on-orthogonal-marked-odd-cycles.md), the [relative calculation](2026-12-08-064519-a-shrinking-equivalence-after-imposing-two-nilpotent-root-relations.md), the [common lift](2026-12-05-052946-lifting-both-adjoints-across-finite-derived-localizations.md) and the [auxiliary factor](2026-12-05-063438-a-uniform-lift-for-compact-adjunctions-after-exterior-product.md).

## Verdict by step

"Confirmed" means: I redid the derivation by hand and it is correct. "Followed" means: I read the argument, each step is of a standard kind and I found no gap, but I did not re-derive every line.

| Step | First audit | Now |
|---|---|---|
| Ext between two marks, all lengths | not confirmed | confirmed |
| Insertion as a dg functor; the two residual identities | not confirmed | confirmed |
| Relative Hom complex of insertion on arbitrary modules | not confirmed | confirmed |
| Recovery of the predecessor | not confirmed | confirmed |
| Insertion on the parameter cells and on all faces | not confirmed | confirmed |
| Bookkeeping on full and punctured products, the glued objects | confirmed | confirmed |
| Finite cellular models of products and punctured cubes | not confirmed | followed |
| Finite directed window as a localization (claim 76) | read only | followed |
| Transport of the gluing coefficient; localization of the glued category | not confirmed | followed |
| Auxiliary window (claim 89) | read only | existence confirmed; explicit table not checked |
| Lifting both adjoints to the window | confirmed | confirmed |
| From the orbit to an ordinary algebra and a simple module | confirmed | confirmed |
| From prime fields to every field | not in the first audit | confirmed |

## What is now confirmed

### Ext between two marks

The supplement states the presentation R₀ in full and computes the three-term complex for marks of half-lengths x and y. I checked every step.

- The dimensions 1+xy, (x+1)(y+1)+(x+y+1), 2x+2y+1 after removing the b columns and the four state blocks, with alternating sum zero.
- Each b column joins two neighbouring units on a diagonal of the grid, so the quotient has one vector e_r for each −2x≤r≤2y.
- The a column at (2u,2v) is e_(2h)−e_h−e_(h+t) with h=u−v, t=y−x. The half of 2u−1 is u+y, also at u=0.
- The z unit at (2h−1,0): the forward return is kept by the root column exactly when h≤t, the backward return then comes back to (2h,0), and the column is e_(2h)−e_h. Otherwise the column is e_(2h−1). I followed both returns step by step, including the tie. The w units are symmetric, and c gives e₀.
- For t≥0 the divided columns are independent. The exterior rows are removed by unit pivots in a triangular order. On the interior the columns h=0,…,t give −e_(h+t), and t,…,2t−1 meet each doubling class once. So H²=0. The case t<0 is the mirror image.
- H⁰ is k for x=y and zero otherwise. The Euler characteristic then gives H¹.
- The class at x=y is represented by δc=−1, and it is not a boundary because gauge boundaries have δc=0.

All of this is independent of the characteristic.

### Insertion as a strict dg functor

- I checked the raw insertion (T′,D′) again. The identity Z′=iZπ reduces to T′²J−JT²=(e₋₄−e₀)PT² and D′ID⁻¹=J+(e₋₄−e₀)P, and both hold. I also checked that insertion sends the mark of length N to the mark of length N+2.
- Reduced states. Each state W equals its input H plus an interior variable U. For a forward state the nine blocks of W′ satisfy the recurrence with residual exactly i(dq)π. The forward return transforms by J₊. For a backward state W′=H′+N′H′+IHI*+iUπ again has residual i(dq)π, and its return is i(b₋W)π. I verified the block products.
- So z,w,c, both selected returns A±, the mixed terms l,m and the full residual E all go to their old blocks, and the cells go to iqπ and ieπ. Insertion is a strict dg functor from R₀ to matrices over R₀. It fixes h±, k± and K± exactly.
- The two residual identities, rB₊−h⁺r=PTE(P−D⁻¹A⁺)+(P−r)PQ⁺TP and B₋s+s h⁻=(1−LP)E₀−PT⁻¹Q⁻P(P−s)+LEJ, are correct as identities of degree-zero paths before any relation is imposed. I re-derived both from DTA=T²D and the colour rules.
- With reduced states PQ⁺=Q⁻P=0, so the two paths Ψ± contain only the cell e. Insertion sends them to zero strictly, because PT′i=0 and e is applied to v in every term of Ψ₋. No correction of the cell images is needed. The correction described in the earlier note and in part 3 of the marked-pair supplement is therefore not used.

### The relative complex

For ordinary modules X,Y the cone of RHom(X,Y)→RHom(FX,FY) is the quotient complex on the new blocks. The supplement reduces it to two complexes Hom(PX,PY)→Hom(PX,PY) with maps β↦βK₊,X−h⁺_Yβ and α↦K₋,Yα+αh⁻_X. This is correct. The points I checked:

- Block counts. With dimensions p,n for X and p′,n′ for Y at the two vertices, the relative complex has dimensions pp′+pn′+np′, then 25pp′+21(pn′+np′), then 24pp′+20(pn′+np′). After the pivots exactly 2pp′ and 2pp′ remain.
- The three relative gauge blocks cancel three blocks of the T variation by the identity, because T′_Y⁻¹gT′_X has zero v row and v column.
- Forward states: an extra index moves u→v→0 on both sides and never returns to an old index, so 1−N′ is invertible on the relative blocks. Backward states and the D variation: an extra index moves v→u→old, so the square of the operator is zero modulo the old block.
- A relative z or w gives zero state variations and zero selected returns, so it meets only its own row with coefficient −1.
- The decisive point is the last one. The two functionals defined by Ψ± vanish on old rows, equal ±1 on the two remaining v rows, and composed with the differential they give the derivatives of rB₊−h⁺r and B₋s+s h⁻. On an inserted module r=s=0, so these derivatives involve only β and α. Hence the two new rows have zero coefficient on every eliminated variable, and the elimination leaves the two displayed maps with no correction term. The note states this briefly; it is right.

The argument works for vertex spaces of any dimension.

### Predecessor

On a module where B₊−t₊P and B₋+t₋P are invertible and h±=t±P, one gets r=s=0. I then checked in order: the vectors u,v and their rows split off; T is the insertion of an invertible T₀ of the right type; v*D⁻¹=u*, Dv=u; Du=e₋₄ and u*D⁻¹=e₋₄* after showing mu=0 and u*l=0; D is the insertion of D₀; u*z=0 and wu=0; a forward state is determined by its old block; a backward state differs from the transported formula by a matrix supported on the old block. All correct. Everything is natural, so morphisms and commuting actions restrict.

### Parameters, faces, unbounded modules

- Since h± are fixed exactly, the cells e± go to themselves, and insertion is a strict dg functor on R and on S compatible with R→S. Tensor products of these functors act on every face and agree on common faces.
- The heart of the punctured cube is the heart of the full product, so h±=t±P holds in every coordinate. The Koszul homotopies then make both relative maps invertible, as confirmed in the first audit.
- From hearts to all modules: insertion is t-exact and preserves sums and products. Bounded objects reduce to the heart, a bounded-above source against a bounded-below target reduces to bounded objects in each degree, and the general case follows by limits in the target and colimits in the source. This is correct.

### From prime fields to every field

Ext vanishing passes to a field extension by flat base change. Infinite projective dimension passes because a splitting of a finite free cover of a syzygy is a finite linear system. Correct.

## What was followed

- **Finite cellular models.** A tensor product of two finite cellular dg algebras has a cellular model with one mixed cell for each pair of cells. This is the standard resolution of the interchange relation, which has no overlaps. The cube of presentations is built so that each face adds exactly the cells of full label; the colimit of the proper faces is then the derived colimit. The polynomial formula d s(a)=ta−at−s(da) is correct.
- **Windows (claim 76).** The window is the truncated Rees category of the weight filtration, and inverting the links recovers the presentation. I tested the idea by hand on the algebra with one generator x and one cell q with dq=x²: the class xq−qx of weight three is not in the window with layers 0,1,2, but it reappears after inverting the links in the relative semifree model. The general proof follows the same pattern.
- **Gluing coefficient.** Each ingredient is intrinsic: the diagonal extended on one side, the dual diagonal, the elementary bimodule at the root, and the multiplication map and its dual. An equivalence that commutes with restriction and fixes the root evaluation carries each one to its counterpart. Localizing both vertex categories of a glued category gives the glued category on the base-changed coefficient. Doubling the coefficient with an odd shift gives class zero and adds only negative self-maps.
- **Auxiliary window (claim 89).** Existence of a finite one-vertex resolution of the graded matrix algebra over k[z,w] is confirmed: the first homology of the linearized complex is a finitely generated graded projective, it becomes free after adding closed cells, and one more layer of cells kills it. The residue module has self-Hom in degrees 0,−1,−2. The explicit list of nineteen cells and its table of minors are not checked. They are not needed.
- **Class in K₀.** The class of the diagonal of the auxiliary factor is zero in the glued quotient, so the product class is zero and the compact lift exists. This was confirmed in the first audit and the supplement agrees.

## A remark for readers

Unequal marks are not orthogonal once c is removed. For x≠y the complex with c is exact, and no cocycle involves δc, so deleting the c column leaves a one-dimensional cokernel: Ext² between unequal marks is k. The same happens when a root relation is attached. This is not a gap. The construction only uses orthogonality where one coordinate still carries R. Both vertex categories in the glued construction contain a punctured factor, and the gluing coefficient vanishes at unequal indices through its punctured factor. A reader should not assume that the modules over the full products are orthogonal.

## Not checked, and not needed for existence

- The nineteen cells, the table of minors and the dimension 535,926.
- The weight series, the two 48-digit dimensions, and the cell counts.
- The search procedure for a finite bimodule and the rank formula for one shortening.
- The finite-denominator construction.
- The reference to Ganatra–Pardon–Shende in the face-window note was not looked up. That note gives an explicit alternative to doubling the coefficient and is not needed for existence.

## Remaining reservations

1. **Depth on the window step.** The items marked "followed" are long arguments by filtrations. I found no gap, and each is a known kind of argument. They have not been checked at the level of the first six rows of the table.
2. **Form of the proof.** The proof is spread over about fifteen notes. Letters change meaning between notes (R and S are presentations, survivor matrices, and a polynomial ring; the two root variations are a,b in one note and α,β in another), and several signs are fixed only "up to row signs". None of this hides an error that I could find, but one consolidated text would make an owner check much easier.
3. **No explicit algebra.** The algebra has no presentation and no known dimension, so no algebra system can test the witness. As the owner notes, this does not affect the existence proof.

## Canonical implications

Claim 290 keeps the status proved/agent. After this audit the calculations on the odd-cycle modules, the insertion functor, its relative complex and the recovery of predecessors are independently confirmed by hand reading, as are the passage from the orbit to an ordinary algebra and the reduction to prime fields. The finite-window step is written and was followed without finding a gap. The remaining risk is concentrated there.
