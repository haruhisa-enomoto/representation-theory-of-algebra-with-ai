# Campaign: settle FDA23-047

Status: resolved

Completed: 2026-08-25T00:05:17+09:00<br>
Evidence: [`notes/2026-08-24-235956-fda23-047-arbitrary-field-proof.md`](notes/2026-08-24-235956-fda23-047-arbitrary-field-proof.md)

The campaign ended with a proof of the exact arbitrary-field statement.  The
finite-field case is literal finiteness; over an infinite field, rigidity
survives extension to an algebraic closure, rigid geometric modules form only
finitely many open orbits, and a determinant argument shows that scalar
extension cannot merge two base-field module isomorphism classes.

## Exact target

Prove or refute the frozen Atlas Conjecture `FDA23-047`:

> Let `A` be a finite-dimensional algebra over an arbitrary field `K`.  For
> every integer `d >= 1`, there are only finitely many isomorphism classes of
> `A`-modules `M` with `dim_K M = d` and `Ext^1_A(M,M) = 0`.

Modules are finite-dimensional left modules, as in the frozen catalog.  The
dimension is vector-space dimension over the stated base field.

## Scope and exclusions

- The owner authorized a full-resolution campaign whose terminal objective is
  to settle one currently nonclosed `FDA23` entry.  All precise conjectures,
  problems, questions, and prose statements were eligible; open-ended prompts
  without an unambiguous proof or counterexample criterion were excluded.
- `FDA23-047` is the first selected exact target.  Literature discovery,
  algebraic-geometric and descent arguments, and bounded computations that
  test a load-bearing lemma are authorized.
- Field hypotheses may not be silently strengthened.  The algebraically
  closed and hereditary cases are prior partial results, not completion.
- No paper drafting, author contact, or `proved/owner-checked` designation is
  authorized.

## Resolution standard

The target is resolved only by either:

- a complete audited proof for every field `K`, every finite-dimensional
  `K`-algebra `A`, and every `d >= 1`; or
- a certified counterexample specifying `K`, `A`, and `d`, together with a
  proof of infinitely many pairwise nonisomorphic rigid `d`-dimensional
  modules.

A proper field or algebra subclass, a finite computation, an equivalent
reformulation, or an existing literature resolution by itself is progress but
not campaign completion.

## Return conditions

Return on a complete audited proof or certified refutation.  If this target
reaches a precise obstruction with clearly diminishing expected value, record
that obstruction and release it; the owner's full-pool authorization permits
selection of another precise nonclosed `FDA23` entry without treating the
failed target as resolved.
