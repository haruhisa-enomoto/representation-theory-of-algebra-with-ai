# Vertex corners are truncated polynomial rings, and square returns clear when `2` is invertible

Date: 2026-08-25T16:52:35+09:00
Agent: codex

## Purpose

Claim 10 computes the local loop-square correction under the extra
assumption `ρ⁴=0`. The first part of that local picture does not require a
truncation at degree four.

For every primitive vertex `e` of a representation-finite algebra, the
corner `eAe` is itself representation-finite and has at most one loop. It is
therefore a truncated polynomial algebra. Inside such a corner, every
element with leading term `ρ²` has a formal square root when `2` is
invertible. Thus no higher odd or even correction at a square return can
survive outside characteristic two.

Characteristic two is different for the literal Frobenius reason: the square
of a polynomial in `ρ` contains only even powers. The remaining structure
theorem must therefore prove that a competing primitive return has only the
cubic odd residue of claim 10, rather than assuming the degree-four
truncation at the outset.

## Proposition 93 — Vertex-corner theorem

Let `A` be a basic finite-dimensional representation-finite algebra over an
algebraically closed field, and let `e` be primitive. Then for some `N≥1`

`eAe≅k[ρ]/(ρᴺ)`.

Here `N=1` is allowed and gives the semisimple corner `k`.

**Status:** `proved/agent`.

### Proof

Put `R=eAe`. The induction functor on left modules

`F=Ae⊗_R−:mod R→mod A`

is fully faithful. Indeed, its right adjoint is `e(−)`, and the adjunction
unit is the natural isomorphism

`M→e(Ae⊗_R M)=eAe⊗_R M≅M`.

Hence

`Hom_A(FM,FN)≅Hom_R(M,N)`.

In particular, an indecomposable `R`-module has local endomorphism ring if
and only if its induced `A`-module does, so induction preserves
indecomposability and isomorphism classes. Representation-finiteness of `A`
therefore implies representation-finiteness of `R`.

Let `J=rad R` and `S=R/J≅k`. If

`d=dim_k J/J²=dim_k Ext¹_R(S,S)`

were at least two, every nonzero extension class would give a nonsplit
length-two module with top and socle `S`. Such a module is indecomposable,
and two of them are isomorphic exactly when their extension classes differ
by the scalar actions on top and socle. Thus `ℙ(Ext¹_R(S,S))` would provide
infinitely many indecomposable isoclasses. This contradicts the
representation-finiteness of `R`. Hence `d≤1`.

Concretely, for `0≠ℓ∈(J/J²)*`, take a basis `v,w` and define
`rv=ℓ(r)w`, `rw=0` for `r∈J`, while `1` acts identically. Its radical is
the unique line `kw`, so an isomorphism between two such modules preserves
that line and identifies the two functionals only up to a nonzero scalar.
This justifies the projective parameter assertion without fixing a chosen
extension sequence.

If `d=0`, Nakayama's lemma gives `J=0`, so `R=k`. Suppose `d=1` and choose
`ρ∈J∖J²`. Since `J=kρ+J²`, multiplication and induction on radical depth
give

`Jᵐ=kρᵐ+Jᵐ⁺¹`

for every `m`. The powers of `ρ` therefore span `R`, and the homomorphism

`k[x]→R`,  `x↦ρ`,

is surjective. The element `ρ` is nilpotent. Its minimal polynomial is
`xᴺ` for its nilpotency index `N`, so the kernel is `(xᴺ)`. This proves the
claim. ∎

## Proposition 94 — Arbitrary-depth square-return theorem

Let

`R=k[ρ]/(ρᴺ)`

and let

`w=Aρ²+B₃ρ³+⋯+B_{N-1}ρᴺ⁻¹`,  `A≠0`.               `(94.1)`

Allow a change of loop generator

`ρ′=aρ+c₂ρ²+⋯+c_{N-1}ρᴺ⁻¹`,  `a≠0`,               `(94.2)`

and a nonzero rescaling of `w`.

1. If `char(k)≠2`, there are choices in `(94.2)` and `η∈k×` such that

   `ηw=(ρ′)²`.

2. If `char(k)=2`, every square in `rad²R` belongs to

   `kρ²+kρ⁴+kρ⁶+⋯`.

   In particular, a nonzero coefficient of an odd power of `ρ` is an
   obstruction to being a square after any change `(94.2)` and rescaling.

**Status:** `proved/agent`.

### Proof

Rescale `(94.1)` by `A⁻¹` and write

`A⁻¹w=ρ²u`,

where `u∈1+ρR` is a unit.

Assume first that `2` is invertible. We construct a truncated square root

`v=1+d₁ρ+d₂ρ²+⋯`

of `u`. The coefficient of `ρᵐ` in `v²` has the form

`2d_m+q_m(d₁,…,d_{m-1})`.

After `d₁,…,d_{m-1}` have been chosen, there is therefore a unique `d_m`
making this coefficient equal to that of `u`. The finite recursion gives
`v²=u` in `R`. Set `ρ′=ρv`. Then `ρ′` has the form `(94.2)` and

`(ρ′)²=ρ²v²=A⁻¹w`.

Now suppose `char(k)=2`. Since `R` is commutative,

`(aρ+c₂ρ²+c₃ρ³+⋯)²=a²ρ²+c₂²ρ⁴+c₃²ρ⁶+⋯`.

All cross terms vanish, so every square has only even powers in the original
coordinate `ρ`. This statement already includes every allowed changed
generator `(94.2)`. Rescaling cannot create an odd coefficient. ∎

## Consequences for the repeated-return gate

The repeated-return recognition problem now splits more sharply.

1. **Recognition of the square.** A support-minimal folded compatibility
   must be shown to identify the two factor variables of one product. After
   contraction this gives a loop generator `ρ` and a competing return whose
   leading term is `ρ²`.
2. **Characteristic not two.** Once item 1 is proved, Proposition 94 clears
   the entire higher correction at once, without a bound on the Loewy length
   of `eAe`.
3. **Characteristic two.** The possible obstruction is the odd part

   `B₃ρ³+B₅ρ⁵+⋯`.

   Claim 10 proves the desired zero/nonzero dichotomy when the structure
   theorem forces `ρ⁴=0`. The remaining local burden is therefore to exclude
   higher odd terms at a primitive competing return, or to show that they
   reduce to the cubic marked site.

The last point is a better target for a bounded local classification than
the previous assumption `ρ⁴=0`: a computation should derive the truncation
or reduction from representation-finiteness and the return axioms.

## Canonical implications

- Every endomorphism corner at a primitive vertex is uniserial and generated
  by one loop.
- Outside characteristic two, arbitrary-depth corrections of a recognized
  loop square have no local invariant.
- Characteristic-two square defects are exactly odd-power terms before the
  remaining representation-finite return restrictions are imposed.
- The local classification no longer needs to assume degree-four truncation
  on the characteristic-not-two side.
