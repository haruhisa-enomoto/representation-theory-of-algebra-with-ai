# The constrained Ext flag and the annihilator syzygy flag are different

Date: 2026-08-25T14:12:36+09:00
Agent: codex

## Correction

Two exact flags have entered the current route:

1. the **constrained Ext flag**

   `0→Ext¹_B(s,-)→Ext¹_A(s,-)→K_ξ→0`;              `(69.1)`

2. the **annihilator syzygy flag** for a based free presentation of `K_ξ`

   `0→P_I→L_𝒞→L_𝒞̄→0`,  where `I=Ann(K_ξ)`.         `(69.2)`

Finite constrainedness is proved for `(69.1)`. It has not been proved for
`(69.2)` or for the radical layers of `P_I`. The fact that the full functor
`K_ξ` recovers its minimal projective presentation does not identify these
two flags and does not transfer finite constrainedness automatically.

Consequently, Claims 13–17 apply directly to `(69.1)`. Applying them to a
terminal correction circuit in `(69.2)` requires a new comparison theorem.
The earlier ledger wording which treated this application as immediate was
too strong.

## Extension coordinates from a projective presentation

There is, however, an exact bridge on the level of extension classes.

Let `𝒞` be a finite Hom-finite Krull–Schmidt category, write

`h_X=𝒞(X,-)`,

and let

`0→h_Ω→^{h_p}h_E→K→0`                               `(69.3)`

be a projective presentation in `fp(𝒞)`, induced by a morphism `p:E→Ω`.
Let `L` be any finite-dimensional covariant functor on `𝒞`.

### Proposition 69 — Presentation coordinate of a functor extension

There is a natural isomorphism

`Ext¹_{fp(𝒞)}(K,L) ≅ L(Ω)/im L(p)`.                 `(69.4)`

For an extension

`0→L→M→K→0`,                                        `(69.5)`

let `κ∈K(E)` be the Yoneda element defining `h_E→K`, and choose a lift
`m∈M(E)` of `κ`. Then `M(p)m` belongs to `L(Ω)`, and its class modulo
`im L(p)` is the coordinate of `(69.5)` under `(69.4)`.

#### Proof

Apply `Hom_{fp(𝒞)}(-,L)` to `(69.3)`. The representables are projective, so
the resulting exact sequence ends in

`Hom(h_E,L)→Hom(h_Ω,L)→Ext¹(K,L)→0`.

Yoneda identifies `Hom(h_X,L)` with `L(X)`, and the first map with
`L(p):L(E)→L(Ω)`. This proves `(69.4)`.

For `(69.5)`, lifting the natural map `h_E→K` through `M→K` is, by Yoneda,
the same as choosing `m∈M(E)` above `κ`. Its composite with
`h_Ω→h_E` corresponds to `M(p)m`. The composite maps to zero in `K` because
`(69.3)` is a complex, so `M(p)m` lies in the kernel `L(Ω)`. Changing the
lift `m` by an element of `L(E)` changes `M(p)m` by an element of
`im L(p)`. This is exactly the connecting-map construction of the extension
class and proves the formula. ∎

## Application to the minimal socle extension

For the pointed sequence

`0→t→E_ξ→^p Ω_B(s)→0`,

Proposition 53 gives the minimal presentation

`0→h_{Ω_B(s)}→h_{E_ξ}→K_ξ→0`.

Taking

`L=Ext¹_B(s,-)`

in Proposition 69 places the constrained Ext flag `(69.1)` at one explicit
coordinate

`η_ξ∈Ext¹_B(s,Ω_B(s))/im Ext¹_B(s,p)`.              `(69.6)`

The class is computed by lifting the Yoneda generator of `K_ξ(E_ξ)` to
`Ext¹_A(s,E_ξ)` and applying `p`, as in Proposition 69. The pointed map `p`
and hence the projective class `[ξ]` are recovered from the full functor
`K_ξ`, but the affine flag `(69.1)` also retains the extension coordinate
`η_ξ`.

Formula `(69.6)` is the correct place to transfer the orbit and Tits
inequalities. A correction in the annihilator syzygy `(69.2)` becomes relevant
only after one proves how it changes or detects `η_ξ`.

## Exact transfer theorem now required

The next load-bearing statement should be formulated as follows:

> **Extension–presentation transfer theorem.** A support-minimal failure to
> lift the quotient zero/collision presentation through `P_I` either changes
> the coordinate `η_ξ` in a family detected by a constrained Ext carrier,
> reduces to a shallower annihilator layer, or is the order-two loop-square
> fold.

Claims 14–17 then become closure tools for the first alternative. Without this
theorem, a Tits inequality for `(69.1)` does not by itself eliminate a circuit
inside `(69.2)`.

There are two legitimate ways forward:

1. compute the effect of the annihilator-layer corrections on the class
   `(69.6)` and prove the transfer theorem; or
2. bypass `(69.2)` and work directly with the constrained Ext class `η_ξ`
   and the binary relation functional.

The second route may be shorter if the presentation corrections can be read
directly as coordinates of `η_ξ`.

## Canonical implications

- The original constrained Ext flag and the annihilator syzygy flag are not
  interchangeable.
- Claims 13–17 are presently certified only for the original constrained flag
  and for any other flag separately known to be finitely constrained.
- Every functor extension of `K_ξ` has the exact projective-presentation
  coordinate `(69.4)`.
- The missing bridge is now a concrete comparison with `η_ξ`, not an
  unspecified appeal to finite constrainedness.
