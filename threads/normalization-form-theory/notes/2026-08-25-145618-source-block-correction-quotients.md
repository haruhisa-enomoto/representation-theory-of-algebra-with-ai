# Simultaneous source-block correction quotients are short chains

Date: 2026-08-25T14:56:18+09:00
Agent: codex

## Purpose

Claim 23 treats one admissible source line at a time. Its translation may
alter the quotient action on other source lines, so pointwise cokernels cannot
simply be placed side by side.

This note instead takes one whole admissible source subspace `U` and quotients
simultaneously by all morphisms which kill `U` in the quotient. The resulting
matrix-valued correction space is a module over the local algebra stabilizing
`U`. Finite constrainedness forces this module to have finitely many unit
orbits. A short elementary argument then shows that it is uniserial, and its
length is at most `dim U≤3`.

Thus simultaneous contamination inside one source object is not an arbitrary
matrix-space problem. It is one chain of at most three residual coordinates.
The remaining gluing problem occurs between different source blocks meeting
the same output and around closed gain transport.

## The simultaneous correction quotient

Work at a relative terminal layer

`0→T→N→^q Q→0`                                      `(79.1)`

of Claim 22, so `rad 𝒞·T=0`. Let `Q→K` be the map to the ultimate quotient.
Choose nonisomorphic indecomposables `X,Y` and a nonzero subspace

`U⊂Q(X)`

whose composite into `K(X)` is injective. Write `i:U↪Q(X)` for its inclusion
and choose a linear lift `s:U→N(X)`.

Define the stabilizer algebra

`A_U={a∈End_𝒞(X) | Q(a)U⊂U}`                       `(79.2)`

and let `ρ:A_U→End_k(U)` be the induced action. Since `End(X)` is local with
residue field `k`, so is `A_U`; its radical is

`J_U=A_U∩rad End(X)`.                               `(79.3)`

Indeed, an element of `A_U` with nonzero residue is a unit of `End(X)`, and
its inverse is a polynomial in that element and therefore still preserves
`U`.

Put

`D_{U,Y}={c∈𝒞(X,Y) | Q(c)U=0}`

and define

`τ_{U,Y}:D_{U,Y}→Hom_k(U,T(Y))`,

`τ_{U,Y}(c)=N(c)s`.                                 `(79.4)`

Because `X` and `Y` are nonisomorphic, every `c:X→Y` is radical, so `(79.4)`
is independent of the lift `s`.

Set

`C_{U,Y}=Hom_k(U,T(Y))/im τ_{U,Y}`.                 `(79.5)`

Precomposition makes this a right `A_U`-module. To check this assertion,
write

`N(a)s=sρ(a)+t_a`,  `t_a:U→T(X)`.

For `c∈D_{U,Y}` and `a∈A_U`, radical-triviality gives `N(c)t_a=0`, and hence

`τ_{U,Y}(ca)=τ_{U,Y}(c)ρ(a)`.                       `(79.6)`

Thus `im τ_{U,Y}` is stable under the right action.

### Proposition 79 — Simultaneous source-block chain theorem

The right `A_U`-module `C_{U,Y}` is uniserial and

`dim_k C_{U,Y}≤dim_k U≤dim_k K(X)≤3`.               `(79.7)`

#### Proof

For `h∈Hom_k(U,T(Y))`, consider the constrained graph lift

`F_h=(U,(s,h),X⊕Y)`                                 `(79.8)`

over the quotient space `(U,(i,0),X⊕Y)`. It is admissible because `U→K(X)`
is injective.

Suppose `F_h≅F_{h′}`. Write the object automorphism in blocks as in
Proposition 76. Its `X`-diagonal block is a unit `a∈A_U`, its induced domain
map is `ρ(a)`, its `Y`-diagonal block has residue `μ∈k×`, and its
`X→Y` block is some `c∈D_{U,Y}`. The `Y`-component of the lift equation gives

`τ_{U,Y}(c)+μh=h′ρ(a)`.                             `(79.9)`

Therefore isomorphic lifts have classes in `(79.5)` lying in the same
`A_U×`-orbit; the independent scalar `μ` is already supplied by scalar units
of `A_U`.

The constrained category has a finite spectroid, so the fixed-domain,
fixed-object family `(79.8)` contains only finitely many isomorphism classes.
Equation `(79.9)` consequently implies that `A_U×` has only finitely many
orbits on `C_{U,Y}`.

We use the following elementary local-algebra observation. If `A` is a
finite-dimensional local algebra with residue field `k` and a finite module
`C` has finitely many `A×`-orbits, then its submodules form a chain. Indeed,
two nonzero vectors are in the same unit orbit exactly when they generate
the same cyclic submodule. One implication is clear. For the other, if
`y=xa` and `yA=xA`, then `a` cannot belong to `rad A`, since otherwise
`xA=x(rad A)` would contradict Nakayama; hence `a` is a unit. Thus `C` has
only finitely many cyclic submodules. Every submodule is a finite sum of
cyclic submodules, so `C` has only finitely many submodules.

If two submodules were incomparable, their images in their sum modulo their
intersection would contain two disjoint simple submodules. Their sum is
`k²`, because `A/rad A=k`, and its infinitely many lines would lift to
infinitely many submodules of `C`. This contradiction proves that `C` is
uniserial. Apply the observation to `A=A_U` and `C=C_{U,Y}`.

It remains to bound the length. The `A_U`-module `U` has dimension `d=dim U`,
and all its composition factors are the unique simple module `k`. Hence

`ρ(J_U^d)U=0`.

By precomposition, the same radical power kills
`Hom_k(U,T(Y))` and its quotient `C_{U,Y}`. A nonzero uniserial module of
length `ℓ` has a strictly descending radical chain of length `ℓ`, so
`J_U^d C_{U,Y}=0` forces `ℓ≤d`. Every composition factor is one-dimensional,
therefore `dim C_{U,Y}=ℓ≤d`.

Finally, the injectivity of `U→K(X)` gives `d≤dim K(X)`, and Claim 2 gives
`dim K(X)≤3`. This proves `(79.7)`. ∎

## Interpretation

The quotient `(79.5)` measures all terminal correction matrices on one
admissible source block after all quotient-preserving `X→Y` changes have been
used simultaneously. Proposition 79 says that this quotient has a chain
basis

`c₁,…,c_ℓ`,  `ℓ≤3`,

adapted to the radical of the stabilizer algebra. In particular:

- there is no arbitrary represented matroid inside one source block;
- a radical stabilizer moves residual coordinates only downward along one
  chain; and
- after passing to successive chain quotients, every remaining coordinate is
  one-dimensional and the binary gain-graph reduction of Claim 24 applies.

This does not yet compare correction chains belonging to different source
objects. Several such chains may meet in the same target `T(Y)`, and extra
off-diagonal maps between the source objects may identify or couple them.
The next carrier should place all sources of one support-minimal collision or
zero circuit in one admissible direct sum. The separated-source case is
already governed by Claim 17; nonzero transports between the sources should
contract the chains or produce the closed gain cycle.

## Canonical implications

- Pointwise correction-line quotients can be replaced by a simultaneous
  source-block quotient without losing finite constrainedness.
- Every nonisomorphic source-target block has at most three residual
  correction coordinates, arranged in one uniserial chain.
- Higher-dimensional simultaneous behavior is radical depth, not branching;
  branching can occur only when several source blocks are glued.
- The remaining global theorem may be organized by contracting transports
  between short source chains and applying the gain-graph carrier test to the
  resulting closed components.
