# Critical paths have a sandwich at every cut

Date: 2026-08-27T03:45:01+09:00
Agent: codex

## Statement

Let

```text
p=α₁α₂⋯αₙ : x₀→x₁→⋯→xₙ
```

be a critical singular arrow path: `p` is singular, while
`α₁⋯αₙ₋₁` and `α₂⋯αₙ` are stable.  Choose arbitrary arrow
representatives `a₁,…,aₙ`.  For `0<i<n`, put

```text
P_i = a₁⋯a_i (rad End_A(x_i)) a_(i+1)⋯aₙ.             (0.1)
```

Then

```text
P_i≠0                         for every 0<i<n,          (0.2)
```

and every interior arrow `α_i`, `1<i<n`, is bitransit.

This is the critical-path propagation lemma needed for the length-two
reduction.  Its proof uses Claim 28 but no path preorder and no classification.

## 1. Every cut is an inward singular pair of composite rays

Every proper contiguous subpath of either stable end-deletion is stable.
Hence for each cut `i`, the prefix and suffix rays

```text
r_i=ray(α₁⋯α_i),              s_i=ray(α_(i+1)⋯αₙ)
```

are nonzero.  Their product is the zero ray because the full path is not
stable.  It is a singular binary product: some choice of arrow
representatives makes the full path nonzero, and the corresponding prefix and
suffix products represent `r_i,s_i`.

Claim 24 therefore says, at every cut,

```text
r_i is target-only at x_i,
s_i is source-only at x_i.                               (1.1)
```

This observation replaces the maximal-index preorder used in the classical
argument.

## 2. At least one middle sandwich is nonzero

Because `p` is singular, choose two systems of representatives for which its
values differ in zero versus nonzero.  Join the systems by changing one arrow
representative at a time.  At one step the product changes from zero to
nonzero or conversely.

A same-ray arrow change is multiplication by endpoint units.  Outer units do
not affect zero versus nonzero.  At the changed internal endpoints, subtracting
the two products gives a finite sum of terms with one inserted element of
`rad End_A(x_i)`.  Since the total difference is nonzero, at least one such
term is nonzero.  Thus

```text
P_m≠0                                                   (2.1)
```

for some `0<m<n`.

Equivalently, this is the telescoping expansion of the two products; no
genericity of the chosen representatives is required.  Multiplying by units
shows that nonvanishing of `P_i` is independent of the representatives.

## 3. A nonzero sandwich forces the adjacent port

Assume `P_i≠0` and `1<i<n`.  Then

```text
a_i (rad End_A(x_i)) a_(i+1)⋯aₙ ≠0,                  (3.1)
```

because left multiplication by the preceding prefix produced a nonzero
element.  Suppose `α_i` were not source-controlled.  Claim 1 would make it
target-only.  By `(1.1)`, the suffix `α_(i+1)⋯αₙ` is source-only.  Claim
28 applied to this inward pair says that

```text
dim_k a_i End_A(x_i)(a_(i+1)⋯aₙ)≤1.                  (3.2)
```

The nonzero radical sandwich `(3.1)` is a subspace of the space in `(3.2)`,
so it is the whole space.  In particular the ordinary product
`a_i⋯aₙ` belongs to its middle-radical sandwich.  Claim 9 would then make
the ray product of the stable subpath `α_i⋯αₙ` zero, a contradiction.
Therefore

```text
P_i≠0 and i>1       ⇒       α_i is source-controlled. (3.3)
```

Dually, if `P_i≠0` and `i<n-1`, apply Claim 28 to the target-only prefix
`r_i` and a hypothetically source-only `α_(i+1)`.  The stable subpath
`α₁⋯α_(i+1)` gives the same contradiction.  Hence

```text
P_i≠0 and i<n-1     ⇒       α_(i+1) is target-controlled. (3.4)
```

## 4. Propagation to neighbouring cuts

If `(3.3)` holds, source control transports the target radical of `a_i` to
its source radical:

```text
a_i rad End_A(x_i)
   ⊆ rad End_A(x_(i-1)) a_i.                           (4.1)
```

Consequently `P_i⊆P_(i-1)`, up to the harmless endpoint unit transports,
and `P_i≠0` implies `P_(i-1)≠0`.

Dually, `(3.4)` transports the source radical through `a_(i+1)` to its
target and gives

```text
P_i≠0       ⇒       P_(i+1)≠0.                         (4.2)
```

Starting from `(2.1)`, iterate `(4.1)` to the left and `(4.2)` to the right.
This proves `(0.2)`.

Finally, for every `1<i<n`, property `P_i` and `(3.3)` make `α_i`
source-controlled, while `P_(i-1)` and `(3.4)` make it target-controlled.
Thus every interior arrow is bitransit.

## Canonical implications

- A critical path of length at least three has nonzero middle-radical
  sandwiches at all cuts and a bitransit interior.
- The next length-two argument may contract the whole interior to one stable
  morphism without losing any port information.
- The proof uses only endpoint uniseriality, binary inwardness, and the new
  classification-free transit lemma.

