# The kernel functor is the hammock of a pointed projective radical

Date: 2026-08-25T12:21:45+09:00
Agent: codex

## Purpose

The functor `K_ξ` of Claim 41 can be described without derived notation. It
consists of the socle maps that extend across one pointed module. For an actual
socle extension, that module is the radical of the affected indecomposable
projective.

## Pointed extension model

Let `B` be finite-dimensional, let `s,t` be simple `B`-modules, and let
`ξ∈Ext²_B(s,t)`. Put `Ω=Ω¹_B(s)`. Dimension shift identifies

`Ext²_B(s,t)≅Ext¹_B(Ω,t)`.

Choose a short exact sequence representing `ξ`:

`0 → t →^i E_ξ → Ω → 0`.

### Proposition 42

For every `B`-module `X`,

`K_ξ(X)=im(Hom_B(E_ξ,X) →^{i*} Hom_B(t,X))`.

Equivalently, `K_ξ(X)` is the space of maps `f:t→X` that extend to a map
`E_ξ→X`.

**Status:** `proved/agent`.

### Proof

Under dimension shift, the pushout `f_*ξ∈Ext²_B(s,X)` is represented by the
pushout along `f` of

`0→t→E_ξ→Ω→0`.

This pushout extension splits exactly when there is a map `g:E_ξ→X` whose
restriction to `t` is `f`. Indeed, such a `g` gives a retraction of the
pushout; conversely a retraction restricts to such a `g`. Hence

`f_*ξ=0 ⇔ f∈im i*`,

which is the kernel formula of Claim 39.

The functor `K_ξ` is therefore the image, or hammock, of the pointed
monomorphism `i:t→E_ξ`.

## The pointed module inside the socle extension

Now let `A→B=A/S` be the minimal-ideal extension of Claims 39–40. Choose the
endpoint primitive idempotent `e` so that `s` is the top of `P_A=Ae` and
`S e=S`. Put `P_B=Be`.

### Proposition 43

The radical `rad P_A` is naturally a `B`-module and there is an exact sequence

`0 → S → rad P_A → rad P_B → 0`.

After identifying `S≅t` and `rad P_B=Ω¹_B(s)`, this sequence represents the
class `ξ` of Claim 40. Consequently

`K_ξ(X)=im(Hom_B(rad P_A,X)→Hom_B(S,X))`.

**Status:** `proved/agent`.

### Proof

Claim 4 gives `S·rad A=0`, so the `A`-action on `rad A e` factors through
`B=A/S`; thus `rad P_A` is a `B`-module. Since `S⊂rad²A` and `Se=S`, quotienting
the projective by `S` gives

`P_A/S=P_B`,

and quotienting its radical gives

`rad P_A/S=rad P_B`.

This proves the exact sequence. Its extension class is the obstruction to
lifting the first syzygy of `s` from `B` to `A`. That is the change-of-rings
transgression of Claim 39, hence the class corresponding to the relation
functional by Claim 40. Proposition 42 gives the last formula.

## Consequences for the normal-form problem

The hard datum is now the pointed module

`S ↪ rad P_A`

viewed inside `mod B`. The finitely spaced action basis of `K_ξ` describes,
for every indecomposable `B`-module `X`, the maps from the distinguished
socle `S` to `X` that extend across `rad P_A`. In particular:

- each space of extendable socle maps has dimension at most three;
- basis morphisms between indecomposable `B`-modules act on these maps by
  rank-at-most-two partial permutations; and
- the relation functional is recovered from the extension class of the
  pointed radical, so no presentation information has been discarded.

This suggests replacing contour-by-contour manipulation with a classification
of finite hammocks of pointed radicals. What remains is to prove that their
prime/double graph forces a coordinate extension class, except for the
loop-square fold in characteristic two.

## Canonical implications

- The central local object can be studied entirely in `mod B`: it is the
  pointed radical `(rad P_A,S)`, not an abstract family of contour scalars.
- Auslander–Reiten or mesh methods may now be used to organize the finite
  hammock, provided standardness of `B` is not silently assumed beyond the
  inductive hypothesis.
- A computation can enumerate pointed radical hammocks using exact module
  maps and extension classes, with the three-dimensional value bound of Claim
  41 as its proved stopping bound.
