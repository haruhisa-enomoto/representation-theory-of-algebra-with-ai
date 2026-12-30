Date: 2026-07-13 06:45 JST
Agent: claude
Type: proof

# The depth-2 trace lemma; corank-3 consolidated as the blocking-forest theorem

Completes the structure theory of note `2026-07-13-0615`, with one
correction to it. Setting as there; Z projective (dual statements for
injective roots throughout).

## 1. Depth-2 trace lemma (chains characterized)

> **LEMMA (depth-2 exactness).** Let D = {Z, X₂, X₁}, Z projective,
> X₁, X₂ ∉ P∪I, with irr Z → X₂ (so X₂ ∉ Gen(C) by (⋆) and
> monotonicity), E_{X₁} = X₂^m ⊕ Z^k ⊕ E′₁, and assume the generic
> incidences: X₁, X₂ ∤ rad Z, no irr X₁ → X₂ (acyclic chain). Then the
> two-step trace computation is EXACT:
>
>   t_C(X₁) = im φ′₁ + φ_Z((rad Z)^k-part) + φ_{X₂}(V₂^m),
>   V₂ := im φ′₂ + φ_{Z,2}((rad Z)^{m₂}) = t_C(X₂),
>
> and the chain triple counts iff this submodule is proper in X₁.
>
> PROOF. Trace formula at X₂: t_C(X₂) = im φ′₂ + φ_{Z,2}(t_C(Z)^{m₂});
> t_C(Z) = rad Z exactly because every indecomposable summand of rad Z
> lies in C (no X₁, X₂, Z incidences) and includes into Z. Trace
> formula at X₁ expands its D-members: Z contributes rad Z-parts, X₂
> contributes t_C(X₂)^m = V₂^m; no further recursion (acyclicity:
> X₁ ∉ E_{X₂}-relevant positions, and Z's expansion terminated). ∎
>
> Degenerate incidences (X_i | rad Z; mutual irr X₁ ⇄ X₂) replace the
> two-step formula by the least fixed point of the finite monotone
> trace system on submodule lattices — still an explicitly computable
> AR-local criterion; blocked ⟺ lfp proper. (The mutual case requires
> a non-projective 2-cycle, hence τ-period-1 members.)

With this, ALL strata of the corank-3 coefficient are characterized by
explicit AR-local conditions.

## 2. Correction to 0615: T2 chains are not logically excluded

The "lemma candidate" excluding depth-2 chains through an
injective-nonprojective PI-middle was too optimistic: the same depth-2
analysis applies verbatim with X₂ replaced by Z₁ ∈ I∖P (root
Z₂ ∈ P, irr Z₂ → Z₁ a projective-to-injective AR arrow, then
irr Z₁ → X). Nothing forbids this shape; it is merely ABSENT in all
six computed algebras (such P→I arrows with the required proper
fixpoint don't occur there). The T2 stratum therefore reads:
inherited pairs (partner-degree formula) PLUS possible T2-chains
counted by the same depth-2 criterion — zero in all data.

## 3. The consolidated theorem

> **THEOREM (corank-3 blocking-forest law).** For a rep-finite artin
> algebra, [q^{N−3}]R_I counts exactly the triples D with:
> every member of D ∖ (P∪I) is blocked through a BLOCKING FOREST
> inside D — a rooted structure on D whose roots are deleted
> projectives (Gen side) / injectives (Cogen side) and whose edges are
> irreducible maps, with properness of the associated iterated trace
> (depth ≤ 2 here). Stratum statuses:
>   T3 (no outside members): C(|P∪I|,3), PROVED;
>   T2-inherited: partner-degree formula, PROVED (via (⋆));
>   T2-chain and T1-chain: characterized by the depth-2 lemma —
>     criterion PROVED, occurrence data-dependent (0 resp. present);
>   T1-star and T1-mixed-root: PROVED via (⋆) and its dual.
> All 17 T1-triples and all T2-triples across the six computed
> algebras realize the taxonomy with no unexplained cases.

This is the corank-3 analogue of T-I1/T-I2″, at the same level of
explicitness the bh corank program achieved for R_Q — with the
qualitative difference that from corank 3 on, the coefficient is no
longer a single closed formula but a FOREST CENSUS over the AR
boundary, matching the observed onset of orientation-sensitivity at
corank 4 (round-4 data: coranks ≤ 3 universal on D5, corank 4 not).

## Proposed ledger changes

1. Row 24 → consolidated: depth-2 lemma proved; T2-chain shape
   re-admitted (correction to 0615's candidate), zero occurrences in
   data; all strata characterized; statuses per the theorem box.
2. Frontier: D5 forest census (generic irr machinery) to certify the
   universal 200 as a forest count; corank-4 forest depth-3 shapes as
   the expected source of orientation-sensitivity.
