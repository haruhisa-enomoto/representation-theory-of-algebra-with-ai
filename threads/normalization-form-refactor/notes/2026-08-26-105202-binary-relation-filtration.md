# The socle-extension defect lives on a one-way binary relation core

Date: 2026-08-26T10:52:02+09:00
Agent: codex
Status: proved/agent

## Result

Let `B` be a basic finite-dimensional algebra with a normed multiplicative
basis `𝔅`, and let `A→B=A/S` be a minimal two-sided socle extension with
`S=kω⊂rad A`.  Then the complete obstruction to lifting `𝔅` to a normed
multiplicative basis of `A` is one linear functional on the binary relation
kernel.

That kernel has a canonical filtration

```text
0 → Z → R → C → 0:                                    (1.1)
```

- `Z` is spanned by quotient-zero products;
- `C` is the direct sum of differences between products with one common
  nonzero output.

The zero part `Z` is a two-sided subbimodule.  Multiplication by a radical
basis element sends a collision either to another collision with strictly
deeper common output or into `Z`.  Thus collision transport is nilpotent and
one-way.  The socle functional annihilates every radical whisker, and
associativity identifies all binary cuts.  Canonically, its primitive domain
is

```text
H₂(bar(B)) ≅ I/(Q⁺I+IQ⁺),                            (1.2)
```

the bimodule of minimal relations.

Consequently an ordinary separated reduction may transport a collision to a
zero boundary, but a zero label can never return as a collision.  A closed
obstruction must reuse input gauge data; it cannot be produced by ordinary
left or right radical transport alone.

## 1. Binary columns and their canonical splitting

Put `B₀=B/rad B` and `J=rad B`.  Let

```text
T₂=J⊗_{B₀}J,                 m:T₂→J,  m(a⊗b)=ab. (2.1)
```

Using `𝔅∩J` on both tensor factors, write a basis tensor as `[a|b]`.
Because `𝔅` is normed, its output is zero or one basis element.

Set `R=ker m`.  Let `Z` be the span of the zero columns.  For each nonzero
basis element `g`, let

```text
C_g={Σ_i λ_i[a_i|b_i] : a_i b_i=g,  Σ_iλ_i=0}.    (2.2)
```

Then

```text
R=Z ⊕ ⨁_{g≠0} C_g.                                   (2.3)
```

Indeed, split the column basis into its fibres under `m`.  On the zero fibre
the whole coordinate space is kernel; on a fibre of size `r` over `g`, the
map is `(λ₁,…,λ_r)↦(Σλ_i)g`, whose kernel is (2.2).  This proves (2.3)
without choosing one preferred factorization.

## 2. One-way collision transport

For radical basis elements `c,d`, define outer multiplication on a column by

```text
c·[a|b]=[ca|b],                 [a|b]·d=[a|bd],       (3.1)
```

with value zero when the displayed product is zero.  Associativity and the
normed basis law make `T₂` a `B`–`B` bimodule and make `m` a bimodule map.

### Proposition 1 — Triangularity

The space `Z` is a two-sided subbimodule of `R`.  For `r∈C_g`,

```text
cr∈C_{cg} or Z,                 rd∈C_{gd} or Z,       (3.2)
```

according as the common output is nonzero or zero.  If `g∈rad^nB`, every
nonzero output in (3.2) belongs to `rad^{n+1}B`.  Hence the radical acts
nilpotently on `C=R/Z` from both sides.

#### Proof

An outer multiple of a zero product is zero by associativity, so `Z` is
invariant.  If the columns of `r` all have common output `g` and their
coefficients sum to zero, their surviving left multiples all have common
output `cg`; when this is nonzero no column disappears, so the coefficient
sum remains zero.  When it is zero, all surviving columns lie in `Z`.  The
right-hand assertion is identical.  Radical depth increases because
`rad B·rad^nB+rad^nB·rad B⊂rad^{n+1}B`.  Nilpotence finishes the proof. ∎

## 3. The defect functional

Choose homogeneous lifts in `A` of the elements of `𝔅∩J`.  Evaluating a
binary cycle in `A` has zero image in `B`, hence belongs to `S`; define

```text
φ:R→k,              eval_A(r)=φ(r)ω.                (4.1)
```

This is independent of the lifts of the **outputs**: changing such a lift by
a multiple of `ω` is killed by any radical factor.  Its values have the
following exact meaning.

- On `[a|b]∈Z`, `φ` is the value of the quotient-zero product in `S`.
- On `[a|b]−[c|d]∈C_g`, `φ` is the difference between two lifted products
  with common quotient output `g`.

### Proposition 2 — Binary lifting criterion

The basis `𝔅` lifts to a normed multiplicative basis of `A` containing a
chosen nonzero `ω′=c₀ω` if and only if

```text
φ(C_g)=0                       for every g≠0,          (4.2)
φ(z)∈{0,c₀}                    for every zero column z. (4.3)
```

#### Proof

Necessity follows because all lifts of factorizations of one nonzero basis
element must equal its one lifted basis vector, while a zero product must be
zero or `ω′`.

Conversely, (4.2) says that the correction to a nonzero output depends only
on that output, not on its factorization.  Add that scalar multiple of `ω`
to the chosen lift of the output.  This clears every nonzero product
simultaneously; outgoing radical products are unchanged because
`rad A·S=S·rad A=0`.  Condition (4.3) then says precisely that every remaining
product is zero or `ω′`.  Together with the identities, the lifted elements
and `ω′` form the desired basis. ∎

### Proposition 3 — Top support

```text
φ((rad B)R)=0=φ(R(rad B)).                             (4.4)
```

#### Proof

For `r∈R`, evaluate `r` in `A` and then multiply by a radical lift.  The
right side of (4.1) becomes a radical multiple of `ω`, hence zero.  Changing
a chosen lift while regrouping the left side contributes only another
radical multiple of `ω`, also zero.  This gives both sides of (4.4). ∎

Thus `φ` is supported on the semisimple bimodule top of `R`; long outer
whiskers carry no independent coordinate.

## 4. Associativity removes binary-cut choices

The normalized relative bar complex begins

```text
J⊗J⊗J  --d₃→  J⊗J  --m→  J,
d₃(a⊗b⊗c)=ab⊗c−a⊗bc.                                (5.1)
```

### Proposition 4 — Primitive relation core

For a quiver presentation

```text
B=T_{B₀}(V)/I,                  V=J/J²,
```

there is a natural isomorphism (1.2).  Under it, a zero column becomes its
zero path and a collision difference becomes the difference of its two path
factorizations.  The functional `φ` vanishes on `im d₃` and is therefore the
minimal-relation functional of the extension.

#### Proof

For `z=Σ_i a_i⊗b_i∈ker m`, choose positive path lifts and send

```text
[z] ↦ [Σ_i â_i b̂_i] ∈ I/(Q⁺I+IQ⁺).                  (5.2)
```

Changing a lift changes (5.2) by a relation with a positive outer factor.
The boundary (5.1) merely moves the binary cut, so it also maps to zero.

Conversely, decompose `r∈I` by its first arrows, `r=Σ_jv_jt_j`, and send it
to the cycle `Σ_jv_j⊗t̄_j`.  A relation with a positive factor on either
side is a bar boundary; moving cuts successively shows that these two maps
are inverse.  This proves (1.2).

Finally, evaluating (5.1) in `A` compares the two bracketings of one triple
product, which are equal by associativity.  Hence `φd₃=0`.  Formula (5.2)
then identifies its value with the defining minimal-relation coefficient of
the socle extension. ∎

## Canonical implications

- Socle induction needs only a `0/1` normal form for one functional on the
  primitive relation bimodule.
- Zero products are an absorbing boundary; collisions can move to that
  boundary but never emerge from it.
- Any persistent ordinary correction loop must close through reused input
  gauge data.  Target or source radical transport alone is nilpotent.
- The remaining labelled separated-realization theorem may work entirely on
  minimal relations, without tracking longer whiskers or parenthesizations.
