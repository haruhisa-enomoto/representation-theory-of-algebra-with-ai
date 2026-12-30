# Singular zero constraints have one additive layer

Date: 2026-08-27T08:57:24+09:00
Agent: codex
Status: proved/agent

## Statement

Write products from left to right.  Let

```text
f:x→y,                    g:y→z
```

be representatives of a singular pair with literal product `fg=0`, and write

```text
End_A(y)=k[t]/(tᴺ)
```

with `t` a first radical parameter.  Then

```text
ftg≠0,                    ftᵠg=0 for q≥2.                (0.1)
```

For a unit

```text
u=a₀(1+a₁t+t²h),                    a₀∈k×,
```

put `ℓ_y(u)=a₁`.  This is a homomorphism

```text
ℓ_y:End_A(y)×→(k,+).                                      (0.2)
```

For arbitrary middle-corner units `u,v`, one has the exact criterion

```text
(fu)(vg)=0                 ⇔                 ℓ_y(u)+ℓ_y(v)=0.   (0.3)
```

Consequently arbitrary scalar changes and all unit changes in `ker ℓ_y`
preserve the literal singular zero.  The full simultaneous compatibility
problem with ordinary contours is therefore concentrated in one additive
first-radical coordinate at each singular middle object.  No higher nonlinear
zero condition remains.

## Proof

Claim 24 makes a singular pair inward: `f` is target-controlled at `y`, `g`
is source-controlled there, and neither has the opposite port.  Singularity
means that `f End_A(y) g` is nonzero even though the chosen constant product
`fg` is zero.

Claim 28 gives

```text
dim_k f End_A(y) g≤1
```

and, more sharply, either `ft²=0` or `t²g=0`.  Hence

```text
ftᵠg=0                         for every q≥2.             (1.1)
```

Some middle unit `w` has `fw g≠0`.  Expand

```text
w=c₀+c₁t+c₂t²+⋯ .
```

The constant term contributes `c₀fg=0` and `(1.1)` kills every term of degree
at least two.  Thus `c₁ftg≠0`, proving the first assertion of `(0.1)`.

Every unit has the displayed unique normalized expansion modulo `t²`.  Since
the corner is the commutative truncated-polynomial algebra of Claim 1,

```text
a₀(1+a₁t+O(t²)) · b₀(1+b₁t+O(t²))
   =a₀b₀(1+(a₁+b₁)t+O(t²)).                              (1.2)
```

This proves the homomorphism law `(0.2)`.  Applying `(0.1)` to `(1.2)` gives

```text
fuvg=a₀b₀(a₁+b₁)ftg,                                    (1.3)
```

which proves `(0.3)`.

Outer endpoint units multiply `(1.3)` by units and therefore do not change
its vanishing.  Thus `(0.3)` is the complete condition for arbitrary
same-ray changes of the two singular arrows: transport them to their unique
middle controlling ports and add the two normalized first coefficients.

Claim 33 makes the singular pairs arrow-disjoint.  Hence these conditions do
not share arrow variables, although the same middle object may support more
than one pair.  Once the equations `(0.3)` have been imposed, all subsequent
changes whose controlling units lie in `ker ℓ_y` preserve every literal
singular zero independently.

## Two-stage consequence

The remaining relative semi-normalization may be separated as follows.

1. Solve ordinary-contour equality through the first effective endpoint
   radical layer while imposing the additive matching equations `(0.3)`.
2. Correct every later endpoint-unit layer inside `ker ℓ_y`.  Such corrections
   cannot reopen a singular pair, so the unrestricted exact-unit mechanism of
   Claim 76 applies once its local corrections have zero first coordinate at
   singular ports.

Step 1 is still open.  It is a linear incidence problem with one equation per
arrow-disjoint singular pair, not a nonlinear unit problem.  This note does
not assert its surjectivity.

## Canonical implications

- A literal singular zero has exactly one representative-sensitive unit
  coordinate.
- Higher endpoint-unit layers are automatically zero-safe.
- The remaining characteristic-≠2 compatibility theorem can be formulated as
  one finite-support additive relative contour problem.
