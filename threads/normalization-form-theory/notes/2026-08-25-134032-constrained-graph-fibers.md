# Constrained graph fibers force local translation surjectivity

Date: 2026-08-25T13:40:32+09:00
Agent: codex

## Purpose

The terminal criterion leaves collision vectors and represented-matroid
circuits. To use representation-finiteness one must work with the original
finitely constrained pair, not only its finitely spaced quotient. This note
gives an exact affine chart for that constrained category.

Over an injective quotient space, all avoiding lifts are graphs of maps into
the old subfunctor. Their isomorphisms form an explicit affine action. For a
one-dimensional quotient space over an indecomposable object, the action is
by translations coming from radical endomorphisms. Finite constrainedness
forces those translations to be surjective.

Consequently, no obstruction supported on one quotient line can survive.
Only incompatibility among several locally removable corrections—a circuit
or holonomy—can be genuine.

## Graph charts for avoiding spaces

Let `𝒞` be a finite Hom-finite Krull–Schmidt category and let

`0→L→M→^q Q→0`                                      `(61.1)`

be an exact sequence of finite-dimensional `𝒞`-modules. An `M`-space
`(V,f,X)` avoids `L` exactly when `qf` is injective.

Fix an injective `Q`-space

`Z=(V,u,X)`,  `u:V↪Q(X)`,

and choose a linear lift `s:V→M(X)` with `qs=u`. Every avoiding `M`-space
projecting to `Z` is uniquely

`F_h=(V,s+h,X)`,  `h∈H_Z:=Hom_k(V,L(X))`.

For a morphism

`α=(φ,a):(V,u,X)→(V′,u′,X′)`

of injective `Q`-spaces, choose lifts `s,s′` and define

`c_s(α)=M(a)s-s′φ∈Hom_k(V,L(X′))`.

### Proposition 61 — Affine graph-fiber action

A pair `α=(φ,a)` is a morphism `F_h→F_{h′}` if and only if it is a morphism
of the quotient spaces and

`c_s(α)+L(a)h=h′φ`.                                `(61.2)`

For fixed `Z`, the isomorphism classes in its graph fiber are exactly the
orbits of `Aut_Q(Z)` on `H_Z` under

`h↦(c_s(α)+L(a)h)φ⁻¹`.                             `(61.3)`

#### Proof

The morphism condition in the constrained space category is

`M(a)(s+h)=(s′+h′)φ`.

Applying `q` gives `Q(a)u=u′φ`, the quotient-space condition. Subtracting
the chosen lifts leaves precisely `(61.2)`. If `α` is invertible as a
quotient-space morphism and satisfies `(61.2)`, the same equation for its
inverse follows by composition, so it is an isomorphism of the lifted spaces.
Solving `(61.2)` for `h′` gives `(61.3)`. ∎

The functions `c_s` form the usual affine `1`-cocycle; changing the splitting
`s` changes it by a coboundary. The orbit set itself is intrinsic.

## Brick fibers

### Corollary 61.1 — Brick-fiber obstruction

If `End_Q(Z)=k`, then every orbit in `(61.3)` is a singleton. Consequently,
if `H_Z≠0`, the constrained category contains an affine family of pairwise
nonisomorphic bricks `F_h`.

#### Proof

Every automorphism of `Z` is `λ(1_V,1_X)`. For this scalar automorphism,
`c_s=0`, `L(a)=λ`, and `φ=λ`; formula `(61.3)` fixes every `h`. Moreover
`End(F_h)` embeds into `End_Q(Z)` by forgetting the lift condition and
contains the scalar identities, so it equals `k`. Distinct parameters give
nonisomorphic bricks. ∎

This is a useful sufficient witness, but invisible endomorphisms in
`Ann(Q)` often prevent a one-line quotient space from being a brick. The next
calculation accounts for them exactly.

## One-line fibers and radical translations

Assume now that

`rad 𝒞·L=0`,                                        `(62.1)`

as at the terminal annihilator layer. Let `X` be indecomposable and choose
`0≠u∈Q(X)`. Put

`Z_u=(k,u,X)`

and choose a lift `s∈M(X)` of `u`. Define the radical line stabilizer

`N_u={r∈rad End_𝒞(X) | Q(r)u=0}`

and the translation map

`τ_u:N_u→L(X)`,  `r↦M(r)s`.

It is independent of the chosen lift `s`, because radical endomorphisms kill
`L(X)`.

### Proposition 62 — Exact one-line orbit quotient

Two graph lifts `F_h` and `F_{h′}`, with `h,h′∈L(X)`, are isomorphic if and
only if

`h′-h∈im τ_u`.

Every `F_h` is indecomposable. Hence the isomorphism classes in the fiber over
`Z_u` are naturally the affine quotient

`L(X)/im τ_u`.                                      `(62.2)`

#### Proof

An endomorphism of `Z_u` is a pair `(λ,a)` satisfying `Q(a)u=λu`. Write the
residue of `a` in the local algebra `End(X)/rad End(X)=k` as `c`. Then

`a=c1_X+r`,  `r∈rad End(X)`.

The operator `Q(r)` is nilpotent. Since

`Q(r)u=(λ-c)u`,

its eigenvalue on the line `ku` must be zero. Thus `λ=c` and `r∈N_u`.
The pair is invertible exactly when `λ≠0`.

For such an isomorphism, equation `(61.2)` becomes

`λh′=M(r)s+λh`,

because `(62.1)` gives `L(r)=0`. Therefore

`h′-h=λ⁻¹τ_u(r)∈im τ_u`.

Conversely, if `h′-h=τ_u(r)`, the unit `1_X+r` together with `1_k` gives the
required isomorphism. This proves `(62.2)`.

The endomorphism ring of `F_h` maps to the local ring `End(Z_u)`. Its
nonunits have scalar component zero and radical object component, hence are
nilpotent; every element with nonzero scalar component is invertible and its
inverse again satisfies the graph equation. Thus `End(F_h)` is local and
`F_h` is indecomposable. ∎

### Corollary 63 — Local translation surjectivity

If the pair `(M,L)` is finitely constrained over an infinite field, then

`τ_u:N_u→L(X)`

is surjective for every indecomposable `X` and every nonzero `u∈Q(X)`.

#### Proof

If the cokernel were nonzero, `(62.2)` would contain infinitely many affine
cosets. Proposition 62 would then give infinitely many pairwise nonisomorphic
indecomposable avoiding spaces, contradicting finite constrainedness. ∎

## Meaning for terminal normalization

Corollary 63 says that every individual terminal correction vector can be
absorbed by a radical endomorphism stabilizing any chosen nonzero quotient
line. Thus a one-column obstruction is never genuine in a
representation-finite minimal-ideal problem.

This does **not** yet normalize several corrections simultaneously. Choosing
translations for one quotient line can change the choices available at
another line or at another object. The remaining obstruction is exactly the
failure to choose the local preimages under all `τ_u` compatibly. A
support-minimal failure is therefore a closed compatibility configuration:

- a collision whose two local translations disagree around a return path; or
- a matroid circuit whose locally chosen translations have nontrivial
  monodromy.

This turns the next theorem into a brick-realization problem of bounded local
rank:

> **Circuit-carrier theorem.** A support-minimal incompatible family of local
> translation choices yields an injective quotient `Q`-space `Z` whose graph
> fiber has a nonzero parameter not moved by `Aut_Q(Z)`, unless the carrier is
> the order-two loop-square fold.

If `Z` is a brick, Corollary 61.1 immediately supplies the forbidden affine
family. More generally Proposition 61 reduces the assertion to an exact
orbit computation. Since every `Q(X)` has dimension at most three and its
action basis has rank at most two, the local matrices of a carrier are already
bounded; what remains unbounded is only the length of a possible closed
carrier. A band construction should handle arbitrary length, while a computer
check is appropriate only after a human reduction bounds the primitive local
vertices.

## Canonical implications

- Avoiding lifts over a fixed injective quotient space form an explicit
  affine orbit problem.
- A brick quotient space with one nonzero flag direction gives an immediate
  affine family of indecomposable avoiding spaces.
- At a radical-trivial terminal layer, finite constrainedness forces every
  one-line translation map `τ_u` to be surjective.
- The first genuine obstruction is therefore simultaneous holonomy among
  several locally removable corrections, not any individual terminal vector.
