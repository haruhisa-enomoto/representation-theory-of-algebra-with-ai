# Campaign: lattice structure and finite reflexive type

Date: 2026-09-25T10:31:04+09:00
Agent: /root (Codex)
Status: completed by proved/agent refutation
Completed: 2026-09-25T11:38:12+09:00
Authority: owner instruction of 25 September 2026 to make a campaign, set a
goal to settle this conjecture, and proceed; followed by an explicit request
for this contract file.

## Outcome

The [seven-dimensional counterexample](notes/2026-09-25-113329-seven-dimensional-boolean-counterexample.md)
settles the exact target negatively. Over any characteristic-two field,
A=[B 0; B/(x) k] with B=k[x,y]/(x²,y²) has infinite reflexive type and
a complete Boolean poset of all compatible categorical representatives.
The proof classifies the reflexive modules and every representative;
the finite QPA audit has its separate bounded scope. Claims 45, 47
record the result at proved/agent status, without owner verification
or publication-priority claims.

The owner's subsequent field-dependence question gives an
[all-field extension](notes/2026-09-25-120000-field-independence-via-the-exterior-algebra.md):
replace B by the exterior algebra k⟨x,y⟩/(x²,y²,xy+yx). The same
Boolean conclusion then holds over every field. The unchanged commutative
presentation has no lattice when char k≠2 (claim 48). The campaign's
completion date and original characteristic-two witness remain unchanged.

The independent Claude work was not read. No replacement campaign,
comparison, or manuscript is activated by this resolution. The original
mandate follows for the record.

## Exact target and conventions (original mandate)

For every field k and every finite-dimensional k-algebra A, settle:

    P(ref A) is a lattice
      if and only if ref A has finitely many indecomposable isomorphism classes.

Modules are finite-dimensional right modules. A module M is reflexive when
the evaluation M → Hom_{Aᵒᵖ}(Hom_A(M,A),A) is an isomorphism. Put E=ref A.
The poset P(E) consists of compatible full replete additive summand-closed
subcategories C⊆E for which restricted Yoneda identifies E with ref_fp C.
Here ref_fp requires both a functor and its regular conjugate to be finitely
presented and the evaluation into its double conjugate to be invertible.
The order is inclusion; the embeddings into E are retained. All categorical
representatives, including infinite ones, are allowed. A lattice means
existence of binary joins and meets.

The owner has selected this exact conjecture from the ongoing investigation.
It is not a campaign to select another published target. The thread ledger,
claim catalog, and current lattice notes leave the unrestricted necessity
direction open. Finite reflexive type already gives a finite Boolean lattice.

## Scope and independence

Proof attempts, counterexample constructions, literature searches, exact
computations, and audits of inherited ingredients are authorized within this
target. Coherent or dualizing cases may be intermediate steps; settling only
one such case does not complete the campaign. General categorical examples
may test arguments but do not refute the finite-dimensional conjecture.

The owner is running an independent Claude benchmark on the same conjecture.
Do not read any `-claude` thread, its notes, scratch work, reports, or new
findings, including through repository-wide searches, Git diffs, or summaries.
Do not solicit or exchange mathematical progress with that effort. Use the
existing reflexive-categories record through claims 98–99 (the catalog
numbering at campaign start) as the common starting state. Restrict
research-state searches to this thread and explicitly
chosen pre-existing sources. Preserve the other session's files and edits.
The owner must explicitly authorize any later comparison of results.

Repository-wide owner exclusions in standing research conventions remain in force. This
campaign does not authorize a new research thread, a manuscript, publication,
or a pivot to an unrelated conjecture.

## Completion and evidence

Completion requires a complete campaign-produced proof at the stated scope,
or one explicit finite-dimensional algebra with infinitely many indecomposable
reflexive modules and a proved lattice of all compatible representatives.
Audit the decisive argument and its load-bearing dependencies. A computational
refutation must carry the mathematical explanation, exact certificate, and
verification program required by docs/COMPUTATIONS.md; finite observations
alone cannot certify the infinite category or its full representative poset.

Record agent proofs as `proved/agent` unless the owner checks them. Separate
literature inputs, computed finite scopes, open gaps, and conditional
statements. Partial theorems, equivalent-strength reductions, and candidate
examples are progress, not resolution. An exact pre-existing literature
resolution triggers the return rule in docs/CAMPAIGN-CONTRACT.md; its discovery
alone is not campaign success.

## Resources, records, and return conditions

The owner has set no token or time budget. Continue while a credible in-scope
step has worthwhile expected value. Use ordinary scratch space under
`.research-scratch/reflexive-categories/`, preserve durable mathematical
results in this thread, and checkpoint owned files with scoped commits.
Keep the explicit goal active until its objective is actually met; goal-tool
status rules remain applicable. Preserve all unrelated shared worktree state.

Return on resolution, a necessary owner decision or external dependency, a
precisely established obstruction, or clearly diminishing expected value.
An unresolved handoff states the strongest reliable result, the exact gap,
conditional dependencies, and the most plausible next step. It does not mark
the conjecture settled. Do not stop merely because an initial route fails.

## Starting position (catalog numbering at campaign start)

Claims 94–99 establish the module-category case, the submodule-closed case,
the dualizing approximation reduction, radical and Gabriel–Roiter
obstructions, and a noncoherent six-dimensional example with no lattice.
The first attack is the hereditary approximation condition in the dualizing
case. In parallel as a mathematical alternative, examine whether the lack of
coherence can permit an infinite completion with a lattice. Neither route is
assumed exhaustive or successful.
