# Hammock action corrections are pushouts of the projective syzygy

Date: 2026-08-25T14:19:22+09:00
Agent: codex

## Purpose

Claim 19 identifies the constrained Ext-flag class with the relation class.
This note computes its action cocycle on every zero or collision column of the
hammock `K_ξ`.

Choose extensions of the hammock vectors across the pointed radical `E_ξ`.
Whenever a morphism sends one hammock vector to another—or to zero—the
difference of the chosen extensions factors uniquely through
`p:E_ξ→Ω_B(s)`. The correction in the original constrained Ext flag is the
pushout of the canonical projective-cover extension along that factor map.

Thus the presentation syzygy and the genuinely constrained flag are connected
by one explicit map, not by an assumed transfer of finite constrainedness.

## Setup

Retain the notation of Claim 19:

`0→t→^iE→^pΩ→0`,                                    `(71.1)`

`ζ_B=[0→Ω→P_B→s→0]∈Ext¹_B(s,Ω)`,                   `(71.2)`

and let

`α_A=[0→E→P_A→s→0]∈Ext¹_A(s,E)`.                   `(71.3)`

Then

`p_*α_A=ζ_B`.                                       `(71.4)`

Recall that

`K_ξ(X)=im(Hom_B(E,X)→Hom_B(t,X))`.

For every `f∈K_ξ(X)`, choose an extension

`g_f:E→X`,  `g_fi=f`,

and set

`m_f=(g_f)_*α_A∈Ext¹_A(s,X)`.                       `(71.5)`

Under the quotient map

`Ext¹_A(s,X)→K_ξ(X)`,

the element `m_f` maps to `f`.

## The correction formula

Let `a:X→Y` be a `B`-module map. If `K_ξ(a)f=f′`, where `f′` may be zero,
take `g_0=0`. Then

`(ag_f-g_{f′})i=af-f′=0`.

Since `p` is the cokernel of `i`, there is a unique map

`h(a,f):Ω→Y`

such that

`h(a,f)p=ag_f-g_{f′}`.                              `(71.6)`

### Proposition 71 — Syzygy-pushout formula

The correction of the lifted hammock action is

`a_*m_f-m_{f′}=h(a,f)_*ζ_B∈Ext¹_B(s,Y)`.            `(71.7)`

For two columns `(a,f)` and `(b,e)` with the same nonzero hammock output
`f′`, their collision correction is

`(h(a,f)-h(b,e))_*ζ_B`.                             `(71.8)`

For a quotient-zero column, its correction is `h(a,f)_*ζ_B`.

#### Proof

Using `(71.5)`, functoriality and linearity of pushout gives

`a_*m_f-m_{f′}
 =(ag_f)_*α_A-(g_{f′})_*α_A
 =(ag_f-g_{f′})_*α_A`.

By `(71.6)` and `(71.4)`, this equals

`(h(a,f)p)_*α_A=h(a,f)_*(p_*α_A)=h(a,f)_*ζ_B`.

It lies in `Ext¹_B(s,Y)` because its hammock quotient is zero. This proves
`(71.7)`. Subtracting two instances of `(71.7)` gives `(71.8)`, and taking
`f′=0` gives the zero-column formula. ∎

## What the constrained flag cannot see

Define

`θ_Y:Hom_B(Ω,Y)→Ext¹_B(s,Y)`,  `h↦h_*ζ_B`.          `(71.9)`

Applying `Hom_B(-,Y)` to `(71.2)` gives

`Hom_B(P_B,Y)→Hom_B(Ω,Y)→^{θ_Y}Ext¹_B(s,Y)→0`.

Hence

`ker θ_Y={h:Ω→Y | h extends across P_B}`.            `(71.10)`

Thus a presentation correction is invisible in the original constrained flag
exactly when it is projectively null-homotopic. Such a correction belongs to
the nonminimal presentation freedom and must be removed during
minimalization, not classified as a genuine terminal obstruction.

This does not yet prove that every invisible annihilator-layer circuit cancels
compatibly with the chosen multiplicative bases. It identifies the exact
kernel that a transfer theorem must handle.

## Consequence for a direct carrier attack

Proposition 71 gives a direct recipe for constrained-space carriers:

1. choose hammock basis vectors `f` and extensions `g_f:E→X`;
2. compute the factor maps `h(a,f)` for zero and collision columns;
3. apply `θ` to obtain the actual correction vectors in the finitely
   constrained Ext flag; and
4. apply Claims 13–17 to those vectors.

A support-minimal circuit which remains nonzero after `θ` is therefore a
genuine constrained correction circuit. A circuit killed by `θ` consists of
maps extending over `P_B` and should be eliminated by presentation homotopy.
The only missing cases are simultaneous compatibility of those homotopies and
the order-two folded overlap.

## Canonical implications

- Every hammock zero/collision correction in the original Ext flag is an
  explicit pushout `h_*ζ_B`.
- The constrained flag sees presentation corrections modulo maps extending
  across the projective cover.
- Projectively null-homotopic corrections are precisely the kernel of the
  extension–presentation comparison.
- Claims 13–17 can now be applied to explicit factor maps derived from the
  full hammock, without treating the annihilator syzygy flag as finitely
  constrained.
