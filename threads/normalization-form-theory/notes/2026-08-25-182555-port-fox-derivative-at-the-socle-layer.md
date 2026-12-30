# The linearized port action is a Fox occurrence derivative

Date: 2026-08-25T18:25:55+09:00

Agent: codex

## Purpose

Claims 21 and 22 reduce presentation changes to endpoint units inserted at
binary port sinks.  This note computes the linearized action on a
minimal-socle relation functional.  It is the ordinary noncommutative Fox
derivative: one term for each signed occurrence of the changed port.

The calculation separates two phenomena which should not be conflated.

- Distinct transported occurrences give arbitrary nonzero scalar gains after
  projection to one-dimensional correction lines.
- If several occurrences become literally the same path term, their
  coefficients add as an integer.  For the power `ρ^q`, the coefficient is
  `q`.

Thus the characteristic-dependent integer is caused only by a repeated
port.  Generic contour transport by itself has no preferred coefficient
`2`.

## Substitution filtered by correction order

Let `T=kQ` be a path algebra and let `A` be a quotient.  Choose arrow values
`a_α∈rad A`.  For parallel corrections `h_α∈rad²A`, let `D_h:T→A` be the
derivation determined by

```text
D_h(α)=h_α.                                         (115.1)
```

Thus for a path `p=α₁⋯α_m`,

```text
D_h(p)=Σ_i a_{α₁}⋯a_{α_{i-1}} h_{α_i}
                 a_{α_{i+1}}⋯a_{α_m}.              (115.2)
```

Filter a substituted expression by the number of correction factors `h_α`
which occur in each term.

### Proposition 115 (correction-order Fox formula)

Modulo terms containing at least two correction factors,

```text
p(a+h)−p(a)=D_h(p).                                 (115.3)
```

For a relation `r=p−q`, the linearized change is the signed occurrence sum

```text
D_h(r)=D_h(p)−D_h(q).                               (115.4)
```

#### Proof

Expand the substituted product distributively.  The terms with exactly one
chosen correction are precisely `(115.2)`; every omitted term contains at
least two corrections.  Linearity gives `(115.4)`.  ∎

## Projection to a minimal socle ideal

Let `A→B=A/S` be a minimal-socle extension with `S=kω`.

At one port sink `x`, claim 21 identifies the effective corner with
`k[ρ]/(ρ^m)`.  A change of the controlling generator at radical order `d`
has unit form

```text
u(c)=1+cρ^d.                                       (116.2)
```

For a binary cut `μ|ν`, its action is exactly

```text
μu(c)ν=μν+c μρ^dν.                                (116.3)
```

### Proposition 116 (linearized socle port-incidence formula)

The derivative at the identity of the action on the `S`-coordinate of the
primitive relation functional is the signed sum of the active contextual
terms `μρ^dν` over all occurrences of the changed port.  Terms belonging to
different one-dimensional correction lines contribute scalar gains
determined by their contextual products.  Terms transported to the same
literal path and the same socle generator add with their signed occurrence
multiplicity.

#### Proof

Claim 22 transports every representative change to binary expressions of
the form `(116.3)`.  Apply Proposition 115 to every occurrence in a relation
and then project to `S`.  Projection of a nonzero contextual term to the line
`S` is multiplication by a scalar, giving a gain.  If transported terms are
literally equal, linearity makes their coefficients add as the signed number
of occurrences.  Formula `(116.3)` is exact when the port occurs only once;
when it is reused, the omitted terms are precisely the nonlinear terms of
second and higher correction order.  ∎

### Corollary 117 (the power derivative)

In a primitive corner, replace

```text
ρ by ρ′=ρ+cρ^{d+1}=ρ(1+cρ^d).
```

Then

```text
(ρ′)^q ≡ ρ^q+q cρ^{q+d}    mod (ρ^{q+2d}).         (117.1)
```

Hence the first correction block of an order-`q` power return is
multiplication by the integer `q`.  Claim 19 excludes recognized returns with
`q≥3`, so the only possible characteristic-dependent power coefficient in a
representation-finite recognized bicycle is `2`.

#### Proof

All `q` one-insertion terms are the same commutative corner monomial
`cρ^{q+d}`.  Proposition 115 adds them, while a term with at least two
corrections is divisible by `ρ^{q+2d}`.  This proves `(117.1)`.  The last
assertion uses claim 19 only after the power fold has been recognized.  ∎

## Campaign consequence

The unresolved classifier is now cleanly divided:

1. the **gain problem** for distinct endpoint-port occurrences; and
2. the **multiplicity problem** when a support-minimal walk returns to the
   same port.

The first is characteristic-independent and should be cleared by the global
finite-type reduction and scalar holonomy.  The second is where the folded
cycle lives.  Once the return is proved to be a recognized power track,
claims 19 and 117 force the order-two square block.

This note does not prove that every tied return is a power track and does not
assert that all contextual gains are signs.

## Canonical implications

- Admit the linearized socle presentation-change map as a signed Fox
  occurrence sum with contextual gains on distinct occurrences.
- Locate integer coefficients only at literally repeated transported port
  terms.
- Interpret the coefficient `q` of a power fold as its derivative, with `2`
  surviving as the only recognized representation-finite case.
