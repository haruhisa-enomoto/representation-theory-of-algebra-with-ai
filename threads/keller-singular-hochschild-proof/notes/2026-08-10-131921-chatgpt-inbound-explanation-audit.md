# Audit and migration of the ChatGPT Keller-conjecture explanation

Date: 2026-08-10T13:19:21+09:00
Agent: codex
Thread: keller-singular-hochschild-proof
Status: inbound audit and canonical clarification

## Provenance and disposition

The owner supplied a Japanese ChatGPT explanation of Keller's singular
Hochschild conjecture.  It is preserved as correspondence at
`chatgpt-keller-conj`, with
its response body unchanged.  The response is not proof evidence.  This note
absorbs only its source-checked terminology, useful background, and the
correction needed to reconcile its literature-era verdict with the current
repository proof.

## The strong/weak distinction

Put

```text
X_A = C_sg(A,A),
Y_A = C(S_dg(A),S_dg(A)).
```

For this thread, the two forms are:

- **Weak form:** `X_A` and `Y_A` are abstractly isomorphic in
  `Ho(B_infinity)`.  No identification of the induced cohomology isomorphism
  is required.
- **Strong form:** such an isomorphism induces Keller's already specified
  canonical graded-algebra comparison
  `Phi:HH_sg^*(A,A)->HH^*(S_dg(A),S_dg(A))`.

This is not merely terminology invented by the inbound response.  Keller's
arXiv:1809.05121v10, TeX lines 322--376, first constructs `Phi`, proves it
invertible under smoothness, and then conjectures that **the morphism `Phi`**
lifts to `Ho(B_infinity)`.  Thus Keller's own formulation is the strong form.
Chen--Li--Wang, arXiv:2007.06895v3, TeX lines 3083--3099, explicitly formulate
an abstract existence conjecture, call the canonical lift a stronger version,
and state that they treat only the weaker version.

## What the inbound gets right

The following load-bearing parts agree with the checked sources.

1. Keller proves a canonical graded-algebra map and its invertibility when the
   bounded dg derived category is smooth.  For a finite-dimensional algebra
   over a field, separability of `A/rad(A)` supplies that smoothness.  See
   arXiv:1809.05121v10, TeX lines 322--345.
2. A finite nonseparable field extension gives a genuine failure of the
   graded comparison without the smoothness hypothesis: the dg singularity
   category is zero, while `HH_sg^0(A,A)` is nonzero.  See the same source,
   TeX lines 354--368.
3. Wang's singular Hochschild cochain complex carries the relevant
   `B_infinity` structure.  See arXiv:1801.07990v1, TeX lines 186--229, and
   Keller's summary at arXiv:1809.05121v10, TeX lines 280--303.
4. Chen--Li--Wang prove the weak form for radical-square-zero algebras and,
   through their invariance results, for gentle and Gorenstein quadratic
   monomial algebras.  Their exact weak/strong caveat is essential; see
   arXiv:2007.06895v3, TeX lines 3094--3099 and 3135--3179.  Xiao-Wu Chen's
   report in *Oberwolfach Reports* 20/2024, pp. 1101--1104 (especially
   p. 1103), likewise says that it treats only the weak version.
5. The 2026 singular-Hochschild **homology** results are logically separate
   from the cohomological `B_infinity` conjecture.  The symmetric-algebra
   theorem and Frobenius counterexamples are stated in Yu Wang--Xiaozhuan
   Liang, arXiv:2606.11641v1, TeX lines 243--263 and 766--785.

The pedagogical explanation of dg categories, brace operations, and why the
chain-level assertion is stronger than a graded-algebra comparison is broadly
sound.  It is background rather than a new theorem and need not be duplicated
in the canonical ledger.

## Corrections and qualifications

### 1. The final open-status verdict is stale here

The inbound concludes that both forms remain open for general
finite-dimensional algebras.  That accurately describes the cited literature
boundary, but it does not incorporate the later proof in this repository.
Claim 1 of this thread is a `proved/agent` proof of the **strong** form for
every finite-dimensional algebra over a field with separable semisimple
quotient.  The weak form follows immediately at the same scope.  The current
answer is therefore not "weak only."

This is an agent proof, not a literature theorem and not owner-checked.  The
second proof audit found no error but identifies three sketch-level places for
owner checking: the claim-4 canonical-action bridge, claim 5's naturality
descent, and undisplayed signs in claim 6.  See
[`2026-08-10 audit`](2026-08-10-124434-audit-of-completed-proof.md).

### 2. Scope must accompany the word "proved"

The repository proof resolves the exact project target

```text
A is finite-dimensional over a field, with A/rad(A) separable over the field.
```

It does not claim Keller's broader smooth noetherian scope over a general
finite-global-dimension ground ring.  Consequently:

```text
finite-dimensional separable-quotient strong form: proved/agent;
same-scope weak form:                              proved/agent (a consequence);
broader smooth noetherian strong form:             not resolved by this thread.
```

### 3. One bibliography marker is insufficient

The inbound groups skew-gentle and quadratic-monomial cases under its
reference `[5]`, arXiv:2009.09356.  That paper constructs singular
equivalences for quadratic monomial algebras; it is not the source for the
skew-gentle assertion.  The skew-gentle source is Yiping Chen,
*A Characteristic free approach to skew-gentle algebras*,
arXiv:2212.06467v2.  The inbound also leaves the conditions on its
non-Gorenstein quadratic-monomial cases unstated.  Neither item is imported as
an exact canonical claim here.

### 4. The transcript is not a reusable formula source

Several TeX expressions were damaged in transit (`Ext*{A^e}`, `D*{sg}`, a
brace commutator rendered as a Markdown heading, and semicolons replacing
relation symbols).  Their intended mathematics is usually recoverable from
context, but the transcript should not be cited for exact notation or signs.

## Canonical implications

- The ledger now states explicitly that claim 1 proves the strong
  canonical-map form at the finite-dimensional separable-quotient scope, so
  the present result is not mistaken for Chen--Li--Wang's weak existence form.
- No claim-catalog change is needed: claim 1 already has the exact strong
  statement and evidence status.
- The broader smooth noetherian version remains outside what this thread has
  proved.
