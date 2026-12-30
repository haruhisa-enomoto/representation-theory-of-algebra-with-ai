# The constrained Ext-flag coordinate is the relation class

Date: 2026-08-25T14:15:49+09:00
Agent: codex

## Purpose

Claim 18 places the original finitely constrained Ext flag at a concrete
coordinate `η_ξ`. This note computes it. The answer is canonical: it is the
first-syzygy projective-cover class, and its dimension shift along the pointed
radical sequence is exactly the minimal-relation class `ξ`.

Thus finite constrainedness acts directly on the same class which defines the
socle extension. It is not necessary to transfer finite constrainedness to the
annihilator syzygy flag before using orbit or Tits arguments.

## Setup

Let `S=kω⊂rad²A` be a minimal ideal, put `B=A/S`, and use the endpoint
conventions of Claims 39–43. Let `s` be the relevant simple top and write

`P_A→s`,  `P_B→s`

for its projective covers over `A` and `B`. Put

`E=rad P_A`,  `Ω=rad P_B`,  `t=S⊗_A s`.

The radical annihilation of `S` makes `E` a `B`-module and gives exact
sequences

`0→t→^iE→^pΩ→0`,                                    `(70.1)`

`0→E→P_A→s→0`,                                      `(70.2)`

and

`0→Ω→P_B→s→0`.                                      `(70.3)`

The quotient of `(70.2)` by `t` is `(70.3)`. Let

`ζ_B∈Ext¹_B(s,Ω)`

be the class of `(70.3)`. The pointed sequence `(70.1)` gives the projective
presentation

`0→Hom_B(Ω,-)→Hom_B(E,-)→K_ξ→0`.                    `(70.4)`

## Exact computation

### Proposition 70 — The Ext-flag coordinate and dimension shift

Under the isomorphism of Claim 18,

`Ext¹_{fp(mod B)}(K_ξ,Ext¹_B(s,-))
 ≅Ext¹_B(s,Ω)/im Ext¹_B(s,p)`,                       `(70.5)`

the constrained Ext flag

`0→Ext¹_B(s,-)→Ext¹_A(s,-)→K_ξ→0`                  `(70.6)`

has coordinate

`η_ξ=[ζ_B]`.                                        `(70.7)`

Moreover, the connecting map obtained by applying `Ext¹_B(s,-)` to `(70.1)`
induces an injection

`Ext¹_B(s,Ω)/im Ext¹_B(s,p) ↪ Ext²_B(s,t)`,         `(70.8)`

and sends `η_ξ` to `ξ`. Equivalently, the constrained flag class is the
relation-functional class under the canonical dimension shift.

#### Proof

Let

`α_A∈Ext¹_A(s,E)`

be the class of the universal projective-cover sequence `(70.2)`. In the
change-of-rings exact sequence of Proposition 39, the edge map

`Ext¹_A(s,E)→Hom_B(t,E)`

sends `α_A` to the inclusion `i:t→E`. Indeed, tensoring `(70.2)` with `B`
identifies its Tor boundary with the kernel `t` of `E→Ω`; this is precisely
the definition of the edge map.

The element `i∈K_ξ(E)` is the Yoneda generator defining the epimorphism
`Hom_B(E,-)→K_ξ` in `(70.4)`. Hence `α_A` is a lift of that generator to the
middle functor `Ext¹_A(s,-)` in `(70.6)`. Proposition 69 says that the
coordinate of `(70.6)` is obtained by applying `p` to this lift.

The pushout of `(70.2)` along `p:E→Ω=E/t` is its quotient by `t`, namely
`(70.3)`. Therefore

`Ext¹_A(s,p)(α_A)=ζ_B`,

viewed in the natural subspace `Ext¹_B(s,Ω)⊂Ext¹_A(s,Ω)`. This proves
`(70.7)`.

Now apply `Ext¹_B(s,-)` to `(70.1)`. Exactness gives

`Ext¹_B(s,E)→^{Ext¹(s,p)}Ext¹_B(s,Ω)
 →^∂ Ext²_B(s,t)`.

Thus `∂` induces the injection `(70.8)`. The class `∂ζ_B` is the Yoneda
splice of `(70.1)` and `(70.3)`:

`0→t→E→P_B→s→0`.

This is the two-extension defining the pointed radical and hence is `ξ` by
Propositions 39–40. Therefore `∂η_ξ=ξ`. ∎

## Direct route to the binary functional

The class `ξ` has three equivalent, now explicitly connected, forms:

1. the minimal-relation functional of Proposition 40;
2. the pointed radical sequence `(70.1)` spliced with the projective cover of
   `s`; and
3. the extension coordinate of the original finitely constrained flag
   `(70.6)`.

The orbit and Tits inequalities of Claims 13–17 may therefore be applied to
the original constrained flag while still measuring the algebra-level
relation functional. The required next theorem can be stated without the
annihilator syzygy flag:

> If the Ext flag `(70.6)` is finitely constrained, then after an inductively
> permitted change of normed presentation of `B`, the relation functional
> corresponding to its coordinate `η_ξ` has the binary `0/1` form of Claim 7,
> except for the order-two loop-square base-law fold.

The annihilator syzygy remains useful for constructing presentation
coordinates, but it is no longer the only route by which finite constrainedness
can reach `ξ`.

## Canonical implications

- The extension coordinate `η_ξ` is the canonical projective-cover class
  `[ζ_B]` modulo the pointed map `p`.
- Dimension shift sends `η_ξ` exactly to the minimal-relation class `ξ`.
- The original finitely constrained flag and the binary relation functional
  are now connected without assuming finite constrainedness of the
  annihilator syzygy flag.
- A direct constrained-orbit proof of normalization is a legitimate shorter
  route alongside the annihilator-lifting route.
