# The layer poset and balanced tie circuits

Date: 2026-08-25T11:43:43+09:00
Agent: codex

## Purpose

Claim 31 finishes the local matrix problem. This note identifies the exact
global scalar object. Radical layers form a poset, every rank-two basis map
ties two comparabilities in that poset, and simultaneous normalization is an
integer incidence problem. A nonzero integer dependency has a concrete
closed alternating tie walk. Realizing that walk as a band is the remaining
finite-spacing gate.

## The layer poset

For an indecomposable `s` and a chain-basis vector `mᵢˢ`, let `sᵢ` denote
the cyclic uniserial layer it generates. Define

`sᵢ≤tⱼ`

when some morphism `f:s→t` carries `sᵢ` onto `tⱼ` on their top simple
quotients; equivalently, the `(j,i)` entry of `M(f)` is a step.

### Proposition 32(a)

This relation is a partial order on the layer vertices.

**Status:** `proved/agent`.

### Proof

Reflexivity comes from identities. Composition of nonzero leading maps gives
transitivity.

Suppose `sᵢ≤tⱼ≤sᵢ`. The two uniserial layers surject onto one another, so
they have the same length, and the composite acts surjectively on `sᵢ`. If
`s` and `t` are distinct, that composite is a radical endomorphism of the
indecomposable `s`; its action is nilpotent and cannot be surjective on a
nonzero invariant layer. Hence `s=t`. Equal-length layers in the same
uniserial chain are equal, so `i=j`. This proves antisymmetry.

## Ties and their scalar equations

Fix rank-at-most-two partial-monomial bases from Claim 31, choosing the
step-quotient vectors with minimal support. This last qualification removes
artificial rank-two vectors whose two rank-one constituents already belong to
the same morphism space. Scale every rank-one map to have coefficient one. An
essential rank-two map `f` has two leading
actions

`p→q` and `p′→q′`.

After scaling `f`, write them as

`f m_p=m_q`, `f m_p′=λ_f m_q′`.

Call the pair of arrows a **tie** and `λ_f` its parameter.

Rescale the module vector at each layer vertex `v` by a unit `x_v`. After
renormalizing `f` on its first arrow, its parameter becomes

`λ_f′=λ_f x_p x_q′ x_q⁻¹ x_p′⁻¹`.

Let `T` be the set of ties and `P` the layer vertices. Define

`D:ℤᵀ→ℤᴾ`

by the column

`d_f=e_p-e_p′-e_q+e_q′`.

Claim 8 gives the exact conclusion:

> All tie parameters normalize to one if and only if every
> `z∈ker D` has holonomy `∏_f λ_f^{z_f}=1`. In particular, injectivity of
> `D` is sufficient over an algebraically closed field in every
> characteristic.

No composition-closure assertion is used here; this is the scalar-action
normalization problem for the finitely spaced module.

## Balanced weightings

Give the first arrow of a tie `f` weight `z_f` and the second arrow weight
`−z_f`. Then `Dz=0` says exactly that, at every layer vertex, total outgoing
weight equals total incoming weight.

### Proposition 32(b)

Every nonzero `z∈ker D` contains a finite closed alternating tie walk.

**Status:** `proved/agent`.

### Proof

Replace a tie with `|z_f|` labeled copies and reverse all signs when
`z_f<0`. Each copy has four signed incidences:

- positive at the tail of its first arrow and the head of its second;
- negative at the head of its first arrow and the tail of its second.

At each layer vertex, `Dz=0` gives equally many positive and negative
incidences, so pair them. Inside each tie copy, pair its two source-side
incidences and pair its two target-side incidences. Every incidence token now
belongs to one vertex pairing and one tie-side pairing. Their union is a
finite two-regular graph, hence a disjoint union of cycles. Any component is
a closed walk alternating between a balance match at one layer vertex and a
switch across one side of a rank-two tie.

Since `z≠0`, at least one such cycle occurs.

## Proposed conceptual replacement theorem

The following statement would give a conceptual proof of the scalar-action
theorem after one also proves that the essential tie bases can be selected
compatibly with products:

> **Alternating-circuit band lemma.** A closed alternating tie walk in the
> layer-poset matrix problem yields a one-parameter family of pairwise
> nonisomorphic indecomposable `M`-spaces.

The intended construction assigns row occurrences to the incidence tokens,
joins vertex-paired occurrences by columns of the space map, and uses each
rank-two morphism to couple the two tie-paired row operations. One gluing
entry carries a parameter. Around the cycle, isomorphisms transport that
entry by conjugacy, leaving its monodromy invariant; filtration-lowering
maps should form the nilpotent radical of the endomorphism ring.

This realization statement is not proved here. Repeated layer vertices,
extra comparabilities, and a tie occurring more than once must be handled,
not silently discarded. A support-minimal integer circuit should provide the
primitive band word, but that reduction also remains to be written.

There is an important scope guard. Claim 31 alone does not provide the
``reduced'' selection condition on products used in the classical graph
proof. An arbitrary partial-monomial basis may contain a decomposable
rank-two vector and hence a spurious column dependency with no associated
band. Thus a proof of the band lemma must either work with support-minimal,
product-compatible ties or simultaneously prove the required selection
theorem. This has not yet been done.

Once those two points are proved, finite spacing forces `ker D=0`; Claim 8
then normalizes every rank-two tie. Translating that module theorem into an
algebra normed basis still requires a separate composition-compatible
extension argument.
