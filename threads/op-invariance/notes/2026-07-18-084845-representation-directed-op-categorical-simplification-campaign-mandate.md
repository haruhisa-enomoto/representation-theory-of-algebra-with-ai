Date: 2026-07-18T08:48:45+09:00
Agent: codex
Type: synthesis
Strand: representation-directed OP proof simplification
Campaign: categorical and combinatorial simplification campaign
Related strands: quotient closure, rejective subcategories, Auslander--Reiten mesh categories, Coxeter words, Bruhat order

# Mandate: expose the mathematics behind the matrix proof

## Exact target

Starting from the independently audited representation-directed graded OP
theorem in claim 124, search for a proof architecture in which each
load-bearing matrix calculation is either:

1. replaced by a categorical construction with specified objects, morphisms,
   and exactness properties;
2. replaced by a computation in the Auslander--Reiten quiver or its mesh
   category;
3. replaced by a discrete Coxeter-theoretic or order-theoretic argument; or
4. retained with a precise explanation of why the linear algebra is carrying
   genuinely irreducible information rather than hiding a simpler mechanism.

The exact theorem scope is unchanged: basic finite-dimensional
representation-directed algebras over an algebraically closed field, with the
graded quotient-closed/submodule-closed equality and the explicit Bruhat
formula.  This campaign does not seek a proof of universal OP.

The purpose is explanatory as well as economical.  A replacement can be
longer than the current matrix calculation if it reveals the actual
categorical or combinatorial mechanism and makes later generalization more
plausible.

## Conventions

`A` is a basic finite-dimensional representation-finite `k`-algebra and all
modules are right modules; `n=|ind A|`. A subset `C` is quotient-closed when
`ind Fac(add C)=C`, using quotients of direct sums, not merely of individual
members; submodule closure is dual. Write
`R_Q(A;q)=sum_(C in L_Q)q^|C|`; duality gives
`R_S(A)=R_Q(A^op)`. Both lattices are convex geometries. ORT grades by the
missing set, `|C_w|=N-ell(w)`, whereas profiles grade by kept-set size.
`[k]_q`, `[k]!_q`, and `Gauss(a,b)` have their usual q-analogue meanings.
Memo numbers are multiply forked: cite filenames only. Dates in older campaign
filenames are opaque identifiers, not assertions about wall-clock order.

## Completion contract

The campaign reaches a resolved checkpoint only after all of the following
have been done.

1. Every matrix-dependent step in claims 93 and 121--125 has been inventoried,
   with its mathematical input and output stated independently of coordinates.
2. The closure, Auslander--Reiten, Coxeter reducedness, greedy-support, and
   Bruhat-enumeration layers have each received at least one serious
   categorical, diagrammatic, or discrete-combinatorial replacement attempt.
3. Every proposed replacement has been tested against the thread's
   Adversarial checklist and the standard small controls.
4. A complete replacement is admitted only if it proves the exact old
   statement and all interfaces.  A partial replacement is recorded with its
   exact residual matrix lemma.
5. The final campaign memo distinguishes genuine simplification, useful
   conceptual interpretation, disguised matrix inversion, failed routes, and
   the linear algebra that remains load-bearing.
6. The active state, ledger, and claim catalog are synchronized at the
   checkpoint.  No TeX manuscript rewrite is part of this campaign.

## What does not count

- Renaming a matrix, Schur complement, or coordinate cone as a functor without
  constructing the corresponding objects and proving the required exactness.
- Omitting quotient closure under arbitrary direct sums, factor-category
  strictness, end-of-orbit cases, the occurrence-level greedy condition, or
  the opposite/grading reversal.
- A result for hereditary, Nakayama, or bounded-size algebras only.
- A bounded computation, an equivalent-strength reformulation with its main
  lemma still open, or an appeal to a global repetition-quiver embedding.
- Repeating the known false shortcuts involving arbitrary inverse-positive
  words, bounded braid sorting, or sink-admissible reflection sequences.

## Stance and route registry

**Stance: PROVE by conceptual reproof.**  Claim 124 remains the theorem being
reproved; the campaign is not a new truth-status audit.

Initial independent routes are:

1. **Closure through approximations and functor categories.**  Interpret the
   trace, the factor by maps through deleted objects, and the complementary
   basis as representable functors, approximation sequences, or rejective
   subcategory data.  The test is whether quotient closure can be recognized
   without solving a block system.
2. **Auslander--Reiten diagram computation.**  Replace inverse-Hom and
   principal-submatrix calculations by mesh exactness, knitting, or a universal
   property of the finite mesh category.  The test is whether positivity is
   realized by actual Hom spaces or multiplicities before coordinates are
   chosen.
3. **Discrete Coxeter mechanism.**  Seek a proof of reducedness and greedy
   support using exchange, deletion, heaps, distinguished subexpressions, or
   another occurrence-sensitive construction.  Any route must survive the
   known failure of fixed root configurations and bounded local moves.
4. **Bruhat layer isolation.**  Determine exactly which remaining matrix/root
   calculations are merely standard Coxeter theory and which can be replaced
   by the subword property, weak order, or a direct discrete bijection.  Some
   linear algebra is explicitly allowed to remain here.

## First-contact battery and guardrails

Candidate mechanisms are tested on the fork orientation of `A3`, the running
nonhereditary bound-quiver algebra, inward hereditary `D4`, the lollipop and
its opposite, crossing, the double fork, and the recorded `D5` Bruhat control.
Direct-sum closure, right-module conventions, multiplicities, boundary meshes,
the no-cycle hypothesis, and the colexicographic right support are mandatory.

The previous simplification campaign's negative results remain binding.  A
new route must identify what new structure it uses; a change of vocabulary is
not a new mechanism.

## Proposed ledger changes

- Record this owner-approved categorical/combinatorial simplification campaign
  as the active mode, superseding the earlier saturation judgment only for this
  new explanatory target.
- Make no theorem-status change at launch.  Claim 124 remains `proved/agent`,
  independently reproved.
