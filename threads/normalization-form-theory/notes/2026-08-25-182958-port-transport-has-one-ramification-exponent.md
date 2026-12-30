# One-sided port transport has one ramification exponent

Date: 2026-08-25T18:29:58+09:00

Agent: codex

## Purpose

The one-port theorem says that every morphism bimodule is controlled from at
least one endpoint.  Transport through such a morphism is therefore a
homomorphism between truncated polynomial corner quotients.  Its entire
leading-depth behaviour is one integer `q`, and these integers multiply.

This separates ordinary transport from folding.  A nonzero closed transport
which returns invertibly can contain only exponent-one, hence bitransit,
edges.  Any exponent greater than one must terminate at a boundary or belong
to a genuinely local fold; it cannot be concealed in scalar monodromy around
an ordinary cycle.

## The transport homomorphism

Let `b:x→y` be nonzero and put

```text
E_x=A(x,x),       E_y=A(y,y),       M=E_ybE_x.
```

Assume the target controls `b`, so `M=E_yb`.  Let

```text
L_b={a∈E_y:ab=0}.                                  (118.1)
```

For every `r∈E_x`, target control gives a unique class
`θ_b(r)∈E_y/L_b` satisfying

```text
br=θ_b(r)b.                                        (118.2)
```

### Proposition 118 (canonical one-sided transport)

The map

```text
θ_b:E_x→E_y/L_b                                   (118.3)
```

is a unital algebra homomorphism.  It is surjective exactly when `b` is also
source-controlled, namely bitransit.  The dual statement holds when the
source is the initially controlling endpoint.

#### Proof

Existence in `(118.2)` is target control, and uniqueness holds modulo the
annihilator `(118.1)`.  If `br_i=a_i b`, then

```text
b(r₁r₂)=(br₁)r₂=a₁(br₂)=a₁a₂b,
```

so `θ_b` preserves multiplication; it visibly preserves the identity.
Under the vector-space isomorphism

```text
E_y/L_b→M,       a↦ab,
```

the image of `θ_b` is `bE_x`.  It is all of `M=E_yb` exactly when the source
also controls.  ∎

## Leading exponent

By claim 14, write the target quotient and the source corner as

```text
E_y/L_b≅k[ρ]/(ρ^d),       E_x≅k[σ]/(σ^e).          (119.1)
```

If `d≥2` and `θ_b(σ)≠0`, there are a unique integer `q≥1` and a unit
`u(ρ)` such that

```text
θ_b(σ)=ρ^q u(ρ).                                   (119.2)
```

Call `q` the ramification exponent of this directed port transport.  A zero
radical image is recorded separately as a truncated transport.

### Proposition 119 (exponent one is exactly bitransit)

For `d≥2` and nonzero radical image, `b` is bitransit exactly when `q=1`.
If `d=1`, the target quotient is `k`, the transport is automatically
surjective, and `b` is bitransit on its one-dimensional effective bimodule.

#### Proof

In `k[ρ]/(ρ^d)`, an element `ρ^q u(ρ)` generates the maximal ideal exactly
when `q=1`.  A unital map onto this truncated polynomial ring is therefore
surjective exactly in that case.  Apply Proposition 118.  When `d=1`, every
unital map onto `k` is surjective.  ∎

### Proposition 120 (ramification exponents multiply)

For directed port transports whose induced homomorphisms between effective
corner quotients are composable, with nonzero leading images and exponents
`p` and `q`, the composite has exponent `pq` unless truncation makes it zero.
Consequently, if a nonzero closed transport induces an automorphism of its
effective endpoint ring, every edge on the closed transport has exponent one
and is bitransit.

#### Proof

Write the two leading substitutions as

```text
σ↦ρ^p u(ρ),       ρ↦τ^q v(τ).
```

Their composite sends `σ` to `τ^{pq}` times a unit whenever that monomial
survives.  An automorphism of a truncated polynomial ring has leading
exponent one.  Since the edge exponents are positive integers and their
product is one, each equals one.  Proposition 119 gives bitransitivity.  ∎

## Campaign consequence

The remaining port geometry has two disjoint regimes.

- Exponent-one edges are invertible transports of effective corner unit
  groups.  They normalize on trees and can carry ordinary scalar monodromy
  around a closed walk.
- Exponent-greater-than-one edges lose radical layers.  They cannot lie on
  an invertible closed transport and must be absorbed at a zero boundary or
  recognized as a local fold.

Thus the still-open bicycle recognition theorem need not classify arbitrary
closed strings of ramified maps.  After all exponent-one transport is
contracted, the only noninvertible data is local to the tied return.  The
campaign must still prove that this local return is the power track covered
by claims 19 and 23.

## Canonical implications

- Admit the ramification exponent as the complete leading-depth invariant of
  a one-sided port transport.
- Treat every ordinary closed transport as a cycle of bitransit quotient-ring
  isomorphisms.
- Confine exponent-greater-than-one behaviour to boundaries and local folds;
  this is a reduction, not yet a classification of those folds.
