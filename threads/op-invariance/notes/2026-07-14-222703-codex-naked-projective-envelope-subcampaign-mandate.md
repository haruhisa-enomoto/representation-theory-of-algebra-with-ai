Date: 2026-07-14T22:27:03+09:00
Agent: codex
Type: theory
Strand: marked-ideal-factors
Campaign: naked-projective-envelope
Related strands: factor-tau-ladders, exact-rejectivity, extriangulated-factors

# Naked projective factors: minimal marked/exact envelope mandate

## Exact target

Let `P` be an arbitrary indecomposable projective `A`-module and put

```text
U_P=(mod A)/[add P].
```

Unlike a simple killed packet, `add P` is usually neither submodule-closed
nor quotient-closed.  The underlying ideal factor is a finite tau-category,
but the closed-factor theorem does not give it a canonical exact structure.

The exact target is to determine the minimal canonical structure that
recovers as much as possible of the closed-factor dictionary:

1. Start with the `add P`-conflation exact structure on `mod A`, in which
   `P` is projective-injective.  Decide exactly when its ideal quotient by
   `add P` inherits an exact structure.
2. When exactness fails, decide whether the quotient has a canonical
   extriangulated or other standard weak-exact structure, and identify its
   projective/injective objects and marked old/new walls.
3. Determine what the full-wall AR characterization detects in that
   structure and how it relates to intrinsic right/left rejectivity of the
   underlying tau-category.
4. Isolate the minimal additional marked data needed to distinguish ambient
   quotient/submodule closure from the intrinsic factor properties.

The desired outcome is a universal construction/criterion, or a certified
minimal counterexample showing that one proposed envelope or wall formula is
not canonical.  A bare observation that the closed-factor theorem does not
apply is not enough.

## First-contact battery

```text
hereditary A2 with simple projective P,
inward hereditary A3 with each projective choice,
equioriented A3 and radical-square-zero A3,
outward D4,
lollipop, crossing, and commutative square.
```

The inward-`A3` factor-induction counterexample in row 55 is mandatory: any
proposed envelope must explain why its intrinsic full wall does not recover
the erased ambient projective root without an extra mark.

## Candidate mechanism and literature gate

The working candidate is:

```text
(mod A, add P-conflations)
    exact with P projective-injective;

quotient by add P
    canonically extriangulated in general,
    exact only under an additional mono/epi condition.
```

This must be source-checked against the primary literature on ideal quotients
of exact/extriangulated categories.  Do not assume that quotienting by an
arbitrary subcategory of projective-injectives is exact, or that its stable
extriangles have ordinary kernels and cokernels.

## Completion contract

The subcampaign completes only with:

- a precise construction and source/proof of the weakest canonical quotient
  structure;
- a necessary-and-sufficient exactness criterion, or an exact unresolved
  criterion plus minimal certified failure of exactness;
- correct projective/injective wall formulas in the quotient structure;
- a categorical interpretation of the AR full-wall test, including whether
  it equals rejectivity or defines a genuinely new closure family;
- a corrected marked state compatible with the inward-`A3` obstruction.

## Guardrails

- Full OP and corank five remain excluded.
- Do not call an extriangulated deflation a categorical epimorphism without a
  proved hypothesis.
- Do not reuse torsion/torsionfree image reduction unless there is an actual
  exact embedding with the required quotient/subobject closure.
- A triangulated stable quotient is not automatically a finite exact
  category or a module-category torsion class.
- Preserve the original old projective/injective walls separately from any
  newly created relative wall.

## Proposed ledger changes

- Treat this as the active in-program exact subcampaign under O9.
- On completion, replace the naked-factor boundary by the proved minimal
  envelope or the exact obstruction that prevents one.
