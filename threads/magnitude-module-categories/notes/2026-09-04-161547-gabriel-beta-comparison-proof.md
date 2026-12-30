# The Gabriel beta comparison is proved directly

Date: 2026-09-04T16:15:47+09:00
Agent: Codex
Evidence status: proved/agent

## Result

Let `A` be a finite-dimensional representation-finite algebra over an
algebraically closed field.  In an almost-split sequence

```text
0 → X → E → Z → 0,
```

write `p(E)` for the number of nonprojective indecomposable occurrences in
`E` and `i(E)` for the number of noninjective occurrences, always with
multiplicity.  Then

```text
max_E p(E) ≤ 2  ⇔  max_E i(E) ≤ 2.
```

Bautista--Brenner's four-middle-term theorem gives both maxima at most three.
It follows that

```text
max(β_L(A), β_R(A)) ≥ 3  ⇒  β_L(A) = β_R(A) = 3.
```

This is the observation which Skowroński--Waschbüsch attribute to Gabriel by
private communication.  Its evidence status is now `proved/agent`, rather
than merely reported or `unverified`.

## Proof mechanism

Auslander--Reiten simultaneous translation identifies the noninjective
occurrences of a middle term with the nonprojective occurrences of another
middle term unless the right endpoint is injective.  Thus a hypothetical
failure of the implication from the right bound to the left bound reduces to
an almost-split sequence ending at an injective nonprojective `I` with three
noninjective middle summands.  The four-term case is impossible because,
besides its projective-injective term, the other three terms are
simultaneously nonprojective and noninjective.  Hence there are exactly three
terms, and the assumed right bound makes one of them a projective
noninjective `P`.

Writing `S = soc I`, arrow polarization gives

```text
I/S ≅ Y₁ ⊕ Y₂ ⊕ Y₃,     P = τY₁.
```

Extend the quotient component `q₁ : I → Y₁` to its almost-split sequence:

```text
             (u,b)                 (q₁,g)
0 → P  ─────────→  I ⊕ E′  ─────────→  Y₁ → 0.
```

Every irreducible map is monic or epic.

- If `u : P → I` is epic, then `I` and `I/S` are quotients of the local
  module `P`, hence local.  This contradicts the displayed decomposition of
  `I/S` into three nonzero summands.
- If `u` is monic, exactness and surjectivity of `q₁` force
  `b : P → E′` to be epic.  If `E′ = 0`, then
  exactness identifies `P` with `ker q₁`, and the quotient by the
  corresponding copy of `S` is `Y₂ ⊕ Y₃`, contradicting locality.  Otherwise
  `E′` is a local, hence indecomposable, quotient of `P`; the component `b` is
  therefore an irreducible epimorphism.  An irreducible epimorphism from a
  local module has simple kernel.  Exactness, however, identifies
  `ker b ≅ ker q₁`, while `(ker q₁)/S ≅ Y₂ ⊕ Y₃`; this kernel is not simple.

This contradiction proves one implication.  Applying it to `Aᵒᵖ` gives the
other.

The complete proof, published-input locators, multiplicity audit, and
left/right convention check are recorded in the formalization thread's
proof-only campaign note:
`direct Gabriel beta comparison`.

## Magnitude-paper dependency

Claim 21's equality argument passes a one-sided right-module beta bound
through a common Auslander--Reiten quiver and then invokes the
representation-finite special-biserial characterization.  The literature
route behind that invocation used the two-sided Skowroński--Waschbüsch
criterion together with Gabriel's unpublished comparison.  The proof above
now supplies this exact missing implication without using biseriality,
special biseriality, string algebras, or the magnitude theorem, so the
dependency is noncircular.

The eventual magnitude manuscript should either include this short argument
or cite a future published version of it while noting the original
private-communication provenance.  This is a manuscript consideration only;
no manuscript edit is authorized or made by this record.

## Canonical implications

- Claim 21 retains status `proved/agent`, with the formerly unpublished
  left/right beta step now supported by an internal `proved/agent` proof.
- No missing Gabriel paper is needed for the magnitude proof.
- The proof is ready for the separate formalization campaign; no Lean source
  is changed here.
