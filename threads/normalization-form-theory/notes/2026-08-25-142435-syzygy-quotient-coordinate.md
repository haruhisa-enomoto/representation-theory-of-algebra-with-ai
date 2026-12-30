# The direct constrained coordinate is the identity in a syzygy quotient

Date: 2026-08-25T14:24:35+09:00
Agent: codex

## Purpose

Claim 20 identifies maps extending over the projective cover as the kernel of
the correction map. For the direct constrained-coordinate route, those maps
do not need to be cleared simultaneously: the coefficient functor is already
their natural quotient.

In that quotient every hammock action correction is simply the class of its
factor map `h(a,f)`, and the whole constrained extension is represented by the
identity of the first syzygy. This is the most economical form of the
extension–presentation bridge.

## The projective-cover syzygy quotient

Fix the projective-cover sequence

`0→Ω→^jP→s→0`                                       `(72.1)`

over `B`. For every `B`-module `Y`, put

`𝓢_s(Y)=Hom_B(Ω,Y)/j*Hom_B(P,Y)`,                  `(72.2)`

where `j*Hom_B(P,Y)` consists of the maps `Ω→Y` which extend across `P`.
This is a covariant quotient functor. It is a relative syzygy quotient; no
self-injectivity assumption is made, so it is not silently identified with
the ordinary stable category modulo all projective factorizations.

### Proposition 72 — Identity coordinate in the syzygy quotient

There is a natural isomorphism

`Θ:𝓢_s→Ext¹_B(s,-)`,  `[h]↦h_*ζ_B`,                `(72.3)`

where `ζ_B` is the class of `(72.1)`.

For the pointed sequence

`0→t→E→^pΩ→0`,                                     `(72.4)`

the constrained Ext-flag class belongs, under Claims 18–19 and `(72.3)`, to

`𝓢_s(Ω)/im 𝓢_s(p)`                                 `(72.5)`

and is represented by

`[1_Ω]`.                                            `(72.6)`

Moreover, the action correction of Claim 20 is exactly

`[h(a,f)]∈𝓢_s(Y)`.                                  `(72.7)`

#### Proof

Apply `Hom_B(-,Y)` to `(72.1)`. Since `P` is projective, the resulting exact
sequence ends in

`Hom_B(P,Y)→^{j*}Hom_B(Ω,Y)→Ext¹_B(s,Y)→0`.

The connecting map sends `h` to the pushout `h_*ζ_B`. Its kernel is exactly
the image of `j*`, proving the natural isomorphism `(72.3)`.

At `Y=Ω`, the identity map pushes `(72.1)` out to itself, so

`Θ_Ω([1_Ω])=ζ_B`.

Claim 19 says that the constrained extension coordinate is `[ζ_B]` modulo
`im Ext¹_B(s,p)`. Naturality of `Θ` identifies that quotient with `(72.5)`
and proves `(72.6)`.

Finally Claim 20 gives the correction `h(a,f)_*ζ_B`; formula `(72.3)` turns
it into `(72.7)`. ∎

## Consequence for the direct route

Projective homotopies are zero in `𝓢_s` before any carrier is constructed.
Therefore the direct normalization problem has no additional kernel-clearing
stage. Its exact data are:

- the finitely spaced hammock `K_ξ`;
- its action factor maps `h(a,f)` taken in the quotient functor `𝓢_s`; and
- the extension coordinate `[1_Ω]` modulo the image of `p`.

The carrier and Tits theorems should be applied to the flag with coefficient
functor `𝓢_s≅Ext¹_B(s,-)`. If they force the resulting relation class `ξ` into
the binary `0/1` orbit, Claim 7 constructs the normed basis of `A` directly.
No representative of a projectively null map has to be normalized first.

The annihilator-aware presentation route still needs compatible actual
representatives if it is pursued for its own sake. It is no longer a logical
prerequisite for the direct constrained-coordinate proof.

## Canonical implications

- The coefficient functor of the original constrained flag is the exact
  syzygy quotient `𝓢_s`.
- Its extension coordinate is the identity class `[1_Ω]` modulo the pointed
  map `p`.
- Every hammock zero/collision correction is the corresponding factor map
  modulo projective-cover homotopy.
- The direct route may quotient projective homotopies immediately and focus
  entirely on genuine constrained corrections.
