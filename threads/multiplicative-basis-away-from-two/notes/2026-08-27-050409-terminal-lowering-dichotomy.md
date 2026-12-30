# Endpoint lowering has only two terminal factor states

Date: 2026-08-27T05:04:09+09:00
Agent: codex
Status: proved/agent

## Statement

Keep the setup of Claim 44.  Thus `α:z→y` and `β:t→y` are the distinct
terminal arrows of a target-controlled nondeep contour, `ρ:y→y` is the
endpoint radical generator, and

```text
P'=P/⟨rρ⟩
```

has standard representation-finite linearization.  Then, after possibly
interchanging `α` and `β`, at least one of the following factor states occurs,
and there are no other types of table failure:

```text
I.   αρ=τ α             for a nonidentity ray τ:z→z;
II.  αρ=φ β             for a nonidentity ray φ:z→t.      (0.1)
```

Here equality is in `P'` and products are written from left to right.  The
residual ray is nonidentity because `αρ` is strictly below the irreducible
arrow layer.

This is an exhausted two-type split, not an appeal to a contour list.  The
present lemma does not yet exclude the possibility that both displayed types
hold simultaneously; that is a later bounded state.

## 1. Four unfolded incoming arms

By Claim 39, the rays

```text
α,              β,              αρ,              βρ       (1.1)
```

are all nonzero in `P'`.  Let `K` be the radical-square-zero path category of
the four-star with one central sink and four source leaves.  Map its four
arrows to the rays in `(1.1)`, using separate occurrence leaves even when two
leaves map to the same actual object `z` or `t`.

If the resulting occurrence satisfied Claim 38, its Hom maps would split and
Claims 12 and 4 would make `kP'` representation-infinite.  Therefore its
typed coefficient table must fail.

For a radical-square-zero source--sink star, a typed failure says precisely
that one displayed incoming ray factors through a different displayed
incoming ray by a residual ambient ray between their source objects.  Target
endpoint factors do not create a typed failure: they occur in the Hom-pair
of the original source leaf, whereas `αρ` and `βρ` are attached to separate
occurrence leaves.  This is exactly the source-pair guard in Claim 38.

## 2. Exhausting the possible failure

Neither `α` nor `β` can be the factorized displayed ray.  They are
ordinary-quiver arrows, so a nontrivial factorization would put them in
`rad²`; an identity residual would identify two rays in `(1.1)`, also
impossible.

Suppose the factorized ray is `αρ`.

- Factoring through `α` gives `αρ=τ α`, case I.
- Factoring through `β` gives `αρ=φ β`, case II.
- Factoring through `βρ` would give

  ```text
  αρ=ψ βρ=(ψβ)ρ.
  ```

  Claim 36 cancels the common nonzero right context `ρ` and gives
  `α=ψβ`, a forbidden factorization of the irreducible arrow `α`.
- Factoring through the other typed copy `αρ` is only the identity
  factorization and is not forbidden.

The list for a factorized `βρ` is symmetric.  Thus every possible table
failure has type I or II after swapping `α,β`, and at least one failure must
occur.  This proves `(0.1)` in the stated nonexclusive sense.

## Canonical implications

- The local contour census now has only two candidate types: return to
  the same terminal arm or cross to the other arm.
- No nilpotence exponent or additional branch variable occurs in this split.
- Subsequent certification can be organized as a finite two-branch state
  machine, with Claim 44 supplying `ρ²=0` in the same quotient.
