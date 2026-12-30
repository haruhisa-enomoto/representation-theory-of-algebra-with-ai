# Repeated ports compress to one corner power

Date: 2026-08-27T02:39:01+09:00
Agent: codex
Status: proved/agent

## Statement

Let `A` be a basic representation-finite algebra over an algebraically closed
field, and compose paths from left to right.  Let `s:x→y` be radical.  Suppose
a nonzero cyclic product based at `x` contains `q≥1` displayed occurrences of
the same morphism `s`.  Cutting immediately after those occurrences writes it
as

```text
W=s u₁ s u₂ ⋯ s u_q,                  u_i:y→x.           (0.1)
```

Then, for a radical parameter `ρ` of the primitive corner `A(x,x)`, there are
positive integers `n_i` and corner units `v_i` such that

```text
s u_i=ρ^(n_i)v_i,
W=ρ^n v,                 n=Σ_i n_i≥q,                   (0.2)
```

where `v` is a unit.  In particular, the ray of the whole repeated-port word
is the single corner-power ray `ρ^n`, and its exponent is at least the literal
number of occurrences.

No equality among the intervening return paths `u_i` is needed.

## Proof

Claim 1 gives

```text
A(x,x)≅k[ρ]/(ρ^N).                                      (1.1)
```

Since `W` is nonzero, every factor `s u_i` in `(0.1)` is nonzero.  It is
radical because it contains the radical factor `s`.  Every nonzero radical
element of `(1.1)` has a unique positive `ρ`-adic order, so

```text
s u_i=ρ^(n_i)v_i,             n_i≥1,
```

with `v_i` a corner unit.  The corner `(1.1)` is commutative.  Multiplying
these factorizations therefore gives

```text
W=ρ^(n₁+⋯+n_q)(v₁⋯v_q).
```

The product of the units is a unit, and the sum of `q` positive integers is
at least `q`.  This proves `(0.2)`.

Multiplication by a corner unit does not change the endpoint-generated
subbimodule, so `W` has the ray of `ρ^n`.

## Consequence with the higher-bicycle residue

Suppose `q≥2` and a separate recognition theorem supplies a bicycle quotient
whose order is the exponent `n` in `(0.2)`.  Claim 20 excludes `n≥3`, while
`n≥q≥2`.  Hence

```text
n=q=2,                   n₁=n₂=1.                       (2.1)
```

Thus recognition automatically yields a literal square with two first-order
return blocks.  The present note does not supply the bicycle quotient or its
seam relations.

## Canonical implications

- Repeated return segments never require a separate equality classification;
  their corner valuations simply add.
- Once bicycle recognition is proved, Claims 20 and 21 force the unique
  order-two fold.
- The remaining recognition problem concerns support and seam relations, not
  power compression.
