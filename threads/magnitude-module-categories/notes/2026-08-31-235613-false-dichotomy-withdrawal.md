# The false arm-sequence dichotomy: withdrawal of the (NS) case collapse

Date: 2026-08-31T23:56:13+09:00

Agent: Claude (Fable 5)

## Scope and status

Tonight's probe refuted Claim 90's Lemma 2 directly, and tracing the
failure exposed a false lemma used as a positive tool in several of
this session's proofs: an "ARS V.5.6 dichotomy" applied to exact
sequences that are not almost split.  This note states the
counterexamples, delimits exactly which results are withdrawn and
which stand, and records the corrected status of the `(NS)` program.

## 1. The false dichotomy

Several proofs invoked, for an irreducible monomorphism
`f: A -> B` with cokernel sequence `zeta: 0 -> A -> B -> C -> 0`
(NOT almost split), one of:

```text
(kernel side)    every v: A -> R    satisfies v = u f  or  f = w v;
(quotient side)  every h: V -> C    satisfies h = q t  or  q = h s,
```

`q: B -> C` the quotient.  The kernel-side form is FALSE by an
elementary argument: let `v` be any irreducible map out of `A`
inequivalent to `f` (present whenever `A` has two arrows out).  Then
`v = u f` with `u` necessarily non-invertible puts the irreducible
`v` in `rad^2`, and `f = w v` likewise puts `f` in `rad^2`.  Both
branches are impossible, so neither factorization exists.

AUDIT RESOLVED (same night, later): the quotient-side form IS a
theorem — for `f` an irreducible monomorphism, every map into
`coker(f)` lifts through the quotient or the quotient factors
through it (pullback proof) — and Claims 72, 74, and 75 use exactly
that form, so the escape-forest foundation is sound and the audit
flag is lifted.  Only the kernel-side crossover above is false, and
only the two proofs that used it stay withdrawn.  The lift/factor
case enumeration of the reduction note is restored.  See
[`2026-09-01-004429-dichotomy-audit-resolution.md`](2026-09-01-004429-dichotomy-audit-resolution.md).

## 2. Direct computational refutation of Claim 90's Lemma 2

For every leaking port in the seven-point stratum, the probe checked
whether the leaking quotient (mono side) or kernel inclusion (epi
side) is an arrow of the AR quiver:

```text
poset7:  224 leaking ports, q irreducible in 0 cases
         (112 mono, 112 epi, all False).
```

All four two-leak witnesses (incidence 6 and poset7) likewise have
non-irreducible quotients.  So "leaking quotients are irreducible" is
maximally false in scope; a leaking port's quotient NEVER lands as an
arrow there.

## 3. What is withdrawn

- **Claim 90, entirely.**  Lemma 2 (irreducibility) is refuted by
  Section 2; Theorem 3 was already refuted by the two-leak witnesses;
  and the "surviving fragment" (same-charge exclusion) relied on
  Lemma 2, so it is not proved HERE — but it holds anyway, by
  counting minima of one total order: see
  [`2026-09-01-001106-same-charge-exclusion-trivial.md`](2026-09-01-001106-same-charge-exclusion-trivial.md).
- **The `(NS)` case collapse.**  Proposition 1 of the case-collapse
  note (case (ii) forces `q` irreducible) used the kernel-side
  dichotomy in both branches; Theorem 2 and Corollary 3 of the
  single-stack note (q irreducible always; `(NS)` open only at the
  length-two stack) used it and the unproven quotient-side
  enumeration.  `(NS)` is again open at every configuration, not just
  the doubly monochromatic stack.  The stack remains ONE candidate
  failure mode, and the stability table and mesh-propagation lemmas
  of the single-stack note remain valid as conditional statements
  about that configuration.
- **The case enumeration in the reduction note** (arms fall into
  lift/factor cases (i)/(ii)): RESTORED by the audit-resolution
  note's Theorem 1 — the enumeration is exhaustive; Lemma 6 (escape
  square) is conditional on case (i) occurring, as before.

## 4. What stands

- Claim 88 (forest sink and leak classification): census-verified,
  proof independent of the false dichotomy.
- Claim 89's core: `(NS)` implies the per-mesh leak bound `2 - s`;
  with Claim 88's role restriction this is the count of leak-capable
  arms.  The unconditional Lemma 4 (no projective factoring) used the
  Ext-pairing argument, not the dichotomy.
- Claim 91 (cross-column monicity, sibling rigidity, rebuilt audit):
  exact-sequence algebra, Claim 75's census-verified statement, and
  length counts only.  In residue `(A)`, the annotation "pairwise
  non-isomorphic charges" weakens to "charges not known equal": the
  same-charge exclusion is now open, so `(A)` includes the
  same-charge case.
- The refutation records themselves (two-leak witnesses; this note).

## Canonical implications

- `(L1)` reverts from "exclude the stack" to "prove `(NS)`", with the
  stack as the only computationally surviving candidate failure mode
  but no proof that it is the only one.
- New empirical anchor: leaking quotients are never irreducible in
  scope.  A correct local theory of leaks should explain this
  non-irreducibility rather than assume its opposite.
- Standing audit task: re-derive the V.5.6 citations in Claims 72-76
  from the almost-split lifting property alone, or re-prove their
  statements; their computational verification is unaffected.
