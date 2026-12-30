# The pointed-lift problem is a binary `0/1` functional

Date: 2026-08-25T13:01:52+09:00
Agent: codex

## Purpose

The pointed-basis criterion previously left a simultaneous lifting problem on
the whole module `rad P_A`. For a fixed normed basis of the quotient algebra,
that problem has a much smaller exact form. The socle extension defines one
linear functional on the kernel of the binary multiplication table. That
kernel has a canonical elementary spanning set: zero products and differences
of two products with the same nonzero output.

The existence of a pointed lift is equivalent to a `0/1` normal form for this
functional. Thus no further higher coherence or global multiplication check
is hidden in the lift itself.

## Setup

Let `S=kω⊂rad²A` be a minimal ideal, put `B=A/S`, and write
`S=e_ySe_x`. Let

`0 → S → E=rad(Ae_x) → Ω=rad(Be_x) → 0`

be the pointed radical extension. Fix a normed basis `𝔅` of `B`, and put

`U=𝔅∩Ω`.

Every nonidentity element of `𝔅` is radical. Let `T_𝔅(x)` be the vector space
with basis the formal symbols `[b|u]`, where `u∈U`, `b∈𝔅` is nonidentity, and
`bu` is defined. The binary multiplication map is

`μ:T_𝔅(x)→Ω`,  `[b|u]↦bu`.

Because `𝔅` is normed, every column of the matrix of `μ` is either zero or a
single basis vector of `U`, with coefficient one.

Choose arbitrary vertex-homogeneous lifts `ũ∈E` of the elements `u∈U` and
define

`μ̃([b|u])=bũ`.

Projection `E→Ω` sends `μ̃` to `μ`. Hence `μ̃(ker μ)⊂S`. Identifying
`S=kω` defines a functional

`φ_{A/B,𝔅}:ker μ→k`

by `μ̃(r)=φ_{A/B,𝔅}(r)ω`.

### Lemma 51.1 — Lift independence

The functional `φ_{A/B,𝔅}` is independent of the chosen lifts `ũ`.

#### Proof

Two homogeneous lifts of `u` differ only when the endpoint of `u` is `y`, and
then their difference is a scalar multiple of `ω`. Since `b` is radical and
`rad B·S=0`, replacing `ũ` by `ũ+aω` does not change `bũ`. Therefore `μ̃`, and
in particular its restriction to `ker μ`, is unchanged. ∎

## The elementary relation basis

For every nonzero `v∈U`, choose one pair `p_v=[b_v|u_v]` with
`b_vu_v=v`, when such a pair exists. Consider two kinds of elements of
`ker μ`:

1. a **zero generator** `[b|u]` whenever `bu=0`;
2. a **collision generator** `[b|u]-p_v` whenever `bu=v≠0` and
   `[b|u]≠p_v`.

### Lemma 51.2 — Binary kernel basis

All zero generators together with all collision generators form a basis of
`ker μ`.

#### Proof

Split the basis of `T_𝔅(x)` into the zero fibres and the fibres over the
basis vectors `v∈U`. The kernel on a zero fibre is the whole coordinate
space. On a fibre of size `m` over `v`, the map is

`k^m→kv`,  `(a₁,…,a_m)↦(a₁+⋯+a_m)v`.

Its kernel has the usual difference basis relative to one chosen coordinate.
The direct sum over the fibres gives the assertion. ∎

## Exact pointed-lift criterion

For a collision between two arbitrary pairs with common output, write

`c((b,u),(d,w))=[b|u]-[d|w]`.

Its value under `φ` is independent of the reference pairs chosen above.

### Proposition 51 — Binary `0/1` criterion

The following are equivalent.

1. There is a normed basis of `A` projecting to `𝔅` and containing some
   nonzero generator `ω′∈S`.
2. The pointed radical `E` has a pointed `𝔅`-lift with distinguished vector
   `ω′`.
3. The binary defect functional satisfies both conditions:

   - `φ(c)=0` for every collision generator `c`;
   - there is a scalar `c₀∈k×` such that the value of `φ` on every zero
     generator belongs to `{0,c₀}`.

Under the identification `S=kω`, the distinguished vector in item 2 is
`ω′=c₀ω`. If `ω` itself is required as the distinguished vector, the second
condition is exactly `φ(z)∈{0,1}` for every zero generator `z`.

#### Proof

The equivalence of items 1 and 2 is the pointed basis-lifting criterion.

Assume item 2 and write its lifted basis as

`{ω′}∪{ũ:u∈U}`.

If `bu=dw=v≠0`, both `bũ` and `dẇ` must be the unique lifted basis vector
over `v`; their difference is zero. Hence `φ([b|u]-[d|w])=0`. If `bu=0`,
then the pointed-lift property gives `bũ=0` or `bũ=ω′`. Relative to
`ω′=c₀ω`, the value of `φ([b|u])` is therefore `0` or `c₀`. This proves item
3.

Conversely, assume item 3 and begin with arbitrary homogeneous lifts. For
each nonzero product `bu=v`, write

`bũ=ṽ+δ(b,u)ω`.

Vanishing on collisions says that, for fixed output `v`, the scalar
`δ(b,u)` is independent of the factorization `(b,u)`; call it `δ_v`.
Replace the chosen lift of `v` by

`ṽ′=ṽ+δ_vω`.

This clears every correction on every nonzero product. These changes do not
alter outgoing products, because every radical basis element annihilates
`ω`; consequently all outputs can be cleared simultaneously, in any order.

For a zero product, lift independence gives

`bũ=φ([b|u])ω∈{0,c₀ω}={0,ω′}`.

Radical basis elements annihilate `ω′`, identities act as identities, and all
nonzero products now land on the chosen lift of their quotient basis output.
Thus `{ω′}∪{ũ′:u∈U}` is a pointed `𝔅`-lift, proving item 2. ∎

## Relation-functional interpretation

Choose arrow paths representing the elements of `𝔅`. A zero generator is a
quotient-zero concatenation, and a collision generator is the difference of
two concatenations representing the same quotient basis element. Multiplying
their chosen lifts in `A` leaves precisely their residual `S`-coordinate.
Therefore `φ_{A/B,𝔅}` is the binary multiplication representative of the
minimal-relation functional of the socle extension:

- collision values are its contour coordinates;
- zero-generator values are its quotient-zero-path coordinates.

Lemma 51.2 shows that these two kinds of coordinates contain the entire
pointed-lift obstruction; this is not merely a necessary test.

If all collision values and all zero-generator values vanished, the cleared
lifts would span a `B`-submodule complementary to `S`, so the pointed radical
extension would split. For the nonzero minimal-ideal class, at least one zero
coordinate is therefore nonzero once collisions have been cleared.

## What remains

The socle-induction theorem is now the following simultaneous basis-selection
statement:

> For every representation-finite minimal socle extension `A→B`, choose a
> normed basis `𝔅` of `B` for which the binary defect functional vanishes on
> collisions and has only one nonzero value on zero generators.

Finite spacing of the factorization annihilator `K_ξ` must be used to force
this normal form under changes of `𝔅`. The local lift-gauge itself is solved;
the remaining difficulty is the orbit of the binary functional under changes
of the quotient's normed multiplication table.

The criterion is characteristic-free. Accordingly, characteristic two can
enter only through the available change of base law—at the order-two
loop-square fold—not through the outputwise lift clearing proved here.

## Canonical implications

- The pointed-lift gate is equivalent to an exact finite `0/1` functional
  problem on zero products and collisions.
- All corrections on nonzero outputs clear independently; there is no hidden
  higher coherence after the collision coordinates vanish.
- The mesh/hammock route now has a precise target: force collision vanishing
  and one-level zero support for `φ`, rather than reconstruct an unspecified
  basis of `rad P_A`.
