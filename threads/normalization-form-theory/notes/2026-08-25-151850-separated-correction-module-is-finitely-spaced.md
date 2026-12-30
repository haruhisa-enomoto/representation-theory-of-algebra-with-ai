# The separated correction module is finitely spaced

Date: 2026-08-25T15:18:50+09:00
Agent: codex

## Purpose

Propositions 79–80 used graph families with one simultaneous correction
matrix. They proved that source-local correction quotients are short chains
and that separated multisource quotients are distributive. The same
construction with arbitrary source and target multiplicities realizes the
entire category of spaces on the correction module.

An additive projection from those admissible graph lifts to the correction
space category is essentially surjective and has radical kernel. It therefore
reflects indecomposability. Since the original constrained category has a
finite spectroid, so does the complete correction space category.

Thus the separated terminal correction module is itself finitely spaced. The
short-chain and distributive results are consequences of a stronger fact, and
the reduced rank-two action theorem applies recursively at the correction
level.

## Marked source aggregate

Work at a relative radical-trivial layer

`0→T→N→^qQ→0`                                      `(83.1)`

of Claim 22. Let `Q→K` be the ultimate quotient. Choose pairwise
nonisomorphic indecomposables `X₁,…,X_r` and nonzero subspaces

`U_i⊂Q(X_i)`

which inject into `K(X_i)`. Write

`Z_i=(U_i,i_i,X_i)`

for the associated injective `Q`-spaces. Each `Z_i` is indecomposable: its
endomorphism algebra is a unital subalgebra of the local algebra `End(X_i)`
and is therefore local. The `Z_i` are pairwise nonisomorphic.

Let `𝒜` be their additive closure inside the category of injective
`Q`-spaces. Fix an indecomposable `Y` not isomorphic to any `X_i`.

For an object

`Z=(U,i,X)∈𝒜`,

choose an additive lift `s_Z:U→N(X)` and put

`D_Y(Z)={c:X→Y | Q(c)i=0}`.

Define

`C_Y(Z)=Hom_k(U,T(Y))/{N(c)s_Z | c∈D_Y(Z)}.         `(83.2)`

If `α=(φ,a):Z→Z′` is a morphism of `Q`-spaces, precomposition by `φ`
induces

`C_Y(α):C_Y(Z′)→C_Y(Z)`.                            `(83.3)`

This is well defined. Indeed, if `c∈D_Y(Z′)`, then `ca∈D_Y(Z)`, and the
splitting correction in

`N(a)s_Z=s_Z′φ+t_α`,  `t_α:U→T(X′)`,

is killed by `N(c)` because `c` is radical and `rad 𝒞·T=0`. Hence

`N(c)s_Z′φ=N(ca)s_Z`.

Thus `C_Y` is a finite module on `𝒜^op`.

## Realization by admissible graph lifts

Let

`Z_n=⊕_i Z_i^{n_i}=(U_n,i_n,X_n)`

and let `V=k^m`. A `C_Y`-space on the object `Z_n` is a linear map

`f:V→C_Y(Z_n)`.                                    `(83.4)`

Choose the standard basis of `V` and representatives

`h_1,…,h_m:U_n→T(Y)`

of its images. Package them as

`h=(h_1,…,h_m):U_n→T(Y^m)`.

The corresponding `N`-space is

`F_h=(U_n,(s_n,h),X_n⊕Y^m)`.                       `(83.5)`

Its composite into `K(X_n⊕Y^m)` is `i_n` followed by the injective map to
`K(X_n)`, so every `F_h` belongs to the finitely constrained category.

Let `𝒢_Y` be the full additive category of all graph lifts `(83.5)`. There is
an additive projection

`Π:𝒢_Y→C_Y-Sp`                                     `(83.6)`

which is essentially surjective on objects. To define it on morphisms, write
an object morphism between two graph lifts in blocks relative to
`X_n⊕Y^m` and `X_{n′}⊕Y^{m′}`. The quotient equation makes its
`X_n→X_{n′}` block, together with the induced domain map, a morphism
`α:Z_n→Z_{n′}` in `𝒜`. The residue of its `Y^m→Y^{m′}` block is a matrix
`β:k^m→k^{m′}`.

The `Y`-component of the lifted morphism equation is

`N(c)s_n+βh=h′φ`,                                  `(83.7)`

where `c:X_n→Y^{m′}` is the lower-left block and `φ` is the domain map in
`α`. Modulo the translation subspace in `(83.2)`, equation `(83.7)` is
exactly the morphism equation for the pair `(β,α)` between the spaces
`(83.4)`. This defines `(83.6)`. Composition is inherited from block
composition and the functoriality in `(83.3)`.

### Proposition 83 — Separated correction finite-spacing theorem

The module `C_Y` on `𝒜^op` is finitely spaced.

#### Proof

We first show that `Π` reflects indecomposability. Let `F_h` be a graph lift
and consider the kernel of

`End_{𝒢_Y}(F_h)→End_{C_Y-Sp}(ΠF_h)`.                `(83.8)`

For an element of this kernel, the complete marked-source block `α` is zero
and the residue matrix `β` on the `Y`-summands is zero. Since `Y` is
nonisomorphic to every `X_i`, all remaining off-diagonal object blocks are
radical. The remaining `Y`-diagonal block is radical as well. Hence the
object component of the kernel lies in

`rad End_𝒞(X_n⊕Y^m)`,

and its domain component is zero. The kernel of `(83.8)` is therefore a
nilpotent ideal.

If `e` is an idempotent endomorphism of `F_h` and `Π(e)` is zero, then `e`
lies in this nilpotent ideal and is zero. If `Π(e)=1`, apply the same argument
to `1-e`. Thus an indecomposable object `ΠF_h` forces `F_h` to be
indecomposable.

Now choose one graph representative for every indecomposable `C_Y`-space.
The preceding paragraph makes every chosen graph lift indecomposable. If two
of the `C_Y`-spaces are nonisomorphic, their graph lifts cannot be
isomorphic, because `Π` sends every graph-lift isomorphism to a space
isomorphism. We have therefore injected the indecomposable isoclasses of
`C_Y-Sp` into the indecomposable isoclasses of the original finitely
constrained category.

The latter set is finite. Hence `C_Y-Sp` has a finite spectroid, which is the
definition that `C_Y` is finitely spaced. ∎

## Consequences

Proposition 83 strictly strengthens the earlier one-vector conclusions.

1. Claim 2 applied to the indecomposable objects `Z_i` shows directly that
   each `C_Y(Z_i)` is uniserial and has dimension at most three. This recovers
   Proposition 79.
2. One-line spaces on all direct sums recover the finite distributive
   submodule lattice of Proposition 80.
3. After quotienting `Ann(C_Y)`, Claim 3 gives a reduced multiplicative
   action basis of rank at most two for the entire separated correction
   module.

The third point is the decisive upgrade. Simultaneous correction matrices of
arbitrary size are governed by the same finite-spacing structure as the
original quotient hammock. The nonfolded terminal problem no longer requires
a separate classification of arbitrary distributive-module dependencies.

There remains a compatibility issue. The action basis of `C_Y` must be
matched with the already chosen action basis of `K` and with the actual
extension cocycle. Claim 3 guarantees a normal form for `C_Y` by itself; it
does not automatically make the two bases product-compatible in the ambient
category. This is now a two-flag compatibility problem between two
rank-at-most-two finitely spaced modules, not an unbounded carrier problem.

The repeated-target case `Y≅X_i` is intentionally absent. There the kernel of
`Π` need not lie in the radical because source and target copies share a
matrix block in the semisimple quotient. Claim 26 shows that its one-line
part still clears; Claim 27 computes the only expected two-column square
return. Proving that no other repeated-target compatibility survives remains
the fold-recognition theorem.

## Canonical implications

- The complete separated terminal correction module is finitely spaced.
- All matrix-sized separated correction configurations are controlled, not
  merely individual vectors or submodules.
- The rank-two action-basis theorem applies recursively to terminal
  correction modules.
- The remaining nonfolded gate is compatibility of two rank-two action
  structures (`K` and `C_Y`); the remaining folded gate is the repeated-target
  two-column return.
